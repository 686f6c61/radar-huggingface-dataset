# c2p-cmd/Jeveration-MLX-8bit

## Resumen

Jeveration es un modelo generativo multimodal que produce imagenes de 512 x 512 en un unico paso forward, sin proceso iterativo de difusion. Desarrollado por Yuhe Liu, Qi Li, Shihua Zhang y Xinchao Wang (paper arXiv:2611.24738), combina un backbone de lenguaje Qwen3.5-4B con adaptadores LoRA de rango 256 y cabezas especificas para generacion y prediccion densa. La version aqui descrita es una conversion no oficial a MLX cuantizada a int8, publicada por el usuario c2p-cmd para Apple Silicon.

El modelo resuelve en una sola arquitectura tres tareas habitualmente separadas: text-to-image, image-to-image y prediccion densa (segmentacion, profundidad y normales de superficie). Frente a los modelos de difusion tradicionales que requieren decenas de pasos de denoising, Jeveration genera la imagen completa en una unica pasada, lo que reduce drasticamente la latencia en hardware Apple.

Esta ficha cubre especificamente la version MLX 8-bit, que pesa 6.2 GB y alcanza un pico de memoria de 7.4 GB en un M3 Pro de 18 GB. Es relevante para desarrolladores que quieran ejecutar generacion de imagenes localmente en Mac sin GPU dedicada, aunque con las limitaciones propias de una conversion no oficial y de un modelo con pocas descargas y validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-4B + LoRA rango 256 + cabezas Jeveration + decodificadores TA-TiTok) |
| Parametros totales | 5.795.794.868 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (group size 64); existe version 4-bit separada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone de lenguaje y vision, sobre el que se fusionan adaptadores LoRA de rango 256. Sobre esa base se anaden las cabezas propias de Jeveration y dos decodificadores, ademas del codebook TA-TiTok (bl128, vq) y la torre de texto CLIP ViT-L/14-336. La generacion se realiza en un unico forward pass: el modelo produce codigos de imagen que el decodificador TA-TiTok convierte en pixeles de 512 x 512. La prediccion densa (segmentacion, profundidad, normales) se obtiene de la misma pasada.

La conversion MLX renombra y cuantiza los pesos a int8 con group size 64, e integra en un unico archivo todo lo necesario para el pipeline: cabezas Jeveration, ambos decodificadores, el modelo de lenguaje y la torre de vision de Qwen3.5-4B, el codebook TA-TiTok y la torre de texto CLIP. El script de conversion es `convert_mlx.py` del repositorio del port. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto a imagen (text-to-image) en 512 x 512 en un unico paso forward.
- Edicion y transformacion imagen a imagen (image-to-image), incluyendo transferencia de estilo.
- Prediccion densa: segmentacion semantica, estimacion de profundidad y estimacion de normales de superficie.
- Generacion de mapas de bordes y estilizaciones tipo acuarela (segun las mediciones de la model card).
- Capacidades de lenguaje y vision heredadas del backbone Qwen3.5-4B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes local en Mac: el modelo produce una imagen de 512 x 512 en aproximadamente 0,5 s tras la carga en un M3 Pro, lo que permite iteracion rapida en prototipado de conceptos visuales sin conexion a la nube.
- Edicion imagen a imagen en escritorio: con alrededor de 1,1 s por imagen, resulta adecuado para herramientas de retoque o transformacion de estilo que requieran respuesta casi interactiva en Apple Silicon.
- Segmentacion y estimacion de profundidad en pipelines de vision: la misma pasada forward devuelve mapa de clases, profundidad y normales, util para preprocesado en aplicaciones de robotica o analisis de escenas.
- Transferencia de estilo por lotes: la capacidad de generar variantes estilizadas (borde, acuarela) permite procesar colecciones de imagenes con un unico modelo en lugar de encadenar varios.
- Investigacion en modelos generativos de un solo paso: sirve como referencia reproducible para estudiar alternativas a la difusion iterativa en hardware Apple.
- Demos y aplicaciones educativas offline: al caber en 18 GB de memoria unificada, se puede desplegar en portatiles Mac para talleres o demostraciones sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card no reporta los benchmarks del paper; solo incluye mediciones de concordancia con la implementacion PyTorch en CPU (bfloat16) sobre ejemplos individuales y las mismas semillas.

| Metrica | Valor |
|---|---|
| Cuantizacion | int8 (group size 64) |
| Pesos / memoria pico | 6,2 GB / 7,4 GB |
| Text-to-image / image-to-image | aprox. 0,5 s / 1,1 s por imagen (tras carga) |
| Mismos codigos de imagen: text-to-image / mapa de bordes / acuarela | 91 % / 84 % / 71 % |
| Prediccion densa: misma clase / diferencia de profundidad / diferencia de normales | 99,7 % / 0,4 % / 1,5 grados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,4 GB de pico de memoria con pesos int8 de 6,2 GB.
- Hardware de referencia: un Apple M3 Pro con 18 GB de memoria unificada ejecuta el modelo con holgura.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta conversion es especifica para MLX y Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de al menos 16 GB; en GPUs NVIDIA no es directamente compatible con estos pesos.
- Despliegue: requiere el codigo de `c2p-cmd/jeveration-mlx-port`; `mlx-lm` y `mlx-vlm` no cargan estos pesos. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,5 s por imagen text-to-image y 1,1 s por imagen image-to-image en M3 Pro de 18 GB, tras la carga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration MLX 8-bit (esta ficha) | 5,8 B | no disponible | Generacion de un solo paso + prediccion densa, MLX | apache-2.0 | Hugging Face, conversion no oficial |
| Jeveration MLX 4-bit | no disponible | no disponible | Igual, cuantizado a 4-bit | apache-2.0 | Hugging Face |
| Jeveration original (PyTorch) | no disponible | no disponible | Generacion de un solo paso, referencia | apache-2.0 | Hugging Face |
| Modelos de difusion para Apple Silicon (p. ej. conversiones MLX de Stable Diffusion) | variable | no aplica | Difusion iterativa multi-paso | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de difusion en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no la mantienen los autores del modelo ni de Qwen3.5-4B; puede contener errores respecto al original.
- Requiere codigo externo especifico (`jeveration-mlx-port`); no funciona con las librerias estandar de MLX.
- Solo soporta ingles segun la model card.
- La concordancia con el original cae al 71 % en transferencia de estilo tipo acuarela, lo que indica deriva perceptible en esa tarea.
- No se han ejecutado los benchmarks del paper; las mediciones son sobre ejemplos individuales, no sobre conjuntos representativos.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, pero heredado del backbone Qwen3.5-4B y del dataset de entrenamiento de Jeveration.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros (`NOTICE`, `THIRD_PARTY_NOTICES.md`) de Jeveration, Qwen3.5-4B, TA-TiTok y CLIP ViT-L/14-336.
- Modelo con muy poca traccion (20 descargas, 0 likes en el momento de la consulta): validacion externa practicamente inexistente.
- Resolucion fija de 512 x 512; no se documenta soporte para otras resoluciones.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/c2p-cmd/Jeveration-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/c2p-cmd/Jeveration-MLX-4bit
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Tokenizer TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Repositorio del port MLX: https://github.com/c2p-cmd/jeveration-mlx-port
- Paper: https://arxiv.org/abs/2611.24738
