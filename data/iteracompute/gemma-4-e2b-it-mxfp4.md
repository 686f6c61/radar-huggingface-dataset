# IteraCompute/gemma-4-E2B-it-MXFP4

## Resumen

gemma-4-E2B-it-MXFP4 es una cuantizacion de pesos del modelo multimodal google/gemma-4-E2B-it, publicada por IteraCompute. Se trata de una version cuantizada en formato OCP MXFP4 (esquema E2M1 con escalas compartidas E8M0 en grupos de 32 y precision mixta W4A16) orientada a reducir la huella de memoria manteniendo la torre de vision, la torre de audio, las proyecciones PLE, los embeddings y las capas de normalizacion en BF16 nativo.

El objetivo de la publicacion es facilitar el despliegue del modelo fuente en aceleradores de distintos fabricantes (Blackwell, ROCm y CPU) reduciendo el tamano del artefacto de 9,54 GiB a 7,01 GiB (un 26,6 % menos), lo que traslada el requisito minimo de una GPU de 16 GB a una GPU de 6-8 GB. La intencion declarada por el autor es ser la primera cuantizacion estandar MXFP4 de este modelo base.

Su relevancia practica ahora reside en que permite ejecutar un modelo any-to-any (texto, imagen y audio) en hardware de consumo compacto mediante vLLM y compressed-tensors, aunque el repositorio no aporta todavia benchmarks ni metricas de calidad de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any (Gemma4ForConditionalGeneration): torre de vision, torre de audio y backbone de lenguaje transformer |
| Parametros totales | No disponible (el autor no verifica el recuento; artefacto cuantizado de 7,01 GiB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32768 tokens segun el ejemplo de despliegue con vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32, escala compartida E8M0, W4A16) en 245 matrices lineales del backbone; BF16 nativo en vision, audio, PLE, embeddings y normas |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), compresion con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un modelo condicional multimodal de la familia Gemma 4 con pipeline any-to-any: recibe y genera texto, imagenes y audio. Esta publicacion no entrena el modelo, sino que aplica una cuantizacion post-entrenamiento sobre el checkpoint fijado en la revision `4adf15748de9e1a0097b6274cee9c15836c41c37`.

La cuantizacion actua sobre 245 matrices lineales del backbone de lenguaje, empaquetadas en 0,92 GiB, siguiendo la especificacion OCP MX v1.0 con elementos E2M1 y escalas E8M0 compartidas cada 32 elementos. Se preservan en BF16 nativo (6,09 GiB) la torre de vision, la torre de audio, las tablas y proyecciones PLE, los `embed_tokens`, `layer_scalar` y todas las capas de normalizacion. El autor reporta una relacion senal-ruido de reconstruccion de pesos (SQNR) media de 18,953 dB (minimo 17,96 dB, error RMSE equivalente del 11,28 %) medida sobre 2256 tensores de salida, y una auditoria de integridad con `SHA256SUMS` sin valores NaN ni Inf.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 32768 tokens de contexto.
- Comprension de imagenes a traves de la torre de vision.
- Comprension de audio a traves de la torre de audio.
- Procesamiento any-to-any: combinacion de entradas y salidas de texto, imagen y audio.
- Soporte multilingue (ingles, chino y otros idiomas).
- Compatibilidad declarada con endpoints y con el pipeline `any-to-any` de transformers.
- Soporte de tool calling y razonamiento agente no detallado en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir imagenes, audio y texto en una misma conversacion y responder en texto con hasta 32768 tokens de contexto, suficiente para historiales de soporte largos con capturas o grabaciones adjuntas.
- Transcripcion y analisis de audio en local: al mantener la torre de audio en BF16 y el backbone en MXFP4, se puede transcribir y resumir grabaciones en una GPU de 6-8 GB, sin depender de servicios externos.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o paginas escaneadas combinando la torre de vision con generacion de texto estructurado.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la reduccion de huella a 7,01 GiB permite servir el modelo en tarjetas de 6-8 GB con vLLM y `compressed-tensors`, recomendable para prototipos y entornos de desarrollo.
- Asistente de escritorio integrado: el autor comercializa IteraBot, un asistente de escritorio, y este checkpoint esta pensado como modelo local ejecutable en ese tipo de aplicacion con consentimiento de memoria reducido.
- Procesamiento por lotes de contenido multimedia en un solo nodo: con vLLM y `--gpu-memory-utilization 0.90` se pueden atender varios flujos de imagen y audio simultaneos siempre que la VRAM disponible sea suficiente.
- Evaluacion comparativa de cuantizacion MXFP4: util como referencia reproducible para medir el impacto de MXFP4 en un modelo multimodal, dado que el autor publica SQNR y sumas SHA256 verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El model-index del autor esta vacio y no aparecen puntuaciones de MMLU, HumanEval, GSM8K ni evaluciones multimodales.

