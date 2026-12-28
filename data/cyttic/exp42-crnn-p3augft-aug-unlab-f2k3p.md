# cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-unlab-f2k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR de línea de texto) desarrollado por cyttic como parte del plan de experimentos "Pinkas pilot" (exp42). Consiste en un lector basado en CRNN con decodificación CTC, afinado sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k` con semilla 42 y entrenado sobre 83 líneas reales del dataset Pinkas.

Con 5.329.926 parámetros de pesos totales y un repositorio de una descripción de tamaño nulo (0.0 GB en metadatos), se trata de un modelo muy pequeño orientado específicamente a manuscritos históricos en hebreo (textos pinkas, libros de registro de comunidades judías). Emplea aumentación de datos en tiempo de entrenamiento (rotación A1, fold 2) y reporta un CER de 0.1436 y un WER de 0.4724 sobre un conjunto de desarrollo de 3 páginas (108 líneas), evaluado con decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de linea, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (entrenado sobre texto manuscrito del dataset Pinkas, presumiblemente hebreo, sin datos oficiales) |
| Licencia | MIT |
| Formato de pesos | safetensors (copia única; incluye results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC clásica, sin mecanismo de atención ni Transformer. Es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k`, con semilla 42, sobre 83 líneas reales extraídas de 3 páginas de adaptación del dataset Pinkas. Durante el entrenamiento se activó aumentación de datos mediante `exp42_pinkas/pinkas_augment.py`, concretamente rotación A1 en el fold 2.

Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), con páginas retenidas como held-out: Pinkas Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se indican número de tokens de entrenamiento ni técnicas como RLHF o DPO, propias de modelos de lenguaje y no aplicables a este tipo.

## Capacidades

- Reconocimiento de texto manuscrito a partir de imágenes de líneas (OCR de línea), mediante CRNN + CTC.
- Especialización en manuscritos históricos del dataset Pinkas (registros comunitarios).
- Robustez parcial frente a variaciones mediante aumentación con rotación A1.
- Salida de transcripción alineada por CTC (sin espacios forzados por palabra).
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multietapa.
- No hay capacidades multilingües documentadas ni modo "thinking" (etiquetas think ausentes en la model card).
- No incluye visión general, audio ni generación de texto libre fuera del reconocimiento de imagen a transcripción.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de libros de registro (pinkas) para proyectos de humanidades digitales, aprovechando el ajuste específico sobre ese corpus.
- Indexación de archivos comunitarios: generación de transcripciones preliminares que luego revisa un paleógrafo, reduciendo el tiempo de catalogación manual.
- Búsqueda por contenido en fondos archivísticos: transcripción rápida para habilitar búsquedas textuales sobre documentos previamente solo escaneados.
- Preanotación para entrenamiento de modelos mayores: las transcripciones del modelo pueden servir como etiquetas iniciales para curar datasets más grandes.
- Investigación en reconocimiento de escritura histórica: referencia reproducible para comparar el efecto de aumentación A1 y de ajuste fino con 83 líneas.
- Control de calidad en pipelines de OCR: segunda opinión o verificación cruzada frente a motores OCR genéricos sobre el subconjunto Pinkas.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de desarrollo reportadas por el autor, con decodificación greedy sobre 3 páginas (108 líneas) y contraste estirado:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas) | 0.1436 |
| WER | Dev (3 paginas, 108 lineas) | 0.4724 |

No hay comparación publicada con otros modelos en la información disponible.

## Requisitos de hardware

- Con ~5,3 millones de parámetros, la inferencia es extremadamente ligera: cabe en CPU y en cualquier GPU de consumo.
- VRAM estimada para inferencia: por debajo de 1 GB, tanto en FP32 como en FP16 (peso de los pesos en el orden de decenas de MB; no se detalla tamaño exacto en la model card).
- GPU recomendadas: no se requieren; tarjetas como RTX 3060, 4070 o superiores son más que suficientes y, en la práctica, se puede ejecutar en CPU.
- Despliegue: puede servirse con PyTorch/safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica, no es un LLM).
- Latencia y throughput estimados: no disponibles (no se han publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| exp42-crnn-p3augft-aug-unlab-f2k3p | 5,33M | no aplica (OCR de linea) | MIT | Publicado en Hugging Face |
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k | no disponible | no aplica | no disponible | Checkpoint previo citado por el autor |
| TrOCR / modelos OCR genericos | no disponibles en esta ficha | no aplica | no disponible | Alternativas de referencia, sin datos aqui |

No se dispone de comparativas numéricas publicadas entre este modelo y las alternativas.

## Limitaciones y advertencias

- Entrenado sobre muy pocas líneas (83 reales) y 3 páginas de adaptación; riesgo alto de sobreajuste y de generalización pobre fuera del dominio Pinkas.
- CER de 0.1436 y WER de 0.4724 sobre dev indican errores de transcripción considerables para uso sin revisión humana.
- No hay información sobre sesgos lingüísticos ni sobre el alfabeto exacto cubierto (presumiblemente hebreo cursivo histórico, no confirmado en la model card).
- Licencia MIT en el modelo, pero los datos Pinkas tienen CC-BY-4.0: cualquier producto derivado debe respetar las condiciones de atribución del dataset.
- El repositorio se muestra con tamaño 0.0 GB en metadatos y cero descargas; el autor no documenta verificación externa ni evaluación independiente.
- No se han listado cuantizaciones, y no hay garantía de compatibilidad con frameworks de inferencia de propósito general.
- El modelo es un componente OCR puntual: no maneja contexto de texto ni instrucciones, y no debe usarse como generador o asistente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p
- Checkpoint previo: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada (citado en la model card sin URL directa)
