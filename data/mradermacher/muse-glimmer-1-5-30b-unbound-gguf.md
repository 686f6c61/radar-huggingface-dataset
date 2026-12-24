# mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-GGUF es la version cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B-Unbound, desarrollado por nokeepai y cuantizado por mradermacher. Se trata de una variante "unbound" (sin censura y abliterated) del modelo base Muse-Glimmer-1.5-30B, orientada a investigacion, generacion de codigo, tool calling y razonamiento con modo thinking. El peso declarado en los metadatos del Hub es de 27.854.794.240 parametros, lo que situa al modelo en la categoria de 30B.

El modelo conserva capacidades multimodales, como indica la presencia de ficheros mmproj (proyeccion multimodal) en el repositorio, y declara soporte para ingles y otros idiomas. La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo y en entornos de servidor con llama.cpp, Ollama u otros motores compatibles con este formato.

La relevancia de esta ficha radica en que agrupa en un unico repositorio las cuantizaciones estaticas (Q2_K hasta Q8_0, mas IQ4_XS) del modelo, lo que facilita la evaluacion y el despliegue en distintos presupuestos de memoria. No obstante, la informacion publicada es escasa: no hay datos de benchmarks ni detalles de arquitectura o entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre y los tags sugieren un transformer multimodal, pero no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 para la parte multimodal |
| Idiomas soportados | Ingles y multilingue (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags de la model card indican que se trata de un modelo multimodal con capacidades de codigo, tool calling y modo thinking, y que el modelo base es nokeepai/Muse-Glimmer-1.5-30B-Unbound. La etiqueta "unbound" junto con "uncensored" y "abliterated" indica que se ha aplicado una intervencion de abliteration para eliminar los mecanismos de rechazo del modelo original. Los ficheros mmproj confirman la existencia de un componente de proyeccion multimodal, aunque no se especifica el tipo de vision encoder ni la resolucion de imagen soportada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Esta cuantizacion concreta ha sido generada por mradermacher mediante cuantizacion estatica (convert_type hf, quantize_version 2 segun los comentarios de la model card); no se ofrecen cuantizaciones ponderadas ni imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Generacion y asistencia en codigo (tag "coding").
- Tool calling / function calling (tag "tool-calling").
- Modo thinking con etiquetas think para razonamiento extendido (tag "thinking").
- Capacidades multimodales mediante el fichero mmproj (tag "multimodal"); el tipo exacto de entradas (imagen, audio) no se detalla.
- Soporte multilingue, con enfasis en ingles (tag "multilingual", "en").
- Orientado a investigacion (tag "research").
- Variante sin censura (abliterated/unbound) que reduce los rechazos del modelo original.

## Casos de uso

- Asistencia a la programacion en local: el modelo puede integrarse en editores o CLI mediante llama.cpp u Ollama para autocompletar y revisar codigo, gracias a sus capacidades de codigo y su formato GGUF cuantizado.
- Agentes con tool calling: su soporte de function calling permite construir agentes que invocan APIs y ejecutan flujos multi-paso, con la ventaja de poder ejecutarse en servidores con GPUs de gama media.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, resulta util para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar respuestas frente al modelo original.
- Procesamiento multimodal en local: con los ficheros mmproj es posible montar un pipeline de descripcion de imagenes o analisis de capturas de pantalla en entornos sin acceso a APIs externas, siempre que el contexto lo permita (longitud de contexto no disponible).
- Generacion de documentacion tecnica multilingue: el soporte multilingue permite producir guias y documentacion en varios idiomas desde una misma instalacion local.
- Razonamiento extendido en tareas de analisis: el modo thinking con etiquetas think puede emplearse para tareas que requieren cadenas de razonamiento largas, como depuracion de codigo o analisis de requisitos.
- Prototipado de chatbots sin restricciones de contenido: en entornos de investigacion controlados, la variante unbound facilita experimentar con conversaciones que el modelo base rechazaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. El repositorio completo ocupa 32,7 GB; los ficheros Q2_K y Q3_K rondarian el rango de 10-14 GB, Q4_K_M en torno a 16-18 GB, Q6_K en torno a 22-24 GB y Q8_0 cerca de 28-30 GB (estimaciones a partir del tamano del repo, no confirmadas por el autor).
- Ficheros multimodales: mmproj-Q8_0 ocupa 2,2 GB y mmproj-f16 3,9 GB, que se anaden a la VRAM si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100). Para cuantizaciones Q2_K/Q3_K, GPUs de 12-16 GB podrian ser suficientes, con calidad reducida.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones bajas (Q2_K/Q3_K) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; tambien endpoints compatibles segun el tag "endpoints_compatible".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-GGUF (este) | 27,85B | No disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal (mmproj), tool calling, thinking |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 27,85B | No disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva esta ficha |
| Otros modelos 30B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de contexto de modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no puede realizarse.

## Limitaciones y advertencias

- Al ser una variante abliterated/unbound, el modelo puede generar contenido que el modelo original rechazaria; debe usarse con cautela en produccion y con filtros externos si el caso de uso lo requiere.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al no haber benchmarks publicados, no se puede evaluar su fiabilidad en tareas especificas.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- El soporte multilingue se declara, pero no se detallan los idiomas concretos ni su calidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; la model card recomienda tener en cuenta las graficas de perplejidad enlazadas.
- No hay cuantizaciones ponderadas ni imatrix disponibles por el momento, lo que limita las opciones de optimizacion de calidad/tamano.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones eticas y legales de un modelo sin censura son responsabilidad del usuario.
- No se documentan sesgos conocidos ni datos de entrenamiento que permitan evaluarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Unbound-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
