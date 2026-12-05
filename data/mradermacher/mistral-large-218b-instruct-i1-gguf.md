# mradermacher/Mistral-Large-218B-Instruct-i1-GGUF

## Resumen

Mistral-Large-218B-Instruct-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo Mistral-Large-218B-Instruct, publicada por el usuario mradermacher en Hugging Face. El modelo original es una version de 218.116 millones de parametros (218B) de Mistral Large, desarrollada por Mistral AI, y en este repositorio se ofrece en formato GGUF para su uso con llama.cpp y ecosistemas compatibles. El autor de las cuantizaciones no es Mistral AI, sino un tercero que transforma los pesos safetensors del modelo base.

La relevancia de este repositorio radica en que permite ejecutar un modelo de 218B parametros en hardware mas modesto mediante cuantizacion agresiva, desde variantes IQ1_S de 46,1 GB hasta variantes de mayor calidad. Las cuantizaciones con imatrix (etiquetadas i1) buscan preservar mejor la calidad que las cuantizaciones estaticas equivalentes en tamano. El modelo soporta diez idiomas y esta orientado a generacion de texto, razonamiento, codigo y tareas multilingues.

La licencia es la Mistral Research License (MRL-0.1), que restringe el uso comercial sin acuerdo adicional con Mistral AI. El repositorio tiene un tamano total de 2094,9 GB, lo que refleja la acumulacion de todas las variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se especifica detalle adicional en la informacion disponible) |
| Parametros totales | 218.116.067.328 (218B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L (y variantes superiores no listadas en el extracto) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | mrl (Mistral Research License 0.1) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer decoder-only de 218B parametros. No se especifican el numero de capas, dimensiones ocultas, mecanismos de atencion ni si emplea atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: mradermacher aplica cuantizacion con pesos calibrados mediante imatrix (etiqueta i1), que ajusta los parametros de cuantizacion segun la importancia de cada tensor. El autor indica que las variantes IQ suelen ser preferibles a las no-IQ de tamano similar, y que algunas variantes IQ3 superan a las Q3_K equivalentes. El proceso parte de los pesos en formato Hugging Face (convert_type: hf) y genera archivos GGUF, algunos divididos en multiples partes por su tamano.

## Capacidades

- Generacion de texto en diez idiomas: ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano.
- Razonamiento y respuesta a instrucciones, al tratarse de una version Instruct del modelo.
- Generacion de codigo y tareas de programacion (capacidad esperable en Mistral Large, aunque no se detalla en la informacion disponible).
- Capacidades matematicas y de razonamiento multi-paso (no confirmadas explicitamente en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 218B en hardware con VRAM limitada: usando las cuantizaciones IQ1 o IQ2 (46-74 GB), es posible cargar el modelo en estaciones de trabajo con varias GPU consumer o una GPU profesional de gran memoria, algo inviable con los pesos originales en safetensors.
- Evaluacion comparativa de calidad por nivel de cuantizacion: el repositorio ofrece variantes desde IQ1_S hasta Q3_K_L, lo que permite medir la degradacion de calidad frente al modelo base en tareas concretas antes de fijar una variante para produccion.
- Procesamiento multilingue en diez idiomas: el modelo puede atender tareas de traduccion, resumen o generacion en ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano, util para equipos con documentacion en varios idiomas.
- Generacion de codigo asistida en entornos con restricciones de red: al ejecutarse con llama.cpp de forma local, el modelo puede integrarse en editores o pipelines sin enviar codigo a servicios externos.
- Investigacion academica sobre cuantizacion: el repositorio sirve como material para estudiar el impacto de imatrix y de los distintos niveles de cuantizacion en un modelo de gran escala.
- Prototipado de asistentes conversacionales de alta capacidad: con la variante de cuantizacion adecuada al hardware disponible, se puede desplegar un asistente Instruct local para pruebas de concepto antes de decidir si se requiere el modelo completo o una API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 46,1 GB para i1-IQ1_S, 50,4 GB para i1-IQ1_M, 57,6 GB para i1-IQ2_XXS, 64,1 GB para i1-IQ2_XS, 68,2 GB para i1-IQ2_S, 74,0 GB para i1-IQ2_M, 80,4 GB para i1-Q2_K, 83,6 GB para i1-IQ3_XXS, 89,2 GB para i1-IQ3_XS, 94,0 GB para i1-Q3_K_S, 94,3 GB para i1-IQ3_S, 98,3 GB para i1-IQ3_M, 105,2 GB para i1-Q3_K_M y 114,9 GB para i1-Q3_K_L (tamanos de archivo; la VRAM necesaria es igual o superior).
- GPU recomendadas: para las variantes de menor tamano, multiples RTX 4090 (24 GB cada una) o una A100 de 80 GB; para variantes de mayor calidad, H100 de 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: solo las variantes IQ1 e IQ2 en configuraciones multi-GPU con varias RTX 4090; una sola GPU consumer no es suficiente.
- Opciones de despliegue: llama.cpp y ecosistemas compatibles con GGUF (por ejemplo, Ollama o interfaces basadas en llama.cpp). El modelo base en safetensors puede servirse con vLLM o TGI, pero no se documenta en este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Large-218B-Instruct-i1-GGUF (este) | 218B | no disponible | MRL-0.1 | GGUF | Cuantizaciones imatrix de terceros |
| Mistral-Large-218B-Instruct (base) | 218B | no disponible | MRL-0.1 | safetensors | Pesos originales, mayor VRAM |
| Mistral-Large-218B-Instruct-GGUF (estatico) | 218B | no disponible | MRL-0.1 | GGUF | Cuantizaciones sin imatrix del mismo autor |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- La licencia MRL-0.1 restringe el uso comercial: es necesario un acuerdo con Mistral AI para explotacion comercial, por lo que no es apta para produccion sin revisar los terminos.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan la calidad de forma notable; el propio autor etiqueta algunas como "for the desperate" o "mostly desperate".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo con certeza.
- El repositorio es una cuantizacion de terceros, no una publicacion oficial de Mistral AI; la integridad y fidelidad de los pesos depende del autor de la cuantizacion.
- El tamano total del repositorio (2094,9 GB) implica requisitos de almacenamiento muy elevados si se descargan varias variantes.
- Algunas variantes estan divididas en multiples archivos (part1of2, part1of3, etc.), lo que requiere concatenacion o carga multi-parte en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mistral-Large-218B-Instruct-i1-GGUF
- Modelo base: https://huggingface.co/leafspark/Mistral-Large-218B-Instruct
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Mistral-Large-218B-Instruct-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mistral-Large-218B-Instruct-i1-GGUF
- Licencia MRL-0.1: https://mistral.ai/licenses/MRL-0.1.md
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
