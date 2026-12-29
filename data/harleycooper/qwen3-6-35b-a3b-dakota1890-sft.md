# HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT

## Resumen

Dakota1890-SFT es un ajuste fino supervisado completo (SFT) de Qwen3.6-35B-A3B, un modelo MoE de 35.107 millones de parametros totales, orientado a responder preguntas cortas sobre entradas lexicograficas y gramatica del dakota historico. Lo publica el usuario HarleyCooper en Hugging Face y deriva del checkpoint del paso 240 de un experimento del proyecto Dakota1890, con mezcla de entrenamiento que incluye significados, division silabica, formas flexionadas, formacion de palabras, trazas de busqueda lexicografica y ejemplos interlineales.

El modelo es relevante como caso de estudio de adaptacion de un MoE grande a una lengua indigena de bajos recursos mediante datos sinteticos, pero tambien como ejemplo de las limitaciones de ese enfoque: la propia model card advierte de que el modelo produce ortografias, significados, analisis gramaticales y citas plausibles pero incorrectas, y de que no cuenta con aval comunitario. El repositorio ocupa 70,2 GB en safetensors BF16 y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Transformer (tipo qwen3_5_moe) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible (la nomenclatura A3B del base sugiere 3B activos, sin dato verificado) |
| Longitud de contexto | no disponible (entrenamiento con contexto empaquetado de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | dak (dakota), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, pipeline image-text-to-text / text-generation) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B (revision `345d467b117d1fd5eda9b879a5988de9ae5f47a7`) y conserva su arquitectura MoE, cargada mediante `AutoModelForImageTextToText` con soporte de Qwen3.5 MoE en Transformers. El ajuste fino se realizo durante 240 pasos sobre 8 GPU con el optimizador Muon y una tasa de aprendizaje maxima de 0,00001, con contexto empaquetado de 4.096 tokens y batch global de 16. El conjunto de entrenamiento consta de 175.987 ejemplos y el de validacion de 7.478. El renderizado de chat emplea la plantilla de Qwen3.6 con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

La perdida de validacion paso de 1,3842 en el paso 1 a 0,5252 en el paso 125 y 0,4975 en el paso 225, ultimo valor registrado antes del guardado en el paso 240. Estos valores miden la prediccion sobre la mezcla sintetica de validacion del proyecto y, segun la model card, no reflejan fluidez conversacional, exactitud factual ni aceptacion por parte de hablantes.

## Capacidades

- Generacion de texto conversacional de un turno orientada a consultas cortas sobre formas y entradas del dakota.
- Division silabica y acentuacion, con 36 aciertos exactos sobre 50 en la evaluacion publicada.
- Insercion de una forma especificada (25/50) y recuperacion de la entrada fuente (23/50).
- Identificacion de categoria gramatical (11/50) y listado de flexiones (5/50).
- Trazas de busqueda lexicografica y ejemplos interlineales incluidos en la mezcla de entrenamiento.
- Soporte multilingue limitado a dakota e ingles.
- Concatenacion de plantilla de chat con etiquetas think desactivables.
- Sin tool calling, agentes ni capacidades multimodales verificadas pese a la etiqueta image-text-to-text heredada del modelo base.

## Casos de uso

- Investigacion linguistica exploratoria: el modelo sirve para generar hipotesis preliminares sobre segmentacion silabica o formacion de palabras que el investigador contrasta despues con la gramatica y el diccionario de Riggs.
- Prototipado de interfaces de consulta lexicografica: permite probar flujos de pregunta-respuesta corta sobre un vocabulario historico antes de invertir en recuperacion documental real.
- Estudio de metodologia de SFT con datos sinteticos: sus resultados por tarea (36/50 en silabas frente a 5/50 en flexiones) ilustran que tipo de conocimiento captura un SFT de 240 pasos.
- Evaluacion de alucinacion en lenguas de bajos recursos: el patron documentado de definiciones inventadas repetidas entre entradas no relacionadas lo convierte en una referencia util para disenar pruebas de deteccion de alucinacion.
- Teaching assistant controlado por verificacion: en un entorno docente podria proponerse como borrador de respuestas que el alumno debe validar contra la pagina fuente.
- Banco de pruebas de inferencia MoE en BF16: con 70,2 GB de pesos sirve para validar despliegues multi-GPU con Transformers 5.x y Accelerate.
- Generacion de ejemplos interlineales de partida para anotacion humana: sus salidas pueden usarse como semilla que un anotador corrige, nunca como referencia final.

