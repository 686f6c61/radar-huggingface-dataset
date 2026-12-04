# mradermacher/B0-27B-i1-GGUF

## Resumen

B0-27B-i1-GGUF es la distribucion en formato GGUF del modelo B0-27B, publicada por el usuario mradermacher a partir de los pesos originales de schneewolflabs. Se trata de un merge de modelos de la familia Qwen (la model card lo etiqueta como qwen3.8) con 27.320.697.856 parametros totales, afinado mediante DPO sobre un conjunto de datasets orientados a agentes, uso de herramientas y conversacion. El repositorio recoge cuantizaciones de tipo imatrix (prefijo i1) en un rango que va de Q2_K a Q6_K, con tamanos de fichero de entre 11,0 y 22,5 GB.

El modelo resuelve el problema de desplegar un modelo de ~27B en hardware modesto: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,6 GB) permiten ejecutarlo en GPU de consumo con 24 GB de VRAM o en configuraciones CPU/GPU mixtas mediante llama.cpp. La model card lo describe como modelo de vision, aunque los ficheros mmproj no se alojan en este repositorio sino en el repositorio estatico del mismo autor.

Es relevante ahora porque combina tres caracteristicas demandadas en el ecosistema abierto: licencia Apache 2.0 (uso comercial sin restricciones adicionales), soporte declarado de tool calling y agentes, y un formato GGUF listo para Ollama, llama.cpp y servidores compatibles con la API de OpenAI. La fecha de creacion del repositorio es el 5 de septiembre de 2026 y la ultima actualizacion el 27 de noviembre de 2026, con 2.049 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, etiqueta qwen3.8); detalles de capas y atencion no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas fichero imatrix para generar cuantizaciones propias |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base schneewolflabs/B0-27B se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3.8 y el numero de parametros (27,32B). Por la nomenclatura y el tamano, se trata de un transformer denso de la familia Qwen, sin indicios de mezcla de expertos. El proceso de publicacion de mradermacher aplica cuantizacion con fichero imatrix (importancia matricial) generado a partir del modelo base, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas; el autor mantiene ademas un repositorio paralelo con cuantizaciones estaticas (B0-27B-GGUF).

El entrenamiento original corresponde a schneewolflabs/B0-27B, un merge afinado con DPO sobre nueve datasets: nbeerbower/weasel-dpo, nbeerbower/grok-politically-incorrect-dpo, nbeerbower/seX-ai-dpo, schneewolflabs/i-DPO, schneewolflabs/Luna-DPO, flammenai/MahouMix-v1, schneewolflabs/egirl-delegation-dpo, schneewolflabs/egirl-hemlock-dpo y schneewolflabs/destructo-dpo. No se especifican el numero de tokens de preentrenamiento, la composicion exacta del corpus ni si hubo fases adicionales de RLHF. La model card menciona que es un modelo de vision, pero no aporta detalles sobre el encoder visual ni sobre el entrenamiento multimodal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones, con ajuste DPO orientado a preferencias.
- Tool calling y function calling, segun las etiquetas agents y tool-use de la model card.
- Flujos de agente y razonamiento multi-paso, aunque sin datos publicados sobre fiabilidad en cadenas largas.
- Capacidad de vision declarada por el autor de las cuantizaciones; requiere los ficheros mmproj del repositorio estatico B0-27B-GGUF.
- Multilingue limitado: el campo language solo declara ingles.
- Sin modo thinking explicito documentado ni soporte de audio.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede mantener dialogos multi-turno con instrucciones complejas, aprovechando el ajuste DPO para respuestas alineadas con preferencias humanas; adecuado para prototipos de atencion al cliente en ingles.
- Agente con herramientas: al declarar soporte de tool calling, puede integrarse en pipelines que consulten APIs, bases de datos o servicios internos mediante esquemas JSON de funciones.
- Automatizacion de tareas de oficina: generacion y reescritura de documentos, resumenes y correos en ingles, desplegado en local con llama.cpp para evitar enviar datos a la nube.
- Evaluacion de modelos en local: las cuantizaciones Q2_K a Q6_K permiten comparar el impacto de la precision en la calidad de salida sobre el mismo modelo base, util para investigacion de cuantizacion.
- Servidor compatible con la API de OpenAI: el tag endpoints_compatible indica que puede servirse con backends que exponen esa interfaz, facilitando sustituir APIs propietarias en aplicaciones existentes.
- Procesamiento de imagenes con texto: si se cargan los ficheros mmproj del repositorio estatico, puede emplearse para descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.
- Entornos con GPU de 24 GB: la cuantizacion Q4_K_M (16,9 GB) cabe en una RTX 4090 o RTX 3090, lo que permite inferencia local de un modelo de 27B con calidad razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-Q2_K ~11 GB; i1-IQ3_S ~12,7 GB; i1-Q4_K_S ~15,9 GB; i1-Q4_K_M ~16,9 GB; i1-Q5_K_M ~19,6 GB; i1-Q6_K ~22,5 GB. Hay que sumar la memoria del contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K con contextos largos o para servir varias peticiones concurrentes.
- GPU de consumo: si, en tarjetas de 24 GB con Q4_K_M; en tarjetas de 12-16 GB solo caben las cuantizaciones Q2_K e IQ3, con perdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (el tag endpoints_compatible lo indica) y cualquier runtime que cargue GGUF. Para el modelo en safetensors, vLLM o TGI sobre el repositorio base.
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| B0-27B-i1-GGUF | 27,32B | no disponible | Apache 2.0 | GGUF | Merge con DPO, etiquetas agents y tool-use, vision declarada |
| schneewolflabs/B0-27B (base) | 27,32B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar; requiere ~55 GB en fp16 |
| mradermacher/B0-27B-GGUF (estatico) | 27,32B | no disponible | Apache 2.0 | GGUF | Mismas cuantizaciones sin imatrix; aloja los ficheros mmproj de vision |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de tamano similar, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No hay benchmarks publicados, por lo que la calidad real del merge y de las cuantizaciones no esta cuantificada.
- Riesgo de alucinacion inherente a los modelos generativos; sin datos especificos de tasas de error en este merge.
- Algunos datasets de DPO del entrenamiento (grok-politically-incorrect-dpo, seX-ai-dpo) apuntan a estilos de respuesta deliberadamente provocadores o sin filtros, lo que puede producir salidas inapropiadas en produccion; se recomienda evaluacion previa y filtros de seguridad.
- La cuantizacion Q2_K e IQ2 pierde calidad de forma significativa; el propio autor recomienda IQ3_XXS o superiores frente a Q2_K.
- La capacidad de vision requiere ficheros mmproj que no estan en este repositorio; hay que descargarlos del repositorio estatico.
- Aunque la licencia Apache 2.0 permite uso comercial, los terminos de los datasets de entrenamiento pueden imponer restricciones adicionales no detalladas en la model card.
- El contexto maximo no esta documentado; configurar ventanas largas sin verificar puede degradar la coherencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/B0-27B-i1-GGUF
- Modelo base: https://huggingface.co/schneewolflabs/B0-27B
- Cuantizaciones estaticas y ficheros mmproj: https://huggingface.co/mradermacher/B0-27B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#B0-27B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
