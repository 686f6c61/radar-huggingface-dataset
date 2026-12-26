# karwin7664/VX-P6-Uncensored-T6-Q6K-Q80

## Resumen

VX-P6-Uncensored-T6-Q6K-Q80 es una cuantizacion GGUF de alta fidelidad (clase Q6/Q7, 7,21 bpw sin PLE) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664 bajo el ecosistema de motores de inferencia Xceed. El modelo base procede de Qwen (serie Qwen3.8-Flash-Next), y las etapas intermedias son orcarouter/Qwen3.8-Flash-Next-Uncensored y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF. Se trata de un modelo de arquitectura MoE con 176.943.899.520 parametros totales en pesos.

La relevancia de esta publicacion radica en que ofrece pesos en tipos GGUF estandar (gate/up en Q6_K, down en Q8_0) que corren de forma nativa tanto en llama.cpp como en VoltaXceed, un fork optimizado para GPU Volta (V100). Incluye ademas un borrador especulativo universal `mtp.vxd` de 1 capa (1,89 GB) y emplea decodificacion especulativa y MTP. Su principal restriccion es el enorme huella de memoria: 114,18 GB en shards de GPU mas 28,80 GB de PLE residente en RAM (142,98 GB en total), lo que lo limita a despliegues multi-GPU o con offload masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (serie Qwen3.8-Flash-Next, familia qwen4exp) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan pruebas de prefill hasta 32K) |
| Tipos de cuantizacion | Q6_K (gate/up), Q8_0 (down), 2D F32 convertidos a BF16, PLE en IQ4_NL; 7,21 bpw no-PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF (7 shards, aprox. 142,98 GB totales) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen3.8-Flash-Next, con 176.943.899.520 parametros totales y una arquitectura de tipo qwen4exp. La cuantizacion se realizo desde cero sobre la variante sin censura y emplea unicamente tipos GGUF estandar: gate y up en Q6_K, down en Q8_0, todos los tensores 2D F32 promovidos a BF16, y las capas PLE cuantizadas en IQ4_NL (28,80 GB residentes en RAM). El resultado son 114,18 GB en shards de GPU y 28,80 GB en RAM.

No se dispone de informacion publicada sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta el uso de decodificacion especulativa mediante un borrador `mtp.vxd` de una capa (huella 5a393b88a1ee86be, 0 discrepancias), compatible con VoltaXceed >= v0.1.4 y con optimizaciones especificas para Volta (offload AVX2 de Q6_K con 11,96x de mejora, prefill Q6_K/Q8_0 T64 y margen de crecimiento multi-etapa de 192 MB).

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento multi-paso y conversaciones multi-turno.
- Arquitectura MoE con decodificacion especulativa mediante el borrador `mtp.vxd` incluido.
- Variante sin censura (uncensored), con menor rechazo de consultas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineacion: al ser una variante sin censura, sirve para estudiar el comportamiento del modelo ante prompts que la version original rechazaria, y para comparar respuestas con la variante base.
- Evaluacion de cuantizacion near-lossless: util para medir la perdida de calidad de un esquema Q6/Q8 frente a los pesos originales en tareas de generacion en ingles, coreano y chino.
- Despliegue en infraestructura Volta (V100): el modelo esta optimizado para VoltaXceed con offload AVX2 y prefill T64, lo que permite aprovechar clusters de V100 existentes que no pueden ejecutar kernels modernos.
- Servicio conversacional multilingue en coreano y chino: el soporte de en/ko/zh permite atender usuarios de esas tres comunidades con un unico modelo.
- Experimentacion con decodificacion especulativa: el borrador `mtp.vxd` incluido permite medir aceleracion de decode con un drafter de una capa en pipelines de investigacion.
- Inferencia por lotes con contexto largo: con prefill mediate hasta 32K y throughput alto en shards en GPU, resulta adecuado para tareas de resumen o analisis de documentos largos en offload multi-GPU.
- Integracion como backend compatible con endpoints: la etiqueta endpoints_compatible permite conectarlo a servidores HTTP compatibles con la API de diseno (`vx serve` en VoltaXceed).

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad de modelo) sobre V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0.30:

