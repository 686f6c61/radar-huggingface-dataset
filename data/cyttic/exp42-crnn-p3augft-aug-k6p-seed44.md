# cyttic/exp42-crnn-p3augft-aug-k6p-seed44

## Resumen

exp42-crnn-p3augft-aug-k6p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic dentro de la serie experimental "exp42", orientada al reconocimiento de texto en manuscritos históricos. Se trata de un lector basado en red neuronal convolucional recurrente (CRNN) con decodificación CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas de adaptación.

El modelo resuelve la transcripción automática de líneas manuscritas del dataset Pinkas (documentos históricos hebreos, Rabaev et al., Zenodo 2019). Es relevante por su carácter especializado: no es un modelo de lenguaje general, sino un componente de un pipeline OCR/HTR entrenado con aumentación de datos activada a tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). Con 5.329.926 parámetros pesos completos según los metadatos del Hub, su tamaño es pequeño y apto para inferencia en hardware modesto.

Los resultados publicados por el autor reportan un CER de 0.1447 y un WER de 0.4661 sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy). No hay información sobre idiomas declarados, pipeline ni benchmarks comparativos adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN, combinación de capas convolucionales para extracción de características visuales de la línea de texto y capas recurrentes para modelar la secuencia, con salida CTC para alineamiento sin segmentación explícita de caracteres. Es un lector CTC, tal como indica la model card, especializado en líneas manuscritas.

El entrenamiento parte de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, con semilla 44, sobre 136 líneas reales de Pinkas extraídas de 6 páginas de adaptación. Se aplicó aumentación de datos a tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. No se documentan en la información disponible el número de tokens, la composición completa del dataset ni el uso de RLHF/DPO (no aplicables a un modelo HTR de este tipo). El dataset de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante CRNN con CTC.
- Decodificación greedy sobre líneas de manuscritos del corpus Pinkas.
- Adaptación a páginas con contraste estirado (contrast-stretched), según las condiciones del conjunto de desarrollo.
- Aumentación de datos integrada en el proceso de entrenamiento (no en inferencia).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking, audio ni multilingüismo documentado (no disponible).

## Casos de uso

- Transcripción de manuscritos históricos del corpus Pinkas: el modelo reconoce líneas manuscritas directamente desde imágenes, útil para digitalizar colecciones archivísticas que siguen el formato de este dataset.
- Pipeline de OCR histórico en investigación: sirve como componente especializado de un sistema de transcripción mayor, donde el preprocesado (recorte de líneas, estirado de contraste) alimenta al CRNN y la salida CTC se postprocesa.
- Evaluación de técnicas de adaptación de dominio: al estar afinado sobre 136 líneas reales de 6 páginas, es un caso de estudio para medir el efecto del finetuning y la aumentación en HTR con pocos datos.
- Reproducción de experimentos: la semilla 44, el log de entrenamiento y `results.json` permiten reproducir y auditar la configuración experimental.
- Generación de transcripciones preliminares para revisión humana: con CER 0.1447 y WER 0.4661 en desarrollo, la salida puede servir como borrador asistido en flujos de corrección manual.
- Docencia y prototipado en HTR: por su tamaño (5,3 millones de parámetros) y pesos safetensors, es adecuado para demostraciones de OCR con CTC en entornos académicos.
- Integración en visores de archivo con búsqueda de texto: las predicciones (`dev_predictions.tsv`) pueden indexarse para búsqueda sobre documentos transcritos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0.1447 |
| WER (dev) | 0.4661 |
| Páginas de desarrollo | 3 |
| Líneas de desarrollo | 108 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, el peso en FP32 ronda los 21 MB, muy por debajo de cualquier GPU consumer actual.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (no se documentan pruebas en A100, H100 o RTX 4090).
- Cabe en GPU consumer: sí, por el tamaño de los pesos; no hay confirmación oficial.
- Opciones de despliegue: no disponible; los pesos están en safetensors, por lo que se requiere el código del autor para cargar el modelo (no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k6p-seed44 | CRNN + CTC (HTR) | 5.329.926 | no disponible | CER 0.1447 / WER 0.4661 (dev) | cc-by-nc-sa-4.0 | Hugging Face (cyttic) |
| exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k | CRNN + CTC (HTR) | no disponible | no disponible | no disponible | no disponible | Hugging Face (cyttic), checkpoint base |
| Otros modelos HTR para Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; relevante si se integra en productos.
- Especialización estrecha: entrenado sobre 136 líneas reales de 6 páginas de Pinkas; el rendimiento fuera de ese dominio (otros manuscritos, tipografías, idiomas) no está documentado.
- Errores de reconocimiento: CER 0.1447 y WER 0.4661 en desarrollo implican una tasa sustancial de errores, especialmente a nivel de palabra, por lo que la salida requiere revisión humana.
- Sesgo de dominio y de preprocesado: los resultados se midieron con contraste estirado y decodificación greedy; otras condiciones pueden degradar el rendimiento.
- Riesgo de alucinación de caracteres: los modelos CTC pueden producir salidas plausibles pero incorrectas en zonas de baja legibilidad; no hay métricas de calibración.
- Idiomas no declarados en los metadatos del Hub; no se garantiza cobertura multilingüe.
- Repositorio con 0 descargas y 0 likes; tamaño del repo 0.0 GB según el Hub, aunque se listan archivos `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento.
- No hay pipeline declarado ni documentación de integración; el despliegue depende del código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la información disponible.
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
