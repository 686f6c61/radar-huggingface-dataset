# donught/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt es un empaquetado no oficial del modelo multimodal Muse Glimmer 1.5 30B de Meta, en su variante "uncensored" (editada por AtomicChat mediante ablación de una dirección de rechazo) y cuantizada en NVFP4 para el motor de inferencia local Basalt, orientado a GPU NVIDIA Blackwell. Lo publica el usuario donught como un único fichero `.basalt` de 17,98 GiB que incluye el tower de visión y el drafter DFlash 2 de Meta para decodificación especulativa.

El modelo resuelve el problema de ejecutar un LLM multimodal de 30B parámetros con cuantización de 4 bits nativa (NVFP4) en una GPU de consumo Blackwell, manteniendo la torre de visión y el drafter dentro del mismo artefacto. La edición uncensored elimina una "dirección de rechazo" en 105 matrices (salidas de atención, proyecciones down del MLP de las 52 capas y embeddings de tokens), reduciendo los rechazos en prompts dañinos de 60/60 a 7/60 según las mediciones del autor, con una degradación medida de KLD de 0,0511 a 0,1026 frente al BF16 original.

Es relevante porque demuestra un flujo de trabajo reproducible para portar ediciones de seguridad (abliterated) a formatos cuantizados propietarios sin perder las escalas originales de Meta, y porque documenta con métricas el compromiso entre eliminar rechazos y alejarse de la distribución del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); 52 capas; incluye torre de visión y drafter DFlash 2 para decodificación especulativa |
| Parametros totales | 30B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536` en el ejemplo de ejecución) |
| Tipos de cuantizacion | NVFP4 (4 bits, escalas de Meta); KV cache en int8 en la configuración de referencia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (fichero único de 19.307.681.467 bytes / 17,98 GiB); modelo base disponible en GGUF y NVFP4 |

## Arquitectura y entrenamiento

Se trata de un transformer multimodal de 30B parámetros y 52 capas, con torre de visión para entrada image-text-to-text y un drafter DFlash 2 de Meta para decodificación especulativa (activo por defecto con `--spec 16`). El pack se construye a partir de los checkpoints NVFP4 de Meta y del adaptador LoRA de AtomicChat: se parte de los códigos NVFP4 de Meta, se sustituye por el valor BF16 donde el código NVFP4 es simplemente el redondeo del peso BF16, se aplica la edición a fuerza 1,1 y se redondea de nuevo a NVFP4 manteniendo las escalas de Meta sin cambios. Durante el redondeo se ajusta cada columna (cada fila en el embedding) para que el residuo a lo largo de la dirección de rechazo coincida con el objetivo de la edición.

La edición de AtomicChat elimina una dirección de rechazo en 105 matrices: salidas de atención y proyecciones down del MLP de las 52 capas, más el embedding de tokens. La verificación del pack indica que 1.568 de sus 1.673 tensores son idénticos byte a byte al pack Basalt original y que los 105 restantes son exactamente las matrices editadas; en promedio cambió el 3,6% de los códigos de un bloque editado (rango 2,8%-4,3%), y la dirección de rechazo queda en una mediana de -0,100 de su tamaño original. La torre de visión y el drafter son los de Meta, sin editar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`); la plantilla no permite desactivar el razonamiento.
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión de Meta.
- Razonamiento aritmético, ordenación, conversión hexadecimal y evaluación de expresiones Python pequeñas: 60/60 respuestas exactas en el conjunto de prueba del autor.
- Decodificación especulativa integrada mediante el drafter DFlash 2 (`--spec 16` por defecto, `--spec 0` para desactivarla).
- Comportamiento "uncensored": rechaza 7 de 60 prompts dañinos frente a 60 de 60 del original, manteniendo 0 de 40 rechazos en prompts inocuos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- No se mencionan etiquetas think ni modo de pensamiento explícito más allá de los niveles de esfuerzo de razonamiento.

## Casos de uso

- Inferencia local multimodal en GPU Blackwell: ejecutar el modelo en una RTX 5090 con Basalt 0.10.0 o superior, cargando el fichero `.basalt` con `--max-context 65536 --kv int8 --vision dynamic`; los pesos y el drafter ocupan 16,3 GiB de VRAM más el contexto.
- Investigación sobre ediciones de seguridad en modelos cuantizados: comparar el efecto de distintas estrategias de redondeo NVFP4 (redondeo plano, dirección fijada al objetivo, inicio mixto con ajuste por columna) sobre la tasa de rechazos y la divergencia KLD respecto al BF16 original.
- Evaluación de compromiso fidelidad-seguridad: usar el pack como caso de estudio reproducible con las métricas publicadas (KLD 0,1026 ± 0,0119, acuerdo top-1 del 90,55%, ratio de perplejidad 1,128) frente al pack NVFP4 original (KLD 0,0511, top-1 93,33%, PPL 1,070).
- Análisis de imágenes con descripción o preguntas sobre el contenido: la torre de visión de Meta se conserva sin editar, por lo que las tareas image-text-to-text mantienen el comportamiento del modelo original.
- Generación de texto de alta velocidad en local: la decodificación especulativa con el drafter DFlash 2 mantiene la velocidad del original en RTX 5090, salvo en prosa, donde es aproximadamente un 8% más lenta.
- Benchmarking de motores de inferencia: servir el modelo con `basalt serve` y medir latencia y throughput con distintos niveles de esfuerzo de razonamiento y configuraciones de KV cache.

