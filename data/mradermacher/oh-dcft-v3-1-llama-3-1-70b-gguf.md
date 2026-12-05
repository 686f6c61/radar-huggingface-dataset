# mradermacher/oh-dcft-v3.1-llama-3.1-70b-GGUF

## Resumen

oh-dcft-v3.1-llama-3.1-70b-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo oh-dcft-v3.1-llama-3.1-70b, publicado por el usuario mradermacher. El modelo original fue desarrollado por el equipo mlfoundations-dev y esta construido sobre la arquitectura de Llama 3.1 70B, afinado con la herramienta llama-factory mediante un entrenamiento completo (full fine-tuning). Este repositorio no contiene los pesos originales en precision completa, sino las conversiones a distintos niveles de cuantizacion pensadas para su uso con llama.cpp y ecosistemas compatibles.

El modelo base es un ajuste fino de Llama 3.1 70B orientado a conversacion, segun indican las etiquetas del repositorio (conversational, llama-factory, generated_from_trainer). La licencia es la de Llama 3.1, lo que condiciona su uso comercial. El idioma declarado es unicamente ingles.

La relevancia de este repositorio es practica: permite ejecutar un modelo de 70B en hardware mas modesto gracias a las cuantizaciones de 2 a 8 bits y a la version f16. La metadata del repositorio declara 8.030.261.312 parametros en safetensors, un dato que resulta inconsistente con la denominacion "70b" del modelo base y que conviene verificar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 70B) |
| Parametros totales | 8.030.261.312 segun metadata safetensors; el nombre indica 70B (dato inconsistente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base oh-dcft-v3.1-llama-3.1-70b es un ajuste fino completo de Llama 3.1 70B realizado con llama-factory, segun las etiquetas del repositorio (llama-factory, full, generated_from_trainer). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. La model card del repositorio de cuantizacion no incluye detalles sobre el proceso de entrenamiento del modelo original.

Este repositorio en concreto no entrena nada: se limita a convertir los pesos del modelo base a formato GGUF en distintos niveles de cuantizacion. La model card indica que se usaron cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existe ademas un repositorio hermano con cuantizaciones ponderadas tipo imatrix (sufijo -i1-GGUF), que el autor recomienda para mayor calidad a igual tamano.

## Capacidades

- Generacion de texto conversacional en ingles, segun las etiquetas del repositorio (conversational).
- Ajuste fino sobre Llama 3.1 70B, por lo que hereda las capacidades generales de la familia (razonamiento, codigo, matematicas), aunque no se documentan capacidades especificas del ajuste.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en ingles con llama.cpp: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en equipos con GPU de consumo, usando llama.cpp como motor de inferencia.
- Prototipado de asistentes conversacionales en ingles: el ajuste esta orientado a conversacion, por lo que encaja en demos de chat multi-turno siempre que se valide la calidad del ajuste.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad y calidad de respuesta con un mismo modelo.
- Investigacion sobre ajustes finos de Llama 3.1: util para reproducir o analizar el comportamiento de un fine-tuning completo frente al modelo original.
- Entornos con recursos limitados: la version Q2_K (3,3 GB) permite probar el modelo en hardware muy modesto, asumiendo la perdida de calidad asociada.
- Servicio de inferencia con Ollama o llama.cpp server: los ficheros GGUF son directamente compatibles con estas herramientas, lo que facilita montar un endpoint local para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: para Q4_K_M y Q5_K_M basta una GPU de consumo con 8-12 GB de VRAM; para Q8_0 se recomienda 12-16 GB; para f16, 24 GB o mas (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2 a Q6) con GPUs de 8 GB o mas; f16 requiere gama alta.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el autor remite a las guias de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oh-dcft-v3.1-llama-3.1-70b-GGUF (este) | 8.030.261.312 segun metadata; nombre indica 70B | no disponible | llama3.1 | GGUF | Cuantizaciones estaticas de un fine-tuning de Llama 3.1 |
| oh-dcft-v3.1-llama-3.1-70b-i1-GGUF | mismo modelo base | no disponible | llama3.1 | GGUF (imatrix) | Version con cuantizacion ponderada, recomendada por el autor |
| mlfoundations-dev/oh-dcft-v3.1-llama-3.1-70b | modelo base | no disponible | llama3.1 | safetensors | Pesos originales sin cuantizar |
| Llama 3.1 70B (Meta) | 70B | 128K | llama3.1 | safetensors, GGUF | Modelo base de referencia de la familia |

## Limitaciones y advertencias

- Inconsistencia de parametros: la metadata declara 8.030.261.312 parametros mientras el nombre indica 70B; conviene verificar el modelo base antes de dimensionar hardware.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia llama3.1: impone restricciones y obligaciones especificas para uso comercial; es necesario revisar los terminos de la licencia de Llama 3.1 antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de este ajuste concreto.
- Sesgos: no documentados en la informacion disponible.
- Calidad de cuantizacion: las versiones Q2_K y Q3_K_S degradan la calidad de forma notable; el autor recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones equilibradas.
- Contexto: no se especifica la longitud de contexto soportada; debe confirmarse empiricamente antes de usarlo con ventanas largas.
- Repositorio de cuantizacion: no incluye informacion sobre el proceso de entrenamiento ni evaluaciones del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/oh-dcft-v3.1-llama-3.1-70b-GGUF
- Modelo base: https://huggingface.co/mlfoundations-dev/oh-dcft-v3.1-llama-3.1-70b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/oh-dcft-v3.1-llama-3.1-70b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#oh-dcft-v3.1-llama-3.1-70b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
