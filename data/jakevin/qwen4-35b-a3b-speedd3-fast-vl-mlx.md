# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX es una cuantización de precisión mixta en formato MLX del modelo vision-language Qwen4-35B-A3B, publicado por el usuario Jakevin. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con 55.960 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica el sufijo A3B. Esta variante concreta está pensada para ejecución local en hardware Apple Silicon mediante la librería MLX, incorporando además el codificador visual completo en BF16 sin cuantizar.

La relevancia de esta ficha radica en que combina un modelo multimodal de gran tamaño con una receta de cuantización agresiva (4 bits en la mayoría de pesos, 2 bits en la tabla PLE de 20B n-gram) que reduce el payload a 27,62 GB, manteniendo el encoder visual íntegro en BF16. Esto permite ejecutar inferencia imagen-texto en Macs con memoria unificada alta, algo que el modelo original en BF16 no permitiría en ese tipo de equipos.

El repositorio incluye mediciones empíricas sobre Apple M4 Pro (perplejidad, KL frente a la referencia, velocidad de prefill y decode) y se distribuye bajo licencia Apache-2.0, heredada del modelo base. Es una opción orientada a desarrolladores que necesitan prototipar aplicaciones multimodales en local sin depender de GPUs dedicadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + QSA), hiper-conexiones y tabla PLE de n-gramas |
| Parametros totales | 55.964.573.296 |
| Parametros activos | ~3.000 millones (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine gs64 (expertos enrutados, proyecciones DeltaNet y QSA, expertos compartidos), 6-bit (lm_head), 8-bit (hiper-conexiones, in_proj_a/b de DeltaNet, embed_tokens), 2-bit (tabla PLE de 20B n-gramas), BF16 (encoder visual, routers, norms, conv1d, indexador QSA) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27.620 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con mecanismos de atención híbridos. La model card de esta cuantización menciona explícitamente componentes Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z y out_proj) y QSA (con proyecciones q/k/v/o), además de hiper-conexiones (hc_*) y una tabla PLE (Probabilistic Lookup Embedding) de n-gramas de 20B entradas. Esta combinación sugiere una mezcla de atención lineal/eficiente con atención estándar, orientada a reducir el coste computacional en contexto largo. El modelo incluye un vision tower independiente con 333 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La presente variante no ha sido reentrenada: es una cuantización de los pesos BF16 oficiales de Qwen/Qwen4-35B-A3B, por lo que sus capacidades y sesgos heredan los del modelo original. La innovación técnica de esta publicación es la receta de cuantización mixta denominada Speed-D3, que asigna distinto número de bits según la sensibilidad de cada componente (4 bits en expertos, 2 bits en la tabla PLE para ahorrar 5,12 GB frente a 4 bits, 8 bits en embeddings y proyecciones sensibles, BF16 en routers y encoder visual) y que según el autor mantiene una perplejidad de 7,6974 frente a una referencia de 7,2608.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text), gracias al vision tower BF16 incluido.
- Razonamiento multi-turno en formato conversacional.
- Procesamiento de prompts multimodales con tokens especiales de visión (vision_start, image_pad, vision_end).
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de trust_remote_code.
- Compatibilidad con mlx-lm estándar en modo solo texto (ignora el vision tower) y con el PR mlx-lm#2141 para entrada imagen+texto.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta una imagen junto a un prompt de texto y genera una descripción o respuesta, adecuado para prototipos de etiquetado o accesibilidad en Macs con memoria unificada suficiente para los 27,62 GB del payload.
- Asistentes conversacionales multilingües inglés-chino: al soportar ambos idiomas de forma nativa, sirve para chatbots de atención al cliente en entornos bilingües, ejecutados en estación de trabajo local.
- Procesamiento de documentos con capturas o diagramas: combinando el encoder visual BF16 con el decodificador MoE, se pueden extraer descripciones de gráficos o pantallas en flujos de documentación técnica.
- Investigación y evaluación de cuantizaciones: el repositorio publica métricas de perplejidad, KL y top-1 frente a la referencia, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización mixta en modelos MoE multimodales.
- Desarrollo offline en entornos sin GPU: al ejecutarse con MLX en Apple Silicon, permite iterar en aplicaciones de visión-lenguaje sin depender de servicios en la nube ni de CUDA.
- Generación de texto de propósito general: la variante es compatible con mlx-lm estándar en modo texto, por lo que puede usarse como modelo de chat o redacción en inglés y chino en un Mac.
- Prototipado de pipelines imagen-texto antes de desplegar el modelo base completo: útil para validar prompts y formatos de tokens de visión con un coste de memoria reducido.

