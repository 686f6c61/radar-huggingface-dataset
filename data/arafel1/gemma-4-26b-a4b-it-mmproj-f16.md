# Arafel1/gemma-4-26B-A4B-it-mmproj-f16

## Resumen

`Arafel1/gemma-4-26B-A4B-it-mmproj-f16` es un repositorio derivado del modelo `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario Arafel1. Por el nombre y el contenido (un unico componente `mmproj` en precision f16, con 572.794.416 parametros y 1,2 GB de tamano de repositorio), se trata de la proyeccion multimodal extraida del modelo base, empaquetada para su uso con el ecosistema GGUF (llama.cpp y derivados como Ollama o LM Studio). No es un modelo de lenguaje completo, sino el adaptador visual que acompana al modelo principal.

El interes de este repositorio es practico: quien quiera ejecutar el modelo Gemma 4 26B-A4B-it en cuantizacion GGUF con soporte de imagen necesita el fichero `mmproj` correspondiente en el mismo formato y precision que el modelo de lenguaje. Este repo aislado facilita ese emparejamiento. Al no incluir los pesos del transformer, no sirve por si solo para generar texto ni para inferencia completa.

La informacion publica disponible es muy limitada: la model card solo declara la licencia Gemma y el modelo base, sin documentacion adicional sobre el proceso de extraccion, el formato exacto del fichero ni los requisitos de uso. Los datos que se ofrecen a continuacion se limitan a lo que consta en el repositorio y en el modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion multimodal (mmproj) del modelo base Gemma 4 26B-A4B-it; arquitectura interna del proyector no disponible |
| Parametros totales | 572.794.416 (corresponden al componente mmproj, no al modelo completo) |
| Parametros activos | no disponible (el modelo base es MoE A4B, pero este repo solo contiene el proyector) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (componente mmproj) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente el componente `mmproj`, es decir, el proyector que alinea las representaciones de un codificador visual con el espacio de embeddings del modelo de lenguaje Gemma 4 26B-A4B-it. En el ecosistema GGUF, este fichero se carga junto al modelo principal para habilitar la entrada de imagenes; sin el, el modelo de lenguaje funciona solo con texto. La precision publicada es f16, lo que preserva la calidad del proyector a costa de un tamano mayor que una version cuantizada.

No se dispone de informacion sobre el proceso de extraccion, los datos de entrenamiento del proyector ni posibles ajustes posteriores. El modelo base Gemma 4 26B-A4B-it es un transformer con mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (de ahi el sufijo A4B), pero esos datos corresponden al modelo base y no a este repositorio, que solo aloja el adaptador multimodal.

## Capacidades

- Habilita la entrada de imagenes cuando se carga junto al modelo Gemma 4 26B-A4B-it en formato GGUF.
- No genera texto por si mismo: carece de los pesos del transformer.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma autonoma; esas capacidades dependen del modelo de lenguaje emparejado.
- Capacidades multilingues no disponibles en este repositorio (dependen del modelo base).
- No incluye modo thinking ni procesamiento de audio.
- Su funcion es exclusivamente la proyeccion de caracteristicas visuales al espacio de embeddings del modelo.

## Casos de uso

- Despliegue local de Gemma 4 26B-A4B-it con vision en llama.cpp: cargar este `mmproj` junto al GGUF cuantizado del modelo de lenguaje para habilitar la descripcion de imagenes en una maquina local.
- Integracion en Ollama o LM Studio: usar el fichero como adaptador visual del modelo base para asistentes que analicen capturas de pantalla o fotografias.
- Pipelines de document understanding: procesar imagenes de documentos (facturas, formularios) con el modelo emparejado y extraer texto estructurado, aprovechando la ventana de contexto del modelo de lenguaje.
- Prototipado de asistentes multimodales en entornos sin GPU de datacenter: al combinarse con cuantizaciones Q4/Q5 del modelo principal, permite ejecutar vision en hardware de consumo.
- Evaluacion comparativa de proyectores: investigadores que quieran probar distintas precisiones del `mmproj` (f16 frente a variantes cuantizadas) sobre el mismo modelo de lenguaje.
- Reproducibilidad de experimentos: fijar una version concreta del proyector para garantizar resultados consistentes en pruebas de vision-language con Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del componente mmproj: aproximadamente 1,2 GB en f16 (coincide con el tamano del repositorio).
- VRAM total: depende del GGUF del modelo de lenguaje emparejado; el modelo base de 26B en Q4 requiere del orden de 15-18 GB, por lo que la suma con el proyector ronda los 17-20 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superior para el conjunto en Q4; A100/H100 para precisiones mayores o contextos largos.
- Cabe en GPU de consumo de gama alta (RTX 3090/4090, 24 GB) con cuantizaciones bajas del modelo principal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF y mmproj.
- Latencia y throughput: no disponibles para este componente; dependen del modelo de lenguaje y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arafel1/gemma-4-26B-A4B-it-mmproj-f16 | 572 M (solo proyector) | no disponible | Si, con modelo base | Gemma | Hugging Face |
| google/gemma-4-26B-A4B-it | ~26 B totales / ~4 B activos | no disponible | Si (incluye proyector) | Gemma | Hugging Face |
| Proyectores mmproj de otros modelos GGUF (p. ej. Llava, Qwen-VL) | variable | variable | Si | variable | Hugging Face |

La comparativa directa es limitada porque este repositorio no es un modelo autonomo. Frente al modelo base oficial, carece de los pesos del transformer y solo aporta el adaptador visual; frente a otros proyectores mmproj de la comunidad, la diferencia principal es el emparejamiento con Gemma 4 y la precision f16.

## Limitaciones y advertencias

- No es un modelo utilizable de forma independiente: sin los pesos del transformer no puede generar texto ni procesar imagenes por si solo.
- La model card no documenta el proceso de extraccion ni verifica la equivalencia con el proyector original de Google; conviene validar la calidad antes de usarlo en produccion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google, que incluyen restricciones y obligaciones de atribucion.
- Riesgo de incompatibilidad si el GGUF del modelo de lenguaje emparejado no coincide en version o arquitectura con este proyector.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas especificas de este componente; esas caracteristicas dependen del modelo base.
- El repositorio tiene muy pocas descargas (132) y ningun like, lo que reduce la evidencia de validacion por parte de la comunidad.
- No se especifica la fecha de creacion real ni el historial de cambios; la fecha mostrada (2026-12-03) resulta anomala y conviene tratarla con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arafel1/gemma-4-26B-A4B-it-mmproj-f16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- llama.cpp (soporte GGUF y mmproj): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
