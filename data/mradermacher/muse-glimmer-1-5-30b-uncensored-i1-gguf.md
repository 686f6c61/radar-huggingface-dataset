# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas con metodo imatrix (i1) por mradermacher a partir del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El modelo original es una variante "uncensored" y "abliterated" de la familia Muse-Glimmer 1.5 de Meta, con aproximadamente 27.850 millones de parametros segun los metadatos del Hub. El autor del modelo base ha eliminado los mecanismos de rechazo tipicos de los modelos alineados, de modo que el modelo responde a practicamente cualquier peticion sin filtros de contenido.

La relevancia de esta ficha reside en que ofrece un modelo de ~28B en formato GGUF listo para ejecutarse en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI, con un rango de cuantizaciones que va desde IQ2_M (9,9 GB) hasta Q4_K_M (17,0 GB). La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico del autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026.

Conviene subrayar que esta ficha describe una cuantizacion de terceros, no el modelo original: los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun los tags; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-Q4_K_S, i1-Q4_K_M (cuantizaciones imatrix i1); el repositorio estatico ofrece ademas Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_S, IQ1_M, IQ3_XS, IQ3_S, IQ3_L, Q3_K_S, Q4_0, Q4_1, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags del repositorio indican que el modelo original pertenece a la familia Muse-Glimmer 1.5 de Meta y que ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) por parte de OpenUncensored, lo que da lugar a la variante "Uncensored". No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion tecnica de este repositorio concreto es la cuantizacion con imatrix: mradermacher genera una matriz de importancia (fichero `Muse-Glimmer-1.5-30B-Uncensored.imatrix.gguf`, 0,1 GB) que se emplea para ponderar los tensores durante la cuantizacion, lo que suele mejorar la perplejidad frente a cuantizaciones estaticas del mismo tamano. Los ficheros i1 se generan con el formato de cuantizacion de llama.cpp y son compatibles con llama.cpp, Ollama y otros motores que soportan GGUF. La model card senala que el modelo es de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico del autor.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y el pipeline declarado.
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico.
- Comportamiento "uncensored" / "abliterated": el modelo no aplica los filtros de rechazo habituales de los modelos alineados.
- Compatibilidad con vLLM y con endpoints compatibles con la API de OpenAI, segun los tags `vLLM` y `endpoints_compatible`.
- Soporte de cuantizacion imatrix para despliegue en CPU y GPU con llama.cpp.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se comporta un modelo abliterated frente a uno alineado, comparando tasas de rechazo y calidad de respuesta en conjuntos de prompts sensibles. Es adecuado porque su condicion de "uncensored" elimina la variable del filtro de rechazo.
- Generacion de ficcion y narrativa sin restricciones tematicas: el modelo puede producir texto creativo en ingles sobre temas que los modelos alineados rechazan, con cuantizaciones Q4_K_M (17 GB) que caben en una GPU de 24 GB.
- Evaluacion de cuantizaciones: el repositorio incluye 7 cuantizaciones i1 de distinto tamano, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Despliegue local en hardware de consumo: con IQ2_M (9,9 GB) o Q4_K_S (16,2 GB) el modelo puede ejecutarse en una RTX 4090 o en un equipo con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin depender de la nube.
- Procesamiento de imagenes en local: al tratarse de un modelo de vision, puede usarse para tareas de descripcion o analisis de imagenes con los ficheros mmproj del repositorio estatico, siempre que el motor de inferencia soporte vision en GGUF.
- Servicio de chat compatible con OpenAI: los tags `endpoints_compatible` y `vLLM` permiten exponer el modelo detras de una API compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Analisis de contenido sensible en entornos controlados: equipos de moderacion o de investigacion pueden usar el modelo para generar casos limite y probar sus propios sistemas de filtrado, dado que el modelo no rechaza las peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ2_M ~9,9 GB; Q2_K ~10,8 GB; IQ3_XXS ~11,2 GB; IQ3_M ~12,9 GB; Q3_K_M ~13,8 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB. Hay que anadir el espacio de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M (17 GB) se necesita una GPU de 24 GB o mas, como RTX 4090, RTX 3090, L4 o A10G; para IQ2_M (9,9 GB) basta una GPU de 12-16 GB como RTX 4070 Ti o RTX 4080. En A100 (40/80 GB) o H100 caben todas las cuantizaciones con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o inferiores, y en GPUs de 12 GB con IQ2_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los tags indican compatibilidad con vLLM y endpoints compatibles con OpenAI. La model card remite a los README de TheBloke para el uso de GGUF y a la concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia estructural, el modelo comparte categoria (LLM de ~28B en GGUF con cuantizaciones imatrix) con otras cuantizaciones de mradermacher de modelos de tamano similar, pero no se dispone de datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF | ~27,85B | no disponible | apache-2.0 | GGUF (i1) | Vision, uncensored/abliterated |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o sensible sin advertencia. No es adecuado para productos orientados al publico general sin una capa de moderacion propia.
- La abliteration puede degradar la calidad y la coherencia del modelo en tareas generales respecto al modelo original alineado; no hay datos de benchmarks que cuantifiquen esta perdida.
- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta disponible, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones de baja precision (IQ2_M, Q2_K, IQ3_XXS) degradan la calidad; la propia model card advierte de que IQ3_XXS es de "lower quality" y sugiere IQ3_S en su lugar.
- La licencia apache-2.0 del repositorio de cuantizacion no garantiza que el modelo base tenga la misma licencia; hay que verificar la licencia de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado recientemente (20 de diciembre de 2026), por lo que no hay validacion comunitaria ni informes de calidad.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el repositorio estatico; hay que descargarlos por separado para usar la capacidad de vision.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
