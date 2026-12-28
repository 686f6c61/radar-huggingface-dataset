# mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-i1-GGUF es la publicacion de cuantizaciones GGUF con calibracion imatrix del modelo Muse-Glimmer-1.5-30B-Unbound, un modelo de lenguaje de tipo base con capacidades multimodales (etiquetado como vision model) y variante "abliterated"/"uncensored", elaborada por mradermacher a partir del checkpoint original de nokeepai.

El modelo base pertenece a la familia Muse-Glimmer 1.5 desarrollada por nokeep-labs, con aproximadamente 27.850 millones de parametros en pesos completos, orientada a generacion de codigo, tool calling y razonamiento con modo de pensamiento (etiquetas think). El paquete GGUF incluye hasta 27 variantes de cuantizacion (desde IQ1_S de 6,6 GB hasta Q6_K de 23,0 GB) junto al fichero imatrix para generar cuantizaciones propias.

Su relevancia practica radica en que permite ejecutar en hardware de consumo un modelo de ~28B parametros con capacidades de codigo, agentes y vision (mediante ficheros mmproj del repositorio estatico), bajo licencia Apache-2.0. El repositorio acumula 10.156 descargas y un tamaño total de 303,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el ecosistema transformers; no confirmado en la informacion) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix; cuantizaciones estaticas en el repo hermano) |
| Idiomas soportados | ingles y multilingue (segun metadatos de la model card; lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint original nokeepai/Muse-Glimmer-1.5-30B-Unbound. La model card del repo cuantizado tan solo declara que se trata de un modelo de vision con capacidades multimodales, etiquetas de codigo, tool calling y "thinking", y que la conversion emplea el formato HF como origen (convert_type: hf) con cuantizacion de tensores ponderada mediante fichero imatrix.

El proceso de produccion de estas cuantizaciones sigue el flujo estandar de mradermacher: se toma el modelo base en safetensors, se genera una matriz de importancia (imatrix.gguf, 0,1 GB) y se producen cuantizaciones i1 de 1 a 6 bits. El modelo base se etiqueta como "abliterated" y "uncensored", lo que indica que sus pesos han sido modificados para reducir comportamientos de rechazo; no se dispone de informacion sobre el procedimiento exacto, la composicion del dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO.

Un detalle operativo relevante: al ser un modelo de vision, los ficheros de proyeccion multimodal (mmproj) no se incluyen en este repositorio y se publican en el repositorio estatico de mradermacher.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (la model card menciona etiquetas think).
- Generacion y asistencia de codigo, segun las etiquetas coding del repositorio.
- Tool calling y function calling, segun las etiquetas del repo.
- Capacidades multimodales de vision, segun las etiquetas multimodal y la referencia a mmproj.
- Razonamiento multi-paso y uso en agentes: no confirmado explicitamente, aunque las etiquetas de tool calling y thinking apuntan en esa direccion.
- Capacidades multilingues ademas del ingles, segun la etiqueta multilingual.
- Variante sin censura filtra: el autor etiqueta el modelo base como uncensored y abliterated, lo que implica una politica de rechazo reducida.
- Orientado a investigacion, segun la etiqueta research.

## Casos de uso

- Asistente de codigo local: con cuantizaciones Q4_K_M de 17,0 GB se puede ejecutar el modelo en una GPU de 24 GB o en equipos con 32-64 GB de RAM, ofreciendo autocompletado y explicacion de codigo sin enviar codigo propietario a servicios externos.
- Agente con tool calling en pipelines internos: la etiqueta tool-calling y el soporte de etiquetas think permiten construir agentes que planifiquen y ejecuten llamadas a herramientas (APIs, consultas SQL, scripts) en entornos controlados.
- Analisis de imagenes y documentos escaneados: mediante los ficheros mmproj del repo estatico, el modelo puede describir imagenes o extraer informacion de capturas y diagramas en flujos de investigacion o catalogacion.
- Investigacion en seguridad de modelos: el caracter uncensored/abliterated lo hace relevante para estudiar comportamiento, sesgos y tasas de rechazo en entornos academicos, comparando con versiones alineadas.
- Prototipado de chatbots multilingues en estacion de trabajo: las cuantizaciones IQ3/IQ4 de 12-16 GB permiten iterar rapido con llama.cpp u Ollama en, por ejemplo, una RTX 4090 para pruebas de conversacion multilingue.
- Generacion de codigo en entornos air-gapped: con cuantizaciones IQ2/IQ3 de 8-13 GB cabe en GPUs de gama media y permite asistencia de programacion en redes desconectadas de fabricas o laboratorios.
- Evaluaciones de razonamiento en modo pensamiento: el modelo puede usarse para comparar respuestas con y sin etiquetas think en tareas de matematicas o logica, midiendo el coste de tokens frente a la mejora de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF mas el contexto. Ejemplos: IQ1_S ~6,6 GB; IQ2_M ~9,9 GB; IQ3_M ~12,9 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB. Con 8K-16K de contexto añada 1-3 GB adicionales.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_S con margen; RTX 4080 (16 GB) para IQ3_S/IQ4_XS; A100 40/80 GB o H100 para Q6_K y contextos largos.
- Cabe en GPU de consumo: si. En 24 GB (RTX 3090, 4090, 7900 XTX) con cuantizaciones Q4 y Q5. En 16 GB con IQ3/IQ4_XS. En 12 GB con IQ2/IQ3_XXS. En modelos tipo Mac con memoria unificada de 32 GB o mas con Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), llama-cpp-python, LM Studio, Jan y motores basados en GGUF; vLLM y TGI requieren pesos safetensors del modelo base. Para vision, los mmproj del repositorio estatico en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-i1-GGUF (este) | ~27,9B | no disponible | Apache-2.0 | GGUF i1 | Cuantizaciones imatrix, etiquetado uncensored, vision con mmproj externo |
| Muse-Glimmer-1.5-30B-Unbound-GGUF (mradermacher, repo estatico) | ~27,9B | no disponible | Apache-2.0 | GGUF | Mismo modelo base, cuantizaciones estaticas e mmproj incluidos |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (original) | ~27,9B | no disponible | Apache-2.0 | safetensors | Pesos completos en HF, requeridos para vLLM/TGI |
| Alternativas de ~30B en GGUF (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de referencias verificadas en la busqueda |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la reduccion de politicas de rechazo implica mayor riesgo de generar contenido inadecuado o incorrecto; no es recomendable exponerlo sin filtros en productos orientados al publico general.
- Riesgo de alucinacion: no hay benchmarks publicados que acoten la tasa de alucinacion; en tareas facticas o de codigo conviene verificar las salidas.
- Cuantizaciones de muy baja precision: IQ1_S, IQ1_M y Q2_K_S (6,6-10,1 GB) degradan sensiblemente la calidad segun las notas del propio autor ("for the desperate", "very low quality"); no las use en produccion.
- Vision incompleta en este repo: los ficheros mmproj estan en el repositorio estatico; sin ellos el modelo no procesa imagenes.
- Longitud de contexto desconocida: no hay dato de contexto maximo; no planifique ventanas largas sin verificacion empirica.
- Idiomas: la model card solo lista "en" y "multilingual" sin especificar; el rendimiento fuera del ingles no esta cuantificado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base incluye datos y procedimientos no detallados; revise las condiciones del checkpoint original nokeepai antes de distribuir derivados.
- Espacio en disco: el repositorio completo ocupa 303,4 GB; descargue solo el fichero cuantizado que necesite.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF
- Modelo base original: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Cuantizaciones estaticas (con mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Listado y descarga facilitada: https://hf.tst.eu/models (referencia de la model card, sin ruta exacta disponible)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
