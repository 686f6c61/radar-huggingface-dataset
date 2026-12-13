# mph/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16

## Resumen

ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16 es una cuantizacion de precision mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un ajuste fino de Qwen/Qwen4-35B-A3B orientado a reducir el numero de tokens dedicados al razonamiento. El checkpoint lo publica el usuario mph y se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0, combinando pesos MXFP8 (E4M3 con escala E8M0 por bloque de 32 elementos) en los expertos enrutados con una tabla N-gram PLE en BF16.

El modelo conserva la arquitectura original Qwen4MoeForConditionalGeneration: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 vias, una capa PLE y una cabeza MTP de una capa. La longitud de contexto es de 1.048.576 tokens y admite entrada image-text-to-text gracias a su torre de vision.

La relevancia de esta ficha radica en que documenta una receta de cuantizacion mixta que reduce el peso en disco a unos 77 GiB y los pesos residentes en GPU a unos 38 GiB, manteniendo la tabla PLE en RAM de host (38,15 GiB). El autor reporta una divergencia KL frente al BF16 de referencia de 0,025297 con un top-1 del 93,99%, lo que la situa como una alternativa practica para desplegar el modelo a contexto completo en una sola GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen4MoeForConditionalGeneration): 30 capas Gated DeltaNet + 10 de atencion dispersa, 256 expertos enrutados (top-8) + experto compartido, hyper-connections 4 vias, capa PLE, cabeza MTP de 1 capa |
| Parametros totales | 56.823.261.808 |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados, sin cifra oficial de parametros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala E8M0 por bloque de 32) en gate_proj/up_proj/down_proj de expertos enrutados; BF16 en el resto (torre de vision, embeddings, lm_head, hyper-connections, Gated DeltaNet, atencion dispersa, experto compartido, routers MoE, cabeza MTP y tabla PLE N-gram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 82,5 GB; checkpoint de unos 77 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido con 40 capas: 30 capas basadas en Gated DeltaNet (atencion lineal con conv1d e in_proj_qkv, in_proj_z, in_proj_a, in_proj_b y out_proj) y 10 capas de atencion dispersa con un indexador QSA (index_qk_proj). El bloque MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, y se complementa con hyper-connections de 4 vias (attn_hyper_connection, mlp_hyper_connection, hyper_connection_mixer), una capa PLE con tabla N-gram y una cabeza MTP de una capa para decodificacion especulativa.

ThinkingCap-Qwen4-35B-A3B es un ajuste fino de Qwen4-35B-A3B entrenado para gastar menos tokens en razonamiento, segun la model card del autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La innovacion tecnica de este checkpoint concreto es la receta de cuantizacion mixta de ModelOpt: MXFP8 solo en las proyecciones de los expertos enrutados, sin calibracion de activaciones, eligiendo por bloque de 32 elementos el exponente redondeado o uno menor segun el error cuadratico de reconstruccion. El resto de modulos permanece en BF16, incluida la tabla PLE N-gram (128 shards de 160.003.584 x 128, unos 38,15 GiB), que se mantiene en RAM de host y se recolecta por token.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento reducido respecto al modelo base, segun el objetivo del ajuste fino ThinkingCap.
- Entrada image-text-to-text: incluye torre de vision (model.visual) en BF16, por lo que procesa imagenes junto con texto.
- Codigo y matematicas: capacidades heredadas de la familia Qwen4, sin datos especificos publicados en esta ficha.
- Tool calling y function calling: el servidor vLLM del autor habilita --enable-auto-tool-choice con --tool-call-parser qwen4.
- Razonamiento multi-paso y agentes: parser de razonamiento qwen4 y decodificacion especulativa MTP con 3 tokens de borrador.
- Capacidades multilingues: no disponible.
- Contexto largo: ventana de 1.048.576 tokens, con soporte de prefix caching en vLLM.
- Decodificacion especulativa MTP integrada en el checkpoint (cabeza mtp* en BF16).
- Servicio solo texto opcional mediante --language-model-only, que omite la torre de vision.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 1.048.576 tokens de ventana, manteniendo el historial completo de la conversacion sin truncar y con prefix caching para reducir el coste de reprocesar el prefijo.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text, permite procesar informes, facturas o capturas junto con texto en una sola llamada, adecuado para extraccion de datos estructurados en pipelines documentales.
- Generacion de codigo en produccion: el soporte de tool calling con el parser qwen4 y la integracion con vLLM permiten conectarlo a herramientas de compilacion, linters o APIs internas dentro de pipelines de CI/CD.
- Agentes autonomos multi-paso: la cabeza MTP con 3 tokens especulativos y el parser de razonamiento permiten cadenas de razonamiento y llamadas a herramientas con menor latencia por token generado.
- Asistente de investigacion sobre corpus largos: con contexto de un millon de tokens, puede resumir y responder preguntas sobre libros tecnicos, expedientes o bases de conocimiento completas en una sola sesion.
- Despliegue en una sola GPU para inference de vision-lenguaje: con unos 38 GiB de pesos residentes y la tabla PLE en RAM, encaja en una RTX PRO 6000 Blackwell de 96 GiB, lo que facilita entornos de desarrollo y prototipado sin clúster multi-GPU.
- Servicio de solo texto de alto rendimiento: con --language-model-only se omite la torre de vision y se reduce el coste de memoria, util para chatbots o clasificacion de texto a gran escala.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si publica una evaluacion de divergencia KL frente al BF16 de referencia, con vocabulario completo y sin top-k, sobre 136 contextos retenidos de 2.048 tokens (278.392 posiciones puntuadas):

| Candidato | KLD media | IC bootstrap 95% | Mediana | Top-1 |
|---|---|---|---|---|
| Este checkpoint | 0,025297 | [0,020235, 0,031350] | 0,006253 | 93,99% |
| mph/ThinkingCap-Qwen4-35B-A3B-MXFP8 | 0,026109 | [0,020753, 0,032601] | 0,006452 | 93,95% |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 0,026264 | [0,020827, 0,032864] | 0,006449 | 93,98% |

La diferencia puntual es de 0,000812 menos que el checkpoint MXFP8 y 0,000967 menos que el FP8, aunque los intervalos bootstrap se solapan. Los estados ocultos se capturan tras el mixer de hyper-connection final y se reproducen por una cabeza LM BF16 compartida; las lineales se desquantizan a BF16 y las posiciones son teacher-forced. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 38 GiB de pesos residentes en GPU; el checkpoint ocupa unos 77 GiB en disco.
- RAM de host: unos 38,15 GiB para la tabla PLE N-gram en BF16, que se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0, por lo que los expertos enrutados usan MarlinExperts (W8A16).
- Cache KV: NVFP4 para el KV cache y FP8 para el cache del indexador QSA; el checkpoint no almacena escalas KV y se apoya en las escalas QAT de Qwen4.
- Cabe en GPU consumer: no disponible confirmacion; por el volumen de pesos y la RAM de host requerida, no es viable en GPUs consumer convencionales de 24-48 GiB.
- Opciones de despliegue: imagen vllm/vllm-openai:qwen4 con frontend Rust (VLLM_USE_RUST_FRONTEND=1), carga como modelopt_mixed, prefix caching, decodificacion especulativa MTP con 3 tokens y parsers qwen4 de tool-call y razonamiento. No se documentan opciones para llama.cpp, Ollama o TGI.
- Memoria y concurrencia: con --gpu-memory-utilization 0.95 cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint | 56.823.261.808 | 1.048.576 | MXFP8 + BF16 (PLE BF16) | 0,025297 | apache-2.0 | Hugging Face (mph) |
| mph/ThinkingCap-Qwen4-35B-A3B-MXFP8 | no disponible | 1.048.576 | MXFP8 + FP8 (PLE FP8) | 0,026109 | no disponible | Hugging Face (mph) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | no disponible | 1.048.576 | FP8 | 0,026264 | no disponible | Hugging Face (bottlecapai) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | no disponible | 1.048.576 | BF16 | referencia | no disponible | Hugging Face (bottlecapai) |

## Limitaciones y advertencias

- La evaluacion publicada mide solo divergencia KL frente al BF16 en contextos teacher-forced; no cubre trazas multi-turno muestreadas ni el efecto del cache KV NVFP4 del servidor.
- Los intervalos bootstrap de KLD se solapan entre los tres checkpoints comparados, por lo que la mejora frente a MXFP8 y FP8 no es estadisticamente concluyente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste fino de Qwen4, hereda los sesgos del modelo base y de sus datos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las precauciones habituales en produccion.
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero no se documentan los idiomas soportados ni el rendimiento por idioma.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos originales de Qwen4.
- Requiere GPU con suficiente VRAM y unos 38 GiB de RAM de host para la tabla PLE; no es desplegable en entornos sin ese margen de memoria.
- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0; en esa GPU se usa MarlinExperts (W8A16), lo que puede afectar al rendimiento esperado.
- El checkpoint se ha verificado con una imagen concreta de vLLM (vllm/vllm-openai:qwen4); otras versiones pueden no cargar el formato modelopt_mixed correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Checkpoint MXFP8 previo: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8
- Checkpoint FP8 del autor original: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
