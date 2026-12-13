# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen
Inkling 2 Mini es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Thinking Machines, con 26.070 millones de parámetros totales. Su rasgo arquitectónico más distintivo es un núcleo con bucle: las capas 6 a 17 se ejecutan tres veces sobre los mismos pesos, lo que incrementa la profundidad efectiva del cómputo sin aumentar el número de parámetros. La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF publicada por el usuario Me-Daniel, optimizada y probada específicamente para Apple Silicon.

El archivo principal, `Inkling-2-Mini-Metal-11.6G-IQ3_XXS.gguf`, ocupa 11,66 GB y está pensado para ejecutarse en Macs con 24 GB de RAM o más, con margen para un contexto de 16K tokens. El autor reporta que esta cuantización se desvía un 6,9% menos del modelo original que el archivo UD-IQ3_XXS de Unsloth, sin ocupar más espacio, según una métrica de divergencia KL medida sobre texto de prueba en cinco dominios.

La relevancia de esta publicación es doble: por un lado, demuestra técnicas de cuantización con asignación de bits por capa y refinado de redondeo inspiradas en el trabajo de ISTA-DASLab; por otro, ofrece una vía práctica para ejecutar un modelo MoE de 26B con bucle en hardware de consumo Apple, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con núcleo recurrente (capas 6-17 ejecutadas 3 veces) |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el comando de ejemplo); 16K recomendado en Macs de 24 GB |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB) e IQ2_XXS (8,9 GB); proyecciones down de expertos en NVFP4 |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos que incorpora un mecanismo de bucle: las capas 6 a 17 se aplican tres veces sobre los mismos pesos de expertos. Este diseño, etiquetado como `inkling2_loop`, permite un razonamiento más profundo reutilizando parámetros en lugar de añadir capas nuevas. Las proyecciones down de los expertos de las capas 0 a 19 se mantienen en formato NVFP4, tal como se distribuye el modelo original, y se copian bit a bit de los pesos originales.

La cuantización de Me-Daniel aplica dos técnicas: primero, una asignación de bits basada en la medición del coste de compresión de cada parte del modelo, incluido el núcleo con bucle, gastando más bits donde la pérdida es mayor; segundo, un refinador de redondeo para 22 de los 24 tensores gate/up de expertos que selecciona los códigos que mantienen la salida de la capa más cercana al original sobre texto real (Wikipedia, conversaciones, prosa, Python y Rust). Ambos pasos se apoyan en el trabajo de ISTA-DASLab: el teorema de linealidad (arXiv:2411.17525) y el redondeo con retroalimentación de error de GPTQ (arXiv:2210.17323). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto conversacional y de propósito general.
- Razonamiento matemático: el autor reporta 30 de 30 problemas de matemáticas de primaria resueltos correctamente en las pruebas de sanidad.
- Llamada a herramientas (tool calling): 5 de 5 llamadas válidas en las pruebas reportadas.
- Modo de razonamiento con presupuesto configurable (`--reasoning-budget`), con advertencia del modelo base sobre bucles de razonamiento largos; se recomienda limitarlo a 16K tokens.
- Recuperación de información en contexto largo: el autor reporta encontrar un dato oculto a 16K tokens de profundidad.
- Generación de código en Python y JavaScript (evaluado en las pruebas de divergencia KL).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional local en Mac: con 11,66 GB y un contexto de 16K tokens, el modelo cabe en un Mac de 24 GB y permite conversaciones multi-turno sin conexión, útil para prototipado y uso personal.
- Generación y revisión de código en el escritorio: el archivo muestra baja divergencia en Python (KL 0,01283) y JavaScript (KL 0,01016) frente al original, por lo que es adecuado para autocompletado y explicación de código en entornos locales.
- Agentes con llamada a herramientas: las pruebas de sanidad confirman tool calling válido, lo que permite integrarlo en flujos de automatización que consulten APIs o ejecuten comandos.
- Razonamiento matemático asistido: los 30 problemas de primaria resueltos correctamente lo hacen apto para tutoría o verificación de cálculos sencillos, con la cautela de limitar el presupuesto de razonamiento.
- Procesamiento de documentos largos: la capacidad de recuperar información a 16K tokens permite resumir artículos, informes o papers en una sola pasada dentro de la ventana recomendada.
- Despliegue con llama-server: el comando `llama-server -hf Me-Daniel/Inkling-2-Mini-Metal-GGUF` levanta un endpoint compatible con la API de OpenAI, adecuado para integrar el modelo en aplicaciones locales o en una red interna.
- Investigación sobre cuantización: el repositorio documenta la metodología y las métricas KL, por lo que sirve como referencia para estudiar técnicas de compresión de MoE con capas recurrentes.

