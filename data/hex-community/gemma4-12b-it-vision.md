# hex-community/gemma4-12b-it-vision

## Resumen

`hex-community/gemma4-12b-it-vision` es una conversion del modelo multimodal `google/gemma-4-12B-it` de Google DeepMind a un contenedor propietario denominado HNF v10, publicada por la comunidad hex-community para su uso en el motor de inferencia local Héctor (C++/CUDA). El modelo acepta texto e imagen como entrada y produce texto como salida, y conserva el tokenizador, la plantilla de chat y las marcas de chat dentro del propio archivo.

La relevancia de esta publicacion es practica: empaqueta los pesos de texto de un modelo de 12B en cuantizaciones calibradas HQ44 y HQ52 (7,12 GB de pesos de texto) junto con el embedder de imagen en FP16 (100 MB), de modo que el conjunto completo ocupa 7,22 GB y cabe en una GPU consumer de 12 GB, con un contexto automatico de 96k tokens y 43-47 tokens/s en una RTX 4070 Ti.

No se trata de un fine-tuning ni de un modelo nuevo: es una redistribucion con pesos renombrados, reempaquetados y cuantizados. La fidelidad medida frente a la implementacion oficial en transformers con computo fp32 es del 75,1 % de coincidencia del token mas probable en 3.550 posiciones, lo que mide fidelidad al original y no calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Google DeepMind; el contenedor HNF v10 no detalla la arquitectura interna) |
| Parametros totales | 12B (segun el nombre del modelo base `gemma-4-12B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | 96k tokens con contexto automatico en el motor Héctor |
| Tipos de cuantizacion | HQ44 y HQ52 calibradas (importancia por columna medida sobre 8.192 tokens); embedder de imagen en FP16 |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre espanol tecnico y narrativo, ingles y codigo Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (`gemma4-12b-it-hq44i-v52-vision.v10.hnf`, 7,22 GB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-12B-it`, un modelo multimodal de Google DeepMind que procesa texto e imagen y genera texto. La model card de esta conversion no describe la arquitectura interna (tipo de transformer, mecanismos de atencion, composicion del dataset de entrenamiento ni si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card del modelo original.

La innovacion tecnica de esta publicacion es el formato de empaquetado y la cuantizacion. Los tensores se renombran y repacketan en el contenedor HNF v10; los pesos de texto se cuantizan con una importancia por columna para cada matriz, medida sobre 8.192 tokens ajenos al conjunto de evaluacion, con atencion en HQ44 y `attn.v` en HQ52. El embedder de imagen se almacena en FP16 y la proyeccion de audio se elimina, de modo que el modelo resultante es solo texto e imagen, sin audio. El tokenizador, la plantilla de chat y las marcas de chat van embebidos en el archivo.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante un embedder de imagen en FP16 integrado en el contenedor.
- Razonamiento y generacion de codigo: la evaluacion de fidelidad incluye codigo Python, con un 79,6 % de coincidencia con la implementacion oficial.
- Soporte multilingue: la evaluacion cubre espanol (tecnico y narrativo) e ingles; no se declara una lista oficial de idiomas.
- Contexto largo de hasta 96k tokens con la configuracion automatica del motor Héctor.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Inferencia local con privacidad de datos: el modelo cabe en una GPU de 12 GB y se ejecuta con el motor Héctor en C++/CUDA, por lo que es adecuado para desplegar analisis de texto e imagen sin enviar datos a la nube.
- Analisis de documentos tecnicos en espanol: con 96k tokens de contexto puede ingerir manuales, informes o documentacion extensa y responder preguntas sobre ellos; la evaluacion en prosa tecnica en espanol muestra un 70,5 % de fidelidad al original.
- Asistencia sobre capturas de pantalla e imagenes tecnicas: al aceptar imagen y texto, sirve para describir diagramas, extraer texto de capturas o responder preguntas sobre figuras en un flujo local.
- Generacion y revision de codigo Python: la mayor fidelidad medida (79,6 %) se da en codigo Python, lo que lo hace util para autocompletado y explicacion de fragmentos en entornos de desarrollo locales.
- Prototipado de aplicaciones multimodales: al incluir tokenizador y plantilla de chat en el archivo, se puede integrar en un pipeline de chat multimodal sin descargar artefactos adicionales.
- Evaluacion de motores de inferencia: el propio autor lo usa para medir la fidelidad de una implementacion alternativa frente a transformers en fp32, por lo que sirve como banco de pruebas de cuantizacion y de motores CUDA.
- Procesamiento por lotes en una sola GPU consumer: con 43-47 tokens/s en una RTX 4070 Ti, es viable para tareas de resumen y clasificacion de documentos e imagenes en volumen moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad es la coincidencia del token mas probable con la implementacion oficial en transformers con computo fp32, en modo teacher-forced, sobre 3.550 posiciones:

| Texto | Coincidencia |
|---|---:|
| Espanol, tecnico | 70,5 % |
| Espanol, narrativo | 71,5 % |
| Model card en ingles | 76,3 % |
| Codigo Python | 79,6 % |
| Total | 75,1 % |

Este indicador mide fidelidad al modelo original, no calidad de respuesta. La cuantizacion se calibro con 8.192 tokens ajenos al conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada: unos 7,5 GB solo para los pesos de texto; el archivo completo ocupa 7,22 GB en disco (7,12 GB de texto mas 100 MB de embedder de imagen).
- GPU recomendadas: RTX 4070 Ti (12 GB) como referencia del autor, con carga en unos 18 s, contexto automatico de 96k tokens y 43-47 tokens/s de generacion.
- No cabe en GPU consumer de 8 GB; se requiere una tarjeta de 12 GB o mas.
- Opciones de despliegue: exclusivamente el motor Héctor (C++/CUDA), a traves de `helios_runtime --model gemma4-12b-it-hq44i-v52-vision.v10.hnf --ctx auto`. El formato HNF v10 no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Requisito de version: el componente de vision exige un motor que lea la configuracion del componente de vision desde sus propias propiedades (Hector-engine-v1.1 commit `6ed3d58`, rama `gemma-marcas-del-hnf`, y releases posteriores). Versiones anteriores no pueden abrir el archivo.
- Latencia y throughput: 43-47 tokens/s en RTX 4070 Ti; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hex-community/gemma4-12b-it-vision` | 12B | 96k (motor Héctor) | HNF v10 | Apache 2.0 | Hugging Face, requiere motor Héctor |
| `google/gemma-4-12B-it` | 12B | no disponible | pesos originales de Google | Apache 2.0 | Hugging Face, ecosistema transformers |
| Alternativas de 12B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al modelo original: misma familia y licencia, pero la conversion elimina la proyeccion de audio, cuantiza los pesos de texto a HQ44/HQ52 y queda atada a un unico motor de inferencia. El modelo original es la opcion a elegir si se necesita audio o compatibilidad con el ecosistema transformers.

## Limitaciones y advertencias

- La coincidencia del 75,1 % con el modelo oficial implica que aproximadamente una de cada cuatro predicciones del token mas probable difiere de la implementacion en fp32; en tareas sensibles a la exactitud esto puede degradar la calidad respecto al original.
- La evaluacion de fidelidad se hizo en modo teacher-forced sobre 3.550 posiciones de cuatro textos; no es una evaluacion de calidad de respuesta ni de capacidades multimodales.
- La proyeccion de audio se ha eliminado: el modelo no procesa audio.
- Dependencia de un motor concreto: sin Héctor (commit `6ed3d58` o posterior) el archivo no se puede abrir; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Requiere 12 GB de VRAM como minimo; no es desplegable en GPU de 8 GB.
- No se declara la lista de idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card de la conversion; debe asumirse el del modelo base.
- Licencia Apache 2.0, con enlace a la pagina de licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/gemma4-12b-it-vision
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
