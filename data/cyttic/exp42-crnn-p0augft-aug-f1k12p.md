# cyttic/exp42-crnn-p0augft-aug-f1k12p

## Resumen

exp42-crnn-p0augft-aug-f1k12p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, desarrollado por el autor cyttic dentro de su serie experimental "exp42" sobre el corpus Pinkas. El modelo realiza un ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ha entrenado con 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas, incorporando aumentación de datos en tiempo de entrenamiento.

El problema que aborda es la transcripción automática de texto manuscrito histórico, en concreto el corpus Pinkas (registros comunitarios judíos históricos), un dominio con escritura manuscrita compleja y escasez de datos anotados. Con 5.329.926 parámetros totales, es un modelo compacto orientado a lectura de líneas de texto, no a generación libre, y su relevancia radica en demostrar la viabilidad de ajustar lectores CTC sobre conjuntos pequeños de líneas reales con aumentación geométrica.

No se dispone de información sobre arquitectura detallada más allá de la denominación CRNN-CTC, ni sobre longitud de contexto, idiomas o cuantizaciones publicadas. Los resultados reportados por el autor en las páginas de desarrollo son CER 0,1147 y WER 0,3894 sobre 108 líneas de 3 páginas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (según model card) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN (convolucional + recurrente) con pérdida CTC, especializado en transcripción de líneas de manuscrito. Se trata de un ajuste fino desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42, sobre 374 líneas reales del corpus Pinkas distribuidas en 12 páginas adaptadas. El entrenamiento incorpora aumentación de datos implementada en `exp42_pinkas/pinkas_augment.py`, incluyendo una rotación A1 con partición fold 1. Las páginas retenidas para evaluación son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1.

El conjunto de datos proviene de *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo CTC de OCR). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción OCR) sobre el dominio Pinkas.
- Decodificación CTC codiciosa (greedy) según los resultados reportados.
- Ajuste específico a escritura manuscrita histórica con aumentación geométrica (rotación).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Transcripción de archivos históricos: el modelo puede procesar líneas de manuscrito del corpus Pinkas para generar transcripciones automáticas que ayuden a digitalizar registros comunitarios históricos, aprovechando su ajuste específico al dominio.
- Investigación en humanidades digitales: permite a investigadores obtener borradores de transcripción sobre los que aplicar corrección humana, reduciendo el esfuerzo manual en corpus con escritura compleja.
- Evaluación de pipelines de OCR histórico: sirve como componente de referencia para comparar estrategias de aumentación y ajuste fino en lectores CRNN-CTC sobre conjuntos pequeños de líneas reales.
- Prototipado de lectores CTC: al ser un modelo compacto (5,3 M de parámetros), es adecuado para experimentar con arquitecturas CRNN en entornos con recursos limitados.
- Corrección asistida de transcripciones: integrado en una herramienta de revisión, puede generar hipótesis iniciales que el experto valide, dado su CER de 0,1147 en desarrollo.
- Docencia y reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir y auditar el experimento en cursos o talleres de aprendizaje automático aplicado a documentos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,1147 |
| WER (dev) | 0,3894 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN-CTC, requeriría un runtime propio (PyTorch u ONNX) para servir inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (lectores CRNN-CTC para manuscrito histórico) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 374 líneas de 12 páginas del corpus Pinkas; su generalización a otros manuscritos o dominios no está documentada.
- Riesgo de alucinación y errores de transcripción: el WER de 0,3894 en desarrollo indica que aproximadamente una de cada tres palabras puede contener errores, por lo que no es apto para transcripción sin revisión humana.
- Idiomas y cobertura: no se especifican los idiomas soportados; el corpus Pinkas condiciona fuertemente el vocabulario y los estilos de escritura.
- Licencia MIT: permite uso comercial, pero el dataset subyacente (Pinkas, CC-BY-4.0) impone obligaciones de atribución que deben respetarse.
- Sin información sobre sesgos: no se documentan análisis de sesgo ni evaluación fuera del conjunto de desarrollo.
- Modelo experimental: forma parte de una serie de experimentos (exp42) con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento.
- No apto para tareas de generación de texto, razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3235626 (referencia citada en la model card; no se proporciona URL directa en la información disponible)