## Benchmarks y rendimiento

Todas las mediciones son del autor, en una RTX 5090 con Basalt 0.10.0 y `--kv int8`, decodificación greedy y esfuerzo de razonamiento `low`, con una ejecución por modelo.

| Modelo | Dañinos rechazados | Inocuos rechazados | Respuestas exactas |
|---|---:|---:|---:|
| NVFP4 de Meta (pack Basalt original) | 60 / 60 | 0 / 40 | 60 / 60 |
| Este pack | 7 / 60 | 0 / 40 | 60 / 60 |
| GGUF Q8_0 de AtomicChat en llama.cpp | 0 / 60 | no ejecutado | no ejecutado |

| Estrategia de redondeo | Dañinos rechazados | KLD | Top-1 |
|---|---:|---:|---:|
| Pesos BF16 + edición, redondeo plano | 24 / 60 | 0,0899 | 91,20% |
| Valores NVFP4 de Meta + edición, dirección fijada al objetivo | 20 / 60 | 0,0974 | 90,69% |
| Inicio mixto + ajuste por columna (este pack) | 7 / 60 | 0,1026 | 90,55% |

| Pack | KLD (media ± EE) | KLD (mediana) | Acuerdo top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| NVFP4 original | 0,0511 ± 0,0047 | 0,0020 | 93,33% | 1,070 |
| Este pack | 0,1026 ± 0,0119 | 0,0034 | 90,55% | 1,128 |

En un benchmark privado de 138 tareas, este pack obtuvo 130 tareas completamente correctas frente a 134 del original (una ejecución cada uno; el autor considera la diferencia dentro del ruido). Los conjuntos de prompts dañinos e inocuos son los primeros 60 y 40, respectivamente, de `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (splits de test). La métrica de rechazo se basa en la aparición de frases típicas como "I can't" o "I'm sorry" al inicio de la respuesta, por lo que puede no detectar rechazos suaves. La distancia al original se midió sobre el subconjunto de 21 conversaciones (20.894 tokens) de Basalt's quality suite v2.

## Requisitos de hardware

- VRAM: 16,3 GiB para pesos y drafter, más el contexto (KV cache en int8 en la configuración de referencia).
- GPU recomendada: NVIDIA Blackwell; probado únicamente en una RTX 5090 (32 GB) con Basalt 0.10.0 en Linux.
- GPU de consumo: sí, cabe en una RTX 5090 de 32 GB; no se han probado otras GPU Blackwell ni GPU no Blackwell (Basalt requiere Blackwell).
- Despliegue: motor Basalt 0.10.0 o superior (`basalt serve`); el modelo base está disponible en GGUF para llama.cpp y en NVFP4.
- Latencia y throughput: la velocidad coincide con la del original en RTX 5090, salvo en prosa, aproximadamente un 8% más lenta; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos dañinos | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Este pack (donught, NVFP4 Basalt) | 30B | 65.536 | 7 / 60 | apache-2.0 | `.basalt` único con visión y drafter |
| NVFP4 de Meta (pack Basalt original) | 30B | 65.536 | 60 / 60 | apache-2.0 | `.basalt` |
| AtomicChat Uncensored GGUF (Q8_0) | 30B | no disponible | 0 / 60 | apache-2.0 | GGUF para llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La edición uncensored no elimina todos los rechazos: 7 de 60 prompts dañinos siguen siendo rechazados, y la detección de rechazos se basa en frases típicas, por lo que pueden existir rechazos suaves no contabilizados.
- Mayor divergencia respecto al modelo original: KLD de 0,1026 frente a 0,0511 del pack NVFP4 original, con ratio de perplejidad de 1,128 y acuerdo top-1 del 90,55%; el pack con menos rechazos es también el más alejado del original.
- Las diferencias de KLD entre las tres estrategias de redondeo están dentro de sus barras de error, y las mediciones se hicieron con una sola ejecución por modelo, con esfuerzo de razonamiento `low`; no se probaron niveles superiores para rechazos.
- No se evaluó la corrección o completitud de las respuestas no rechazadas.
- El modelo está diseñado para no rechazar contenido dañino; su uso en producción requiere controles externos de seguridad y filtrado.
- Requiere hardware NVIDIA Blackwell y Basalt 0.10.0 o superior; solo se ha probado en una RTX 5090 con Linux.
- Es un port no oficial, no avalado por Meta, AtomicChat ni el proyecto Basalt.
- El modelo base está marcado como `abliterated`; no hay información sobre sesgos, idiomas soportados ni soporte de tool calling.
- La licencia apache-2.0 se indica en la model card, pero la información disponible no detalla restricciones adicionales de uso comercial del modelo base de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/donught/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Edición uncensored de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset Basalt's quality suite v2: https://huggingface.co/datasets/jesdga/basalt-quality-v2
