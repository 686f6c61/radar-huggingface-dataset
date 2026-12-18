# ModalityDance/Depth-MOPD-SmolLM3-3B

## Resumen

Depth-MOPD-SmolLM3-3B es un modelo de generacion de texto de 3.337 millones de parametros (3,3B) desarrollado por ModalityDance, resultado de un proceso de destilacion on-policy multi-profesor sobre el checkpoint base BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT. El modelo combina la guia de tres especialistas (matematicas, codigo e instrucciones) tanto a nivel de salida como en tres capas intermedias seleccionadas dinamicamente, segun el articulo "A Fusion of Minds: Multi-Teacher On-Policy Distillation across Dynamic Depth" (arXiv:2612.28238). Para inferencia solo se necesita el estudiante.

El checkpoint publicado corresponde al paso 150 final del entrenamiento. Su interes radica en que demuestra que un modelo de 3B puede recuperar el 88,94% de la brecha de rendimiento frente a especialistas de dominio mas grandes mediante destilacion multi-profesor con profundidad dinamica, manteniendo una licencia permisiva Apache 2.0. La arquitectura subyacente es SmolLM3, un transformer denso con modo de razonamiento activable mediante etiquetas think.

La ficha se apoya exclusivamente en los metadatos del Hub y en la model card proporcionada; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en SmolLM3 (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 3.337.766.912 (3,34B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 6,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer denso de 3,34B parametros. Sobre el checkpoint inicial Open-MOPD-SmolLM3-3B-MixSFT se aplica destilacion on-policy multi-profesor: tres profesores especializados (RL-Math, RL-Code y RL-IF, todos de 3B y Apache 2.0) supervisan al estudiante en la salida y en tres capas intermedias elegidas dinamicamente. Este esquema de "profundidad dinamica" es la innovacion principal del trabajo y permite que un unico estudiante absorba capacidades de dominios distintos sin aumentar el tamano del modelo.

Los datos de entrenamiento citados en la model card incluyen BytedTsinghua-SIA/DAPO-Math-17k, agentica-org/DeepCoder-Preview-Dataset y BytedTsinghua-SIA/Open-MOPD-Data. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible. El checkpoint liberado corresponde al paso 150 final del procedimiento de destilacion. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o RLHF/DPO independiente del proceso de destilacion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incluida.
- Razonamiento matematico: el modelo obtiene un 35,18% en el conjunto de benchmarks matematicos del articulo (AIME 2024, AIME 2025, AIMO).
- Generacion de codigo: 15,97% en LiveCodeBench v5 (167 problemas), CodeContests y CodeElo.
- Seguimiento de instrucciones: 51,89% en IFEval e IFBench.
- Modo de razonamiento activable mediante el parametro `enable_thinking=True` en la plantilla de chat (etiquetas think).
- Destilacion multi-profesor que integra capacidades de matematicas, codigo e instrucciones en un solo modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues distintas del ingles.

## Casos de uso

- Asistencia matematica en entornos educativos: el modelo puede resolver problemas de competicion (AIME, AIMO) con modo de razonamiento activado, adecuado para tutoria automatizada en ingles donde se requiere explicacion paso a paso.
- Generacion de codigo en pipelines de desarrollo: con un 15,97% en LiveCodeBench v5, es util como asistente de autocompletado o generacion de funciones en entornos con recursos limitados, aunque no se documenta tool calling para integracion en CI/CD.
- Seguimiento de instrucciones para agentes conversacionales: su 51,89% en IFEval/IFBench lo hace adecuado para chatbots que deben respetar formatos y restricciones estrictas en las respuestas.
- Destilacion y experimentacion academica: al ser un checkpoint de investigacion con codigo MIT y recetas reproducibles, sirve como referencia para estudiar destilacion on-policy multi-profesor en modelos de 3B.
- Despliegue en hardware de consumo: con 3,34B parametros y pesos safetensors de 6,7 GB, puede ejecutarse en GPUs consumer (por ejemplo, RTX 4090) para prototipos de generacion de texto en ingles.
- Evaluacion comparativa de tecnicas de destilacion: el modelo permite reproducir los resultados del articulo (suite de ocho benchmarks) y comparar con los profesores originales RL-Math, RL-Code y RL-IF.
- Generacion de texto general en ingles: uso como modelo base para aplicaciones de chat o resumen donde no se requiera multilingue ni contexto extremadamente largo.

## Benchmarks y rendimiento

Resultados reportados en el articulo para el checkpoint del paso 150 sobre la suite de ocho benchmarks (AIME 2024, AIME 2025, AIMO, LiveCodeBench v5 con 167 problemas, CodeContests, CodeElo, IFEval e IFBench):

| Dominio | Resultado |
|---|---:|
| Matematicas | 35,18% |
| Codigo | 15,97% |
| Seguimiento de instrucciones | 51,89% |
| Overall (media equiponderada) | 34,35% |
| Overall recovery (brecha cerrada frente a especialistas) | 88,94% |

No se proporcionan resultados desglosados por benchmark individual ni comparativas numericas con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,7 GB de pesos mas overhead de activaciones y KV cache; el repositorio ocupa 6,7 GB en safetensors.
- Cuantizacion no documentada en la model card; no se ofrecen cifras de VRAM para formatos de 4 u 8 bits.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en GPUs consumer como RTX 4090 (24 GB) en bf16 y en GPUs de datacenter (A100, H100) con holgura.
- Opciones de despliegue: la model card documenta inferencia con `transformers==4.57.6`, `torch==2.8.0` y `accelerate` con `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-MOPD-SmolLM3-3B | 3,34B | No disponible | Overall 34,35%; recovery 88,94% | Apache 2.0 | Hugging Face (ModalityDance) |
| Open-MOPD-SmolLM3-3B-MixSFT (estudiante inicial) | 3,34B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face (BytedTsinghua-SIA) |
| Open-MOPD-SmolLM3-3B-RL-Math / RL-Code / RL-IF (profesores) | 3,34B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face (BytedTsinghua-SIA) |
| Depth-MOPD-R1-Distill-Qwen-1.5B / 7B | 1,5B / 7B | No disponible | No disponible en la informacion | No disponible | Hugging Face (ModalityDance) |

La comparativa se limita a los checkpoints de la misma familia Depth-MOPD y Open-MOPD; no hay datos de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la model card; el rendimiento en codigo (15,97%) es bajo en terminos absolutos y limita su uso en produccion para tareas de programacion exigentes.
- La longitud de contexto no esta documentada, lo que impide garantizar conversaciones largas o documentos extensos.
- No se documenta soporte de tool calling, function calling ni uso como agente, por lo que no debe asumirse en produccion.
- El checkpoint corresponde a un paso intermedio (paso 150) de un procedimiento de investigacion; no hay garantia de estabilidad frente a versiones finales.
- Aunque la licencia del modelo es Apache 2.0, los datasets de prompts subyacentes mantienen sus propios terminos; el codigo de entrenamiento y evaluacion se distribuye bajo MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Requiere versiones especificas de dependencias (`torch==2.8.0`, `transformers==4.57.6`) segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/Depth-MOPD-SmolLM3-3B
- Articulo arXiv: https://arxiv.org/abs/2612.28238
- Repositorio GitHub: https://github.com/ModalityDance/Depth-MOPD
- Coleccion Depth-MOPD: https://huggingface.co/collections/ModalityDance/depth-mopd-6b20f75b15b6d7a0e258bbd7
- Checkpoint inicial: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT
- Profesor de matematicas: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Math
- Profesor de codigo: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Code
- Profesor de instrucciones: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-IF
- Otros checkpoints: https://huggingface.co/ModalityDance/Depth-MOPD-R1-Distill-Qwen-1.5B y https://huggingface.co/ModalityDance/Depth-MOPD-R1-Distill-Qwen-7B
- Script de inferencia: https://github.com/ModalityDance/Depth-MOPD/blob/main/inference.py
- Licencia del codigo: https://github.com/ModalityDance/Depth-MOPD/blob/main/LICENSE
