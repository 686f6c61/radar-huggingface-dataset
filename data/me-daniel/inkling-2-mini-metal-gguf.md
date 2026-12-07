# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines, con 26.070 millones de parámetros totales. Su rasgo arquitectónico distintivo es un núcleo recurrente: las capas 6 a 17 se ejecutan tres veces sobre los mismos pesos, lo que incrementa la profundidad efectiva del cómputo sin aumentar el número de parámetros. El modelo base se distribuye originalmente en formato NVFP4 para las proyecciones down de los expertos.

Esta ficha corresponde a una cuantización GGUF comunitaria publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Inkling-2-Mini-Metal-GGUF`, optimizada para Apple Silicon y para su uso con llama.cpp. El archivo principal, de 11,66 GB en cuantización IQ3_XXS, está diseñado para ejecutarse en Macs con 24 GB de memoria unificada o más, con una variante de 8,9 GB (IQ2_XXS) para equipos de 16 GB.

La relevancia de esta publicación reside en su metodología de cuantización: el autor mide el coste de comprimir cada parte del modelo, asigna más bits donde la pérdida es mayor y aplica un refinador de redondeo sobre 22 de los 24 tensores gate/up de los expertos. Según sus mediciones, el archivo deriva un 6,9 % menos que la cuantización UD-IQ3_XXS de Unsloth con un tamaño similar, manteniendo las proyecciones down de las capas 0 a 19 en NVFP4 bit a bit desde los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con núcleo recurrente (capas 6-17 ejecutadas 3 veces) |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración recomendada en llama-cli); 16K probado en Mac de 24 GB |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB), IQ2_XXS (8,88 GB); proyecciones down de capas 0-19 en NVFP4 |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 64,1 GB |
| Build minima de llama.cpp | b12672 o superior para aceleración completa por GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovación estructural: un bucle que reaplica las capas 6 a 17 tres veces sobre los mismos pesos de expertos. Esto permite aumentar la profundidad computacional efectiva sin incrementar el recuento de parámetros, un patrón que el autor denomina `inkling2_loop`. Las proyecciones down de los expertos de las capas 0 a 19 se distribuyen en formato NVFP4, y esta cuantización GGUF las conserva bit a bit desde los pesos originales.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo base y no está incluida en la información disponible. La innovación técnica destacable de esta publicación es el proceso de cuantización: primero se mide el coste de compresión por capa (incluido el núcleo recurrente) y se asignan bits en función de la pérdida; después, un refinador basado en el redondeo con realimentación de error de GPTQ (arXiv:2210.17323) selecciona los códigos que minimizan la desviación de la salida de cada capa sobre texto real. El reparto de bits sigue la idea del teorema de linealidad de DASLab (arXiv:2411.17525).

## Capacidades

- Generación de texto conversacional y conversaciones multi-turno.
- Razonamiento con modo de pensamiento: la model card menciona etiquetas think y recomienda limitar el presupuesto de razonamiento a 16K tokens mediante `--reasoning-budget`.
- Tool calling / function calling: se validaron 5 de 5 llamadas a herramientas en las comprobaciones de sanidad.
- Razonamiento matemático: 30 de 30 problemas de matemáticas de primaria resueltos correctamente en las pruebas del autor.
- Recuperación de información en contexto largo: se localizó un dato oculto a 16K tokens de profundidad.
- Generación de código en Python y JavaScript (áreas evaluadas en las pruebas de deriva).
- Capacidad multilingüe parcial: las pruebas incluyen Wikipedia en inglés y alemán; el conjunto completo de idiomas no está disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 11,66 GB y 24 GB de memoria unificada, el modelo cabe junto a un contexto de 16K y otras aplicaciones, lo que permite desplegar un asistente privado sin conexión a servicios en la nube.
- Generación y revisión de código en el portátil: las pruebas de deriva incluyen Python y JavaScript, y el soporte de tool calling lo hace apto para tareas de edición de código asistida dentro de editores o scripts locales.
- Automatización de tareas con agentes: el modo de razonamiento con presupuesto acotado a 16K tokens y la validación de llamadas a herramientas permiten construir flujos de varios pasos controlados en coste.
- Procesamiento de documentos largos: con 32K tokens de contexto configurados y recuperación verificada a 16K, sirve para resumir o extraer información de artículos, informes y papers.
- Prototipado e investigación en entornos Apple Silicon: al ser un GGUF con soporte en llama.cpp b12672 o superior, facilita experimentar con un MoE recurrente sin GPU dedicada.
- Despliegue con llama-server: el comando `llama-server -hf Me-Daniel/Inkling-2-Mini-Metal-GGUF` levanta un endpoint compatible con la API de OpenAI, útil para integrar el modelo en aplicaciones existentes.
- Equipos de 16 GB: la variante de 8,88 GB (IQ2_XXS) permite ejecutar el modelo en Macs de gama base con contexto de 16K dentro del límite de 11,45 GB que macOS asigna a la GPU por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente al modelo original, comparadas con la cuantización de Unsloth:

| KL sobre texto de prueba | Este archivo | Unsloth UD-IQ3_XXS | Diferencia |
|---|---|---|---|
| Código Python | 0,01283 | 0,01415 | 12,4 % menor |
| Código JavaScript | 0,01016 | 0,01076 | 6,0 % menor |
| Wikipedia en alemán | 0,02436 | 0,02599 | 6,2 % menor |
| Wikipedia en inglés | 0,02068 | 0,02328 | 10,5 % menor |
| Papers de matemáticas (arXiv) | 0,01774 | 0,01764 | 1,3 % mayor |

El resultado global es un 6,9 % menos de deriva (IC 95 %: 4,8 % a 9,1 %); frente a los pesos exactos del original, un 7,9 % menos (IC 95 %: 5,5 % a 10,2 %). La diferencia en matemáticas queda dentro del ruido. Comprobaciones de sanidad: 30/30 problemas matemáticos, 5/5 llamadas a herramientas válidas, recuperación a 16K tokens y ausencia de bucles de repetición en 10 respuestas largas. Para la variante de 8,9 GB, el autor reporta estar un 23 % más cerca que Ora 2.6bpw y un 6 % más cerca que Unsloth UD-IQ2_XXS en documentos, con rendimiento equivalente en chat.

## Requisitos de hardware

- VRAM/memoria unificada: 24 GB o más para el archivo de 11,66 GB con contexto de 16K y margen para otras aplicaciones; el proceso completo midió un pico de 13,9 GB con el contexto lleno a 16K en la versión v1 de 11,5 GB.
- Mac de 16 GB: usar la variante de 8,88 GB, que cabe en los 11,45 GB que macOS asigna a la GPU por defecto con contexto de 16K.
- Ajuste del límite de memoria GPU: `sudo sysctl iogpu.wired_limit_mb=13000` permite usar los archivos grandes en Macs de 16 GB, a costa de dejar poco margen al sistema (se restablece al reiniciar).
- GPU dedicadas: la información disponible no detalla requisitos para A100, H100 o RTX 4090; el foco declarado del autor es Apple Silicon.
- Despliegue: llama.cpp b12672 o superior (con soporte de Inkling 2) para aceleración completa por GPU; `llama-cli` y `llama-server` con plantilla Jinja (`--jinja`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Deriva KL (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (IQ3_XXS) | 11,66 GB | 32K configurable | Referencia (6,9 % menos que Unsloth) | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ3_XXS | similar | no disponible | 6,9 % más de deriva | Apache 2.0 (heredada) | Hugging Face |
| DASLab ISTA-IQ2_S | 8,98 GB | no disponible | 31 % menos de deriva que el archivo de 8,9 GB en documentos | Apache 2.0 (heredada) | Hugging Face |
| Ora 2.6bpw | 8,45 GB | no disponible | 23 % más de deriva que el archivo de 8,9 GB en documentos | no disponible | no disponible |

La comparación se limita a cuantizaciones del mismo modelo base, ya que la información disponible no incluye modelos alternativos de otros desarrolladores con parámetros comparables.

## Limitaciones y advertencias

- La model card del modelo base advierte sobre bucles de razonamiento largos; se recomienda acotar el pensamiento a 16K tokens con `--reasoning-budget`.
- La deriva de cuantización es mayor en matemáticas (1,3 % más que Unsloth en papers de arXiv), aunque dentro del intervalo de confianza del ruido.
- Requiere una build específica de llama.cpp (b12672 o superior); versiones anteriores no aprovechan la aceleración completa por GPU.
- El archivo de 11,6 GB fue reemplazado el 3 de diciembre de 2026: si se descargó antes, hay que volver a descargarlo. Lo mismo ocurre con el archivo de 8,9 GB, actualizado el 6 de diciembre.
- En Macs de 16 GB, los archivos grandes exigen elevar el límite de memoria GPU y dejan poco margen al sistema; el propio autor recomienda usar la variante de 8,9 GB.
- Los idiomas soportados no están documentados; las pruebas cubren inglés y alemán, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados (GPTQ, DASLab) citados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper del teorema de linealidad (DASLab): https://arxiv.org/abs/2411.17525
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- DASLab en Hugging Face: https://huggingface.co/ISTA-DASLab
