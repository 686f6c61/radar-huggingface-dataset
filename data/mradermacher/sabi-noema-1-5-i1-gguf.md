# mradermacher/sabi-noema-1.5-i1-GGUF

## Resumen

`sabi-noema-1.5-i1-GGUF` es la colección de cuantizaciones GGUF en formato imatrix del modelo `sabicap/sabi-noema-1.5`, publicada por el usuario mradermacher. El modelo base es un transformer de aproximadamente 26.895.998.464 parámetros (unos 26,9 mil millones) con arquitectura de atención híbrida y etiquetas que indican especialización en uso agéntico, generación de código, uso de herramientas y conversación.

La relevancia de esta publicación radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con tamaños de archivo que van desde 7,8 GB (IQ1_S) hasta 22,2 GB (Q6_K). El repositorio incluye además el archivo imatrix empleado para generar las cuantizaciones ponderadas, lo que facilita la reproducción y el ajuste de las mismas.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, y el idioma declarado es únicamente inglés. No se dispone de información sobre la longitud de contexto, el número de tokens de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (etiqueta `hybrid-attention`); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también archivo imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea una arquitectura de atención híbrida (etiqueta `hybrid-attention`) y que está orientado a tareas agénticas, código, uso de herramientas y conversación. La etiqueta `loopres` sugiere algún mecanismo de razonamiento iterativo o recurrente, aunque no se detalla su funcionamiento en la documentación proporcionada. El número total de parámetros ronda los 26,9 mil millones, lo que sitúa al modelo en la categoría de modelos medianos-grandes.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas más allá de las etiquetas mencionadas. Tampoco se especifica si el modelo base incorpora componentes de visión: la model card de la cuantización indica que "este es un modelo de visión" y que los archivos mmproj, si existen, se encuentran en el repositorio estático, pero no se confirma la arquitectura multimodal del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Generación y asistencia de código (etiqueta `coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Posible razonamiento iterativo o recurrente (etiqueta `loopres`).
- Posible soporte de visión, según la referencia a archivos mmproj en el repositorio estático; no confirmado en la documentación disponible.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en editores o terminales para autocompletar, explicar y refactorizar código, aprovechando su especialización en `coding` y `tool-use` y su despliegue mediante GGUF en estaciones de trabajo con GPU de consumo.
- Agentes autónomos de automatización: gracias a las etiquetas `agentic` y `tool-use`, puede orquestar llamadas a herramientas y ejecutar tareas multi-paso en pipelines internos, con la ventaja de ejecutarse en infraestructura propia sin depender de APIs externas.
- Atención al cliente en inglés: su orientación conversacional y su licencia Apache 2.0 permiten desplegar chatbots multi-turno en entornos de soporte, siempre que el tráfico sea en inglés.
- Asistente de documentación técnica: puede generar y resumir documentación de proyectos, con la ventaja de que las cuantizaciones Q4_K_M (16,9 GB) ofrecen un equilibrio razonable entre calidad y requisitos de memoria.
- Prototipado de agentes en investigación: el archivo imatrix y el rango completo de cuantizaciones permiten experimentar con distintos niveles de compresión para estudiar el impacto en tareas agénticas y de código.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp u Ollama, el modelo es adecuado para procesar código o datos internos sin enviarlos a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio facilita estudiar la degradación de calidad entre IQ1 y Q6_K en un modelo de 26,9 mil millones de parámetros, útil para decidir el formato óptimo según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (i1-IQ1_S, 7,8 GB) y 23 GB (i1-Q6_K, 22,2 GB), más overhead de contexto y caché KV.
- Cuantizaciones recomendadas: i1-Q4_K_M (16,9 GB) para uso general; i1-Q4_K_S (15,7 GB) como alternativa de tamaño óptimo; i1-Q5_K_M (19,5 GB) si se busca mayor fidelidad.
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con cuantizaciones de hasta Q6_K; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) funcionan hasta Q4_K_S/Q4_K_M; en GPUs de 12 GB solo caben cuantizaciones IQ2/IQ3 con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (26,9 mil millones de parámetros, orientados a agentes y código) en la documentación proporcionada. Los datos de benchmarks y contexto del modelo base no están disponibles, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sabi-noema-1.5 (i1-GGUF) | 26,9 mil millones | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo declara inglés, por lo que su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado en la documentación; como todo modelo generativo, requiere validación en tareas críticas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el soporte multilingüe no está confirmado (solo inglés).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones IQ1 e IQ2 (7,8-10,5 GB) están marcadas por el autor como de calidad baja o "para desesperados"; no se recomiendan para producción. Las cuantizaciones Q2_K_S y Q2_K también se señalan como de calidad muy baja. Para uso serio, el autor sugiere Q4_K_M o superiores.
- El repositorio ocupa 306,6 GB en total, lo que exige planificar la descarga selectiva de los archivos necesarios.
- No se dispone de información sobre el rendimiento real del modelo base en tareas agénticas o de código, por lo que las capacidades declaradas mediante etiquetas deben validarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-i1-GGUF
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/sabi-noema-1.5-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#sabi-noema-1.5-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
