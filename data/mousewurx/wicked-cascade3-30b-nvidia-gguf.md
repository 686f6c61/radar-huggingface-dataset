# MouseWurX/Wicked-Cascade3-30B-Nvidia-GGUF

## Resumen

Wicked-Cascade3-30B-Nvidia-GGUF es una coleccion de cuantizaciones GGUF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, elaborada por el usuario MouseWurX mediante su tecnica propia WickTrim. El modelo base es un transformer MoE de NVIDIA orientado a generacion de codigo y flujos agenticos, con aproximadamente 31.600 millones de parametros totales. Esta version permite ejecutarlo en equipos domesticos mediante llama.cpp, reduciendo el peso de los pesos completos a ficheros de entre 14,3 GB y 22,6 GB.

La relevancia de esta publicacion radica en su enfoque de cuantizacion de precision mixta (MXFP4, IQ4_NL, Q5_0) combinada con imatrix propia, que segun el autor reduce el error de divergencia respecto al modelo original frente a las cuantizaciones estandar de llama.cpp y frente a ficheros de terceros del mismo modelo. El fichero de 14,3 GB esta pensado para tarjetas de 16 GB de VRAM. Dispone de 14.033 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 151,9 GB.

Se trata de una cuantizacion no oficial: NVIDIA no respalda esta version. El autor indica que los ficheros procesan unicamente texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `nemotron_h`, familia Nemotron Labs Cascade 3) |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | no disponible (el sufijo 30B-A3B del modelo base sugiere ~3 B activos, sin confirmar en la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | MXFP4, IQ4_NL, Q5_0; los ficheros 14.3 GB-18.0 GB usan MXFP4 de precision mixta |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano de los ficheros | 14,3 GB / 15,2 GB / 16,0 GB / 17,0 GB / 18,0 GB / 18,9 GB / 22,6 GB |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de arquitectura Mixture of Experts etiquetado como `nemotron_h`. La cuantizacion emplea WickTrim, un metodo de precision mixta (MXFP4) con matrices de importancia (imatrix), desarrollado por MouseWurX y descrito en un informe tecnico propio. La cuantizacion se aplica sobre los pesos MoE del modelo original, produciendo ficheros GGUF que la aplicacion llama.cpp puede cargar.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos ni si se aplicaron RLHF o DPO. Tampoco hay datos en la informacion proporcionada sobre innovaciones tecnicas de la cuantizacion mas alla de la precision mixta y el uso de imatrix.

## Capacidades

- Generacion de texto y codigo, orientada a programacion agentica segun las etiquetas del autor (`agentic-coding`).
- Razonamiento multi-turno y conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Uso en flujos agenticos y de codigo multi-paso, segun la orientacion declarada del modelo base.
- Gestion de conversaciones con contexto hasta 32.768 tokens segun el ejemplo de ejecucion (limite maximo real no confirmado).
- Procesamiento exclusivamente de texto: el autor indica expresamente que los ficheros manejan solo texto.
- Soporte de cuantizacion para ejecucion local con llama.cpp.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y explicar codigo en un entorno sin conexion, ejecutado con llama-server y cuantizaciones MXFP4 de 14,3-18,9 GB segun la VRAM disponible.
- Agentes de codigo multi-paso: la orientacion agentica del modelo base permite encadenar ediciones, generacion de tests y correcciones en pipelines automatizados.
- Autocompletado y generacion en IDE: integraccion como backend de llama.cpp en extensiones de desarrollo para tarjetas de 16 GB o sobremesa.
- Documentacion tecnica automatizada: generacion de docstrings y comentarios a partir de codigo fuente, aprovechando la ventana de contexto de hasta 32k tokens.
- Prototipado rapido en investigacion: evaluacion de un MoE de ~31,6 B totales en GPU consumer sin acceso a infraestructura de servidor.
- Despliegue en entornos con restricciones de conectividad: inferencia local con licencia OpenMDW-1.1 en estaciones de trabajo sin acceso a la nube.
- Revision de codigo y sugerencias en batch: generacion de parches y pruebas unitarias sobre repositorios medianos dentro del contexto disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aparecen en la ficha). El autor publica, en cambio, metricas de error de cuantizacion respecto al modelo original, que no son benchmarks de calidad de tarea sino divergencias de distribucion de siguiente token:

| Fichero | Tamano | Error Wikipedia (WickTrim) | Error codigo (WickTrim) | Error Wikipedia (llama.cpp estandar) |
|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 0,125 | 0,054 | 0,572 |
| 15.2GB-MXFP4 | 15,2 GB | 0,113 | 0,048 | sin fichero |
| 16.0GB-MXFP4 | 16,0 GB | 0,098 | 0,042 | sin fichero |
| 17.0GB-MXFP4 | 17,0 GB | 0,078 | 0,032 | sin fichero |
| 18.0GB-MXFP4 | 18,0 GB | 0,053 | 0,024 | 0,075 |
| 18.9GB-IQ4_NL | 18,9 GB | 0,037 | 0,015 | 0,040 |
| 22.6GB-Q5_0 | 22,6 GB | 0,032 | 0,012 | 0,032 |

