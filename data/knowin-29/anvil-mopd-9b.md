# Knowin-29/Anvil-MOPD-9B

## Resumen

Anvil-MOPD-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Knowin-29, construido mediante fine-tuning sobre Qwen/Qwen3.5-9B. Su proposito es unificar percepcion espacial, razonamiento geometrico y tareas orientadas a accion en un unico modelo de 9.653 millones de parametros, orientado a aplicaciones de IA encarnada (embodied AI) y comprension de escenas. El modelo genera salidas estructuradas para grounding visual, relaciones espaciales y prediccion de poses, e incorpora un pipeline de destilacion de conocimiento de especialistas a generalista denominado MOPD (specialist-to-generalist MOPD).

La relevancia del modelo reside en su enfoque de "una sola red para muchas formas espaciales": soporta 11 formas espaciales nativas (incluyendo representaciones de pose como `rotation128` y grados de libertad) en lugar de depender de cabezales o modelos especializados por tarea. Su entrenamiento parte de una ascendencia SFT de 5,22 millones de registros y una evaluacion nativa de 580.000 ejemplos espaciales, con cinco etapas de entrenamiento publicadas como checkpoints independientes.

El modelo se distribuye con pesos BF16 listos para cargar en el directorio raiz y un adaptador LoRA final en `adapter/`. La model card reporta una media del 72,27% en siete benchmarks publicos de razonamiento espacial, con resultados destacados en CV-Bench (88,44%) y EmbSpatial (81,29%). La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text, basado en Qwen3.5-9B (clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (evaluacion con hasta 1.536 tokens de imagen) |
| Tipos de cuantizacion | BF16 en el repositorio; no se listan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), mas adaptador LoRA en `adapter/` |
| Tamano del repositorio | 96,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La carga se realiza con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, en BF16 y con el modo thinking desactivado. La evaluacion utiliza hasta 1.536 tokens de imagen por muestra. El modelo incorpora una interfaz nativa (`anvil/anvil_interface.py`) que gestiona prompts de grados de libertad y decodificacion de poses: se llama a `prepare_native_prompt("dof", prompt)` antes de la generacion y a `decode_native_response("dof", text, prompt)` despues. La representacion de pose es `rotation128`; las demas formas espaciales nativas usan sus prompts y respuestas originales.

El entrenamiento se articula en torno al paradigma MOPD (specialist-to-generalist multi-... distillation), que transfiere feedback de especialistas sobre los propios rollouts del estudiante a un modelo unificado. La ascendencia SFT comprende 5,22 millones de registros y una division de evaluacion nativa de 580.000 ejemplos espaciales. Se publican cinco etapas de entrenamiento con sus adaptadores y estado de continuacion: adaptacion inicial (`ancestor_repair/checkpoint-2048`), MOPD equilibrado (`balanced_mopd/checkpoint-512`), MOPD con formato mejorado (`format_mopd/checkpoint-256`), MOPD de coordenadas (`coordinate_mopd/checkpoint-256`) y adaptacion de geometria visual (`visual_repair/checkpoint-7168`), esta ultima con 458.752 exposiciones de muestras en la etapa de reparacion. No se detalla en la informacion disponible la composicion exacta del dataset, el numero total de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Percepcion espacial: interpretacion de escenas, relaciones espaciales y geometria visual a partir de imagenes.
- Grounding visual: localizacion de objetos y regiones (RefSpatial, Location100).
- Razonamiento de profundidad relativa (BLINK · Relative Depth) y razonamiento espacial general (EmbSpatial, CV-Bench).
- Prediccion de poses y grados de libertad mediante la interfaz nativa (`rotation128`, prompts DoF).
- Tareas orientadas a accion para IA encarnada (embodied AI), incluyendo Where2Place y VABench · Point.
- Generacion de texto conversacional (tag `conversational`).
- Soporte de 11 formas espaciales nativas en un unico modelo.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible; de hecho, la evaluacion se realiza con thinking desactivado.

## Casos de uso

