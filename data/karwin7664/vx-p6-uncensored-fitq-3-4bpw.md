# karwin7664/VX-P6-Uncensored-FITQ-3.4bpw

## Resumen

VX-P6-Uncensored-FITQ-3.4bpw es una cuantización GGUF de precisión mixta (3,50 bits por peso) del modelo Qwen/Qwen3.8-Flash-Next, concretamente sobre la variante sin censura orcarouter/Qwen3.8-Flash-Next-Uncensored. El modelo lo publica el usuario karwin7664 (ecosistema VoltaXceed/CUDAXceed) y emplea el esquema propietario FITQ-128 (Hadamard-trellis, sin calibración ni imatrix), diseñado para ejecutarse de forma nativa en GPUs Volta (V100/Titan V) mediante el motor VoltaXceed.

El modelo base es una arquitectura MoE identificada como `qwen4exp`, con 176.943.899.520 parámetros totales según los metadatos del Hub. El repositorio ocupa 85,7 GB y separa los shards de GPU (55,04 GB a 3,50 bpw) de un componente PLE en IQ4_NL de 28,80 GB residente en RAM, lo que permite operar el modelo en configuraciones de 64 GB de VRAM (4× V100-16GB, 2× V100-32GB o combinaciones 16+16+32 GB).

Su relevancia radica en que demuestra que un modelo MoE de ~177.000 millones de parámetros puede servir en hardware Volta (arquitectura sin soporte nativo para la mayoría de cuantizaciones modernas) gracias a tipos de tensor FITQ propios y a decodificación especulativa MTP incluida (`mtp.vxd`, 1,89 GB). Está orientado a generación de texto conversacional en inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta `qwen4exp`, base Qwen3.8-Flash-Next) con decodificación especulativa MTP |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (soporte f16 KV documentado en 4× V100-16GB) |
| Tipos de cuantizacion | FITQ-128 trellis (FITQ_T3 en gate/up, FITQ_T3P5 en down), Q8_0 en proyecciones densas, BF16 en router, IQ4_NL en PLE; 3,50 bpw global |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (licencia "other"; enlace LICENSE en el repo) |
| Formato de pesos | GGUF (tipos de tensor propietarios FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento original: los datos disponibles indican que este es un artefacto de cuantización derivado de orcarouter/Qwen3.8-Flash-Next-Uncensored (a su vez derivado de Qwen/Qwen3.8-Flash-Next) y de la ruta GGUF de mradermacher. No se detallan número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base.

La innovación técnica está en la cuantización: FITQ-128 (FITQ 1.0) es un esquema trellis con transformada de Hadamard que no requiere calibración ni matriz de importancia. La receta combina `FITQ_T3` para las proyecciones gate/up y `FITQ_T3P5` para down, mantiene Q8_0 sin pérdida en las proyecciones densas del bloque MoE y el router en BF16 (SQNR de 15,87/19,18 dB). Los pesos se decodifican de forma nativa en VoltaXceed; `llama.cpp` estándar no soporta los tipos FITQ-128 y existe una variante compatible con llama.cpp (tier T4 IQ4XS/IQ4NL). El repo incluye además un drafter MTP universal (`mtp.vxd`) y admite drafters auxiliares `4+1` como karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino con 128K de contexto.
- Variante "uncensored": sin las restricciones de rechazo habituales del modelo base.
- Arquitectura MoE, con mayor eficiencia de cómputo por token en escenarios de alta concurrencia.
- Decodificación especulativa mediante drafter MTP incluido (`mtp.vxd`) y compatibilidad con drafters auxiliares 4+1, que reducen la latencia en GPUs Volta donde no hay Tensor Cores compatibles con fp16/bf16 acelerado.
- Without-loss projections densas en Q8_0 y router BF16, que preservan la precisión de enrutamiento del MoE.
- No se documenta soporte de tool calling ni function calling, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de un MoE de ~177.000 millones de parámetros en clústeres de V100: el esquema FITQ-128 permite ejecutar el modelo en 4× V100-16GB (64 GB) con KV en f16 até 128K, un escenario inviable con cuantizaciones convencionales en Volta.
- Generación conversacional multilingüe (en/ko/zh): la ventana de 128K permite mantener historiales extensos y documentos de referencia sin truncar.
- Servicio de chat de bajo rechazo: la variante uncensored está pensada para aplicaciones que necesitan respuestas sin filtros editoriales (áreas creativas,�קר, pruebas aquel), con responsabilidad del operador sobre el contenido.
- Investigación sobre cuantización trellis: el repo sirve como referencia práctica de FITQ-128 (3,50 bpw) frente a imatrix (NL3-CNY256) o Q8_0, con métricas KL y argmax documentadas.
- Prototipado con drafters especulativos: la integración de `mtp.vxd` y los drafters 4+1 permite medir speedups de decodificación sobre hardware Volta.
- Ante falta de datos sobre tool calling o agentes, no se recomienda como nodo de un pipeline de agentes sin validar previamente en VoltaXceed.

## Benchmarks y rendimiento

Solo se han publicado métricas de fidelidad de la cuantización respecto a Q8_0 en 307 posiciones (teacher-forced), no benchmarks de tarea.

| Metrica | Valor FITQ-128 3,4bpw | Referencia NL3-CNY256 imatrix |
|---|---|---|
| KL_mean | 0,01124 | 0,02789 (2,48× peor) |
| KL_med | 0,00029 | 0,00114 (3,93× peor) |
| argmax | 303/307 (98,7 %) | no disponible |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~55,04 GB en shards de GPU; el componente PLE (28,80 GB, IQ4_NL) reside en RAM.
- Configuraciones objetivo: 64 GB de VRAM totales, p. ej. 4× V100-16GB, 2× V100-32GB o 16+16+32 GB.
- Contexto largo: soporte documentado de KV f16 en 128K sobre 4× V100-16GB.
- GPUs objetivo: Volta (V100, Titan V) como build principal; compatibles con Ampere (A100, RTX 30), Turing (T4, 2080 Ti), Ada (RTX 40, L40S) y Hopper/Blackwell mediante los forks correspondientes.
- No cabe en una GPU consumer individual (RTX 4090 de 24 GB insuficiente).
- Motor de despliegue: VoltaXceed (branch `feat/qfn-fitq-2p5-4p5`, >= v0.1.8) o el hub unificado CUDAXceed; no compatible con `llama.cpp` estándar para los tipos FITQ-128.
- Latencia: no disponible; se cita un speedup por decodificación especulativa con MTP sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.4bpw | 176.9B (MoE) | 128K | FITQ-128 3,50 bpw | qwen-community-1.0 | HF (2.097 descargas) |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | 128K | IQ4XS/IQ4NL (llama.cpp) | qwen-community-1.0 | HF |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16/FP16 | qwen-community-1.0 | HF |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | BF16 | qwen-community-1.0 | HF |

No se dispone de otros MoE comparables de tamaño similar con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,50 bpw introduce pérdida frente a BF16/Q8_0; las métricas KL documentadas son respecto a Q8_0, no al modelo original.
- La variante uncensored elimina las salvaguardas del modelo base; el operador asume la responsabilidad legal y ética del contenido generado.
- Licencia qwen-community-1.0: restricciones específicas que deben revisarse en el LICENSE antes de uso comercial.
- Sin soporte documentado de tool calling ni de capacidades de agente; no apta para pipelines de función si no se valida previamente.
- Solo se documentan idiomas en/ko/zh; el castellano no está declarado como soportado.
- Requiere motor específico (VoltaXceed/CUDAXceed); no funciona en `llama.cpp` estándar ni en vLLM/TGI convencionales, lo que reduce portabilidad y soporte.
- Tamaño del repo 85,7 GB y dependencia de 64 GB de VRAM + 28,80 GB de RAM; el despliegue exige infraestructura dedicada.
- Riesgo de alucinación inherente a modelos conversacionales de gran tamaño; no se han publicado benchmarks de tarea que acoten su calidad.
- Repo con 0 likes y autor individual; el mantenimiento y la actualización del soporte dependen de una sola persona.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter MTP auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar DFlash: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
