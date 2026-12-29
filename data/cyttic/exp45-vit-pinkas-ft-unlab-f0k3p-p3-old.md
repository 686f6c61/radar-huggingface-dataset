# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old

## Resumen

Se trata de un modelo de Vision Transformer (ViT) especializado en reconocimiento de texto manuscrito (lector CTC) sobre el corpus histórico Pinkas, un conjunto de manuscritos hebreos. Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos de investigación etiquetados como "exp45" / "Pinkas pilot" / "exp42". El modelo se obtiene mediante ajuste fino (fine-tuning) del checkpoint previo `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` con semilla 42 y 108 líneas reales de tres páginas de adaptación del dataset Pinkas.

Resuelve una tarea de OCR sobre escritura histórica hebrea, un campo con pocos modelos públicos. Aunque su relevancia práctica es limitada por buscarse un experimento aislado con métricas modestas (CER 0,1639 y WER 0,5289 en dev), resulta de interés como referencia reproducible para investigacion en transcripcion de documentos históricos con arquitecturas ViT+CTC.

El repositorio pesa 0,4 GB y contiene 88.496.664 parámetros. La model card no especifica pipeline, idiomas ni arquitectura detallada más allá de la descripción "vit CTC reader".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con decoder CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas manuscritas del corpus Pinkas, presumiblemente hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC ("vit CTC reader"), orientado a reconocer líneas de texto manuscrito. El checkpoint es un ajuste fino del modelo `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3`, realizado con semilla 42 sobre 108 líneas reales procedentes de tres páginas de adaptación del corpus Pinkas. Se aplicó aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación "A1 rotation fold 0".

Las páginas retenidas para evaluación (held-out) son: pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. Las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) alcanzan CER 0,1639 y WER 0,5289. No se documentan número total de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) a nivel de línea sobre imágenes del corpus Pinkas.
- Transcripción de escritura histórica hebrea mediante un esquema de decodificación CTC.
- Salida de texto secuencial a partir de una imagen de entrada (lectura de páginas escaneadas).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo think.
- Capacidades multilingües no disponibles; no hay evidencia de soporte para idiomas distintos del representado en el corpus Pinkas.
- Aumentación de datos y protocolo de evaluación reproducibles en el repositorio.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo permite transcribir líneas manuscritas escaneadas del corpus Pinkas, facilitando la creación de ediciones digitales consultables. Su entrenamiento específico sobre este corpus lo hace adecuado como base de un pipeline de transcripción archivística.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla 42, página held-out definidas) para comparar variantes de arquitectura ViT+CTC o estrategias de aumentación en escritura manuscrita.
- Experimentos de adaptación con pocos datos: al estar ajustado con 108 líneas reales, sirve como referencia para estudiar regímenes de data scarcity en transcripción de manuscritos.
- Extracción de índices y metadatos: transcribiendo líneas de encabezados, fechas o nombres puede alimentar catálogos de archivo, siempre con revisión humana dada la tasa de error reportada.
- Evaluación comparativa de cuantización e inferencia: adecuado para medir el impacto de cuantizaciones sobre CER/WER en un ViT pequeño (88M parámetros).
- Pruebas de despliegue en pipelines de visión: puede integrarse en servicios de OCR por lotes con modelos safetensors y evaluar latencia en hardware modesto.
- Demostraciones docentes y prototipos: ejemplo público de un pipeline ViT+CTC entrenado sobre un dataset histórico con licencia CC-BY-4.0 (Pinkas).

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1639 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,5289 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas de desarrollo anteriores. No hay comparativa con MMLU, HumanEval, GSM8K ni similares porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 353 MB de pesos (88,5 M parámetros × 4 bytes) más activaciones; el repo completo ocupa 0,4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 177 MB de pesos más activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es capaz de ejecutarlo con margen amplio.
- Cabe en GPU consumer: sí, con cualquier GPU con al menos ~1 GB de VRAM libre, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no especificadas por el autor. El formato safetensors permite cargarlo con `transformers` o `safetensors` y exportarlo a otros formatos si se dispone de los scripts de inferencia (no incluidos en la información proporcionada). vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old | 88,5 M | no disponible | CER 0,1639 / WER 0,5289 en dev | MIT | Hub de HF |
| cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3 | no disponible | no disponible | no disponible | no disponible | Hub de HF (checkpoint base) |
| Otros lectores ViT+CTC para manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No hay datos públicos en la información suministrada para comparar con modelos de la misma categoría distintos del propio checkpoint base del autor.

## Limitaciones y advertencias

- Métricas modestas: CER 0,1639 y WER 0,5289 implican que más de la mitad de las palabras evaluadas requieren corrección; no es apto para transcripción sin revisión humana.
- Evaluación sobre muestra pequeña: la validación se realiza con solo 3 páginas y 108 líneas, lo que limita la fiabilidad estadística de las métricas.
- Sesgos desconocidos: no se documenta análisis de sesgos; el modelo está entrenado sobre un corpus histórico concreto (Pinkas) y probablemente generaliza mal fuera de ese dominio.
- Riesgo de alucinación o inserción: en CTC, la decodificación greedy puede producir transliteraciones erróneas o caracteres inesperados en regiones con baja calidad de escaneo.
- Cobertura de idioma: no está confirmado qué conjunto de caracteres cubre; solo se declara el corpus de origen, no un soporte multilingüe general.
- Licencia MIT en el modelo, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que se debe atribuir la fuente de los datos al redistribuir derivados.
- Pipeline y scripts de inferencia no disponibles: la model card no indica la firma exacta de entrada/salida ni el vocabulario; será necesario consultar el repositorio o el experimento previo para reproducir la inferencia.
- Condiciones de evaluación específicas: las métricas usan contraste estirado y decodificación greedy; otras condiciones pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): Zenodo, referencia citada en la model card (URL directa no proporcionada)
