# mph/Swift-Qwen4-35B-A3B-MXFP8-BF16

## Resumen

Swift-Qwen4-35B-A3B-MXFP8-BF16 es una cuantización de precisión mixta del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune de Qwen/Qwen4-35B-A3B orientado a reducir el gasto de tokens en razonamiento. Lo publica el usuario mph y se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. La relevancia del checkpoint está en que combina expertos enrutados en MXFP8 (FP8 E4M3 con escala E8M0 compartida por bloques de 32 elementos) con el resto de componentes en BF16, incluida la tabla N-gram PLE, lo que permite servir el modelo completo con un contexto de 1.048.576 tokens en una única GPU de 96 GiB.

El modelo conserva el layout Qwen4MoeForConditionalGeneration: 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con top-8 más un experto compartido, hyper-connections de 4 vías, una capa PLE y una cabeza MTP de 1 capa. Es un modelo multimodal image-text-to-text, por lo que acepta entradas de imagen y texto. La licencia es Apache 2.0.

El checkpoint pesa unos 77 GiB en disco, con aproximadamente 38 GiB de pesos residentes en GPU y la tabla PLE BF16 (unos 38,15 GiB) en RAM de host, recolectada por token. Está verificado en una NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con la imagen vllm/vllm-openai:qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Qwen4MoeForConditionalGeneration: 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados top-8 + experto compartido, hyper-connections 4 vías, capa PLE, cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros del Hub está sin verificar) |
| Parametros activos | no disponible (MoE con top-8 sobre 256 expertos enrutados, sin cifra publicada) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 por bloque de 32) en gate_proj/up_proj/down_proj de expertos enrutados; BF16 en el resto; KV cache NVFP4; caché del indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, config de cuantización modelopt MIXED_PRECISION) |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido que alterna 30 capas Gated DeltaNet (atención lineal) con 10 capas de atención dispersa, e incorpora un indexador QSA en la atención dispersa. Cada capa MoE tiene 256 expertos enrutados con activación top-8 más un experto compartido, y el modelo usa hyper-connections de 4 vías. Dispone de una capa PLE con tabla N-gram de 128 shards de 160.003.584 elementos cada uno (unos 38,15 GiB) y una cabeza MTP de una capa para decodificación especulativa. El modelo base es un finetune de Qwen/Qwen4-35B-A3B entrenado para gastar menos tokens en razonamiento.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica de este checkpoint es la receta de cuantización: MXFP8 sin calibración de activaciones, eligiendo por bloque de 32 elementos el exponente redondeado a par o un paso menor según el error cuadrático de reconstrucción, y manteniendo en BF16 la torre de visión, embeddings, lm_head, hyper-connections, Gated DeltaNet, atención dispersa e indexador QSA, experto compartido, routers, cabeza MTP y toda la capa PLE. La decodificación especulativa usa MTP con 3 tokens de borrador.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (el finetune está optimizado para reducir tokens de razonamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4, sin cifras publicadas en esta ficha).
- Tool calling y function calling: la imagen de vLLM incluye el parser de tool calls qwen4 y el flag --enable-auto-tool-choice.
- Razonamiento multi-paso y uso como agente, con parser de razonamiento qwen4 en el servidor.
- Contexto ultralargo de hasta 1.048.576 tokens, con caché de prefijos habilitable.
- Decodificación especulativa con MTP (3 tokens de borrador) para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos largos y bases de código completas: con 1.048.576 tokens de contexto y caché de prefijos, el modelo puede ingerir repositorios o expedientes enteros en una sola petición y responder preguntas sobre ellos sin trocear el contenido.
- Asistentes con tool calling en producción: el servidor vLLM con parser qwen4 y elección automática de herramientas permite integrar el modelo en flujos que consultan APIs, bases de datos o sistemas internos.
- Agentes multi-paso: la cabeza MTP con decodificación especulativa y el parser de razonamiento facilitan bucles de planificación y ejecución con latencia reducida.
- Atención al cliente multimodal: al aceptar image-text-to-text, puede gestionar conversaciones multi-turno con capturas de pantalla o fotos de producto además de texto, aprovechando el contexto largo para mantener el historial.
- Generación de código en pipelines de CI/CD: el tool calling y el contexto extenso permiten revisar diffs, ejecutar análisis estáticos vía herramientas y proponer parches con el repositorio completo como contexto.
- Despliegue en una sola GPU de 96 GiB: gracias a la cuantización mixta, un equipo con RTX PRO 6000 Blackwell puede servir el modelo completo con contexto máximo y unas 6 secuencias concurrentes a longitud completa, sin clúster multi-GPU.
- Evaluación de fidelidad de cuantizaciones: el checkpoint sirve como referencia práctica para medir la divergencia KL frente al BF16 en pipelines de compresión de modelos.