- Robotica de manipulacion: el modelo predice poses y grados de libertad (`rotation128`, prompts DoF) para tareas de agarre y colocacion, aprovechando su entrenamiento en Where2Place y geometria visual.
- Navegacion de agentes embodied: interpretacion de relaciones espaciales y profundidad relativa para planificacion de movimiento en entornos simulados o reales.
- Anotacion automatica de datasets espaciales: generacion de etiquetas de grounding y relaciones espaciales sobre imagenes para acelerar la creacion de datos de entrenamiento.
- Analisis de escenas en inspeccion industrial: localizacion de componentes y verificacion de posiciones relativas en imagenes de planta.
- Asistentes de realidad aumentada: comprension de la geometria de la escena para anclar objetos virtuales con coherencia espacial.
- Evaluacion de modelos espaciales: uso como referencia unificada en pipelines de benchmarking de razonamiento espacial (CV-Bench, EmbSpatial, BLINK).
- Investigacion en destilacion de especialistas: las cinco etapas publicadas permiten estudiar la transferencia specialist-to-generalist con checkpoints intermedios.

## Benchmarks y rendimiento

| Benchmark | Modelo publicado (%) | Referencia del paper (%) |
|---|---:|---:|
| CV-Bench | 88,44 | 88,21 |
| EmbSpatial | 81,29 | 82,34 |
| RefSpatial · Location100 | 60,38 | 59,00 |
| Where2Place | 71,47 | 68,00 |
| BLINK · Relative Depth | 82,26 | 91,13 |
| ERQA | 47,74 | 50,52 |
| VABench · Point | 74,33 | 80,67 |
| Media publica | 72,27 | no disponible |

La model card reporta ademas una evaluacion completa sobre 580.000 ejemplos espaciales nativos, 7.366 ejemplos de benchmarks publicos y 10.105 ejemplos de habilidad general. No se proporcionan en la informacion disponible resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos (9,65B parametros x 2 bytes), mas memoria para el procesador de vision, cache KV y tokens de imagen (hasta 1.536 por muestra); en la practica se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para despliegue en BF16 con margen. Una RTX 4090 (24 GB) puede resultar justa en BF16 y requeriria cuantizacion para contexto amplio.
- Cabe en GPU consumer: si, en GPUs de 24 GB o mas con cuantizacion; no se publican pesos GGUF oficiales, por lo que la cuantizacion requeriria conversion propia.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor` (soporte oficial); vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible y su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio completo ocupa 96,3 GB; para inferencia conviene descargar ignorando `checkpoints/**` y `docs/**` con `snapshot_download`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (razonamiento espacial multimodal de ~9B) con parametros, contexto, rendimiento y licencia verificables. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anvil-MOPD-9B | 9,65B | no disponible | 72,27% media en 7 benchmarks espaciales | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; es un bloqueante potencial para produccion.
- Los idiomas soportados no estan documentados; el comportamiento multilingue es incierto.
- La longitud de contexto no se especifica; solo se conoce el limite de 1.536 tokens de imagen usado en evaluacion.
- Riesgo de alucinacion en predicciones de pose, coordenadas y relaciones espaciales; los benchmarks muestran margen de mejora (ERQA 47,74%, VABench · Point 74,33%).
- Brecha entre el modelo publicado y la referencia del paper en varios benchmarks (BLINK · Relative Depth 82,26% frente a 91,13%; VABench · Point 74,33% frente a 80,67%), lo que sugiere degradacion respecto al modelo de investigacion.
- El modo thinking debe desactivarse segun la model card; no se documenta su comportamiento con thinking activado.
- Requiere usar la interfaz nativa (`anvil_interface.py`) para prompts DoF y decodificacion de poses; un uso directo sin ella puede producir salidas mal formadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El modelo tiene pocas descargas (25) y cero likes, lo que reduce la validacion comunitaria.
- El repositorio es grande (96,3 GB) por incluir checkpoints y documentacion; conviene filtrar la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Knowin-29/Anvil-MOPD-9B
- Paper: https://arxiv.org/abs/2610.21882
- Proyecto: https://knowin-29.github.io/Anvil.github.io/
- Codigo: https://github.com/Knowin-29/Anvil
- Dataset: https://huggingface.co/datasets/Knowin-29/Anvil-Ben
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
