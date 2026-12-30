# KKartikos/Kartik-OSuncensored_32b

## Resumen

KARTIK OS 32B es una distribucion conversacional en formato GGUF del modelo Qwen3-32B en su variante "abliterated" publicada por huihui-ai, mantenida por KKartikos (KKartikos AI). El modelo base tiene 32,76 mil millones de parametros en arquitectura densa y se distribuye como un unico archivo de 15,97 GB pensado para ejecutarse en local con llama.cpp.

El proyecto se presenta como un modelo de chat "sin censura" (uncensored) para uso local: la variante abliterated elimina las direcciones de rechazo del modelo original, lo que reduce las negativas a responder solicitudes. El contexto declarado en la cabecera GGUF es de 40.960 tokens, muy por encima de la mayoria de modelos densos de su tamano en despliegues locales.

Su relevancia practica es acotada pero clara: ofrece un modelo de 32B en un solo archivo, con notebook de Colab y Kaggle incluido y una guia de memoria de aproximadamente 20 GB, lo que permite desplegarlo en una estacion de trabajo con una GPU de 24 GB o en un servidor con dos GPUs de consumo. La licencia es apache-2.0 con aviso de terceros, y no hay datos de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3, transformer denso (segun cabecera GGUF) |
| Parametros totales | 32.762.123.264 (32,76 B) |
| Parametros activos | No aplica: modelo denso, 32,76 B por token |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Cuantizacion GGUF (el repo contiene una unica variante de 15,97 GB; tipo exacto de cuantizacion no disponible) |
| Idiomas soportados | No disponible en la metadata del repositorio |
| Licencia | apache-2.0-with-third-party-notice (identificador Hub: other) |
| Formato de pesos | GGUF (llama.cpp); archivo KARTIK_OS_Model.gguf |

## Arquitectura y entrenamiento

El modelo es una adaptacion de huihui-ai/Qwen3-32B-abliterated, a su vez derivado de Qwen3-32B. La cabecera GGUF confirma una arquitectura `qwen3` densa con 32,76 B de parametros almacenados, que coinciden con los parametros activos por token al no tratarse de un modelo de mezcla de expertos. El contexto declarado es de 40.960 tokens.

El autor de la model card no detalla el proceso de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o decodificacion especulativa. Lo unico documentado es la linea de linaje (Qwen3-32B, luego abliterated por huihui-ai, luego empaquetado en GGUF) y que la cuantizacion se realizo para llama.cpp. La tecnica de "abliteration" aplicada en el modelo intermedio consiste en eliminar la direccion de rechazo en el espacio de activaciones; no hay documentacion en esta ficha sobre el metodo concreto ni sobre el impacto en el rendimiento de referencia.

## Capacidades

