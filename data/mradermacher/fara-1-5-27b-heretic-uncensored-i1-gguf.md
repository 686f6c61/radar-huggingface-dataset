# mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo multimodal FerroLoop/Fara-1.5-27B-Heretic-Uncensored. El modelo original es un vision-language de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los metadatos del Hub), orientado a tareas de computer-use, automatizacion de navegador y agentes web. La cuantizacion la firma mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos abiertos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B con capacidades de agente web y vision en hardware de consumo o en servidores modestos, gracias a la amplia bateria de cuantizaciones publicadas (desde IQ1_S de 7,8 GB hasta Q6_K de 19,4 GB). El modelo base lleva las etiquetas "heretic", "uncensored" y "abliterated", lo que indica que ha sido modificado para eliminar o reducir los mecanismos de rechazo del modelo original.

El repositorio acumula 6.868 descargas y una licencia MIT, lo que facilita su uso comercial y su integracion en pipelines propios. La informacion publicada no incluye detalles sobre la arquitectura interna, la longitud de contexto ni datos de entrenamiento del modelo base, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-language; detalles internos no publicados) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base FerroLoop/Fara-1.5-27B-Heretic-Uncensored. Las etiquetas del repositorio indican que se trata de un modelo multimodal de tipo vision-language, con capacidades de computer-use (CUA), web-agent, browser-automation y "magentic", termino que sugiere entrenamiento o diseno orientado a agentes. El tamano de 26.895.998.464 parametros es consistente con un transformer denso de aproximadamente 27B, aunque no se confirma si incorpora componentes MoE.

El sufijo "Heretic-Uncensored" y las etiquetas "abliterated" y "decensored" indican que el modelo base ha sido sometido a tecnicas de abliteration o eliminacion de direcciones de rechazo, un procedimiento que modifica los pesos para reducir la probabilidad de respuestas negativas o de rechazo ante solicitudes sensibles. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion i1 utiliza un fichero imatrix (0,1 GB) generado por mradermacher para ponderar la cuantizacion de cada tensor, lo que suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato conversacional (etiqueta "conversational").
- Capacidades de vision-language: el modelo es multimodal y procesa imagenes junto con texto; los ficheros mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones.
- Computer-use y automatizacion de navegador: etiquetas "computer-use", "cua", "web-agent" y "browser-automation" indican que el modelo esta orientado a interactuar con interfaces graficas y entornos web.
- Soporte de agentes y razonamiento multi-paso: la etiqueta "magentic" y "agent" sugiere entrenamiento especifico para tareas agenticas.
- Tool calling y function calling: no se confirma de forma explicita en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de pensamiento (thinking): no se menciona en la informacion disponible.

## Casos de uso

- Automatizacion de navegador web: el modelo puede actuar como agente que interpreta capturas de pantalla y decide acciones (clics, rellenado de formularios, navegacion) gracias a su naturaleza vision-language y a las etiquetas de computer-use y browser-automation. Es adecuado para tareas de scraping interactivo o pruebas end-to-end.
- Agentes de escritorio (computer-use): con entrada visual de la pantalla, el modelo puede guiar la interaccion con aplicaciones de escritorio en flujos automatizados, siempre que se disponga de un entorno controlado y de un bucle de ejecucion de acciones.
- Asistente de investigacion en entornos web: el modelo puede resumir paginas, extraer datos estructurados y encadenar pasos de navegacion para completar consultas complejas, aprovechando su orientacion agentica.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF con opciones desde 7,8 GB (IQ1_S) hasta 19,4 GB (Q6_K), puede ejecutarse en GPUs de consumo como una RTX 4090 (24 GB) usando Q4_K_M o Q5_K_M, o en equipos con menos VRAM mediante cuantizaciones IQ2/IQ3.
- Prototipado de agentes en pipelines de CI: la licencia MIT y el formato GGUF permiten integrar el modelo en pruebas automatizadas de agentes web sin restricciones comerciales, usando llama.cpp u Ollama.
- Evaluacion de modelos sin censura: investigadores interesados en estudiar el comportamiento de modelos abliterated pueden usar esta version para comparar tasas de rechazo frente al modelo base original.
- Generacion de codigo y texto tecnico en ingles: aunque no es su enfoque principal, el modelo de 27B puede generar texto tecnico y codigo en ingles en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Para Q4_K_M (16,8 GB) se recomienda al menos 18-20 GB de VRAM; para Q5_K_M (19,4 GB), al menos 22 GB; para IQ3_M (12,9 GB), al menos 14-16 GB; para IQ2_M (10,5 GB), al menos 12 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) para IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3; en equipos con menos VRAM mediante offload a CPU (llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente mencionados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos GGUF de ~27B de la misma familia de cuantizaciones de mradermacher, pero no se han facilitado resultados que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored-i1-GGUF | ~27B | no disponible | MIT | GGUF | Vision-language, computer-use, uncensored |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se han proporcionado alternativas en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored" y "abliterated", es probable que presente una menor tendencia a rechazar solicitudes sensibles o potencialmente daninas; esto incrementa el riesgo de generar contenido inapropiado y requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 27B sin benchmarks disponibles, el riesgo de alucinacion no puede acotarse con datos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta publicada, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo base procede de una modificacion "uncensored" cuyos terminos originales no se detallan; conviene revisar la licencia del modelo base FerroLoop/Fara-1.5-27B-Heretic-Uncensored antes de uso comercial.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 tienen calidad reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj para vision se encuentran en el repositorio estatico, no en este repositorio i1, por lo que el despliegue multimodal requiere descargar tambien esos ficheros.
- El repositorio ocupa 305,8 GB en total debido a la gran cantidad de cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-27B-Heretic-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
