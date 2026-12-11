# mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF es la distribucion en formato GGUF, generada por mradermacher, del modelo therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic. Se trata de una variante "herética" (abliterated/decensored) de un modelo de la familia Nemotron con etiquetas que apuntan a una base tipo Gemma 4, orientada a conversacion, con soporte multimodal de vision y audio segun los tags del repositorio. El paquete incluye cuantizaciones estaticas desde Q2_K hasta f16, ademas de los ficheros mmproj necesarios para las capacidades multimodales.

El modelo cuenta con 7.518.069.290 parametros totales segun los pesos en safetensors del modelo base, lo que lo situa en la categoria de modelos de ~7,5 mil millones de parametros. La nomenclatura "E4B" sugiere una configuracion de mezcla de expertos con aproximadamente 4 mil millones de parametros activos, aunque este dato no se confirma de forma explicita en la informacion disponible. La licencia declarada es openmdw-1.1 (etiquetada como "other" en Hugging Face), lo que conviene revisar antes de un uso comercial.

Su relevancia practica reside en que ofrece una version cuantizada y ejecutable localmente de un modelo conversacional multimodal con ajustes de "decensurado", lo que interesa a quienes necesitan desplegar inferencia en hardware de consumo sin depender de APIs externas. El repositorio acumula 1371 descargas y fue creado el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision y audio segun tags); detalles no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun la model card); resto no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | GGUF (tambien existen pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a una base tipo Gemma 4 con capacidades de vision y audio, y a la familia Nemotron en la denominacion. El numero de parametros totales (7,518 mil millones) y la etiqueta "E4B" sugieren una posible configuracion de mezcla de expertos con pocos parametros activos, pero no se confirma en la documentacion proporcionada. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El rasgo tecnico mas destacable es el ajuste "heretic", que en la practica corresponde a una variante abliterated/decensored: se han eliminado o atenuado las direcciones de rechazo del modelo base para reducir las negativas a responder. Este proceso suele implicar intervenciones sobre los pesos o sobre las activaciones, y suele conllevar una perdida de alineacion y de seguridad respecto al modelo original. No se dispone de detalles sobre el metodo exacto empleado ni sobre el volumen de datos usado en el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes (vision) mediante los ficheros mmproj incluidos.
- Procesamiento de audio (segun tags del repositorio).
- Comportamiento "decensurado": menor tendencia a rechazar peticiones que el modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno ejecutandose en una estacion de trabajo con GPU de consumo usando las cuantizaciones Q4_K_M o Q5_K_M (5,4 y 5,9 GB respectivamente), sin depender de servicios en la nube.
- Procesamiento de imagenes en local: con el fichero mmproj-Q8_0 (0,7 GB) se pueden realizar tareas de descripcion de imagenes o extraccion de informacion visual dentro de un pipeline de llama.cpp, util para prototipos de analisis documental.
- Transcripcion y analisis de audio: los tags indican soporte de audio, lo que permite experimentar con resumenes o clasificacion de fragmentos de audio en entornos controlados.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como cambia el comportamiento del modelo al eliminar las direcciones de rechazo, comparando respuestas con el modelo base.
- Generacion de contenido creativo sin filtros: para escritura de ficcion o guiones donde el modelo base rechazaria ciertos temas, esta variante permite explorar narrativas mas libremente.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (4,5 GB) permite ejecutar el modelo en GPUs con 6-8 GB de VRAM, adecuado para pruebas de concepto y demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,5 GB (Q2_K) y 15,1 GB (f16); las cuantizaciones recomendadas Q4_K_M (5,4 GB) y Q5_K_M (5,9 GB) requieren alrededor de 6-7 GB de VRAM incluyendo overhead.
- Para vision o audio hay que sumar el fichero mmproj correspondiente (0,7 GB en Q8_0 o 1,1 GB en f16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB con cuantizaciones Q4/Q5, e incluso en GPUs de 8 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF | 7,5B totales | no disponible | openmdw-1.1 | GGUF | Variante decensurada con vision y audio |
| Modelo base therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic | 7,5B totales | no disponible | openmdw-1.1 | safetensors | Version original alineada |
| Alternativas de ~7-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Al ser una variante abliterated/decensored, la alineacion de seguridad esta degradada: puede generar contenido que el modelo base rechazaria, con el riesgo asociado en produccion.
- Riesgo de alucinacion inherente a modelos de ~7,5B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- La licencia openmdw-1.1 esta etiquetada como "other": es imprescindible revisar el texto de la licencia antes de un uso comercial.
- No hay benchmarks publicados que permitan estimar la calidad real frente a alternativas.
- La nomenclatura E4B sugiere parametros activos reducidos, pero al no confirmarse no se puede garantizar el rendimiento esperado de una arquitectura MoE.
- El tamano del repositorio (76,7 GB) incluye todas las cuantizaciones; conviene descargar solo los ficheros necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Modelo base: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
