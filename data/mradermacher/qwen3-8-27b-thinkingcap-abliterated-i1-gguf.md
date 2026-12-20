# mradermacher/Qwen3.8-27B-thinkingcap-abliterated-i1-GGUF

## Resumen

Esta ficha cubre la publicacion de cuantizaciones GGUF con imatrix (prefijo i1) realizadas por mradermacher sobre el modelo `hotdogs/Qwen3.8-27B-thinkingcap-abliterated`, un modelo de la familia Qwen 3.8 de 27.000 millones de parametros afinado mediante SFT con LoRA sobre el dataset `hotdogs/thinkingcap-sft-qwen38-27b`. El objetivo del afinado es el razonamiento eficiente en tokens ("efficient-thinking", "token-efficient"), es decir, reducir la verbosidad de las etiquetas think sin perder precision en tareas de razonamiento.

El modelo base ha sido sometido a una tecnica de "abliteration", que elimina o atenua las direcciones de rechazo en los pesos del transformer para reducir las negativas del modelo a peticiones sensibles. Ademas, la model card lo describe como un modelo con capacidad de vision, con ficheros `mmproj` disponibles en el repositorio de cuantizaciones estaticas. La relevancia practica de esta publicacion es que permite ejecutar un modelo de 27B con modo de razonamiento en hardware de consumo mediante cuantizaciones de 11 a 22,5 GB.

El repositorio contiene 22 cuantizaciones GGUF (desde i1-Q2_K hasta i1-Q6_K), el fichero imatrix usado para generarlas y un total de 218,6 GB en el repositorio. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.8 / Qwen 3.5, con multi-token prediction y modo de razonamiento (etiquetas think) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien existen cuantizaciones estaticas en repositorio separado |
| Idiomas soportados | ingles (segun la model card; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parametros de la familia Qwen 3.8, con soporte de multi-token prediction y un modo de razonamiento explicito delimitado por etiquetas think. Sobre ese base se aplico un afinado supervisado (SFT) con LoRA usando el dataset `hotdogs/thinkingcap-sft-qwen38-27b`, orientado a un razonamiento mas eficiente en tokens: se busca que el modelo llegue a la respuesta con cadenas de pensamiento mas cortas, reduciendo el coste de inferencia en tareas de razonamiento.

Posteriormente, el modelo fue "abliterated", una tecnica que modifica los pesos para suprimir la direccion de rechazo aprendida durante el alineamiento, lo que reduce las negativas del modelo a peticiones que normalmente rechazaria. Las cuantizaciones de este repositorio se generaron con cuantizacion ponderada por imatrix (i1), que usa un fichero de importancia de activaciones para asignar mas bits a las capas mas sensibles. La model card indica que el modelo tiene capacidad de vision y que los ficheros `mmproj` se encuentran en el repositorio de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (etiquetas think) optimizado para eficiencia en tokens.
- Capacidad multimodal de vision segun la model card (requiere ficheros `mmproj` del repositorio estatico).
- Soporte de multi-token prediction en la arquitectura base.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones sensibles.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el afinado "thinkingcap" reduce la longitud de las cadenas de pensamiento, lo que lo hace adecuado para pipelines donde el coste por consulta de razonamiento es critico, como clasificacion compleja o extraccion estructurada.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,6 GB) permiten ejecutar un modelo de 27B en GPUs de consumo de 24 GB con llama.cpp u Ollama.
- Analisis de documentos e imagenes: con los ficheros `mmproj` del repositorio estatico, el modelo puede procesar entradas visuales junto con texto para tareas de descripcion o extraccion de informacion.
- Asistentes conversacionales sin filtros restrictivos: el proceso de abliteration reduce las negativas, util en entornos de investigacion sobre seguridad, red teaming o evaluacion de sesgos donde se necesita observar el comportamiento no censurado del modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 22 variantes y el fichero imatrix, lo que permite medir el impacto de la cuantizacion en la calidad del razonamiento (por ejemplo, comparando IQ3_S con Q4_K_M en tareas de logica).
- Generacion de codigo en local: aunque no esta confirmado en la informacion disponible, un modelo Qwen de 27B con modo de razonamiento es un candidato habitual para asistencia de codigo offline; conviene validar el rendimiento antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 11 GB con i1-Q2_K, 12,7 GB con i1-IQ3_S, 15,9 GB con i1-Q4_K_S, 16,9 GB con i1-Q4_K_M, 19,6 GB con i1-Q5_K_M y 22,5 GB con i1-Q6_K. Hay que sumar la cache KV, cuyo tamano depende del contexto y no esta documentado.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (por ejemplo, RTX 4090) y las variantes Q2 a Q4 caben en GPUs de 16 GB.
- Cabe en GPU de consumo: si, con cuantizaciones de hasta Q5_K_M en 24 GB; las variantes Q2_K e IQ3_S son las opciones para 12-16 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), ademas de cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers y, previsiblemente, con vLLM y TGI (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-thinkingcap-abliterated (i1-GGUF) | 27B | no disponible | Apache 2.0 | GGUF imatrix (22 variantes) y safetensors | Razonamiento eficiente en tokens, abliterated, vision |
| Qwen3.8-27B-thinkingcap-abliterated (GGUF estatico) | 27B | no disponible | Apache 2.0 | GGUF estatico + mmproj | Mismo modelo, cuantizaciones sin imatrix |
| Qwen3.8-27B-thinkingcap-abliterated (base) | 27B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Otras variantes de la familia Qwen 3.x de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration reduce las negativas del modelo, lo que implica un mayor riesgo de generar contenido sensible o inapropiado; no es recomendable desplegarlo en atencion al cliente o aplicaciones publicas sin moderacion adicional.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad en la informacion disponible; el modo de razonamiento no elimina este riesgo.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Las cuantizaciones de baja precision (Q2_K, IQ3_S) degradan la calidad del razonamiento; la propia model card recomienda IQ3_XXS sobre Q2_K y IQ3_XS sobre Q3_K_S.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de SFT podrian tener condiciones adicionales no documentadas en esta ficha.
- El recuento de parametros de 27B proviene del nombre del modelo y no ha sido verificado; el tamano de los pesos no debe inferirse de ese dato.
- El repositorio ocupa 218,6 GB, por lo que descargar todas las cuantizaciones no es practico; conviene seleccionar una o dos variantes.
- Los ficheros `mmproj` para vision estan en el repositorio estatico, no en este; para usar la capacidad multimodal hay que descargarlos de alli.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-thinkingcap-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/hotdogs/Qwen3.8-27B-thinkingcap-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-thinkingcap-abliterated-GGUF
- Dataset de SFT: https://huggingface.co/datasets/hotdogs/thinkingcap-sft-qwen38-27b
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-thinkingcap-abliterated-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil del autor: https://huggingface.co/mradermacher
- Perfil del autor del modelo base: https://huggingface.co/hotdogs
- Perfil de nicoboss: https://huggingface.co/nicoboss
- nethype GmbH: https://www.nethype.de/
