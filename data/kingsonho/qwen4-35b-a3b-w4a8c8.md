# KingsonHO/Qwen4-35B-A3B-w4a8c8

## Resumen

Qwen4-35B-A3B-w4a8c8 es una cuantizacion del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, publicado por el usuario KingsonHO en Hugging Face. La cuantizacion se ha realizado con la herramienta msModelSlim 26.1.0 (repositorio Ascend) en formato w4a8c8, es decir, pesos en 4 bits y activaciones en 8 bits, lo que reduce el tamano del repositorio a 46,7 GB frente a los pesos en precision completa del modelo original.

El modelo base esta orientado a tareas de imagen-texto-a-texto (image-text-to-text), lo que indica capacidades multimodales de vision, y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que permite desplegar un MoE de 35B en hardware con menos memoria que el modelo original, manteniendo segun el autor una precision de 86,9 % en GPQA identica a la reportada oficialmente para el modelo sin cuantizar.

No obstante, la informacion disponible es muy limitada: no se publican resultados de benchmarks adicionales, no se detallan los idiomas soportados ni la longitud de contexto, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; el script de cuantizacion referencia el tipo de modelo Qwen3.8-Flash-Next y renombra Qwen4Moe a Qwen4Exp |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a8c8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 46,7 GB; el script copia config.json, tiktoken.model y tokenizer-compat) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de representacion de un modelo de 35B. La model card del autor indica que el modelo esta orientado a tareas image-text-to-text, por lo que incorpora un codificador visual junto al backbone de lenguaje, aunque no se detallan la arquitectura exacta del codificador ni la composicion del dataset de entrenamiento.

Esta variante concreta no ha sido entrenada, sino cuantizada a partir del modelo original mediante msModelSlim 26.1.0 (commit bae82161e9aacdf8c900045f493e138498d59f88) sobre hardware Ascend NPU. El proceso aplica cuantizacion de pesos a 4 bits y activaciones a 8 bits (w4a8c8) con la configuracion lab_practice/qwen4_exp_flash_next/qwen3_8_flash_next_w4a8c8.yaml. No se dispone de informacion sobre el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con resultados reportados de 86,9 % en GPQA.
- Capacidades multimodales de vision: el pipeline declarado es image-text-to-text, por lo que acepta imagenes como entrada junto con texto.
- Razonamiento de tipo MoE con activacion dispersa: solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card esta redactada en chino pero no especifica los idiomas soportados.
- Modo de pensamiento (thinking) y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico y tecnico: el modelo obtiene 86,9 % en GPQA, un benchmark de preguntas de nivel posgrado en fisica, quimica y biologia, por lo que es adecuado para asistentes de investigacion que requieran razonamiento experto con coste de inferencia reducido gracias a los ~3B parametros activos.
- Analisis de documentos con imagenes: al soportar entrada image-text-to-text, puede emplearse para extraer y razonar sobre informacion de capturas, diagramas o figuras tecnicas combinadas con texto, integrándose en pipelines de procesamiento documental.
- Despliegue en infraestructura Ascend: la cuantizacion se ha generado y validado con msModelSlim sobre NPU Ascend, por lo que es la opcion natural para entornos con aceleradores Ascend donde el modelo original en precision completa no cabria en memoria.
- Servicio de inferencia con requisitos de memoria ajustados: el formato w4a8c8 reduce el peso del repositorio a 46,7 GB, lo que facilita el alojamiento en nodos con VRAM limitada en comparacion con el modelo sin cuantizar.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de precision de la cuantizacion w4a8c8 frente al modelo original, ya que el autor reporta paridad en GPQA (86,9 % en ambos).
- Prototipado de aplicaciones multimodales: para equipos que necesiten experimentar con un MoE de 35B con vision sin disponer de un cluster de GPU de gran memoria, esta variante cuantizada reduce la barrera de entrada.

## Benchmarks y rendimiento

| Modelo | Dataset | Precision (%) | Precision oficial (%) |
|---|---|---|---|
| Qwen4-35B-A3B-w4a8c8 | GPQA | 86,9 | 86,9 |

El autor advierte de que los resultados varian con los parametros de muestreo y la semilla aleatoria, y recomienda repetir las pruebas. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,7 GB en disco con cuantizacion w4a8c8; la VRAM necesaria para inferencia no esta detallada, pero sera del orden del tamano de los pesos mas la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible. La cuantizacion se ha generado en NPU Ascend (device npu, 8 dispositivos en el script), lo que sugiere compatibilidad prioritaria con hardware Ascend.
- Cabe en GPU consumer: no disponible; con 46,7 GB de pesos, no cabria en GPUs consumer de 24 GB sin tecnicas adicionales de offloading.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-w4a8c8 | 35B totales, ~3B activos (MoE) | no disponible | GPQA 86,9 % | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos (MoE) | no disponible | GPQA 86,9 % (oficial) | Apache 2.0 | ModelScope |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, existe riesgo de generar contenido incorrecto, especialmente en dominios fuera de su entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas o idiomas distintos del chino e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base Qwen4-35B-A3B sea compatible, ya que la model card enlaza a ModelScope y no se detalla la licencia del original.
- Caveats para produccion: la cuantizacion w4a8c8 puede degradar el rendimiento en tareas distintas de GPQA; el autor solo reporta un benchmark. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad. El script de cuantizacion modifica el config.json (renombra Qwen4Moe a Qwen4Exp) y requiere copiar de vuelta el config.json original, tiktoken.model y tokenizer-compat, lo que introduce pasos manuales propensos a error.
- El modelo se ha cuantizado con hardware Ascend; no se garantiza el funcionamiento en GPU NVIDIA sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/KingsonHO/Qwen4-35B-A3B-w4a8c8
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion msModelSlim: https://gitcode.com/Ascend/msmodelslim
- Commit de msModelSlim utilizado: https://gitcode.com/Ascend/msmodelslim/commit/bae82161e9aacdf8c900045f493e138498d59f88