Como unica metrica de calidad se reporta la fidelidad de reconstruccion de pesos:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion | 18,953 dB |
| SQNR minimo | 17,96 dB |
| RMSE equivalente | 11,28 % |
| Tensores evaluados | 2256 |
| Referencia | google/gemma-4-E2B-it @ 4adf15748de9e1a0097b6274cee9c15836c41c37 |

## Requisitos de hardware

- VRAM estimada: el artefacto cuantizado ocupa 7,01 GiB (7,52 GB) en 3 shards, por lo que la inferencia necesita aproximadamente 8 GB de VRAM considerando overhead de activaciones y KV cache.
- GPU minima recomendada por el autor: una tarjeta de 6-8 GB, frente a una de 16 GB para el BF16 original.
- Cabe en GPU de consumo: si, en modelos de 8 GB o superiores (el autor cita 6-8 GB como objetivo). No se detallan modelos concretos.
- Aceleradores soportados: NVIDIA Blackwell, AMD ROCm y aceleradores de Open Compute, todo con vLLM y `compressed-tensors`.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`), `transformers>=4.51.0` y `compressed-tensors`. No se menciona soporte de llama.cpp ni de Ollama.
- Comando de ejemplo proporcionado:
  ```bash
  vllm serve IteraCompute/gemma-4-E2B-it-MXFP4 \
    --dtype bfloat16 \
    --max-model-len 32768 \
    --gpu-memory-utilization 0.90
  ```
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Precision | Huella en disco | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| google/gemma-4-E2B-it | BF16 | 9,54 GiB (1 shard) | No especificado en esta ficha | Apache 2.0 | vLLM en BF16, GPU de 16 GB |
| IteraCompute gemma-4-E2B-it-MXFP4 | MXFP4 W4A16 + BF16 protegidos | 7,01 GiB (3 shards) | 32768 (ejemplo vLLM) | Apache 2.0 | vLLM + compressed-tensors, GPU de 6-8 GB |
| IteraCompute gemma-4-E2B-it-NVFP4 | NVFP4 | No disponible | No disponible | Apache 2.0 | vLLM en NVIDIA Blackwell, segun el autor |

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce perdida de calidad; el SQNR medio de 18,953 dB indica una reconstruccion aproximada de los pesos y no garantiza que las tareas complejas rindan como el modelo BF16.
- No se han publicado benchmarks de tarea, por lo que no se puede cuantificar el impacto real en razonamiento, codigo o percepcion multimodal.
- El SQNR minimo de 17,96 dB sugiere que algunos tensores presentan una degradacion superior a la media.
- El modelo base puede alucinar; no se documentan tecnicas adicionales de mitigacion.
- El soporte de tool calling, razonamiento agente y otros comportamientos no se describe en la informacion disponible; deben validarse antes de usarse en produccion.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los terminos de google/gemma-4-E2B-it para usos concretos.
- Las capacidades multilingues declaradas se centran en ingles y chino; el rendimiento en otros idiomas no esta documentado.
- El autor recomienda vLLM y compressed-tensors; otros motores no estan probados y pueden no reconocer los tensores MXFP4.
- La model card incluye promocion de productos del autor (plataforma API, IteraBot, Microsoft Store) que no aportan garantias tecnicas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-E2B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Edicion NVFP4 del mismo modelo: https://huggingface.co/IteraCompute/gemma-4-E2B-it-NVFP4
- Coleccion de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Especificacion OCP MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/57_colab_gemma_4_e2b_it_nvfp4_mxfp4.ipynb
- IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
