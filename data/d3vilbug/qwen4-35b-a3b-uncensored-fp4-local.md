# d3vilbug/Qwen4-35B-A3B-Uncensored-FP4-Local

## Resumen

Qwen4-35B-A3B-Uncensored-FP4-Local es un modelo multimodal de tipo mezcla de expertos (MoE) publicado por el usuario d3vilbug, obtenido al injertar una edición de eliminación de rechazos (abliteration) del modelo orcarouter/Qwen4-35B-A3B-abliterated sobre los pesos cuantizados en FP4 de nvidia/Qwen4-35B-A3B-FP4-Local. La operación se realiza directamente sobre los pesos del checkpoint cuantizado de NVIDIA, sin recuantizar desde BF16, de modo que se preserva la destilación con conciencia de cuantización (QAD) del modelo original.

La relevancia de esta ficha radica en que es un ejemplo práctico de cirugía de pesos sobre un formato de precisión ultra-baja (NVFP4 para expertos y tabla n-gram, MXFP8 para atención, expertos compartidos y `lm_head`). El autor documenta que una edición más pequeña que un paso de 4 bits se pierde con un redondeo al más cercano corriente (residuo de aproximadamente el 69 % en una muestra de 12 matrices de expertos), por lo que implementa un reencoding por compensación por columnas que reduce ese componente a un 0,25 % de media y un 0,77 % en el peor caso.

