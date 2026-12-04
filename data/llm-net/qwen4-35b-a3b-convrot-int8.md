# llm-net/Qwen4-35B-A3B-ConvRot-INT8

## Resumen

Qwen4-35B-A3B-ConvRot-INT8 es una cuantizacion W8A8 (pesos y activaciones en INT8) del modelo multimodal de mezcla de expertos Qwen4-35B-A3B, desarrollada por el usuario llm-net y publicada bajo licencia Apache 2.0. El checkpoint aplica una rotacion Hadamard normalizada (ConvRot) sobre bloques de 256 canales de entrada antes de cuantizar simetricamente cada fila de pesos a INT8, reduciendo el tamano del repositorio un 30,2 % (de 113,65 GB en BF16 a 79,33 GB) manteniendo una fidelidad alta respecto al original.

El modelo base es un transformer multimodal de tipo mixture-of-experts con 35B parametros en el modelo de lenguaje (3B activos por token), aproximadamente 20B adicionales en embeddings n-gram y 2B en una capa de prediccion multi-token (MTP). El safetensors real del repositorio suma 56.856.185.491 parametros, aunque la model card aclara que la designacion "35B" se refiere solo al LM y que el computo total incluye los componentes auxiliares. El checkpoint conserva vision encoder, embeddings, routers, normalizaciones y cabeza de vocabulario en su dtype original.

