# mradermacher/Gemma-4-22B-A4.20B-GGUF

## Resumen

Gemma-4-22B-A4.20B-GGUF es la distribucion en formato GGUF del modelo Nitral-AI/Gemma-4-22B-A4.20B-it, una variante de la familia Gemma 4 de Google sometida a un proceso de poda de expertos (expert pruning) mediante la tecnica REAP. El modelo original parte de una arquitectura de mezcla de expertos (MoE) y conserva un subconjunto de expertos por capa, dando lugar a un modelo con 20.948.991.566 parametros totales (aproximadamente 20,95 mil millones) y un numero de parametros activos por token reducido respecto al modelo base completo. El sufijo "A4.20B" indica que se activan en torno a 4,20 mil millones de parametros por paso de inferencia.

Esta ficha se centra en la version cuantizada publicada por mradermacher, que ofrece un conjunto de cuantizaciones estaticas K-quant e I-quant en formato GGUF, junto con los ficheros mmproj necesarios para el soporte multimodal. El repositorio ocupa 154,0 GB en total y esta pensado para su uso con llama.cpp y entornos compatibles con GGUF, no con transformers nativo (aunque la libreria declarada sea transformers). La licencia declarada es Apache 2.0, lo que facilita su integracion en productos comerciales.

La relevancia de este modelo radica en su eficiencia: al reducir los parametros activos a 4,20 mil millones manteniendo una capacidad representacional cercana a un modelo denso de mayor tamano, resulta atractivo para despliegues con restricciones de VRAM y para escenarios de inferencia de bajo coste. El idioma declarado es unicamente ingles, y no se dispone de informacion publica sobre la longitud de contexto ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) sometido a poda de expertos (REAP) |
| Parametros totales | 20.948.991.566 (aprox. 20,95 B) |
| Parametros activos | Aprox. 4,20 B por token (segun nomenclatura A4.20B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en bfloat16/safetensors |

## Arquitectura y entrenamiento

El modelo base Nitral-AI/Gemma-4-22B-A4.20B-it deriva de la familia Gemma 4 de Google y emplea una arquitectura de mezcla de expertos (MoE), en la que cada capa contiene multiples expertos y solo se activa un subconjunto por token. Sobre esta base se aplico un proceso de poda de expertos mediante la tecnica REAP, que elimina los expertos menos utilizados o menos relevantes segun criterios de activacion, reduciendo el numero total de parametros y el coste computacional por token. El resultado conserva aproximadamente 20,95 mil millones de parametros totales con unos 4,20 mil millones activos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el mecanismo exacto de enrutamiento de expertos ni el numero de expertos por capa tras la poda. El repositorio de mradermacher es una conversion a GGUF del modelo base, realizada con herramientas de conversion de llama.cpp, e incluye ficheros mmproj para el componente multimodal. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesamiento de imagenes junto con texto.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de la familia Gemma 4; se indica como no verificado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles con despliegue local: el modelo puede ejecutarse en llama.cpp con cuantizaciones Q4_K_M (14,1 GB) o Q5_K_M (16,0 GB), lo que permite montar un chatbot en una estacion de trabajo con GPU de consumo y sin dependencia de la nube.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede emplearse para tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados, combinando entrada visual y textual.
- Prototipado rapido de aplicaciones de IA: al estar en formato GGUF y con licencia Apache 2.0, es adecuado para integrarse en herramientas como Ollama o llama.cpp server y validar flujos de producto antes de escalar a modelos mayores.
- Generacion de texto en entornos con VRAM limitada: con cuantizaciones Q3_K_S (10,3 GB) o IQ4_XS (11,8 GB) puede desplegarse en GPUs de 12-16 GB, manteniendo una calidad aceptable para tareas de resumen y redaccion.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el efecto de la poda de expertos (REAP) en la calidad de un MoE, comparando cuantizaciones y midiendo perplejidad.
- Servicios de backend de bajo coste: al activar solo 4,20 mil millones de parametros por token, el coste de inferencia por peticion es menor que el de un modelo denso de 20 B, lo que lo hace viable para APIs internas con alto volumen de peticiones cortas.
- Traduccion y redaccion asistida en ingles: util para equipos que trabajan en ingles y necesitan un modelo local para correccion de estilo o generacion de borradores sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,9 GB (Q2_K) y 22,4 GB (Q8_0) segun la cuantizacion; los ficheros mmproj anaden 0,9 GB (Q8_0) o 1,3 GB (f16) si se usa el modo multimodal.
- GPU recomendadas: para Q4_K_M (14,1 GB) o Q5_K_M (16,0 GB) se recomienda una RTX 4090 (24 GB) o una A100 40 GB; para Q8_0 (22,4 GB) es necesaria una GPU de 24 GB o superior, como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con cuantizaciones Q3_K_S (10,3 GB) o IQ4_XS (11,8 GB); en tarjetas de 16 GB con Q4_K_M (14,1 GB) o Q5_K_S (15,0 GB); en tarjetas de 24 GB con Q8_0 (22,4 GB).
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y, para el modelo base, transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al activar solo 4,20 B de parametros por token, se espera un throughput superior al de un modelo denso de 20 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-22B-A4.20B-GGUF (este) | 20,95 B | aprox. 4,20 B | no disponible | Apache 2.0 | GGUF |
| Modelo base Nitral-AI/Gemma-4-22B-A4.20B-it | 20,95 B | aprox. 4,20 B | no disponible | Apache 2.0 | safetensors/bfloat16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Sesgos: al derivar de Gemma 4, puede heredar sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: como todo modelo generativo, puede producir contenido facticamente incorrecto; no se aportan metricas de fidelidad.
- Poda de expertos: el proceso REAP puede degradar capacidades especificas si los expertos eliminados cubrian dominios concretos; no se publican evaluaciones comparativas frente al modelo sin podar.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo sin validacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales de Gemma 4.
- Formato: las cuantizaciones GGUF estan pensadas para llama.cpp y herramientas compatibles; no son directamente cargables en transformers sin conversion.
- Calidad por cuantizacion: las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad en la propia model card; para produccion se recomienda Q4_K_M o superior.
- Repositorio de gran tamano: 154,0 GB en total, lo que exige planificar el almacenamiento y la descarga selectiva de ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-22B-A4.20B-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-22B-A4.20B-it
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gemma-4-22B-A4.20B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Gemma-4-22B-A4.20B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
