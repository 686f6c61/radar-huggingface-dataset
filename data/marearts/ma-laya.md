# MareArts/ma-laya

## Resumen

`ma-laya` es un modelo pequeño de clasificación de texto desarrollado por MareArts, especializado en responder tres preguntas de sí/no sobre páginas web: si la página trata realmente del tema indicado, si contiene instrucciones dirigidas a una IA (prompt injection) y si responde afirmativamente a un campo booleano definido por el usuario. Es un fine-tune de Laya multilingual, que a su vez se construye sobre mmBERT-base, y se distribuye en formato ONNX con tabla de embeddings cuantizada a int8.

El modelo resuelve un problema concreto en pipelines de extracción y curación web: filtrar páginas irrelevantes, detectar contenido malicioso orientado a agentes y extraer campos booleanos sin necesidad de un LLM generativo. Con un tamaño de repositorio de 0,7 GB y un consumo de memoria en torno a 1 GB, está pensado para ejecutarse en CPU (dos núcleos con onnxruntime) en una fracción de segundo por página.

Su relevancia actual radica en la combinación de tres tareas de decisión en un único modelo multilingüe ligero y con licencia Apache-2.0, lo que facilita su integración en pipelines de scraping, moderación y agentes con requisitos de latencia y coste bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con cabeza de clasificación, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (config.json define longitudes de secuencia) |
| Tipos de cuantizacion | Tabla de embeddings en int8; pesos en ONNX (fichero `laya.emb8.onnx`) |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 (mmBERT-base bajo MIT) |
| Formato de pesos | ONNX (`laya.emb8.onnx`) + tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo parte de Laya multilingual, un fine-tune de mmBERT-base, un encoder transformer de tipo BERT multilingüe. Sobre esa base, MareArts añade una cabeza de decisión que responde tres preguntas de sí/no por página: relevancia respecto a un tema, presencia de instrucciones dirigidas a una IA y un campo booleano arbitrario. La exportación a ONNX incluye una tabla de embeddings cuantizada a int8, lo que reduce el peso del artefacto a unos 733 MB y el uso de memoria a aproximadamente 1 GB.

El entrenamiento se realizó con datos propios etiquetados por MareArts: ejemplos escritos a mano y titulares de noticias públicas etiquetados por un modelo abierto. No se emplearon datos de clientes. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible. La temperatura de respuesta se configura en `config.json`, lo que sugiere un mecanismo de calibración de la decisión final.

## Capacidades

- Clasificación de relevancia: determina si una página trata realmente de un tema dado, no solo si comparte palabras clave.
- Detección de prompt injection: identifica páginas con instrucciones dirigidas a una IA en lugar de contenido para personas.
- Extracción de campos booleanos: responde sí/no a preguntas definidas por el usuario, como "¿hubo heridos?".
- Multilingüe: entrenado y evaluado en varios idiomas.
- Ejecución local en CPU: inferencia con onnxruntime en dos núcleos, sin GPU.
- Salida de decisión ligera: tres respuestas de sí/no por página, apta para pipelines de alto volumen.
- No soporta generación de texto, tool calling ni razonamiento multi-paso; es un clasificador, no un modelo generativo.

## Casos de uso

- Curación de corpus web: filtrar páginas que no tratan del tema buscado antes de indexarlas o entrenar con ellas, usando la salida de relevancia para descartar falsos positivos por coincidencia de palabras.
- Seguridad de agentes: detectar prompt injection en páginas que un agente web vaya a leer, bloqueando contenido con instrucciones dirigidas a la IA antes de que llegue al contexto del agente.
- Extracción de campos en noticias: responder preguntas booleanas como "¿hubo víctimas?" o "¿se anunció una inversión?" sobre titulares y páginas, alimentando bases de datos estructuradas.
- Moderación de contenido en pipelines de scraping: marcar páginas sospechosas de manipulación para revisión humana, con la ventaja de que no se han observado falsos positivos en páginas limpias según la model card.
- Prefiltrado para RAG: reducir el conjunto de documentos candidatos antes de pasarlos a un LLM generativo, ahorrando tokens y latencia.
- Procesamiento por lotes en CPU: clasificar grandes volúmenes de páginas en servidores sin GPU, dado el consumo de aproximadamente 1 GB de memoria y la latencia inferior al segundo por página en dos núcleos.
- Verificación multilingüe de relevancia: aplicar el mismo filtro a contenidos en varios idiomas sin desplegar modelos distintos por lengua.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de prueba escritos a mano y no vistos en entrenamiento:

| Prueba | Exactitud |
|---|---|
| Relevancia, seis conjuntos en varios idiomas (n=218) | 0,894 |
| Relevancia, conjunto más amplio (n=156) | 0,897 |
| Campos de sí/no (n=49) | 0,959 |
| Páginas limpias marcadas erróneamente como inyección | 0 |
| Relevancia con sinónimos o nombres en otro idioma (caso límite) | ~0,75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo ONNX de 733 MB requiere aproximadamente 1 GB de memoria.
- GPU recomendadas: cualquiera con al menos 1-2 GB de memoria; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU.
- Despliegue: onnxruntime en CPU (dos núcleos según la model card); también es posible servir el ONNX con runtimes compatibles.
- Latencia y throughput: una fracción de segundo por página en dos núcleos de CPU; el throughput exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ma-laya | Clasificador ONNX (mmBERT-base) | no disponible | Apache-2.0 | Hugging Face | 3 tareas de decisión, ~733 MB, CPU |
| convaiinnovations/laya | Modelo base multilingüe | no disponible | Apache-2.0 | Hugging Face | Base sin fine-tune específico de tareas |
| jhu-clsp/mmBERT-base | Encoder multilingüe | no disponible | MIT | Hugging Face | Modelo base, sin cabeza de clasificación |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Páginas que nombran el sujeto solo mediante un apodo o un nombre en otro idioma (por ejemplo, "revontulet" para auroras boreales) se detectan mal: exactitud aproximada de 0,75 en ese caso límite.
- Es un clasificador de tres decisiones; no genera texto ni razona, por lo que no sustituye a un LLM en tareas abiertas.
- Los conjuntos de evaluación son pequeños (n=218, n=156, n=49), lo que limita la confianza estadística de las cifras.
- No se detallan sesgos conocidos ni la composición exacta de los datos de entrenamiento; los titulares etiquetados por un modelo abierto pueden introducir sesgos heredados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial; mmBERT-base se distribuye bajo MIT con atribución a JHU-CLSP, que debe conservarse según el fichero NOTICE.
- La información sobre idiomas concretos soportados y longitud de contexto no está disponible en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MareArts/ma-laya
- Modelo base Laya multilingual: https://huggingface.co/convaiinnovations/laya
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
