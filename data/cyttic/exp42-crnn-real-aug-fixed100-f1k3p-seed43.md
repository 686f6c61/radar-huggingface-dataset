# cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f1k3p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) publicado por el usuario cyttic en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, entrenado desde cero (finetune from scratch) sobre líneas reales del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). El identificador indica que corresponde al experimento "exp42" del piloto Pinkas, con semilla 43, 100 épocas fijas y aumento de datos activado.

El modelo resuelve la transcripción de líneas de texto manuscrito histórico (manuscritos Pinkas, libros de registro de comunidades judías) a secuencia de caracteres. Es relevante como artefacto de investigación reproducible: incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar el experimento. Con 5.329.926 parámetros en pesos, es un modelo pequeño orientado a un corpus muy específico (83 líneas reales de 3 páginas de adaptación) y no a un uso generalista.

Los resultados del autor en las páginas de desarrollo son modestos: CER 0,4220 y WER 0,9114 sobre 3 páginas (108 líneas) con estirado de contraste y decodificación greedy. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (corpus: lineas manuscritas del Pinkas Dataset) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN con salida CTC para transcripción de secuencias de imagen a texto: capas convolucionales para extraer características visuales de la línea manuscrita seguidas de capas recurrentes que modelan la secuencia, y una cabeza CTC que emite caracteres sin necesidad de segmentación previa. El modelo se entrenó desde cero (no es un finetune de un checkpoint previo) con semilla 43.

Datos de entrenamiento: 83 líneas reales del *Pinkas Dataset* correspondientes a 3 páginas de adaptación, con aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, "A1 rotation fold 1"). El calendario de entrenamiento es fijo a 100 épocas y se conserva el modelo final; no se realizó selección de checkpoint en las páginas de desarrollo ("the dev pages chose nothing"). Las páginas mantenidas fuera del entrenamiento son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. No se documentan número de tokens, composición completa del dataset, RLHF ni DPO (no aplica en OCR).

## Capacidades

- Transcripción de líneas de texto manuscrito histórico (OCR/HWR) mediante decodificación CTC.
- Reconocimiento sobre imágenes preprocesadas con estirado de contraste (condición reportada en la evaluación de desarrollo).
- Evaluación reproducible con artefactos incluidos: `results.json` (métricas), `dev_predictions.tsv` (predicciones de desarrollo) y el log de entrenamiento.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni multimodalidad más allá de la entrada de imagen de línea.
- Capacidad multilingüe: no disponible; el entrenamiento se limita a las líneas del corpus Pinkas.

## Casos de uso

- Digitalización de libros de registro comunitarios (Pinkas): transcribir automáticamente líneas manuscritas escaneadas a texto plano para indexación posterior, aprovechando el entrenamiento específico sobre este corpus.
- Investigación en HWR histórico: servir como punto de partida reproducible (semilla, aumento y calendario fijos, artefactos completos) para estudiar el efecto del aumento de datos y de la rotación en el rendimiento de CRNN+CTC.
- Línea base en pruebas comparativas: utilizar el CER/WER reportado (0,4220 / 0,9114) como referencia para comparar nuevas arquitecturas sobre las mismas páginas de desarrollo.
- Procesamiento en entornos con recursos muy limitados: con 5,3 millones de parámetros puede ejecutarse en CPU o en GPU de consumidor para prototipos de transcripción de líneas a baja escala.
- Análisis de errores cualitativo: el archivo `dev_predictions.tsv` permite examinar confusiones de caracteres y palabras en las páginas retenidas para guiar mejoras de preprocesado.
- Herramienta auxiliar de anotación: generar transripciones preliminares que un humano revisa y corrige (human-in-the-loop), dado el WER elevado.

## Benchmarks y rendimiento

Únicos datos publicados por el autor en la model card (páginas de desarrollo: 3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,4220 |
| WER (dev) | 0,9114 |
| Lineas de entrenamiento | 83 (3 paginas de adaptacion) |
| Epocas | 100 (calendario fijo) |
| Semilla | 43 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 5.329.926 parámetros en precisión de 32 bits el peso ronda los 21 MB, almacenable en cualquier GPU de consumidor e incluso en CPU.
- GPU recomendadas: no especificadas; cualquier GPU de consumidor (RTX 3060, RTX 4090) es más que suficiente por tamaño.
- Cabe en GPU de consumidor: sí, por el reducido tamaño del modelo (sin datos de latencia concretos).
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN CTC; sería necesaria una integración con PyTorch/ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k3p-seed43 | 5,3 M | no aplicable (OCR) | CER 0,4220 / WER 0,9114 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos OCR manuscrito genericos (p. ej. TrOCR, modelos OCR de Kraken) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Rendimiento bajo en la propia evaluación del autor: WER de 0,9114 y CER de 0,4220 en desarrollo, insuficiente para transcripción automática sin revisión humana.
- Entrenamiento con solo 83 líneas de 3 páginas de adaptación: alta probabilidad de sobreajuste al estilo de escriba y de las páginas concretas; no se ha evaluado generalización fuera del corpus Pinkas.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; además obliga a atribución.
- Sesgos: dependientes del corpus (un único tipo de documento histórico); no se documentan análisis de sesgo.
- Riesgo de alucinación: en OCR/CTC se manifiesta como sustituciones, inserciones y omisiones de caracteres no detectables sin referencia.
- No se documenta el conjunto de caracteres, el preprocesado exacto de inferencia ni la longitud máxima de secuencia; la evaluación usa estirado de contraste y decodificación greedy, lo que condiciona la reproducibilidad fuera de ese pipeline.
- Sin información sobre cuantización ni formatos de despliegue; solo se publican pesos en safetensors.
- Idiomas soportados no disponibles; no asumir cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
