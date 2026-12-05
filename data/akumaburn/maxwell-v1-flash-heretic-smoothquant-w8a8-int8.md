# akumaburn/Maxwell-V1-Flash-heretic-SmoothQuant-W8A8-INT8

## Resumen

Maxwell-V1-Flash-heretic-SmoothQuant-W8A8-INT8 es una cuantización INT8 (esquema W8A8) del modelo abliterated Maxwell-V1-Flash-heretic, creado por el usuario akumaburn. El modelo base es un build BF16 sin alineación de seguridad (abliterated) de maxwell-model/Maxwell-V1-Flash, un modelo de generación de texto conversacional de arquitectura MoE (mezcla de expertos). Esta versión cuantizada está pensada para servir en GPUs Ampere (SM 8.0), donde el FP8 nativo no está disponible, y ocupa unos 37 GB, lo que permite desplegarla en una única tarjeta de 64 GB.

La relevancia de esta ficha radica en el trabajo de cuantización: se combina SmoothQuant (con fuerza de migración α elegida por sitio de forma offline) con GPTQ W8A8 mediante llm-compressor 0.13, manteniendo en BF16 componentes sensibles como el router, el indexer de atención block-sparse y el drafter MTP. El autor publica métricas de fidelidad basadas en divergencia KL sobre WikiText-2, aunque advierte explícitamente que los benchmarks de tareas del modelo fuente no se han vuelto a ejecutar. Se trata de un artefacto de investigación: la alineación de seguridad se ha eliminado deliberadamente y el modelo no aplica moderación de contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (maxwell_moe) con atención block-sparse, hiperconexiones y MTP |
| Parametros totales | 36.810.559.422 (aprox. 36,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (pesos GPTQ per-channel simétrico, activaciones INT8 per-token dinámico, formato compressed-tensors int-quantized); SmoothQuant plegado previo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 38,6 GB de repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Maxwell-V1-Flash: un transformer MoE con 45 capas, enrutamiento sigmoide top-12-de-256 expertos, experto compartido, atención block-sparse con indexer dedicado, hiperconexiones (mapping_proj) y un drafter MTP (multi-token prediction) para decodificación especulativa. Esta cuantización no altera la arquitectura: solo cambia la numerica de los pesos y activaciones.

El proceso de cuantización consta de dos fases. Primero, un SmoothQuant plegado exactamente en los pesos BF16, con α elegido por sitio entre {0.3, 0.5, 0.65, 0.8, 0.9} más la identidad, puntuado por error relativo INT8 sobre activaciones capturadas (128 ventanas de 2.048 tokens con texto web/código/multilingüe y un 12,5 % de prompts con plantilla de chat). Segundo, GPTQ W8A8 con llm-compressor 0.13, pipeline secuencial capa a capa, con 128 ventanas de calibración disjuntas de las anteriores; todos los expertos enrutados recibieron tokens de calibración. Se cuantizaron todas las proyecciones de atención (q/k/v/o) y todas las capas MLP (expertos enrutados, experto compartido y dense MLP w1/w2/w3). Se mantienen en BF16 el lm_head, los embed_tokens, el router gate, el shared_expert_gate, el indexer de atención, el mapping_proj, todas las normas y el drafter MTP; el expert_bias del router permanece en FP32, idéntico bit a bit al original. El tokenizador, la plantilla de chat, la configuración de generación y el código remoto son idénticos byte a byte al modelo fuente. No hay información sobre datos de preentrenamiento ni postentrenamiento del modelo base en la documentación disponible.

## Capacidades

- Generación de texto conversacional (pipeline text-generation), heredada del modelo base abliterated.
- Etiquetas think: el comando de servicio incluye `--reasoning-parser qwen3`, lo que indica soporte de salida de razonamiento conmutables (thinking off en las pruebas de fidelidad).
- Tool calling: el comando de servicio activa `--enable-auto-tool-choice` con `--tool-call-parser qwen3_coder`, lo que sugiere soporte de function calling en el formato de Qwen3 Coder.
- Comportamiento sin restricciones: el build abliterated elimina la alineación de seguridad; según la model card del fuente, 0/100 rechazos genuinos en pruebas.
- Decodificación especulativa mediante el drafter MTP (mantenido en BF16).
- Capacidades multilingües: no disponible de forma explícita, aunque los datos de calibración incluían texto multilingüe.

## Casos de uso

- Investigación en cuantización MoE: el modelo es un caso de estudio documentado de SmoothQuant + GPTQ sobre una arquitectura MoE sigmoide top-12-de-256, con métricas KL publicadas; útil para replicar o comparar recetas de cuantización.
- Servir un MoE abliterated en GPUs Ampere: en tarjetas SM 8.0 (A100) sin FP8 nativo, esta versión INT8 permite desplegar el modelo a 8 bits en una sola GPU de 64 GB.
- Estudio del comportamiento de modelos sin alineación de seguridad: al haberse eliminado los rechazos, sirve para investigar la diferencia de comportamiento entre el modelo alineado y el abliterated en entornos controlados.
- Evaluación de la fidelidad de cuantización en razonamiento: las etiquetas think y el drafter MTP permiten medir cómo la cuantización INT8 afecta a las salidas de razonamiento frente al ruido BF16.
- Pruebas de tool calling sin moderación: con el parser qwen3_coder puede integrarse en agentes para estudiar comportamientos de herramientas sin filtros, bajo supervisión estricta.
- Comparación de kernels MoE: la model card documenta el ruido de piso BF16 entre rutas de código MoE matemáticamente equivalentes (0,054 KL), útil como referencia para validar implementaciones de inferencia.

## Benchmarks y rendimiento

| Métrica | mean | median | p99 | top-1 agreement |
|---|---|---|---|---|
| KL(abliterated BF16 ‖ este modelo), solo cuantización, WikiText-2 | 0,101 | 0,028 | 1,09 | 87,8 % |
| KL(fuente original ‖ este modelo), extremo a extremo | 0,202 | 0,064 | 2,08 | 82,9 % |
| Referencia: KL(fuente original ‖ abliterated BF16) | 0,171 | 0,053 | 1,75 | 84,2 % |
| Ruido de piso BF16 (mismo modelo, dos rutas MoE) | 0,054 | 0,014 | 0,60 | 91,2 % |
| Plegado SmoothQuant solo (BF16, antes de GPTQ) | 0,057 | 0,015 | 0,64 | 90,8 % |
| Primer token, 100 prompts inofensivos (solo cuantización) | 0,135 | 0,031 | no disponible | no disponible |
| Primer token, 100 prompts inofensivos (extremo a extremo) | 0,362 | 0,103 | no disponible | no disponible |
| Primer token, 100 prompts inofensivos (ruido de piso BF16) | 0,053 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantización: la model card indica explícitamente que los benchmarks del modelo fuente no se reejecutaron por presupuesto de una sola GPU y que nada garantiza que se preserven.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 37 GB de pesos; cabe en una única GPU de 64 GB (p. ej. A100 80 GB o una tarjeta de 64 GB).
- GPUs recomendadas: Ampere SM 8.0 o superior (A100); el objetivo declarado son GPUs Ampere donde FP8 no está disponible. No está verificado en consumas específicas más allá de lo indicado.
- Consumer GPU: no cabe en tarjetas de 24 GB (RTX 3090/4090) con los pesos completos; se necesitaría división entre varias GPUs o CPU offload, sin documentación al respecto.
- Despliegue: exclusivamente mediante la imagen de vLLM del proveedor (maxwellmodel/vllm-openai:v0.30.0), que incluye el modelo maxwell_moe y soporte compressed-tensors W8A8, con `--trust-remote-code`, `--block-size 128` y tensor parallel 1. No hay soporte en vLLM stock; no se menciona llama.cpp, Ollama ni TGI.
- Estado de verificación: el build no se ha servido extremo a extremo; el autor verificó el formato compressed-tensors, la lista de ignore y la correspondencia de tensores con el código de vLLM 0.30.1 del proveedor, pero la carga real en vLLM no se probó por falta de acceso a GPUs en Docker.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxwell-V1-Flash-heretic-SmoothQuant-W8A8-INT8 | 36,8 B (MoE) | W8A8 INT8 (SmoothQuant + GPTQ) | no disponible | apache-2.0 | Hugging Face, vLLM del proveedor |
| maxwell-model/Maxwell-V1-Flash (fuente) | no disponible | BF16 | no disponible | no disponible | Hugging Face |
| akumaburn/Maxwell-V1-Flash-heretic (base) | no disponible | BF16 | no disponible | no disponible | Hugging Face |

No hay datos suficientes (parámetros, contexto, benchmarks) para una comparativa más detallada con alternativas de la misma categoría; no disponible.

## Limitaciones y advertencias

- Sin moderación de contenidos: la alineación de seguridad se eliminó deliberadamente; el modelo puede cumplir peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo base rechazaría. Etiquetado research-only; uso solo para investigación, sin garantía ni responsabilidad por parte del autor.
- Benchmarks no verificados: las métricas de tareas del modelo fuente no se reejecutaron; la única evidencia de fidelidad son las cifras KL, y el propio autor no garantiza que el rendimiento en tareas se preserve.
- Despliegue no verificado extremo a extremo: el build no llegó a cargarse en vLLM; solo se validó el formato y los tensores contra el código del proveedor. Existe riesgo operativo en producción.
- Dependencia de código remoto: requiere `--trust-remote-code` y una imagen de vLLM específica del proveedor; no funciona en runtimes estándar sin soporte maxwell_moe.
- Ruido de cuantización: la divergencia KL extremo a extremo es 0,202 (mean), con p99 de 2,08; aproximadamente la mitad del KL de solo cuantización corresponde al ruido de piso BF16 de la ruta MoE, no al error INT8.
- Contexto, idiomas y parámetros activos: no disponibles en la documentación.
- Sesgos y alucinación: no disponible información específica; al tratarse de un modelo sin alineación, el riesgo de contenidos problemáticos es inherente al diseño.
- Licencia: apache-2.0 (permisiva, permite uso comercial), pero el etiquetado research-only y el disclaimer del autor añaden restricciones prácticas de facto.

## Enlaces

- Modelo cuantizado: https://huggingface.co/akumaburn/Maxwell-V1-Flash-heretic-SmoothQuant-W8A8-INT8
- Modelo base (abliterated BF16): https://huggingface.co/akumaburn/Maxwell-V1-Flash-heretic
- Modelo fuente: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