## Benchmarks y rendimiento

La model card solo publica una evaluación de divergencia KL frente al modelo BF16 de referencia (ukisai/Swift-Qwen4-35B-A3B), sobre 136 contextos retenidos de 2.048 tokens (278.392 posiciones puntuadas), con intervalos de confianza bootstrap sobre 48 clústeres de origen.

| Candidato | KLD media | IC 95% bootstrap | Mediana | Top-1 |
|---|---|---|---|---|
| Este checkpoint | 0,022603 | [0,018139; 0,027969] | 0,005853 | 94,24% |
| mph/Swift-Qwen4-35B-A3B-MXFP8 | 0,023369 | [0,018706; 0,029035] | 0,006047 | 94,18% |
| ukisai/Swift-Qwen4-35B-A3B-FP8 | 0,023372 | [0,018702; 0,029014] | 0,005992 | 94,21% |

Por estrato, la KLD media en el estrato literario es 0,041977 para este checkpoint, frente a 0,043479 para MXFP8. La diferencia frente a las otras dos variantes es de aproximadamente 0,00077 puntos, con intervalos solapados, por lo que la mejora en fidelidad distribucional es pequeña. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Disco: aproximadamente 77 GiB para el checkpoint completo.
- VRAM: unos 38 GiB de pesos residentes en GPU; hay que reservar espacio adicional para la caché KV NVFP4 y la caché del indexador QSA en FP8.
- RAM de host: unos 38,15 GiB para la tabla PLE BF16, que se recolecta por token desde CPU.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Con utilización de memoria de 0,95 cabe el contexto completo de 1.048.576 tokens y unas 6 secuencias concurrentes a longitud máxima.
- En SM 12.0 los expertos enrutados usan MarlinExperts (W8A16), porque los kernels MXFP8 MoE de SM100 requieren compute capability 10.x.
- Despliegue: imagen vllm/vllm-openai:qwen4 con frontend Rust (VLLM_USE_RUST_FRONTEND=1), --trust-remote-code, --enable-prefix-caching, --kv-cache-dtype nvfp4, --attention-config.indexer_kv_dtype fp8 y configuración especulativa MTP. El flag --language-model-only permite servir solo texto sin la torre de visión.
- Latencia y throughput: no disponibles. La decodificación especulativa con 3 tokens MTP está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| mph/Swift-Qwen4-35B-A3B-MXFP8-BF16 | no disponible (MoE top-8) | 1.048.576 | MXFP8 expertos + BF16 resto, PLE BF16 | Apache 2.0 | KLD media 0,022603; top-1 94,24% |
| mph/Swift-Qwen4-35B-A3B-MXFP8 | no disponible (MoE top-8) | 1.048.576 | MXFP8 expertos, PLE FP8 | Apache 2.0 | KLD media 0,023369; top-1 94,18% |
| ukisai/Swift-Qwen4-35B-A3B-FP8 | no disponible (MoE top-8) | 1.048.576 | FP8 | Apache 2.0 | KLD media 0,023372; top-1 94,21% |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | no disponible (MoE top-8) | 1.048.576 | BF16 | Apache 2.0 | Referencia de fidelidad; requiere más memoria |

## Limitaciones y advertencias

- La mejora de fidelidad frente a las variantes MXFP8 y FP8 es pequeña y los intervalos bootstrap se solapan; no debe interpretarse como una ventaja significativa.
- La evaluación KL usa posiciones teacher-forced y no cubre trazas multi-turno muestreadas ni la caché KV NVFP4 del servidor, por lo que el comportamiento real en producción puede diferir.
- La tabla PLE BF16 en RAM de host añade latencia de recolección por token y requiere unos 38,15 GiB de memoria de sistema; un host con poca RAM degradará el rendimiento.
- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0; en esa GPU se usa MarlinExperts W8A16, lo que puede afectar al throughput esperado.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se publican datos sobre sesgos, riesgo de alucinación ni cobertura idiomática; deben evaluarse empíricamente antes de un despliegue en producción.
- El modelo base es un finetune orientado a razonamiento abreviado; para tareas que exigen cadenas de razonamiento muy largas puede quedarse corto frente al Qwen4 original.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4 deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/mph/Swift-Qwen4-35B-A3B-MXFP8-BF16
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante MXFP8: https://huggingface.co/mph/Swift-Qwen4-35B-A3B-MXFP8
- Variante FP8: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