- Generacion de texto conversacional multi-turno, con la ventana de 40.960 tokens documentada en la cabecera.
- Conversacion en formato chat mediante el flag `-cnv` de llama.cpp o `create_chat_completion` en `llama-cpp-python`.
- Respuestas con menos rechazos que el modelo original, al partir de la variante abliterated.
- Capacidad de tutoriales y codigo: la model card incluye ejemplos completos de uso con llama.cpp y la libreria de Python del proyecto.
- Ejecucion totalmente local en CPU, GPU o mixta mediante offload de capas (`-ngl`, `n_gpu_layers`).
- Soporte de notebook listo para Google Colab y Kaggle, con deteccion de entorno y planificacion de memoria.
- Capacidades de razonamiento extremo a extremo, tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local y privado: el modelo puede ejecutarse con llama.cpp sin enviar datos a terceros, gracias a que ocupa un unico archivo de 15,97 GB y funciona en un equipo con GPU de consumo grande o varios modestos.
- Experimentacion con modelos sin filtros editoriales: util para investigadores que estudian el efecto de la abliteration en las respuestas del modelo, comparando Qwen3-32B original con la variante abliterated.
- Prototipos de generacion de texto en entornos de laboratorio: el notebook de Colab elimina el trabajo de configuracion y permite pruebas rápidas con seleccion de archivo y control de memoria.
- Evaluacion de llama.cpp en produccion: el repositorio sirve como caso de prueba de un modelo de 32B en un solo GGUF, con cifras concretas de tamano (16 GB) y contexto (40.960 tokens) para planificar capacidad de inferencia.
- Generacion y reescritura de texto largo: la ventana de 40.960 tokens permite procesar documentos extensos en un unico prompt sin trocear, siempre que la memoria disponible lo permita.
- Chat de apoyo a tareas creativas: escritura de fichas, guiones o borradores en un entorno offline, con el modelo cargado en local via `llama-cli` o `llama-cpp-python`.
- Despliegue de API interna: mediante `create_chat_completion` en `llama-cpp-python` se expone un endpoint compatibles con OpenAI si el runtime del equipo lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio autor recomienda planificar aproximadamente 20 GB (15,97 GB de archivo mas un 25% de margen), cantidad que edera con la longitud de contexto elegida.
- GPU recomendadas: por tamano y tipo de cuantizacion, encaja en una GPU de 24 GB (RTX 4090, RTX 3090, A5000) con offload completo; en A100/H100 se ejecuta con amplio margen.
- Compatibilidad con GPU de consumo: si en una GPU de 24 GB con `n_gpu_layers=-1`; en GPUs de 12-16 GB habria que descargar capas a CPU o recurrir a cuantizaciones menores (fuera del repo actual).
- Opciones de despliegue: llama.cpp como runtime principal (soporte completo), llama-cpp-python para Python, Ollama si se importa el GGUF, y el notebook incluido para Colab/Kaggle. vLLM y TGI no se mencionan y no estan confirmados para este archivo.
- Latencia y throughput: no disponibles; el autor no publica mediciones en equipo alguno.
- Hosted Inference API no es aplicable: el repositorio es exclusivamente GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| KARTIK OS 32B | 32,76 B denso | 40.960 tokens | GGUF | apache-2.0-with-third-party-notice | Repo publicado con 1.162 descargas |
| huihui-ai/Qwen3-32B-abliterated | 32 B | no disponible en esta ficha | safetensors (previsible) | no disponible | Modelo base declarado |
| Qwen3-32B | 32 B | no disponible en esta ficha | safetensors | no disponible | Origen de la linea de linaje |
| Otros GGUF de 32B en llama.cpp | 32 B dense | variable | GGUF | variable | Alternativas genericas; dados concretos no disponibles |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de rendimiento, por lo que la comparativa se limita a los nodos del linaje documentado.

## Limitaciones y advertencias

- La variante abliterated reduce los rechazos del modelo; esto puede aumentar la produccion de contenido inapropiado o sensible y reduce la seguridad de uso preventivo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de fidelidad en la informacion proporcionada.
- La licencia requiere leer los avisos de terceros incluidos en el repositorio; el identificador del Hub es `other`, con nombre `apache-2.0-with-third-party-notice`, por lo que hay que revisar las condiciones de distribucion antes de uso comercial.
- Idioma: no se declara lista de idiomas soportados; la herencia Qwen sugiere soporte multilingue, pero no hay confirmacion en la ficha.
- El tipo exacto de cuantizacion del archivo de 15,97 GB no esta documentado; a 32,76 B de parametros, ese tamano corresponde a una cuantizacion de aproximadamente 4 bits, no a una cuantizacion sin perdidas.
- Es necesario verificar el contexto real util: que la cabecera declare 40.960 tokens no implica que la calidad se mantenga en todo ese rango, y el consumo de memoria crece con la longitud de contexto.
- Solo hay una variante cuantizada y un unico archivo; no hay pesos en safetensors como alternativa para vLLM o TGI, lo que limita las opciones de despliegue.
- El proyecto procede de un autor individual (KKartikos) con 2 likes y 1.162 descargas en el momento de la consulta; la documentacion de entrenamiento y evaluacion es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b
- Notebook de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/resolve/main/notebook.ipynb
- Notebook de Kaggle: https://www.kaggle.com/kernels/welcome?src=https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/resolve/main/notebook.ipynb
- notebook.ipynb en el repositorio: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/blob/main/notebook.ipynb
- Guia de hardware: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/blob/main/docs/HARDWARE.md
- Licencia (seccion en el README): https://huggingface.co/KKartikos/Kartik-OSuncensored_32b#license
- Modelo base: https://huggingface.co/huihui-ai/Qwen3-32B-abliterated
- Perfil del autor: https://huggingface.co/KKartikos
