# cyttic/exp42-crnn-p3ft-f0k12p-seed43

## Resumen
`exp42-crnn-p3ft-f0k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura hebrea histórica, desarrollado por el usuario `cyttic` en el contexto de una serie de experimentos denominada "exp42 (Pinkas pilot)". Se trata de una red neuronal convolucional recurrente (CRNN) con capa de decodificación CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` con la semilla 43.

El modelo resuelve la transcripción de líneas de manuscritos del conjunto de datos Pinkas (libros de registro comunitarios hebreos), un problema de lectura de texto manuscrito con alta variabilidad caligráfica. Su relevancia es acotada: es un artefacto experimental de 5,3 millones de parámetros, publicado con licencia no comercial y sin validación más allá de su conjunto de desarrollo propio. No incluye pipeline declarado en el Hub ni metadatos de idiomas.

El modelo reporta un error de carácter (CER) de 0,1365 y un error de palabra (WER) de 0,4560 sobre 108 líneas de tres páginas de desarrollo, medidas con decodificación greedy.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con capa de decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles (orientado a hebreo manuscrito según la model card) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es una CRNN (red convolucional recurrente) con pérdida CTC, diseñada para transcribir imágenes de líneas de texto. El entrenamiento parte de un ajuste fino sobre el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, con la semilla 43, empleando 428 líneas reales de Pinkas procedentes de 12 páginas adaptadas. La augmentación durante el entrenamiento estaba desactivada y se aplicó un esquema de validación cruzada por páginas ("A1 rotation fold 0").

El conjunto de retención incluye las páginas `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. La evaluación sobre desarrollo se realizó con tres páginas (108 líneas) con estirado de contraste y decodificación greedy, obteniendo CER 0,1365 y WER 0,4560. No se dispone de información sobre número de tokens de texto, composición detallada del dataset, ni uso de RLHF o DPO.

## Capacidades
- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción secuencial a nivel de carácter mediante CTC).
- Decodificación greedy integrada en el flujo de evaluación reportado.
- Orientado específicamente a manuscritos hebreos del corpus Pinkas.
- No se describe soporte de tool calling, function calling, agentes, visión multiformato, audio ni razonamiento multi-paso.
- No se documentan capacidades multilingües; solo se indica el dominio hebreo del dataset.

## Casos de uso
- Digitalización de libros de registro comunitarios hebreos: el modelo transcribe líneas de manuscritos del corpus Pinkas y puede integrarse en pipelines de humanidades digitales para generar borradores editables.
- Asistencia a transcripción archivística: usando el CER de ~0,14 como referencia, se puede emplear como primera pasada que un paleógrafo revisa, reduciendo el trabajo manual en documentos de caligrafía similar.
- Investigación sobre OCR de escritura histórica: sirve como línea base reproducible (semilla 43, fold 0, páginas de retención documentadas) para comparar arquitecturas CRNN y esquemas de augmentación.
- Experimentación con ajuste fino: su tamaño (5,3 M de parámetros) permite reentrenar y evaluar rápidamente en GPU de consumo sobre conjuntos pequeños anotados a nivel de línea.
- Generación de datos sintéticos o aumentados: puede combinarse con modelos generadores del propio autor (`pinkasglyph-f0k12p-llmgen`) para estudiar el impacto del preentrenamiento sintético en el reconocimiento real.
- Evaluación comparativa de preprocesado: el uso de estirado de contraste y decodificación greedy está documentado, lo que permite medir el efecto de distintas técnicas de imagen sobre el CER/WER.

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,1365 | 3 páginas de desarrollo (108 líneas) | Estirado de contraste, decodificación greedy |
| WER | 0,4560 | 3 páginas de desarrollo (108 líneas) | Estirado de contraste, decodificación greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,3 M de parámetros, los pesos en safetensors ocupan del orden de decenas de MB (tamaño del repo reportado: 0,0 GB), por lo que la carga en memoria es mínima.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU de consumo moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (no se indican modelos concretos).
- Opciones de despliegue: no se documentan (no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI; es un modelo CRNN con CTC, no un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni resultados de benchmarks frente a alternativas de OCR manuscrito.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Dominio muy restringido: entrenado con 428 líneas reales de 12 páginas de Pinkas; la generalización a otros manuscritos o caligrafías no está demostrada.
- El WER de 0,4560 indica que cerca de la mitad de las palabras requieren corrección humana; no es apto para transcripción automática sin revisión.
- Evaluación sobre un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas), con posible sesgo de selección.
- No se documentan sesgos demográficos ni análisis de robustez frente a ruido, rotaciones o cambios de contraste.
- Riesgo de alucinación incierto: en OCR con CTC puede producir caracteres espurios o saltos cuando la imagen no se parece a las de entrenamiento.
- No hay información sobre idiomas soportados ni sobre el comportamiento fuera del alfabeto hebreo.
- Artefacto experimental sin pipeline declarado en el Hub, sin descargas ni valoraciones al momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p-seed43
- Checkpoint base: `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` (referenciado en la model card; URL no proporcionada)
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL no proporcionada en la información disponible.