## Benchmarks y rendimiento
Los datos disponibles son métricas de divergencia KL frente al modelo original (8 bits), no benchmarks estándar. Menor es mejor.

| Texto de prueba | Este archivo (KL) | Unsloth UD-IQ3_XXS (KL) | Diferencia |
|---|---|---|---|
| Código Python | 0,01283 | 0,01415 | 12,4% menor |
| Código JavaScript | 0,01016 | 0,01076 | 6,0% menor |
| Wikipedia en alemán | 0,02436 | 0,02599 | 6,2% menor |
| Wikipedia en inglés | 0,02068 | 0,02328 | 10,5% menor |
| Papers de matemáticas (arXiv) | 0,01774 | 0,01764 | 1,3% mayor |

El resultado global es un 6,9% menos de divergencia (IC 95%: 4,8% a 9,1%). Frente a los pesos exactos del original, la mejora es del 7,9% (IC 95%: 5,5% a 10,2%). Pruebas de sanidad: 30/30 problemas matemáticos, 5/5 tool calls válidos, recuperación a 16K tokens y ausencia de bucles de repetición en 10 respuestas largas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM unificada: 11,66 GB para el archivo IQ3_XXS; el proceso completo alcanzó un pico de 13,9 GB con contexto lleno a 16K tokens en el Mac del autor.
- Macs de 24 GB o más: el archivo de 11,6 GB cabe con holgura, dejando espacio para 16K de contexto y otras aplicaciones.
- Macs de 16 GB: usar el archivo de 8,9 GB (IQ2_XXS), que cabe en los 11,45 GB que macOS asigna por defecto a la GPU. Los archivos mayores requieren elevar el límite con `sudo sysctl iogpu.wired_limit_mb=13000` y dejar poco contexto.
- GPU recomendadas: Apple Silicon (probado en Mac); no se documentan requisitos para GPU NVIDIA o AMD.
- Despliegue: llama.cpp build b12672 o superior (necesario para soporte de Inkling 2 y velocidad completa en GPU), con `llama-cli` o `llama-server`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Metal (este) | 26,07B | 32K (16K recomendado) | IQ3_XXS 11,66 GB / IQ2_XXS 8,9 GB | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ3_XXS | 26,07B (base) | no disponible | IQ3_XXS | Apache 2.0 (base) | Hugging Face |
| ISTA-DASLab GSQ-RCO-GGUF | 26,07B (base) | no disponible | hasta 11,4 GB | Apache 2.0 (base) | Hugging Face |

La comparación se limita a otras cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La model card del modelo base advierte sobre bucles de razonamiento largos; se recomienda limitar el presupuesto de razonamiento (16K tokens en el ejemplo).
- El propio autor señala que la divergencia en papers de matemáticas es un 1,3% mayor que la de Unsloth, dentro del ruido pero identificada como área de mejora.
- El archivo de 8,9 GB para Macs de 16 GB incorpora tensores de atención y proyecciones down de 16 de las 24 capas procedentes de Unsloth; el autor indica que la versión anterior de ese archivo tenía el hábito de anunciar tool calls sin ejecutarlas, corregido en la versión del 12 de diciembre.
- Los archivos se han renombrado y actualizado en varias fechas (3 y 12 de diciembre); descargas anteriores pueden contener versiones distintas bajo el mismo nombre.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse la licencia del modelo base.
- El rendimiento medido se limita a Apple Silicon; no hay datos de latencia ni throughput en otras plataformas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper del teorema de linealidad (DASLab): https://arxiv.org/abs/2411.17525
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Repositorio de ISTA-DASLab en Hugging Face: https://huggingface.co/ISTA-DASLab