Comparativa del autor con ficheros de terceros a igual tamano aproximado (error menor es mejor):

| Fichero | Tamano | Error Wikipedia | Error codigo |
|---|---|---|---|
| WickTrim 18.9GB-IQ4_NL | 18,9 GB | 0,037 | 0,015 |
| Xylolabs IQ4_NL_M | 18,9 GB | 0,040 | 0,017 |
| WickTrim 18.0GB-MXFP4 | 18,0 GB | 0,053 | 0,024 |
| Xylolabs IQ4_XS | 17,9 GB | 0,081 | 0,035 |
| mradermacher i1 IQ4_XS | 18,0 GB | 0,118 | 0,054 |
| WickTrim 17.0GB-MXFP4 | 17,0 GB | 0,078 | 0,032 |
| Xylolabs Q3_M | 17,0 GB | 0,105 | 0,045 |
| FiskQ MXFP4 | 17,1 GB | 0,099 | 0,054 |
| WickTrim 16.0GB-MXFP4 | 16,0 GB | 0,098 | 0,042 |
| netprojects LayerFit Q2_0_L | 16,0 GB | 0,158 | no disponible |

## Requisitos de hardware

- VRAM estimada: entre 14,3 GB y 22,6 GB solo para pesos, mas margen para el contexto KV y el overhead de ejecucion. El autor recomienda el fichero de 14,3 GB para tarjetas de 16 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para los ficheros de 18,9-22,6 GB; tarjetas de 16 GB (RTX 4080, RTX 4070 Ti Super) para el fichero de 14,3-15,2 GB.
- CPU o GPU consumer: si cabe en GPU consumer de 16 GB o superior. El parametro `-ngl 99` del ejemplo descarga todas las capas a GPU.
- Opciones de despliegue: llama.cpp (`llama-server -m [fichero] --jinja -ngl 99 -c 32768`), y cualquier aplicacion construida sobre llama.cpp que soporte el modelo y los tipos Q2_0 y MXFP4. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Requiere que la version de llama.cpp soporte el modelo base y los tipos Q2_0 y MXFP4.
- Reducir `-c` si se agota la memoria grafica para el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Cascade3-30B-Nvidia-GGUF (esta ficha) | ~31,6 B totales | ~32k (segun ejemplo) | No disponible; error de cuantizacion 0,037-0,125 | OpenMDW-1.1 | GGUF en Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | ~31,6 B totales | no disponible | No disponible | OpenMDW-1.1 (base) | Pesos originales en Hugging Face |
| Xylolabs Nemotron-Labs-Cascade-3-30B-A3B-GGUF | ~31,6 B totales | no disponible | Error Wikipedia 0,040-0,105 segun fichero | OpenMDW-1.1 | GGUF en Hugging Face |
| mradermacher Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF | ~31,6 B totales | no disponible | Error Wikipedia 0,118 (IQ4_XS) | OpenMDW-1.1 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Cuantizacion no oficial: NVIDIA no respalda ni revisa estos ficheros. Los resultados pueden diferir del modelo original.
- Solo texto: el autor indica explicitamente que los ficheros procesan unicamente texto; no hay soporte multimodal.
- Error de cuantizacion: incluso el fichero mayor (22,6 GB) mantiene un error distinto de cero respecto al modelo original, por lo que el comportamiento no es identico.
- Compatibilidad: requiere una version de llama.cpp que soporte este modelo y los tipos Q2_0 y MXFP4, lo que puede limitar el ecosistema de herramientas.
- Idiomas: la informacion no detalla los idiomas soportados; no se puede garantizar el rendimiento fuera del ingles o de los idiomas principales del entrenamiento base.
- Licencia OpenMDW-1.1: es una licencia `other` que debe revisarse antes de uso comercial; no es una licencia permisiva universal. El enlace de licencia figura en la ficha del autor.
- Sesgos y alucinaciones: no hay informacion especifica sobre sesgos del modelo base ni tasas de alucinacion publicadas.
- Benchmarks ausentes: no hay datos de evaluacion de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas del autor son solo de error de cuantizacion.
- El limite de contexto real del modelo base no esta confirmado; el ejemplo de 32.768 tokens es una configuracion de ejecucion, no una especificacion verificada.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Cascade3-30B-Nvidia-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Informe tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio GitHub WickTrim: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Cuantizacion de Xylolabs: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Cuantizacion de mradermacher: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Cuantizacion de FiskQ: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- Cuantizacion de netprojects: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Graficas de error: https://mousewurx-wicktrim-paper.static.hf.space/graphs/cascade-makers-wiki.svg y https://mousewurx-wicktrim-paper.static.hf.space/graphs/cascade-makers-code.svg