| Hardware y modo | Decode (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| 4x V100-16GB NVLink (64 GB offload en RAM, PP-4) | 95,02 tok/s (64,53 s) | no disponible |
| 6x V100-16GB (96 GB, 2 PIX x8 + 4 NV2 offload, PP-6) | 87,28 tok/s (70,25 s) | 273,6 / 560,0 / 659,9 tok/s (49,7 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los shards de GPU ocupan 114,18 GB y las capas PLE requieren 28,80 GB de RAM adicionales; el total del repo es de 144,9 GB.
- Configuracion documentada: 4x V100-16GB con 64 GB de offload en RAM (PP-4) y 6x V100-16GB con 96 GB de offload (PP-6).
- Recomendado para GPUs de 80 GB o superiores en multi-GPU (A100, H100, B200) o para clusters Volta/Turing/Ampere/Ada/Blackwell mediante los forks Xceed.
- No cabe en GPU de consumo (RTX 4090 de 24 GB o similares) salvo con offload masivo o usando las variantes compactas de la misma familia (NL3-XXS de 48 GB, NL3-CNY256 de 64 GB, T4 de 80 GB).
- Opciones de despliegue: VoltaXceed (`./build-volta/vx chat` y `vx serve`), llama.cpp estandar, y el hub unificado CUDAXceed. La compatibilidad con vLLM, Ollama o TGI no esta documentada.
- Latencia y throughput: 87-95 tok/s en decode con spec decoding en configuraciones de 4-6 V100; prefill de hasta 659,9 tok/s a 32K en 6x V100.

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | GPU / RAM | Decode documentado | Licencia |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T6-Q6K-Q80 (este) | 176.943.899.520 | Q6K/Q8_0, 7,21 bpw | 114 GB GPU + 28,8 GB RAM | 87-95 tok/s (4-6x V100) | qwen-community-1.0 |
| VX-P6-NL3-XXS (48 GB, Base) | no disponible | 2,96 bpw | 46,5 GB GPU + 28,8 GB PLE | no disponible | qwen-community-1.0 |
| VX-P6-Uncensored-NL3-XXS | no disponible | 2,96 bpw | 46,5 GB GPU + 28,8 GB PLE | 187,24 tok/s (3x) / 272,70 tok/s (4x) | qwen-community-1.0 |
| VX-P6-NL3-CNY256 (Base) | no disponible | 3,55 bpw | 55,5 GB GPU + 28,8 GB PLE | 295,50 / 318,64 tok/s | qwen-community-1.0 |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | 3,55 bpw | 55,5 GB GPU + 28,8 GB PLE | 297,48 / 315,47 tok/s; 32K 5.850 tok/s | qwen-community-1.0 |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | 4,36 bpw | 70,6-71,3 GB GPU + 28,8 GB PLE | no disponible | qwen-community-1.0 |

## Limitaciones y advertencias

- El modelo es una variante sin censura: puede producir contenido que los modelos alineados rechazarian, con implicaciones legales y de seguridad en produccion.
- La cuantizacion Q6/Q8 es near-lossless segun el autor, pero no se han publicado benchmarks de calidad que lo verifiquen.
- Requiere entre 114 y 143 GB de memoria combinada de GPU y RAM, lo que limita su despliegue a infraestructura profesional.
- Solo soporta en, ko y zh; el castellano no aparece entre los idiomas declarados.
- La licencia qwen-community-1.0 (etiqueta "other") impone condiciones que deben revisarse antes de un uso comercial.
- La compatibilidad de ejecucion depende de los forks Xceed; llama.cpp funciona pero sin las optimizaciones de prefill y offload descritas.
- El borrador especulativo `mtp.vxd` tiene un unico autor y huella; no hay evidencia independiente de su estabilidad fuera de VoltaXceed.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
