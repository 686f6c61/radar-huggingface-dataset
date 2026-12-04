# mradermacher/Laguna-S-2.1-Uncensored-Heretic-GGUF

## Resumen

Laguna-S-2.1-Uncensored-Heretic-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base llmfan46/Laguna-S-2.1-Uncensored-Heretic, publicada por el usuario mradermacher. El modelo original es una variante "abliterated" o "decensored" del modelo Laguna-S-2.1, es decir, una version en la que se ha intervenido sobre las capas de rechazo para eliminar o reducir los mecanismos de negativa del modelo, orientada a usos donde el filtrado de contenido del modelo base resulta limitante.

El repositorio no aporta informacion sobre la arquitectura interna, el proceso de entrenamiento ni el contexto maximo del modelo original; la model card se limita a describir las cuantizaciones disponibles y a remitir al modelo base. El dato objetivo disponible es el numero de parametros reportado en safetensors: 117.561.977.600 parametros (aproximadamente 117,6 mil millones), lo que situa al modelo en la categoria de modelos de gran tamano, con un repositorio que ocupa 798,2 GB en total.

La relevancia de esta publicacion es practica: ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0) para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp u otros motores compatibles con GGUF. La licencia es openmdw-1.1 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 117.561.977.600 (~117,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre del modelo sugiere que se trata de una variante del modelo Laguna-S-2.1, pero no se detalla si emplea un transformer denso, una arquitectura MoE u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica relevante es el proceso de "abliteration" o "decensoring" aplicado al modelo original, que da lugar a la variante Heretic. Este tipo de intervencion suele consistir en la modificacion de las direcciones de activacion asociadas al rechazo para reducir la probabilidad de respuestas negativas ante determinadas peticiones. No se especifican en la model card los detalles del metodo ni el impacto sobre las capacidades generales del modelo. Las cuantizaciones publicadas son estaticas (no imatrix); el autor indica que las versiones ponderadas con imatrix estan disponibles en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Reduccion de los mecanismos de rechazo del modelo base (variante uncensored/abliterated), lo que permite respuestas ante peticiones que el modelo original rechazaria.
- Compatibilidad declarada con vLLM y con el ecosistema transformers para el modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun el campo de idiomas.
- No se especifican capacidades de codigo o matematicas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo con los mecanismos de rechazo intervenidos, comparandolo con el modelo base para analizar que tipo de peticiones se aceptan o rechazan y como cambia la distribucion de respuestas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde tematicas sensibles y que el modelo original rechazaria; el uso de cuantizaciones Q4_K_M o Q5_K_M permite ejecutarlo en hardware de gama alta de consumo.
- Analisis de contenido sensible en entornos controlados: clasificacion y reescritura de textos que incluyen lenguaje adulto o controvertido, donde un modelo censurado introduciria sesgos de rechazo.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_S y Q4_K_M (67,0 GB y 71,3 GB) estan marcadas como "fast, recommended" por el autor, lo que las hace adecuadas para servidores con varias GPU o para inferencia en CPU con suficiente RAM.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once niveles de cuantizacion del mismo modelo, lo que permite medir la degradacion de calidad (perplejidad) frente al tamano en un pipeline de evaluacion propio.
- Experimentacion con modelos de gran tamano en investigacion academica: al estar disponible en GGUF y con licencia openmdw-1.1, puede usarse en laboratorios con recursos limitados que no pueden ejecutar el modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamanos de archivo reportados por el autor): Q2_K 43,0 GB; Q3_K_S 50,9 GB; Q3_K_M 56,3 GB; Q3_K_L 61,0 GB; IQ4_XS 63,4 GB; Q4_K_S 67,0 GB; Q4_K_M 71,3 GB; Q5_K_S 81,1 GB; Q5_K_M 83,6 GB; Q6_K 96,7 GB; Q8_0 125,1 GB (dividido en tres partes).
- Ninguna cuantizacion cabe en una GPU de consumo individual de 24 GB (RTX 4090); se requiere reparto entre varias GPU o inferencia parcial en CPU.
- GPU recomendadas para el modelo completo: configuraciones multi-GPU con A100 80 GB o H100 80 GB; para Q8_0 se necesitan al menos dos GPU de 80 GB o una configuracion equivalente.
- Para cuantizaciones bajas (Q2_K a Q4_K_M) es viable un servidor con 64-96 GB de RAM y offloading parcial a GPU, o configuraciones con 2-4 GPU de consumo (por ejemplo, varias RTX 3090/4090 de 24 GB).
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para GGUF; el modelo base es compatible con vLLM y transformers segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laguna-S-2.1-Uncensored-Heretic (este) | ~117,6 mil millones | no disponible | openmdw-1.1 | GGUF, safetensors | Variante uncensored; solo ingles |
| llmfan46/Laguna-S-2.1-Uncensored-Heretic (base) | ~117,6 mil millones | no disponible | openmdw-1.1 | safetensors | Modelo original sin cuantizar |
| Laguna-S-2.1 (original, sin intervenir) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia antes del proceso heretic |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales del modelo (razonamiento, coherencia, instruction following); no se aportan evaluaciones que cuantifiquen este impacto.
- Riesgo elevado de generar contenido sensible, ofensivo o inapropiado al haberse reducido los mecanismos de rechazo; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Idioma limitado al ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida; no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan en la model card las restricciones concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- Las cuantizaciones son estaticas; el autor recomienda las versiones imatrix de un repositorio separado para mayor calidad.
- El modelo base no documenta el origen de los datos de entrenamiento ni posibles sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/llmfan46/Laguna-S-2.1-Uncensored-Heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Laguna-S-2.1-Uncensored-Heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
