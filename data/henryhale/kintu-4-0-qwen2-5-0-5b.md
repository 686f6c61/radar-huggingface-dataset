# henryhale/Kintu-4.0-Qwen2.5-0.5B

## Resumen

Kintu-4.0-Qwen2.5-0.5B es un modelo de lenguaje base derivado de Qwen/Qwen2.5-0.5B mediante preentrenamiento continuado (continual pretraining) sobre texto en luganda e ingles. Lo desarrolla el usuario de Hugging Face henryhale y su objetivo es adaptar un modelo multilingue pequeno a un idioma de bajos recursos como el luganda, uno de los idiomas oficiales de Uganda con escasa representacion en los grandes corpus de entrenamiento.

El modelo conserva la arquitectura Qwen2 del modelo original, con 494.032.768 parametros, y se distribuye en formato safetensors con licencia Apache 2.0. No es un modelo de chat ni esta alineado con instrucciones: es un modelo base de completado de texto pensado como punto de partida para la variante Instruct (Kintu-4.0-Qwen2.5-0.5B-Instruct).

Su relevancia actual reside en el bajo coste computacional (fue entrenado en 2 GPU T4) y en que demuestra una receta reproducible de adaptacion linguistica mediante mezcla de datos nativos en luganda, pares de traduccion ingles-luganda y datos de replay en ingles para mitigar el olvido catastrofico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible (el entrenamiento uso bloques empaquetados de 1024 tokens) |
| Tipos de cuantizacion | no disponible en la model card (al ser safetensors, admite cuantizacion estandar a 8 y 4 bits con herramientas como bitsandbytes o llama.cpp) |
| Idiomas soportados | Luganda (lg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only denso de aproximadamente 0,49 mil millones de parametros. Sobre esa base se realizo preentrenamiento continuado durante 1 epoca con bloques empaquetados de 1024 tokens, tasa de aprendizaje 1e-4 con schedule coseno, 500 pasos de warmup, optimizador AdamW en 8 bits y 64 secuencias por paso, ejecutado en 2 GPU T4.

Los datos de entrenamiento combinan fuentes en luganda y en ingles: noticias en luganda de Bukedde (todos los documentos con cuerpo mayor de 120 caracteres), 40.000 documentos de FineWeb-2 con codigo de idioma lug_Latn y puntuacion de idioma mayor o igual a 0,85, 80.000 historias de Luganda SimpleStories, articulos no esbozo de Wikipedia en luganda, 25.000 pares de traduccion ingles-luganda en ambas direcciones (10 pares por documento) y 15.000 articulos de Wikipedia en ingles como datos de replay limitados a 3.500 caracteres. No se menciona uso de RLHF, DPO ni datos sinteticos de instrucciones.

## Capacidades

- Generacion y completado de texto en luganda e ingles.
- Traduccion bidireccional ingles-luganda, adquirida a partir de los pares de traduccion del corpus.
- Continuacion de texto con contexto de hasta 1024 tokens segun la configuracion de entrenamiento (la longitud maxima de contexto expuesta no consta en la model card).
- Mejora de la fluidez y ortografia en luganda respecto al modelo base Qwen2.5-0.5B original, por el preentrenamiento especifico.
- No dispone de plantilla de chat ni de ajuste por instrucciones: no responde a preguntas, solo continua texto.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Punto de partida para ajuste supervisado: el modelo sirve como base para entrenar la variante Instruct o para fine-tuning con datos propios en luganda, gracias a la licencia Apache 2.0 y a su tamano reducido.
- Traduccion ingles-luganda en entornos con recursos limitados: el corpus de pares de traduccion y la mezcla linguistica lo hacen adecuado para experimentos de traduccion automatica mediante prompts de completado del tipo "English: ...\nLuganda:".
- Completado de texto en luganda para aplicaciones editoriales: generacion de borradores o autocompletado en plataformas de noticias y contenidos locales, donde el luganda tiene poca cobertura de modelos de gran tamano.
- Investigacion en NLP de bajos recursos: banco de pruebas reproducible para estudiar tecnicas de continual pretraining, mezcla de datos y replay en idiomas con pocos recursos.
- Prototipado y educacion: la inferencia cabe en GPU consumer y en CPU con cuantizacion, lo que facilita experimentar en docencia universitaria o proyectos academicos en Uganda y la region.
- Generacion de texto ingles como tarea secundaria: aunque el foco es el luganda, el contenido de replay en ingles le permite mantener capacidades basicas de completado en ingles para tareas no sensibles a la exactitud factual.
- Base para modelos ligeros embebidos: al tener menos de 0,5 mil millones de parametros, puede compilarse o cuantizarse para dispositivos de borde en aplicaciones de asistencia linguistica offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos mas activaciones y cache KV, alrededor de 1,5-2 GB en total para secuencias de 1024 tokens.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,5-1 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 0,3-0,6 GB.
- CPU: inferencia viable en CPU con llama.cpp u Ollama, con latencia mayor pero funcional para prototipos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, GTX 1660, RTX 4090); tambien cabe holgadamente en T4, A100 y H100 aunque no los aprovecha.
- Opciones de despliegue: transformers con AutoModelForCausalLM, vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput: no se han publicado mediciones; el entrenamiento se realizo en 2 GPU T4 con 64 secuencias por paso, lo que sugiere un modelo muy ligero pero sin cifras oficiales de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kintu-4.0-Qwen2.5-0.5B | 494M | no disponible (entrenado a 1024) | lg, en | Apache 2.0 | Base, sin instrucciones |
| Qwen/Qwen2.5-0.5B | 494M | 32k (segun ficha de Qwen) | multilingue | Apache 2.0 | Modelo base original, sin adaptacion a luganda |
| Kintu-4.0-Qwen2.5-0.5B-Instruct | 494M (mismo base) | no disponible | lg, en | Apache 2.0 | Variante con ajuste por instrucciones del mismo autor |
| Otros modelos 0.5B afinados a idiomas africanos | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion en la fuente consultada |

## Limitaciones y advertencias

- No es un modelo de chat: no tiene plantilla de chat ni instrucciones, por lo que puede continuar texto cuando se espera una respuesta.
- Con 0,5 mil millones de parametros se esperan errores factuales, alucinaciones frecuentes y faltas de ortografia en luganda, segun advierte el propio autor.
- La ventana de contexto efectiva durante el entrenamiento fue de 1024 tokens; no consta en la model card una longitud de contexto mayor declarada.
- Sesgos y calidad de datos: depende de noticias, Wikipedia y fineweb-2, con posibles sesgos contenidos en esas fuentes.
- Riesgo de olvido del idioma original: aunque se incluyeron datos de replay en ingles, las capacidades multilingues originales de Qwen2.5 pueden haberse degradado.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias de exactitud ni soporte; se recomienda evaluacion humana antes de produccion.
- Descargas y likes en el Hub a la fecha de la ficha: 0, por lo que la comunidad de validacion es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B
- Repositorio de codigo en GitHub: https://github.com/henryhale/kintu4-qwen
- Variante Instruct: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de noticias en luganda: https://huggingface.co/datasets/henryhale/luganda-news
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Luganda SimpleStories: https://huggingface.co/datasets/henryhale/luganda-simplestories
- Dataset de traduccion ingles-luganda: https://huggingface.co/datasets/henryhale/english-luganda-translation
- Wikipedia multilingue: https://huggingface.co/datasets/wikimedia/wikipedia