La relevancia de esta ficha esta en que demuestra una via practica para servir un MoE multimodal de gran tamano en una sola GPU con pesos INT8, algo imposible en BF16 para la mayoria de despliegues. El runtime incluido soporta generacion de texto e imagen-condicionada, y la validacion reportada por el autor muestra una coincidencia del 96,67 % en el top-1 token frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal mixture-of-experts (MoE) con atencion lineal y atencion completa, capa MTP y embeddings n-gram |
| Parametros totales | 56.856.185.491 (safetensors); 35B en el LM, ~20B en embeddings n-gram y 2B en MTP segun el autor |
| Parametros activos | 3B por token (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (ConvRot) sobre pesos seleccionados del LM; resto en dtype original |
| Idiomas soportados | no disponible (la validacion usa chino, ingles, python y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 79,33 GB) con codigo custom (`trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal de mezcla de expertos que combina capas de atencion lineal y capas de atencion completa, con expertos enrutados y un experto compartido por capa. Incluye ademas una capa de prediccion multi-token (MTP) y un conjunto masivo de embeddings n-gram (128 shards) que el autor cifra en unos 20B parametros. El pipeline declarado es `image-text-to-text`, por lo que integra un vision encoder para entradas de imagen.

Esta version no reentrena el modelo: es una conversion de cuantizacion. El convertidor rota bloques de 256 canales de entrada en FP32 con la transformada de Hadamard normalizada H4 ⊗ H4 ⊗ H4 ⊗ H4 / 16, cuantiza simetricamente cada fila de salida a INT8 en [-127, 127] y guarda una escala FP32 por fila de cada experto como `<weight key>.convrot_scale`. En inferencia, el runtime aplica la misma rotacion a las activaciones, calcula una escala dinamica INT8 por token, acumula los productos enteros en INT32 y aplica las escalas de pesos y activaciones. La cobertura alcanza 339 tensores (34.453.061.632 parametros) en 40 capas del LM mas la capa MTP; los 1.127 tensores restantes (vision encoder, embeddings, routers, normalizaciones y cabeza de vocabulario) se conservan byte a byte en su dtype original. El checkpoint se ancla al commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del modelo base.

## Capacidades

- Generacion de texto autoregresiva con KV cache y decodificacion greedy o por muestreo.
- Generacion condicionada por imagen (pipeline image-text-to-text) mediante `AutoProcessor` y `AutoModelForImageTextToText`.
- Soporte de plantilla de chat (`apply_chat_template`) con parametro `reasoning_effort` para activar o desactivar el modo de razonamiento.
- Capacidad multilingue: la validacion cubre chino, ingles y japones, ademas de codigo Python; el listado oficial de idiomas no esta disponible.
- Pesos MTP incluidos en el checkpoint, aunque `generate()` estandar usa solo el modelo principal.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en una sola GPU: el checkpoint INT8 de 79,33 GB permite cargar el modelo completo en un dispositivo unico de 80 GB (el autor valida en una NVIDIA GB300), algo inviable con los 113,65 GB en BF16.
- Asistentes multimodales de documento: usar el vision encoder para responder preguntas sobre capturas, diagramas o imagenes junto con contexto textual, aprovechando la generacion image-text-to-text.
- Razonamiento controlado por coste: activar o desactivar `reasoning_effort` segun la tarea para equilibrar latencia y calidad en pipelines de produccion.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de ConvRot W8A8 en un MoE multimodal, con scripts de evaluacion (`quality_eval.py`) y resultados de divergencia KL frente a BF16.
- Generacion de codigo asistida: la validacion incluye entradas en Python y el modelo base es un LM de proposito general; util en entornos donde el presupuesto de VRAM impide servir la version BF16.
- Prototipado offline: el autor documenta ejecucion con `local_files_only=True` tras `snapshot_download`, adecuado para entornos aislados o sin conectividad.
- Evaluacion comparativa de cuantizaciones: comparar salidas INT8 frente a BF16 en tareas cortas multilingues usando el codigo de validacion incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si reporta una validacion de fidelidad frente a BF16 en una NVIDIA GB300 con cuatro entradas cortas (chino, ingles, Python y japones) y una prueba con imagen:

| Medicion | Resultado |
|---|---:|
| Posiciones de texto con mismo top-1 token | 58/60 (96,67 %) |
| Similitud coseno de logits, media / minimo | 0,996284 / 0,987321 |
| Divergencia KL media BF16 → INT8 | 0,012388 nats |
| NLL media siguiente token, BF16 / INT8 | 2,260659 / 2,320718 nats |
| Generacion greedy con KV cache | 3/3 tokens coincidentes |
| Imagen y texto, posicion final | Coseno de logits 0,953066, mismo top-1 |
| Multiplicaciones INT8 en CUDA durante validacion | 29.604 completadas, 0 rechazadas |
| Error L2 relativo agregado tras dequantizar | 0,008053 |
| Error L2 relativo maximo por tensor | 0,012952 |

## Requisitos de hardware

- VRAM estimada: los pesos INT8 ocupan 79,33 GB; sumando tensores intermedios y KV cache, el autor recomienda una GPU de 80 GB o superior (valida en GB300).
- GPU recomendadas: NVIDIA GB300 (validada), A100 80 GB, H100 80 GB, H200. No cabe en GPUs de consumo con 24 GB (RTX 4090) ni en 48 GB sin offloading o sharding.
- Cabe en consumer GPU: no, con los pesos completos en un solo dispositivo.
- Opciones de despliegue: el runtime oficial es Transformers (`AutoModelForImageTextToText` con `trust_remote_code=True`) sobre PyTorch 2.10.0+cu130 y Transformers 5.26.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ConvRot-INT8 (este) | 56,86B reales; 3B activos | no disponible | INT8 W8A8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B LM + ~22B auxiliares | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el checkpoint BF16 del que deriva. No se dispone de datos de benchmarks que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: 2 de 60 posiciones de texto cambian el top-1 token en la validacion del autor, con NLL media ligeramente superior (2,32 frente a 2,26 nats).
- Requiere `trust_remote_code=True`, lo que ejecuta codigo Python incluido en el checkpoint (`convrot_runtime.py`, `tokenization_qwen4.py`); es imprescindible revisar ese codigo antes de ejecutarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (llm-net), no el equipo oficial de Qwen; conviene tratar la calidad como no auditada por terceros.
- La validacion es muy limitada: cuatro entradas cortas y una imagen, sin benchmarks estandar ni evaluacion a contexto largo.
- El listado de idiomas soportados no esta disponible; la cobertura multilingue solo esta evidenciada de forma anecdotal en chino, ingles y japones.
- No se documenta soporte para tool calling, agentes o function calling, por lo que no debe asumirse en integraciones.
- El modelo base puede heredar sesgos y riesgo de alucinacion propios de un LM de gran escala; no se han publicado evaluaciones de sesgo para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento depende tambien de las condiciones del modelo base Qwen4-35B-A3B.
- El autor recomienda verificar la integridad de los shards con `sha256sum -c weights.sha256` antes de usar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Runtime ConvRot: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/convrot_runtime.py
- Tokenizer Qwen: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/tokenization_qwen4.py
- Guia de tokenizer y processor: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/README-tokenizer.md
- Lista de tensores cuantizados: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/convrot_config.json
- Codigo de conversion: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/quant_shard.py
- Codigo de evaluacion: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/quality_eval.py
- Resultados de inferencia: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/inference-validation.json
- Detalles de arquitectura upstream: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/README.upstream.md
- README en chino: https://huggingface.co/llm-net/Qwen4-35B-A3B-ConvRot-INT8/blob/main/README_zh.md