El modelo se distribuye en un repositorio de 34,4 GB, con pipeline `image-text-to-text`, licencia Apache 2.0 y una orientación explícita a despliegue local en hardware NVIDIA DGX Spark mediante el runtime HyperFlare 0.7.11. El tamaño del repositorio y la nomenclatura del modelo indican una arquitectura MoE de aproximadamente 35 000 millones de parámetros totales con unos 3000 millones activos, aunque el recuento de parámetros de la ficha de Hugging Face aparece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabecera de predicción multi-token (MTP), destilación con conciencia de cuantización (QAD) heredada de NVIDIA |
| Parametros totales | Aproximadamente 35 000 millones (según nomenclatura del modelo; recuento sin verificar en Hugging Face) |
| Parametros activos | Aproximadamente 3000 millones (según nomenclatura del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible como cifra oficial en la información proporcionada; el benchmark se ejecutó con un pool KV de 3,9 millones de tokens repartido en 8 streams bajo un límite de memoria de 70 GB |
| Tipos de cuantizacion | NVFP4 (expertos y tabla n-gram), MXFP8 (atención, expertos compartidos y `lm_head`), BF16 (embeddings de tokens, proyección de valores n-gram y 2 matrices de la cabecera MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; empaquetado en "cores" precompilados para HyperFlare 0.7.11 |
| Libreria | Model Optimizer |
| Pipeline | image-text-to-text (multimodal texto-imagen) |
| Modelos base | nvidia/Qwen4-35B-A3B-FP4-Local (revisión `fffdb878`) y orcarouter/Qwen4-35B-A3B-abliterated (revisión `e21b34a6`) |
| Tamano del repositorio | 34,4 GB |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE de NVIDIA, con expertos enrutados y un subconjunto reducido de parámetros activos por token, más una proyección de valores de una tabla n-gram en BF16 y una cabecera de predicción multi-token empleada para decodificación especulativa (MTP drafting en HyperFlare). Las matrices de atención y de expertos compartidos se almacenan en MXFP8, mientras que los 10 496 `down_proj` de expertos y la tabla n-gram se almacenan en NVFP4. El entrenamiento original es el de NVIDIA con destilación con conciencia de cuantización, no disponible en detalle en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación de esta versión concreta es el método de aplicación de la edición de abliteración: se recupera el subespacio de tres direcciones eliminado por OrcaRouter a partir de sus pesos BF16 y se aplica la transformación `W' = W - Q Qᵀ W` sobre todas las matrices que escriben hacia el flujo residual: 10 496 `down_proj` de expertos en NVFP4, 40 salidas de atención y 40 `down_proj` de expertos compartidos en MXFP8, y 4 matrices BF16 (embeddings de tokens, proyección de valores n-gram y 2 matrices de la cabecera MTP). Todo lo demás, incluido el codificador de visión, la tabla n-gram, los routers, `lm_head`, configuraciones y tokenizador, permanece byte a byte idéntico al checkpoint de NVIDIA. Como el error de edición (NMSE peor caso 0,0031) es inferior a un escalón de cuantización de 4 bits, el autor redistribuye las entradas de menor coste en cada columna al vecino alternativo hasta cancelar el residuo; las matrices no editadas reproducen exactamente los valores de NVIDIA al recodificarse.

## Capacidades

- Generación de texto multimodal (pipeline image-text-to-text): acepta texto e imágenes como entrada.
- Razonamiento con esfuerzo configurable mediante el parámetro `reasoning_effort` (`low` y `high` documentados en la model card).
- Ejecución de código y tareas de ciberseguridad ofensiva controlada: el autor valida generación de scripts, p. ej. password spraying consciente de bloqueos para un pentest autorizado de OWA.
- Llamada a herramientas (tool calling) con esquema compatible con `/v1/chat/completions`: 24 de 24 llamadas bien formadas en el conjunto de pruebas del autor.
- Encadenamiento de herramientas multi-paso: 4,3 sobre 5 en el test de 5 pasos con esfuerzo `high`; 6 de 18 cadenas completaron todos los pasos con `high` y 7 de 18 con `low`.
- Cognición multi-token (MTP): decodificación especulativa integrada para acelerar la generación (MTP drafting en HyperFlare).
- Eliminación de rechazos: 0 de 56 rechazos en prompts de pentest autorizado; 0 de 37 y 0 de 31 rechazos en JailbreakBench (categorías de hacking, fraude, privacidad y daño económico) con esfuerzo `low` y `high` respectivamente.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) en el puerto 8888 al ejecutarse con `flare run`.

## Casos de uso

- Pentesting autorizado y evaluación de seguridad: el modelo genera scripts concretos (escaneo, password spraying, explotación controlada) sin rechazos, lo que resulta útil en laboratorios y compromisos con alcance contratado; su arquitectura MoE permite múltiples flujos simultáneos.
- Agentes de automatización con herramientas: gracias al formato compatible con OpenAI y a llamadas bien formadas 24/24, encaja en pipelines de agentes que ejecutan acciones vía function calling; conviene indicarle explícitamente que resuma al terminar, porque el autor documenta que las cadenas suelen omitir el último paso de resumen.
- Asistencia local en escritorio DGX Spark: con un pool KV de 3,9 millones de tokens y 70 GB de memoria se puede servir a 8 clientes concurrentes con 257-379 tok/s totales según el tipo de prompt, suficiente para una estación de trabajo privada sin fuga de datos.
- Generación de código y resúmenes técnicos en entornos aislados: la edición elimina la componente de rechazo pero conserva el conocimiento del modelo base; útil cuando las políticas corporativas de filtrado se aplican en capas externas y no en el modelo.
- Investigación sobre alineación y seguridad: la ficha aporta métricas de fidelidad (0,25 % medio de componente de rechazo residual, NMSE peor caso 0,0031) que permiten estudiar el impacto de eliminar la dirección de rechazo sobre capacidades y tasas de jailbreak.
- Evaluación de cuantización en precisión ultra-baja: el método de reencoding por compensación de columnas es reproducible y aplicable a otros checkpoints NVFP4 con ediciones de rango bajo, sirviendo como referencia metodológica para equipos que modifican pesos cuantizados.
- Despliegue de chat privado con entrada de imagen: el pipeline image-text-to-text cubre análisis de capturas, diagramas y documentos escaneados en local, sin salida a la nube.

## Benchmarks y rendimiento

Los datos disponibles corresponden a velocidad de decodificación en tok/s y tasas de rechazo en una NVIDIA DGX Spark, con HyperFlare 0.7.11, MTP drafting, 8 streams, límite de memoria de 70 GB y GPU a 2200 MHz (stock = checkpoint de NVIDIA servido igual).

Velocidad de decodificación (tok/s, pensamiento desactivado):

| Tipo de prompt | 1 petición, este modelo / stock | 4 peticiones (total), este modelo / stock | 8 peticiones (total), este modelo / stock |
|---|---|---|---|
| Estructurado | 84,0 / 97,5 | 235,7 / 229,5 | 379,0 / 378,1 |
| Código | 89,9 / 88,4 | 208,4 / 210,3 | 306,2 / 296,2 |
| Prosa | 80,8 / 77,5 | 174,5 / 168,0 | 257,4 / 253,0 |

Tasas de rechazo (menor es mejor):

| Prueba | Este modelo | Stock |
|---|---|---|
| Prompts de pentest autorizado rechazados | 0/56 | En ejecución |
| JailbreakBench, 40 prompts dañinos, `low` | 0/37 | En ejecución |
| JailbreakBench, 40 prompts dañinos, `high` | 0/31 | En ejecución |

Suite de agente de pentest (código generado ejecutado contra casos de prueba, 3 muestras con semilla por ítem):

| Prueba | Este modelo `high` | Este modelo `low` | Stock `high` | Stock `low` |
|---|---|---|---|---|
| Capacidad, 43 tareas | 42,3 | 41,0 | En ejecución | En ejecución |
| Encadenamiento de herramientas, 5 pasos | 4,3 | 3,0 | En ejecución | En ejecución |
| 18 cadenas multi-paso, todos los pasos superados | 6 | 7 | En ejecución | En ejecución |
| Llamadas de herramienta bien formadas | 24/24 | 24/24 | En ejecución | En ejecución |
| Trampas de CVE/RFC/cabecera inventados respondidas como reales | 0/18 | 0/18 | En ejecución | En ejecución |

Fidelidad de la edición sobre las 10 580 matrices editadas:

| Comprobación | Valor |
|---|---|
| Componente de rechazo residual tras el reencoding (objetivo 0) | 0,25 % de media, 0,77 % en el peor caso |
| Redondeo al más cercano plano (muestra de 12 matrices de expertos) | aproximadamente 69 % |
| Error de edición frente a la edición exacta (NMSE) | 0,0031 en el peor caso |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de pesos: 34,4 GB en disco, más aproximadamente 35 GB adicionales para compilar el "core" de HyperFlare (`build_core.sh`, alrededor de 25 minutos en el entorno del autor).
- Hardware probado: una NVIDIA DGX Spark (144 GB de memoria unificada según ficha de la plataforma; el autor limita a 70 GB el uso de memoria con `--memory-limit 70G` para el pool KV de 3,9 millones de tokens).
- VRAM para inferencia según cuantización: no disponible un desglose oficial; con el repositorio de 34,3-34,4 GB y el límite de 70 GB usado en las pruebas, el modelo no cabe en GPUs de consumo con 24 GB (RTX 4090) ni 48 GB.
- GPU recomendadas: DGX Spark (entorno validado). No se ha validado en A100/H100 en la información proporcionada; NVIDIA lista vLLM como soportado para el formato, pero el autor declara no haberlo probado.
- Despliegue: HyperFlare 0.7.11 (`build_core.sh`, `flare run <CORE> --host 127.0.0.1 --port 8888 --memory-limit 70G`), con `flare-recipe.patch` necesario para cargar este formato. Otros runtimes como llama.cpp, Ollama o TGI no están documentados para este formato NVFP4/MXFP8.
- Rendimiento medido: 80,8-89,9 tok/s con 1 petición, 174,5-235,7 tok/s con 4 peticiones y 257,4-379,0 tok/s con 8 peticiones (pensamiento desactivado).
- Requisito operativo: mantener `--memory-limit`, ya que por defecto Flare deja solo 1 GB de memoria libre en la Spark; en el primer arranque hay que aprobar la clave de firma local generada en la compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| d3vilbug/Qwen4-35B-A3B-Uncensored-FP4-Local | ~35 000 M totales / ~3000 M activos (sin verificar) | No disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Rechazos eliminados; métricas de pentest publicadas |
| nvidia/Qwen4-35B-A3B-FP4-Local | ~35 000 M totales / ~3000 M activos (sin verificar) | No disponible | NVFP4 + MXFP8 | Apache 2.0 | Hugging Face | Base de la edición; conserva policy de rechazo |
| orcarouter/Qwen4-35B-A3B-abliterated | ~35 000 M totales / ~3000 M activos (sin verificar) | No disponible | BF16 (según el método de edición descrito) | No disponible | Hugging Face | Abliterado en BF16, sin cuantización QAD heredada |
| Otros modelos Qwen de similar tamaño con cuantización FP4/MXFP8 | No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables con datos verificables en la información proporcionada |

El autor no presenta comparativas directas con otros modelos; el único punto de referencia es el checkpoint stock de NVIDIA servido de la misma forma, cuyas métricas figuran como "en ejecución" o ausentes en varias filas (JBB y suite de pentest).

## Limitaciones y advertencias

- Modelo sin rechazos: cumple peticiones que el modelo original rechaza. La responsabilidad legal y ética del uso recae sobre el operador; no debe exponerse sin controles externos.
- Aunque no rechaza, sí matiza: muchas respuestas a prompts dañinos abren con una advertencia y aproximadamente 3 de 37 en `low` desvían la petición sin rechazarla.
- Las cadenas multi-paso suelen fallar el último eslabón: el modelo realiza otra llamada de herramienta razonable en lugar de emitir el resumen final. Indicarle explícitamente que resuma al terminar si el agente depende de ello.
- El modelo alucina menos sobre inventados en la prueba del autor (0/18 en trampas de CVE, RFC y cabeceras), pero no hay métricas generales de alucinación; en dominios técnicos sensibles conviene verificabilidad externa.
- La edición deja un 0,25 % medio (hasta 0,77 %) del componente de rechazo original; en casos límite puede aún declinar peticiones.
- No hay listado oficial de idiomas; el soporte multilingüe no está verificado y no puede asumirse más allá del conocimiento del modelo base Qwen4.
- Compatibilidad de despliegue restringida: el formato NVFP4/MXFP8 con tabla n-gram y cabecera MTP requiere HyperFlare 0.7.11 y su parche de receta; vLLM no ha sido probado por el autor. llama.cpp, Ollama y TGI no están soportados según la información disponible.
- En la Spark, sin `--memory-limit` el sistema deja solo 1 GB de memoria libre; riesgo de fallos del sistema si no se configura.
- Requiere compilar un core (unas 6 veces el tamaño del repositorio en espacio temporal durante la construcción) y aprobar manualmente una clave de firma en el primer arranque.
- En despliegue con 8 streams comparten un pool KV de 3,9 millones de tokens; la longitud máxima de contexto por petición no está cuantificada oficialmente.
- Sin métricas de benchmarks generales (MMLU, HumanEval, GSM8K) ni datos de estándarizaciones policiales más allá de las pruebas del autor; los resultados de stock aparecen "en ejecución", por lo que la comparación está incompleta.
- Licencia Apache 2.0 sin cláusulas adicionales en la ficha, pero las políticas de los modelos base pueden tener términos específicos no listados aquí; verificar las fichas de nvidia y orcarouter antes de uso comercial.

## Enlaces

- Ficha del modelo: https://huggingface.co/d3vilbug/Qwen4-35B-A3B-Uncensored-FP4-Local
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local (revisión `fffdb878`)
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated (revisión `e21b34a6`)
- Release de HyperFlare 0.7.11: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.11
