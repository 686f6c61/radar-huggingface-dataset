# keptn/nemotron-3.5-bolt-74b-w4a8

## Resumen

Nemotron 3.5 Bolt 74B-A9B W4A8 es una cuantización de precisión mixta del modelo multimodal NVIDIA Nemotron 3.5 Bolt 74B-A9B, publicada por el usuario keptn (StillDeadcode) para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 74.000 millones de parámetros totales y 9.000 millones activos por token, entrenado por NVIDIA a partir de Nemotron 3.5 Super VL 120B-A12B, con torre de visión RADIO y capacidad de entrada texto-imagen.

La contribución de esta ficha no es un nuevo modelo, sino un empaquetado optimizado: los expertos se cuantizan a 4 bits (una escala por cada 64 pesos) y el resto de capas lineales a entero de 8 bits (una escala por cada 128 pesos), todo en un único fichero de 43,10 GiB en formato propietario `.rad`. Incorpora además el drafter LiLiCorr de NVIDIA para decodificación especulativa con 7 tokens de borrador, lo que acelera la generación sin cambiar la distribución de salida de forma apreciable.

Es relevante porque demuestra que un MoE de 74B con contexto de 262.144 tokens y visión puede servirse en hardware AMD de consumo profesional (Radeon AI PRO R9700 de 32 GB), un nicho tradicionalmente dominado por CUDA. La fidelidad respecto al original en bf16 es alta: KL medio de 0,00399 sobre MT-Bench y 98,1% de coincidencia en el token top.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), torre de visión RADIO, drafter LiLiCorr |
| Parametros totales | 74B |
| Parametros activos | 9B (aproximado, segun nomenclatura A9B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A8: expertos 4-bit (escala por 64 pesos), resto de lineales int8 (escala por 128 pesos); KV cache bf16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.rad` (formato propietario de radiance), 43,10 GiB en un unico fichero |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 74B parámetros totales y 9B activos, post-entrenado por NVIDIA a partir de Nemotron 3.5 Super VL 120B-A12B. Integra una torre de visión RADIO para entrada de imágenes y un drafter LiLiCorr específicamente entrenado para decodificación especulativa sobre bloques de 8 tokens. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original; esa información corresponde a la ficha de NVIDIA, no a esta cuantización.

La innovación de este artefacto es el esquema de cuantización y el empaquetado para radiance: expertos en 4-bit con redondeo al más cercano y una escala por cada 64 pesos, capas lineales restantes en int8 con una escala por cada 128 pesos, y KV cache en bf16. La versión 1.1 sustituye el FP8 por bloque de la versión 1.0 por int8, ya que radiance 2.x no soporta FP8 por bloque. El drafter opera con 7 tokens de borrador (entrenado sobre bloques de 8) y acepta entre el 20% y el 75% de los tokens propuestos según el tipo de texto, con la tasa más baja en prosa y la más alta en JSON.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal texto-imagen mediante la torre de visión RADIO; la model card indica que la lectura de imágenes está probada en radiance 2.2.0 sobre dos tarjetas.
- Modo de razonamiento (thinking) desactivable por petición mediante `chat_template_kwargs`; desactivado por defecto.
- Decodificación especulativa integrada con el drafter LiLiCorr (7 tokens de borrador).
- Plantilla de chat propia del modelo, con parámetros de muestreo recomendados por NVIDIA (temperatura 1.0, top_p 0.95).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio y vídeo: no medidas según la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un MoE de 74B en hardware AMD: el fichero de 43,10 GiB cabe en una Radeon AI PRO R9700 de 32 GB con parte de los expertos en memoria host (`expert_tiered`, `host-pool-mib: 40960`), lo que permite servir el modelo sin GPUs de数据中心 NVIDIA.
- Inferencia de alta concurrencia en dos tarjetas: con `tp: 2` y 8 secuencias en vuelo se alcanzan 368 tokens/s agregados en decodificación, adecuado para APIs internas de chat con varios usuarios simultáneos.
- Procesamiento de documentos largos: el contexto de 262.144 tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con un pool KV de 376.320 tokens repartido entre 4 secuencias en configuración de dos tarjetas.
- Generación de JSON estructurado: el drafter LiLiCorr acepta hasta el 75% de sus tokens en salidas JSON, por lo que tareas de extracción de datos y function calling se benefician de mayor throughput que en prosa.
- Análisis de imágenes en pipelines de accesibilidad o moderación: la entrada image-text-to-text permite describir capturas, clasificar contenido visual o responder preguntas sobre diagramas, aunque la model card advierte que el rendimiento multimodal no está medido.
- Razonamiento con thinking desactivable: para tareas de clasificación o resumen de baja latencia se puede desactivar el modo thinking por petición, mientras que consultas analíticas complejas pueden activarlo selectivamente.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL frente al bf16 original, útil para equipos que necesitan justificar la pérdida de calidad de un despliegue cuantizado.

## Benchmarks y rendimiento

Calidad frente al original bf16 en las 80 preguntas de MT-Bench (ambos turnos, 41.586 tokens de respuesta, thinking desactivado, dos tarjetas, KV bf16):

| Metrica | Este fichero (v1.1) | v1.0 | iq8r | iq2-nvidia |
|---|---|---|---|---|
| KL medio | 0,00399 | 0,00503 | 0,00122 | 0,0416 |
| KL percentil 99 | 0,0479 | 0,0602 | 0,0163 | 0,468 |
| Token top coincidente | 98,1% | 97,9% | 99,0% | 94,2% |
| Ratio de perplejidad | ×1.000 | ×1.000 | ×1.000 | ×1.017 |

Velocidad en Radeon AI PRO R9700 a 300 W, radiance 2.1.0 con PR #389, KV bf16, 7 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0,7 (mediana de tokens por segundo):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---|---|
| Decodificación, un stream | 71,4 | 211,4 |
| Prefill a 24k tokens | 2.158 | 5.485 |
| 4 streams, total | 60 | 368 |

Memoria de contexto (pool KV total en tokens, `max-model-len: 262144`, bf16):

| Configuracion | 2 secuencias | 4 secuencias | 8 secuencias |
|---|---|---|---|
| 1 tarjeta | 524.288 | 730.112 | 661.776 |
| 2 tarjetas | 462.848 | 376.320 | no cabe |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 43,10 GiB; con dos tarjetas de 32 GB todos los expertos residen en VRAM. Con una sola tarjeta de 32 GB parte de los expertos se colocan en memoria host (`placement: expert_tiered`) y se requieren 40 GiB de RAM libre (`host-pool-mib: 40960`).
- GPU recomendadas: Radeon AI PRO R9700 (probada); el motor radiance está orientado a AMD RDNA4 con ROCm. No hay soporte documentado para GPUs NVIDIA en este formato.
- Consumer GPU: cabe en una Radeon AI PRO R9700 de 32 GB con host pooling; no se documenta compatibilidad con GPUs de consumo de 24 GB o menos.
- Despliegue: exclusivamente mediante radiance 2.2.0 o superior (imagen Docker `stilldeadcode/radiance:2.2.0`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este fichero.
- Latencia y throughput: 71,4 tok/s en un stream con una tarjeta y 211,4 tok/s con dos; prefill de 2.158 y 5.485 tok/s a 24k tokens respectivamente. La configuración de una tarjeta rinde peor en concurrencia (60 tok/s agregados con 4 streams) que en un solo stream.
- Escalado: cuatro tarjetas no están medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL medio vs bf16) | Licencia | Hardware |
|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-74b-a9b-w4a8 (este) | 74B totales, 9B activos | 262.144 | 0,00399 | openmdw-1.1 | AMD RDNA4, radiance |
| keptn/nemotron-3.5-bolt-74b-a9b-iq8r | 74B totales, 9B activos | no disponible | 0,00122 | openmdw-1.1 | radiance |
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 74B totales, 9B activos | no disponible | 0,0416 | no disponible | radiance |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales, 9B activos | no disponible | referencia | openmdw-1.1 | GPUs NVIDIA, transformers |

Las tres cuantizaciones de keptn comparten modelo base y licencia; la diferencia está en el equilibrio entre tamaño, fidelidad y velocidad. La versión iq8r es más fiel (KL 0,00122) pero presumiblemente de mayor tamaño y menor throughput; la iq2-nvidia es más agresiva y acumula un 5,8% de discrepancia en el token top. Este fichero W4A8 se sitúa en un punto intermedio, optimizado para caber en dos tarjetas de 32 GB con decodificación especulativa.

## Limitaciones y advertencias

- Las mediciones de velocidad, calidad y memoria se realizaron con radiance 2.1.0 y el PR #389, no con la versión 2.2.0 final; pueden variar ligeramente en producción.
- El rendimiento con imágenes, audio y vídeo no está medido; solo se confirma que en radiance 2.2.0 sobre dos tarjetas el modelo arranca, responde y lee una imagen.
- La configuración de una tarjeta exige 40 GiB de memoria host libre y degrada la concurrencia: 4 streams agregados (60 tok/s) rinden menos que un único stream (71,4 tok/s).
- Con dos tarjetas, 8 secuencias no caben junto a los expertos; el pool KV máximo práctico es de 462.848 tokens con 2 secuencias.
- El drafter solo acepta entre el 20% y el 75% de los tokens propuestos según el tipo de texto; la aceleración es menor en prosa que en JSON.
- La licencia openmdw-1.1 es una licencia "other" que debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- El formato `.rad` es propietario del motor radiance y no es portable a otros runtimes; dependencia fuerte de una única implementación mantenida por un solo desarrollador.
- No se publican datos de sesgos, tasas de alucinación ni cobertura idiomática, por lo que la evaluación en dominios sensibles requiere pruebas propias.
- El modelo base es un post-entrenamiento de Nemotron 3.5 Super VL 120B-A12B; hereda los sesgos y limitaciones del original, no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-w4a8
- Modelo base bf16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización iq8r: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-iq8r
- Cuantización iq2-nvidia: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-iq2-nvidia
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- PR #389 de radiance: https://codeberg.org/StillDeadcode/radiance/pulls/389
