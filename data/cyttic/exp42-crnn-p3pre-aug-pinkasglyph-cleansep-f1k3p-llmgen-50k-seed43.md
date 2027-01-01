# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, desarrollado por cyttic en el marco del proyecto experimental "Pinkas pilot" (exp42). El modelo está diseñado para leer líneas de texto manuscrito en hebreo de la colección histórica Pinkas, partiendo de un entrenamiento desde cero (pretrain from scratch) sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`.

No es un modelo de lenguaje generativo con parámetros activos de tipo transformer de gran escala: se trata de un lector CRNN pequeño, con 5.329.926 parámetros, orientado a transcripción de líneas manuscritas. Su relevancia es metodológica: documenta una ablación concreta (aumento de datos activado, fold de rotación A1, semilla 43) con métricas de validación publicadas (CER 0,2444; WER 0,7236 sobre 3 páginas y 108 líneas), lo que permite reproducir y comparar experimentos en OCR de manuscritos históricos hebreos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto secuencial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datos manuscritos hebreos de Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con salida CTC, entrenado desde cero (no fine-tuning de un backbone preentrenado) con la semilla 43. El preentrenamiento utiliza el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`, generado con glifos sintéticos de estilo Pinkas. Se aplicó aumento de datos en entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación ("A1 rotation fold 1"). El particionado retiene como páginas held-out: pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1.

Los datos reales provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. Las predicciones de dev se generaron con decodificación greedy sobre 3 páginas (108 líneas) con contraste estirado.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en hebreo (transcripción línea a línea) con decodificación CTC greedy.
- Lectura de imágenes de manuscritos históricos de la colección Pinkas, incluidas páginas con contraste estirado.
- Salida de transcripción a nivel de secuencia (texto de la línea), con métricas CER y WER evaluables.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni flujos de agentes multi-paso.
- No incluye modo "thinking" ni etiquetas think.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a escritura manuscrita hebrea de Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: transcribir líneas de páginas de la colección Pinkas para construir corpus consultables, aprovechando que el modelo está entrenado específicamente sobre ese dominio y estilo de glifo.
- Investigación en OCR histórico: usar el checkpoint como línea base reproducible (semilla 43, fold A1) para comparar ablaciones de aumento de datos y preentrenamiento sintético.
- Evaluación de pipelines de preprocesado: medir el impacto del estiramiento de contraste y la binarización sobre CER/WER usando `dev_predictions.tsv` y `results.json` como referencia.
- Generación de datos sintéticos y validación cruzada: emplear el lector para etiquetar automáticamente líneas candidatas del conjunto sintético `heb-pinkasglyph-cleansep-f1k3p-llmgen-50k` y depurar el generador de glifos.
- Análisis de calidad de digitalizaciones: detectar páginas o líneas con CER anómalo para priorizar revisión humana en proyectos de preservación documental.
- Integración en herramientas de transcripción asistida: desplegar el modelo como componente de un pipeline OCR local (por ejemplo, segmentación de líneas + CRNN + corrección humana) en entornos con requisitos de licencia permisiva (MIT).

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el conjunto de dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Dev (3 páginas, contraste estirado, greedy) | 108 | 0,2444 | 0,7236 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,33 M de parámetros en safetensors, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: cualquier GPU consumer (GTX/RTX), así como GPUs de datacenter (A100, H100) si se integra en un pipeline de procesamiento por lotes; no requiere aceleradores de gran memoria.
- Cabe en consumer GPU: sí, sin restricciones relevantes de memoria.
- Opciones de despliegue: no disponibles en la model card; al tratarse de un CRNN con pesos safetensors, el despliegue dependerá del código de inferencia del proyecto `exp42_pinkas` (no incluido en la información proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros lectores CRNN/CTC ni con modelos OCR de manuscritos hebreos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena exclusivamente con datos de Pinkas y glifos sintéticos del mismo dominio, por lo que su generalización fuera de ese corpus y estilo caligráfico es incierta.
- Riesgo de alucinación: propio de un decodificador CTC; puede producir sustituciones, omisiones e inserciones de caracteres, reflejadas en el CER de 0,2444 y el WER de 0,7236 en dev.
- Limitaciones de contexto o idioma: no hay información sobre otros idiomas; el alcance es la transcripción de líneas manuscritas hebreas de Pinkas. No es un modelo de contexto largo ni de generación.
- Restricciones de licencia: el modelo se publica bajo MIT; los datos de entrenamiento reales (Pinkas, Zenodo 2019) están bajo CC-BY-4.0, por lo que conviene mantener la atribución correspondiente en productos derivados.
- Caveats para producción: el rendimiento publicado (WER 0,7236) es alto para uso directo sin revisión humana; se recomienda postprocesado o corrección asistida. El repositorio indica 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB en los metadatos, lo que puede reflejar una publicación reciente y sin validación externa. No se documentan cuantizaciones ni scripts de inferencia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43
- Dataset sintético: `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k` (referenciado en la model card; URL no disponible en la información proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL no disponible en la información proporcionada
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado; URL no disponible)