## Benchmarks y rendimiento

Evaluacion de la version publica sobre referencias sinteticas del proyecto, con 50 registros por tarea, decodificacion greedy, razonamiento desactivado, limite de 64 tokens nuevos y coincidencia exacta tras recortar espacios:

| Tarea corta | Coincidencias exactas |
|---|---|
| Silabas y acento | 36/50 |
| Insercion de una forma especificada | 25/50 |
| Entrada fuente | 23/50 |
| Categoria gramatical | 11/50 |
| Listas de flexion | 5/50 |

Comprobacion inicial con 20 preguntas del conjunto de validacion sintetico (4 por tarea): 9/20 coincidencias exactas, con 1/4 en categoria gramatical, 2/4 en silabas y acento, 4/4 en insercion de forma, 0/4 en listas de flexion y 2/4 en entrada fuente.

Prueba de estres de entradas completas: 0/50 coincidencias, incluso eliminando el prefijo de respuesta; 32 salidas contenian la frase "make a hole" y solo una incluia cita de pagina, ademas incorrecta. En una ejecucion posterior sobre 250 referencias de respuesta corta se obtuvieron 100 coincidencias. No hay datos de MMLU, HumanEval, GSM8K ni comparativas externas.

## Requisitos de hardware

- Pesos completos en BF16: aproximadamente 70,2 GB, mas la sobrecarga de inferencia.
- GPU recomendadas: NVIDIA H200 para el modelo completo en una sola tarjeta; tambien valen A100/H100 de 80 GB o configuraciones multi-GPU con Accelerate y `device_map="auto"`.
- No cabe en GPU de consumo en BF16; no hay versiones GGUF ni cuantizadas publicadas para ejecucion en RTX 4090 o inferiores.
- Opciones de despliegue: Transformers reciente con soporte Qwen3.5 MoE y Accelerate; endpoints compatibles segun las etiquetas del Hub. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica carga y respuesta a 20 preguntas cortas en una H200 con Transformers 5.22.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dakota | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dakota1890-SFT (este) | 35,1B totales (MoE) | no disponible | 100/250 y 9/20 en pruebas cortas | Apache 2.0 | Hugging Face, Space demo |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales (MoE) | no disponible | no disponible para dakota | Apache 2.0 | Hugging Face |
| Alternativas especializadas en dakota | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria y lengua.

## Limitaciones y advertencias

- Alucinacion documentada: el autor reporta ortografias, significados, analisis gramaticales y citas plausibles pero incorrectas, y la repeticion de una misma definicion inventada entre entradas no relacionadas.
- Las etiquetas de edicion del prompt de sistema se describen como texto de prompt, no como informacion bibliografica verificada.
- El proyecto usa datos sobre 1890 y materiales que tambien se apoyan en la gramatica y el diccionario de Riggs de 1852; la salida por si sola no permite establecer edicion ni pagina.
- El modelo es experimental y no tiene aval comunitario; el uso contemporaneo del dakota corresponde a sus hablantes y comunidades.
- No incorpora diccionario en vivo, mecanismo de correccion automatica ni flujo de retroalimentacion de hablantes.
- Evaluacion limitada a tareas de texto; sin validacion de fluidez conversacional ni de respuestas largas (0/50 en la prueba de entradas completas bajo el estilo de respuesta corta).
- Licencia Apache 2.0: permite uso comercial con atribucion, pero eso no elimina la inexactitud de los contenidos linguisticos generados.
- Cualquier uso en produccion exige verificacion humana contra la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del proyecto Dakota1890: https://github.com/HarleyCoops/Dakota1890
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/HarleyCooper/Dakota1890-Qwen
- Ejemplo de API en Python: https://huggingface.co/spaces/HarleyCooper/Dakota1890-Qwen/blob/main/README.md
