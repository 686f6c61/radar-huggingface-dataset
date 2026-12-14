# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3. El autor de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF de modelos abiertos. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con 35B parametros en la denominacion comercial y 56.376.690.560 parametros totales segun los metadatos del Hub, del que solo una fraccion (A3B, aproximadamente 3B) se activa por token.

La particularidad del modelo es su naturaleza "uncensored" o "abliterated": el autor original ha aplicado tecnicas de "abliteration" y "heretic" para eliminar o reducir los rechazos y el alineamiento de seguridad del modelo base. Esto lo orienta a usos donde se requiere baja tasa de negativas, a costa de perder las salvaguardas habituales. La cuantizacion de mradermacher ofrece una bateria amplia de niveles (desde IQ1_S de 20,8 GB hasta Q5_K_M de 41,9 GB) pensada para ejecucion local en llama.cpp y derivados.

El modelo esta etiquetado como vision model en la model card, con archivos mmproj en el repositorio estatico, y soporta los idiomas ingles y japones segun las etiquetas. La licencia declarada es Apache 2.0. Su relevancia actual radica en que permite desplegar un MoE de gran tamano con activacion reducida en hardware de consumo, aunque con las advertencias propias de un modelo sin alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (imatrix i1) |
| Idiomas soportados | ingles y japones (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repositorio estatico con cuantizaciones adicionales |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts de la familia Qwen4, con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (denominacion A3B). Esta configuracion dispersa permite un coste de computo por token mucho menor que un modelo denso del mismo tamano total, lo que facilita su despliegue en entornos con recursos limitados. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovacion principal de esta version concreta no esta en la arquitectura, sino en el post-entrenamiento: el autor original (OS-Software) aplico tecnicas de "abliteration" y "heretic" para reducir los rechazos del modelo alineado, y mradermacher genera las cuantizaciones con ficheros imatrix (i1) para preservar mejor la calidad en niveles bajos de bits. La model card indica que se trata de un modelo de vision, con archivos mmproj disponibles en el repositorio estatico, aunque no se especifican detalles del encoder visual.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y japones.
- Razonamiento y respuesta a instrucciones con baja tasa de rechazos gracias al proceso de abliteration.
- Capacidades de vision (el autor lo etiqueta como vision model, con mmproj en el repositorio estatico).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y japones segun las etiquetas; otros idiomas no disponibles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como API.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el proceso de abliteration reduce los rechazos, lo que lo hace adecuado para escritura de ficcion, guiones o narrativa adulta donde otros modelos alineados declinan la peticion.
- Asistente conversacional local en ingles o japones: con cuantizaciones Q4_K_M de 37 GB puede ejecutarse en estaciones de trabajo con 48 GB de VRAM, gestionando dialogos multi-turno sin depender de la nube.
- Procesamiento de documentos con vision: al ser un modelo de vision con mmproj, puede emplearse para extraer informacion de imagenes y PDF escaneados en pipelines locales.
- Investigacion sobre alineamiento y seguridad: util como caso de estudio de modelos abliterated para comparar tasas de rechazo, sesgos y utilidad frente a la version alineada.
- Prototipado de aplicaciones que requieren baja latencia por token: con solo 3B parametros activos, el coste de inferencia por token es reducido frente a modelos densos de 35B, lo que favorece iteracion rapida en desarrollo.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ3 (entre 22 y 31 GB) permiten ejecucion en GPUs de 24 GB con offload parcial o en configuraciones con RAM del sistema, usando llama.cpp u Ollama.
- Traduccion y generacion bilingue ingles-japones: el modelo declara soporte para ambos idiomas, lo que permite tareas de traduccion y redaccion en esos pares linguisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,8 GB (IQ1_S) y 41,9 GB (Q5_K_M) solo para pesos; anadir overhead de contexto y cache KV.
- Cuantizacion recomendada por el autor: Q4_K_M (37 GB), descrita como "fast, recommended"; Q4_K_S (35,3 GB) como "optimal size/speed/quality".
- GPU recomendadas: A100 80 GB o H100 para Q5_K_M completo; RTX 4090 (24 GB) solo admite las cuantizaciones IQ1 e IQ2 con offload parcial de capas a RAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones IQ2 (22-25 GB) y offload parcial; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben Q3 y Q4 sin offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, se espera throughput superior a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (estatico) | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF (sin imatrix) |

La comparacion con modelos de otras familias no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento ni especificaciones de alternativas.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: el proceso de abliteration elimina o reduce los rechazos, por lo que puede generar contenido danino, ilegal o sensible sin filtros; no apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; como todo modelo generativo, puede inventar hechos, especialmente en idiomas distintos del ingles y el japones.
- Sesgos conocidos: no documentados en la model card; la ausencia de alineamiento puede amplificar sesgos presentes en los datos de entrenamiento.
- Limitaciones de idioma: solo se declaran ingles y japones; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el uso de un modelo abliterated puede contravenir politicas de plataformas o normativas sectoriales.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar casos de uso con documentos largos.
- Cuantizaciones muy bajas (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 697,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