## Benchmarks y rendimiento

Datos medidos por el autor sobre Apple M4 Pro (chunks 0–19 de WikiText-2 test, c=512, 5.100 tokens puntuados, referencia ppl_ref=7,2608):

| Metrica | Valor |
|---|---|
| Payload safetensors | 27,620 GB (27.619.679.254 bytes, 7 shards) |
| Bytes activos por token (decode texto) | 2.232,6 MB |
| Perplejidad (PPL) | 7,6974 |
| KL medio frente a referencia | 0,176089 |
| Same Top-1 | 84,29% |
| Prefill (512 tokens texto) | 658,69 tok/s |
| Decode (128 tokens texto) | 46,90 tok/s |
| Carga VL verificada (mlx-lm#2141) | 7,98 s, has_vision_tower=True |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: al menos 27,62 GB para cargar el payload completo en memoria; en la práctica se recomienda disponer de 32 GB o más de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M4 Pro (medido por el autor), así como chips Apple Silicon de gama alta (M3/M4 Max o Ultra) con memoria unificada suficiente.
- No está pensado para GPUs NVIDIA: el formato es MLX, no GGUF ni safetensors estándar de PyTorch; para CUDA existen variantes GGUF del mismo autor.
- Cabe en consumer GPU: no en el sentido habitual de GPUs dedicadas; sí en equipos Apple Silicon con memoria unificada de 32 GB o superior.
- Opciones de despliegue: mlx-lm (modo texto) y mlx-lm con el PR #2141 (modo imagen+texto). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 658,69 tok/s en prefill y 46,90 tok/s en decode de texto sobre M4 Pro; tiempo de carga VL de 7,98 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Tamano | Licencia | Rendimiento medido |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX (este) | 55,96B totales / ~3B activos | no disponible | Sí (BF16) | MLX safetensors | 27,62 GB | Apache-2.0 | PPL 7,6974, 46,9 tok/s decode |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 55,96B totales / ~3B activos | no disponible | Sí (BF16) | MLX safetensors | 30,53 GB | Apache-2.0 | PPL 7,43, 43,7 tok/s decode |
| Qwen4-35B-A3B-SpeedD3-GGUF | 55,96B totales / ~3B activos | no disponible | Sí (mmproj) | GGUF | 19,52 GB + 0,90 GB mmproj | Apache-2.0 | PPL 7,81, 55,8 tok/s con MTP |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 55,96B totales / ~3B activos | no disponible | Sí (mmproj) | GGUF | 15,74 GB + 0,90 GB mmproj | Apache-2.0 | PPL EN 8,45, 57,5 tok/s con MTP |

Las alternativas comparadas son variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- La cuantización introduce degradación medible: perplejidad de 7,6974 frente a 7,2608 de referencia y solo 84,29% de coincidencia en top-1, lo que puede afectar a tareas sensibles a la precisión.
- La tabla PLE se cuantiza a 2 bits, lo que puede degradar el modelado de n-gramas y, con ello, la coherencia en dominios especializados.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- No se documentan sesgos específicos, pero al heredar los del modelo base Qwen4-35B-A3B, conviene auditar su comportamiento en producción.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si añaden restricciones adicionales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconvertir a GGUF u otro formato.
- Requiere instalar una rama no fusionada de mlx-lm (PR #2141) para el modo imagen+texto, lo que implica riesgo de inestabilidad y falta de soporte oficial.
- No incluye pesos MTP, por lo que no se beneficia de decodificación especulativa en esta variante.
- El repositorio tiene pocas descargas (112) y ningún like, lo que reduce la validación comunitaria de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- PR de mlx-lm para visión: https://github.com/ml-explore/mlx-lm/pull/2141
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
