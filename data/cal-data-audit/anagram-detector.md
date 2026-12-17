# cal-data-audit/anagram-detector

## Resumen

Anagram Detector es un modelo de clasificación de autoría desarrollado por cal-data-audit que etiqueta pasajes de prosa en inglés como humanos, asistidos por IA o generados por IA, y emite un veredicto a nivel de documento (Human, Mixed o AI). El repositorio ocupa 4,7 GB e incluye dos checkpoints: uno basado en Ettin de 400M parámetros (por defecto) y otro basado en Qwen 0.8B.

El modelo resuelve el problema de detectar contenido generado por IA en documentos en inglés, con una aproximación granular que puntúa segmentos individuales y agrega un porcentaje ponderado de texto IA (`weighted_ai_fraction`). Es relevante en el contexto actual de auditoría de contenido, integridad académica y verificación editorial.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; muchos datos técnicos (arquitectura exacta, cuantizaciones, benchmarks numéricos) no están publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints basados en Ettin 400M y Qwen 0.8B) |
| Parámetros totales | 400M (checkpoint por defecto, Ettin) / 0.8B (checkpoint Qwen) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se distribuye como dos checkpoints seleccionables mediante `--revision`: uno basado en Ettin 400M (`2026-11-28-400m-ettin_research`, por defecto) y otro basado en Qwen 0.8B (`2026-11-28-0.8b-qwen3.5_research`). Cada model card de checkpoint lista los generadores usados en el entrenamiento. La tarea es de clasificación por segmentos con etiquetas `human`, `AA` (AI-assisted) y `AG` (AI-generated), más una etiqueta `na` para texto excluido del scoring.

El pipeline de inferencia descarga además un modelo de identificación de idioma y puntúa el texto localmente en CPU. La agregación usa `weighted_ai_fraction`: cada carácter IA cuenta como 1, cada carácter AI-assisted como 0,5, dividido entre el número de caracteres evaluados. Los umbrales de veredicto son: Human ≤ 10 %, AI ≥ 80 %, Mixed entre ambos. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Clasificación de autoría de prosa en inglés a nivel de pasaje y de documento.
- Etiquetado granular: `human`, `AA` (AI-assisted), `AG` (AI-generated) y `na` (excluido).
- Veredicto agregado: Human, Mixed o AI según `weighted_ai_fraction`.
- Salida en texto plano o JSON (`--json`) con veredicto, puntuaciones y offsets de caracteres.
- Ejecución local en CPU sin necesidad de GPU.
- Identificación de idioma integrada (descarga un modelo adicional en la primera ejecución).
- Requiere al menos 50 palabras de prosa en inglés en UTF-8; si el archivo se omite, imprime el motivo.
- No dispone de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Auditoría editorial de manuscritos: el modelo puntúa un artículo y devuelve offsets de caracteres por segmento, permitiendo al editor localizar exactamente qué pasajes son sospechosos de generación IA y revisar solo esas secciones.
- Integridad académica: universidades pueden ejecutar el detector en CPU sobre trabajos enviados en inglés para obtener un veredicto Human/Mixed/AI y revisar manualmente los documentos con veredicto Mixed.
- Moderación de contenido en plataformas: pipelines que reciben artículos en inglés pueden clasificar automáticamente el porcentaje de texto IA antes de publicar, usando `--json` para integrar la salida en sistemas de revisión.
- Verificación de contribuciones en repositorios de datos: el tag `authorship-detection` y los datasets asociados (training, bench y corpus) sugieren su uso para auditar la procedencia de texto en corpus de investigación.
- Análisis forense de documentos: la granularidad por segmento con etiquetas `AA` y `AG` permite distinguir texto asistido de texto totalmente generado, útil en peritajes editoriales.
- Integración en CI de documentación: al ejecutarse en CPU y aceptar archivos de texto, puede incorporarse como paso de verificación en pipelines que validen que la documentación de un proyecto en inglés no contiene texto IA no declarado.
- Evaluación comparativa de generadores: el checkpoint Qwen 0.8B y el Ettin 400M pueden usarse para comparar detección entre distintos modelos generadores, según los generadores listados en cada model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un benchmark externo (`cal-data-audit/anagram-bench`) y a un informe de investigación (`https://anagram.cal-data-audit.org/`), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los checkpoints son de 400M y 0.8B parámetros, por lo que en FP16 el primero rondaría los 0,8 GB y el segundo los 1,6 GB de pesos, más overhead (estimación orientativa, no publicada).
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU (`--device cpu`).
- Cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` para ejecución local con Python 3.12; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 4,7 GB (incluye ambos checkpoints y artefactos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anagram Detector (Ettin 400M) | 400M | No disponible | Detección de autoría IA (inglés) | No disponible | Hugging Face |
| Anagram Detector (Qwen 0.8B) | 0.8B | No disponible | Detección de autoría IA (inglés) | No disponible | Hugging Face |
| Alternativas de detección de IA | No disponible | No disponible | Detección de texto IA | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La propia model card advierte que estas estimaciones no pueden establecer autoría de forma concluyente.
- Solo soporta inglés; textos en otros idiomas no están cubiertos.
- Requiere un mínimo de 50 palabras de prosa en inglés; archivos más cortos se omiten.
- La licencia no está especificada, por lo que el uso comercial queda sin garantía legal hasta consultar al autor.
- Riesgo de falsos positivos y negativos inherente a la detección de texto IA; los umbrales (10 % y 80 %) son heurísticos y documentados, pero no validados con métricas publicadas.
- El modelo depende de un modelo de identificación de idioma descargado en la primera ejecución, lo que introduce una dependencia externa.
- No se publican datos sobre sesgos, contexto máximo ni comportamiento con texto mixto o editado manualmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cal-data-audit/anagram-detector
- Checkpoint Ettin 400M: https://huggingface.co/cal-data-audit/anagram-detector/blob/2026-11-28-400m-ettin_research/README.md
- Checkpoint Qwen 0.8B: https://huggingface.co/cal-data-audit/anagram-detector/blob/2026-11-28-0.8b-qwen3.5_research/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/cal-data-audit/anagram-training
- Benchmark: https://huggingface.co/datasets/cal-data-audit/anagram-bench
- Corpus fuente: https://huggingface.co/datasets/cal-data-audit/anagram-corpus
- Informe de investigación: https://anagram.cal-data-audit.org/
