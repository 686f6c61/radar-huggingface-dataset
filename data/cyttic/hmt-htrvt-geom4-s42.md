# cyttic/hmt-htrvt-geom4-s42

## Resumen

`cyttic/hmt-htrvt-geom4-s42` es un modelo de reconocimiento automático de texto manuscrito (HTR, Handwritten Text Recognition) entrenado con un cabezal CTC sobre una arquitectura ViT (transformer de visión) adaptada a líneas de texto. Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en su primera ola, con el modelo `htrvt`, el esquema de aumento `geom4` y la semilla 42.

Con 13.821.574 parámetros y un repositorio de 0,1 GB en formato safetensors, está orientado a transcripción de manuscrito en hebreo (`he`), que es el único idioma declarado. El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo, y se evalúa sobre el test de HHD Option-B con decodificación greedy y sin modelo de lenguaje.

Su relevancia es acotada pero clara: se publica con métricas reproducibles y trazabilidad del experimento (CER 0,0666 y WER 0,2987), lo que lo convierte en una referencia útil para investigadoras que trabajan en HTR hebreo y quieran comparar estrategias de aumento geométrico o transferencia de métricas entre modelos. No es un modelo conversacional ni de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (transformer de vision) con cabezal CTC para HTR |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como `htrvt`, es decir, un Vision Transformer con un cabezal CTC (Connectionist Temporal Classification) para transcripción de líneas manuscritas. Este esquema evita la necesidad de alineaciones carácter a carácter durante el entrenamiento y permite decodificar secuencias de longitud variable directamente desde el mapa de activaciones del transformer. El checkpoint es el resultado de la semilla 42 dentro del esquema de aumento `geom4`, perteneciente a la ola 1 del estudio `htr-metrics-transfer`.

Los datos de entrenamiento proceden de `cyttic/hhd-optionb-split`, concretamente del split de entrenamiento con los escritores del conjunto de desarrollo excluidos, lo que previene fuga de información en la evaluación. La evaluación se realizó sobre el test de HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,0666 y un WER de 0,2987. No se especifica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO, que en HTR supervisado no son habituales.

## Capacidades

- Transcripción de texto manuscrito en hebreo a partir de imágenes de líneas.
- Salida a nivel de carácter mediante CTC, sin necesidad de un modelo de lenguaje adicional durante la decodificación.
- Evaluación reproducible con métricas CER (0,0666) y WER (0,2987) sobre HHD Option-B.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, etiquetas think ni capacidades de agente.
- No incluye visión generalista: la entrada visual está especializada en manuscrito.
- No dispone de capacidades multilingües más allá del hebreo declarado.

## Casos de uso

- Digitalización de archivos históricos en hebreo: transcripción por líneas de manuscritos escaneados usando el cabezal CTC para obtener texto plano alineado con la imagen.
- Evaluación de estrategias de aumento de datos: comparar el efecto de `geom4` frente a otros esquemas del estudio `htr-metrics-transfer` manteniendo la misma semilla y configuración.
- Línea base reproducible para HTR hebreo: servir como referencia de CER y WER en el benchmark HHD Option-B para nuevas investigaciones.
- Investigación de transferencia de métricas entre modelos HTR: el checkpoint se publica con `results.json` y trazabilidad del experimento, lo que facilita la reproducción.
- Integración en pipelines de transcripción de datos manuscritos con separación por líneas previa: el modelo asume entrada de línea, por lo que encaja detrás de un detector de líneas.
- Ablaciones de decodificación: medir el impacto de decodificación greedy sin LM frente a decodificación con un modelo de lenguaje hebreo externo.
- Selección de hiperparámetros por semilla: la publicación con semilla explícita (42) permite cuantificar la varianza entre semillas en la misma familia de experimentos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,0666 | HHD Option-B test | greedy, sin LM |
| WER | 0,2987 | HHD Option-B test | greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 55 MB solo para pesos (13,8 M de parámetros); sumando activaciones de un ViT para imágenes de línea, el consumo debería mantenerse por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el modelo es lo suficientemente pequeño para ejecutarse en CPU para lotes pequeños.
- Cabe en GPU de consumo (RTX 3050, RTX 4060, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: PyTorch con safetensors; no se indica soporte oficial de vLLM, llama.cpp, Ollama o TGI (la arquitectura ViT+CTC no encaja en esos runtimes estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom4-s42 | 13,8 M | no disponible | CER 0,0666 / WER 0,2987 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros checkpoints `cyttic/hmt-htrvt-*` (otras semillas o aumentos) | misma familia | no disponible | no disponible en esta busqueda | cc-by-nc-sa-4.0 (previsible por la familia) | Hugging Face |
| Kraken (modelos HTR hebreos) | no disponible | no disponible | no disponible | según modelo | Zenodo / Hugging Face |
| TrOCR (variantes multilingües) | no disponible | no disponible | no disponible | según variante | Hugging Face |

No se dispone de datos comparativos publicados en la información proporcionada para otros modelos HTR en hebreo; las filas anteriores son orientativas y no deben tomarse como métricas verificadas.

## Limitaciones y advertencias

- La licencia `cc-by-nc-sa-4.0` prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia, lo que limita su empleo en productos.
- Solo cubre hebreo; cualquier uso en otros idiomas no está soportado.
- El modelo asume entrada de línea manuscrita; no realiza detección de líneas ni segmentación.
- Evaluado únicamente con decodificación greedy y sin LM; un LM hebreo podría mejorar el WER, pero no está integrado.
- Riesgo de alucinación a nivel de carácter en trazos ambiguos y caligrafías fuera de la distribución de entrenamiento (HHD Option-B).
- Sesgos potenciales asociados a los escritores presentes en `cyttic/hhd-optionb-split`: la evaluación excluye los escritores del dev set, lo que reduce sesgo de escritor, pero se desconoce la composición del test.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- No se especifican hiperparámetros de inferencia (resolución de imagen, tamaño de lote, normalización), lo que complica la reproducción exacta.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom4-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- `results.json` (detalles del experimento, referenciado en la model card, no se ofrece URL directa en la información disponible)
