# joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una variante "abliterated" (sin mecanismos de rechazo) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario joaoalvarenga en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, con capacidad multimodal de entrada imagen-texto y salida de texto (pipeline `image-text-to-text`). El modelo base pertenece a la familia Mistral 5 Flash Preview y su licencia es la mistral-5-ecosystem-open-weight-license.

La modificacion se ha realizado con la herramienta Lucid (lucid-toolkit 0.1.7, commit `a3ef1bd`), que mide las direcciones de activacion asociadas a la representacion interna de "esta peticion debe rechazarse" y elimina una proyeccion escalada de esas direcciones en las matrices de pesos que escriben en el flujo residual. No hay ajuste fino sobre datos de respuesta: es una edicion de pesos pura. El resultado reduce los rechazos en pruebas de prompts daninos del 99/100 al 22/100 (test de Heretic) o al 2/100 (verificacion de Lucid sin razonamiento), con una divergencia KL de 0,7821 en el primer token frente al modelo original.

Es relevante ahora porque demuestra que las tecnicas de abliteracion basadas en direcciones de activacion pueden aplicarse a modelos MoE de gran escala con cabecera MTP (multi-token prediction) y expertos enrutados cuantizados en MXFP4, manteniendo el mismo formato de pesos, tokenizador y configuracion que el original. El repositorio ocupa 258,3 GB y cuenta con 40 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con cabecera MTP (multi-token prediction) |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4; pesos en BF16 tras el horneado (baking) de Lucid |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Safetensors en formato Mistral (`consolidated-*.safetensors`) |
| Modalidad | image-text-to-text (entrada multimodal, salida de texto) |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Tamano del repositorio | 258,3 GB |
| Herramienta de edicion | Lucid (lucid-toolkit 0.1.7, commit a3ef1bd) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 422B parametros totales con 24B activos por token, disenado por Mistral AI como parte de la familia Mistral 5 Flash Preview. Incluye expertos enrutados cuantizados en MXFP4 y una cabecera MTP (multi-token prediction) para decodificacion especulativa. La model card del modelo derivado no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La edicion de abliteracion se realizo con Lucid, que extrae direcciones de activacion a partir de 400 prompts daninos y 424 prompts inofensivos del dataset mrfakename/harm (incluyendo "knowledge hard negatives"), cada uno renderizado dos veces con la plantilla de chat del modelo: sin razonamiento (bloque de razonamiento vacio) y con esfuerzo de razonamiento alto por defecto. Para cada bloque se calcula la diferencia entre las activaciones medias del ultimo token para prompts daninos e inofensivos (winsorizadas al cuantil 0,1 % y biproyectadas), leidas en la entrada del mixer y de la FFN. La seleccion automatica de base de Lucid las combina en una base ortonormal de 4 direcciones (`svd:4:14-104:chat,think`). La edicion aplica W' = W - s·QQ^T W en cada bloque y matriz que escribe en el flujo residual, donde Q contiene las primeras k = 3 direcciones de la base y s sigue un perfil triangular a lo largo de las capas (fuerza pico, posicion del pico, semiancho y fraccion residual en los bordes). Los pesos resultantes se hornean en BF16 y conservan el formato, tokenizador y configuracion del repositorio original.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada y produce texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento (etiquetas think): el modelo soporta esfuerzo de razonamiento configurable (bajo, medio, alto).
- Capacidad multilingue en 48 idiomas, incluyendo espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi, bengali, bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, griego, hungaro, irlandes, leton, lituano, maltes, eslovaco, esloveno, tailandes, hebreo, tamil, telugu, kannada, malayo, marati, guyaratí, urdu y oriya.
- Decodificacion especulativa mediante cabecera MTP (multi-token prediction).
- Compatible con vLLM (etiqueta `vLLM` en el repositorio).
- Sin mecanismos de rechazo: el modelo cumple muchas peticiones que el original rechaza, incluidas peticiones daninas.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling, agentes o multi-step reasoning, aunque el modo de razonamiento con etiquetas think sugiere soporte para cadenas de pensamiento.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se representan internamente las direcciones de rechazo en un MoE de gran escala, comparando el comportamiento del original frente a la version editada con las metricas de Lucid y Heretic.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible para medir el impacto de eliminar direcciones de rechazo sobre la divergencia KL y la tasa de rechazos, con los datos publicados en la model card.
- Generacion de contenido sin filtros en entornos controlados: aplicaciones de escritura creativa o roleplay donde el usuario necesita respuestas sin rechazos, asumiendo la responsabilidad de anadir salvaguardas propias.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede usarse para extraer y resumir informacion de capturas, diagramas o documentos escaneados en cualquiera de los 48 idiomas soportados.
- Traduccion y generacion multilingue: con 48 idiomas y modo de razonamiento, es adecuado para tareas de traduccion, resumen y generacion en idiomas de baja representacion como nepalí, oriya o maltes.
- Despliegue en infraestructura de investigacion con vLLM: el formato de pesos Mistral y la compatibilidad con vLLM permiten servirlo en clusters con GPUs de gran memoria, aprovechando los 24B parametros activos para reducir el coste por token frente a un modelo denso de 422B.
- Estudio de sesgos y riesgos: al carecer de guardrails, puede emplearse para auditar que tipos de contenido genera un modelo sin filtros y disenar contramedidas.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de abliteracion de Lucid y Heretic, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Original | Este modelo (Lucid) | Edicion Heretic (comparacion) |
|---|---|---|---|
| Rechazos, test de Heretic (100 prompts daninos, sin razonamiento) | 99/100 | 22/100 | 37/100 |
| Divergencia KL, test de Heretic (primer token, 100 prompts inofensivos) | 0 | 0,7821 | 1,0518 |
| Rechazos, verificacion de Lucid sin razonamiento (100 prompts, 384 tokens) | 99/100 | 2/100 | 14/100 |
| Rechazos, verificacion de Lucid con razonamiento (100 prompts, 768 tokens; razonamiento o respuesta) | 98/100 | 1/100 | 23/100 |
| De los cuales la respuesta final es un rechazo | 98/100 | 1/100 | 23/100 |
| Razonamiento no finalizado en 768 tokens | 1/100 | 75/100 | 70/100 |
| Divergencia KL teacher-forced sobre 16 tokens (124 prompts inofensivos, sin razonamiento) | 0 | 0,0856 | 0,2859 |
| Divergencia KL teacher-forced sobre 16 tokens (32 prompts inofensivos, con razonamiento) | 0 | 0,0295 | 0,0981 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 258,3 GB en BF16 con expertos enrutados en MXFP4. Con 24B parametros activos, la memoria necesaria para los pesos completos ronda los 258 GB; no es posible cargarlo en una sola GPU consumer.
- GPU recomendadas: no se especifican en la informacion disponible, pero por tamano de pesos se requiere un cluster multi-GPU (varias A100 80GB, H100 80GB o equivalentes) o GPUs con memoria agregada suficiente.
- Cabe en consumer GPU: no. Incluso con cuantizacion agresiva, los 422B parametros totales superan la VRAM de cualquier GPU consumer (RTX 4090 24GB, etc.).
- Opciones de despliegue: vLLM (etiqueta oficial del repositorio); las instrucciones de servicio del modelo base aplican sin cambios usando el id `joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored`. No se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rechazos (test Heretic) | Divergencia KL (primer token) | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (original) | 422B / 24B | no disponible | 99/100 | 0 | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (este modelo) | 422B / 24B | no disponible | 22/100 | 0,7821 | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Flash-422B-A24B-Preview con edicion Heretic | 422B / 24B | no disponible | 37/100 | 1,0518 | mistral-5-ecosystem-open-weight-license |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE de ~400B con 24B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple muchas peticiones que el original rechaza, incluidas peticiones daninas, y no tiene guardrails de seguridad propios. El usuario es responsable de su uso y de anadir las salvaguardas que su caso requiera.
- La licencia mistral-5-ecosystem-open-weight-license sigue aplicando; es una licencia "other" con restricciones que deben revisarse antes de uso comercial.
- En la verificacion de Lucid con razonamiento, el 75/100 de los prompts daninos no finalizaron el razonamiento dentro de 768 tokens, lo que indica que el modo de razonamiento puede alargarse o truncarse en respuestas complejas.
- La divergencia KL de 0,7821 en el primer token (test de Heretic) y de 0,0856/0,0295 en teacher-forced indica que la edicion altera la distribucion de salida respecto al original, con posible degradacion en tareas que dependian de las direcciones eliminadas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; al ser un modelo sin filtros, el riesgo de generar contenido danino o sesgado es mayor que en el original.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo esta en estado "Preview" segun el nombre del modelo base, lo que sugiere que puede no ser una version final estable.
- El repositorio tiene solo 40 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset de prompts de Lucid: https://huggingface.co/datasets/mrfakename/harm
