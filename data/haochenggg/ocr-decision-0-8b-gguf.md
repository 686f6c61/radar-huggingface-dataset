# haochenggg/ocr-decision-0.8b-GGUF

## Resumen

`haochenggg/ocr-decision-0.8b-GGUF` es una coleccion de cuantizaciones GGUF del modelo multimodal `davanstrien/ocr-decision-0.8b`, un modelo de vision-lenguaje de aproximadamente 752 millones de parametros (0,8B) disenado para tareas de decision relacionadas con OCR. El modelo original lo desarrolla davanstrien y esta pensado para determinar, a partir de una imagen de documento, si es necesario aplicar OCR o si el contenido ya es texto extraible, una tarea auxiliar habitual en pipelines de digitalizacion documental.

Esta version GGUF la publica el usuario haochenggg y se ha generado con la herramienta `gguf-forge` y `llama.cpp` (build b13041), incorporando en varias de las cuantizaciones una matriz de importancia (imatrix) calibrada con `wikitext-2-raw-v1` para preservar mejor la calidad en bitrates bajos. El resultado son ficheros que van de 0,44 GiB (Q3_K_M) a 0,76 GiB (Q8_0), ejecutables en CPU y GPU de consumo mediante llama.cpp u Ollama.

Su relevancia practica reside en el tamano reducido y la licencia Apache 2.0: permite desplegar un clasificador multimodal de decision OCR en entornos con recursos limitados, integrado en servidores locales compatibles con la API de OpenAI. El contexto de inferencia recomendado en los ejemplos de la model card es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector de vision separado `mmproj-ocr-decision-0.8b-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo base `davanstrien/ocr-decision-0.8b` es un modelo multimodal de tipo image-text-to-text con unos 752 millones de parametros y un codificador de vision integrado, segun indica la presencia del fichero `mmproj` en esta version GGUF. La model card de esta cuantizacion no detalla la arquitectura interna (tipo de transformer, atencion, capas) ni los datos de entrenamiento del modelo original, por lo que esa informacion no esta disponible en el material proporcionado.

Lo que si documenta esta ficha es el proceso de cuantizacion: se han generado seis variantes GGUF con `gguf-forge` y `llama.cpp` b13041. Las variantes Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M incorporan imatrix calibrada sobre `wikitext-2-raw-v1`; Q8_0 y Q6_K no la usan. El proyector de vision se distribuye por separado en precision f16 y debe pasarse explicitamente al runtime (`--mmproj`) para tareas multimodales.

## Capacidades

- Procesamiento de imagen y texto (image-text-to-text): recibe una imagen de documento y genera una decision o respuesta textual.
- Decision OCR: el proposito declarado del modelo base es determinar si un documento requiere OCR, segun el nombre `ocr-decision`.
- Generacion de texto conversacional: la model card lo etiqueta como `conversational` y los ejemplos usan modo chat (`-cnv`).
- Ejecucion local con llama.cpp y Ollama, incluyendo servidor compatible con la API de OpenAI (`llama-server`).
- Soporte multimodal mediante `llama-mtmd-cli` o `llama-server` con el fichero `mmproj`.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion previa en pipelines de digitalizacion documental: dado un lote de imagenes de documentos, el modelo decide que ficheros necesitan OCR antes de pasarlos por un motor como Tesseract o un OCR comercial, reduciendo coste computacional. Su tamano de 0,8B y su licencia Apache 2.0 lo hacen adecuado para ejecutarse en el mismo servidor del pipeline.
- Enrutamiento en sistemas de gestion documental: integrado como paso de triaje que separa documentos nativos (texto extraible) de escaneos que requieren procesamiento de imagen, usando la salida conversacional del modelo.
- Preprocesado en servidores locales con API OpenAI: desplegado con `llama-server` en el puerto 8080, cualquier cliente compatible con la API de OpenAI puede enviar imagenes y recibir la decision, sin depender de servicios en la nube.
- Prototipado en equipos de investigacion con GPU de consumo: las cuantizaciones Q4_K_M (0,50 GiB) o Q5_K_M (0,54 GiB) caben en GPUs de gama media y permiten iterar rapidamente sobre la tarea de decision OCR.
- Automatizacion en estaciones de trabajo sin GPU: al ser GGUF ejecutable en CPU con llama.cpp u Ollama, puede desplegarse en portatiles o servidores sin acelerador para tareas de bajo volumen.
- Filtrado previo en corpus de investigacion: para conjuntos de imagenes de documentos academicos, el modelo puede etiquetar que fraccion requiere OCR antes de construir un dataset de texto, ahorrando horas de procesamiento.
- Evaluacion comparativa de cuantizaciones: los ficheros publicados y sus metricas de perplejidad permiten a un equipo medir el equilibrio calidad/tamano antes de fijar una variante en produccion.

## Benchmarks y rendimiento

La model card publica perplejidad (PPL) sobre WikiText-2 para cada cuantizacion, no benchmarks de tareas (MMLU, HumanEval, etc.), que no estan disponibles.

| Fichero | Cuantizacion | Tamano (GiB) | imatrix | PPL (WikiText-2) | Delta PPL |
|---|---|---:|---:|---:|---:|
| `ocr-decision-0.8b-Q8_0.gguf` | Q8_0 | 0.76 | No | 151.1676 ± 5.9079 | referencia |
| `ocr-decision-0.8b-Q6_K.gguf` | Q6_K | 0.59 | No | 152.2177 ± 5.9439 | +1.0501 (+0.69%) |
| `ocr-decision-0.8b-Q5_K_M.gguf` | Q5_K_M | 0.54 | Si | 145.7467 ± 5.7174 | -5.4209 (-3.59%) |
| `ocr-decision-0.8b-Q4_K_M.gguf` | Q4_K_M | 0.50 | Si | 152.6120 ± 6.0081 | +1.4444 (+0.96%) |
| `ocr-decision-0.8b-IQ4_XS.gguf` | IQ4_XS | 0.47 | Si | 178.8609 ± 6.9520 | +27.6933 (+18.32%) |
| `ocr-decision-0.8b-Q3_K_M.gguf` | Q3_K_M | 0.44 | Si | 242.4854 ± 9.4208 | +91.3178 (+60.41%) |

El autor recomienda Q4_K_M como equilibrio entre calidad y tamano. Q5_K_M obtiene una perplejidad inferior a la referencia Q8_0, probablemente por efecto de la imatrix y la varianza estadistica. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1,0 GB para los pesos segun cuantizacion, mas el proyector de vision f16 y la cache KV para 8192 tokens; en la practica, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin aprovechar su capacidad, dado el tamano reducido del modelo.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida.
- CPU: viable en CPU sola con llama.cpp u Ollama, al ser un modelo de 0,8B; el cuello de botella sera el codificador de vision y la latencia de preprocesado de imagen.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/haochenggg/ocr-decision-0.8b-GGUF:Q4_K_M`) y descarga directa con `hf` CLI. vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de modelos comparables documentados en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, se puede contrastar con el modelo base sin cuantizar:

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `haochenggg/ocr-decision-0.8b-GGUF` (este) | 752M | GGUF (6 cuantizaciones) | 8192 (ejemplos) | apache-2.0 | Hugging Face, llama.cpp, Ollama |
| `davanstrien/ocr-decision-0.8b` (base) | 752M | safetensors (presumiblemente) | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no declara idiomas soportados; no se puede asumir cobertura multilingue sin validacion propia.
- No hay benchmarks de tareas (precision de decision OCR, exactitud en documentos reales); la unica metrica publicada es perplejidad sobre WikiText-2, que no mide el rendimiento en la tarea objetivo.
- Las cuantizaciones agresivas degradan la calidad: IQ4_XS sube la perplejidad un 18,32% y Q3_K_M un 60,41% respecto a Q8_0; no se recomiendan para produccion si la precision importa.
- El modelo base es de 0,8B, por lo que su capacidad de razonamiento y de manejo de documentos complejos es limitada en comparacion con modelos multimodales de mayor tamano.
- Riesgo de alucinacion inherente a los modelos generativos: la salida de decision debe validarse o acotarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los terminos del modelo original y de los datos de entrenamiento, no detallados aqui.
- Para uso multimodal es imprescindible pasar el fichero `mmproj` al runtime; omitirlo desactiva la capacidad de vision.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haochenggg/ocr-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/davanstrien/ocr-decision-0.8b
- Herramienta de cuantizacion gguf-forge: https://github.com/haolungg/gguf-forge
- Perfil del autor de la cuantizacion: https://huggingface.co/haochenggg
- llama.cpp: https://github.com/ggml-org/llama.cpp
