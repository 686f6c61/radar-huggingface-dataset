# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42

## Resumen
`cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HWR/OCR de líneas) desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC como cabecera de decodificación, formada por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas al estilo PyLaia. Resuelve la transcripción de líneas de texto manuscrito a nivel de carácter y palabra.

El modelo se ha entrenado sobre el conjunto de datos `cyttic/hhd-optionb-split`, una partición del corpus HHD (colección de documentos históricos manuscritos). Con un total de aproximadamente 5,33 millones de parámetros, es un modelo compacto orientado a la transcripción línea a línea, no a la generación de texto libre. Los resultados publicados en la model card reportan un CER de 0,0657 y un WER de 0,2879 sobre 955 líneas de test evaluadas con decodificación greedy y entrada con contraste estirado.

Es relevante por su carácter específico y experimental: combina entrenamiento en dos fases (pretrain con el 80% de los escritores del conjunto y ajuste posterior sobre las 4821 líneas completas), aumentación de datos específica para documentos históricos y una inicialización desde el modelo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN + CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus HHD incluye documentos históricos manuscritos, probablemente europeos, pero no se declara) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue el diseño clásico de reconocimiento de líneas manuscritas de PyLaia: una pila de 5 bloques convolucionales que extraen características locales de la imagen de la línea, seguida de una capa Bidirectional LSTM de 3 capas que modela dependencias secuenciales en ambas direcciones, y una cabecera CTC para alinear la predicción con la secuencia objetivo sin necesidad de segmentación explícita de caracteres. El modelo se entrenó en dos fases: fase 1 con el 80% de los escritores del conjunto de entrenamiento (mejor época: 78, evaluada sobre el 20% restante de escritores), y fase 2 con 78 épocas adicionales sobre las 4821 líneas completas de entrenamiento. La inicialización proviene del modelo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`.

El entrenamiento incluye aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), y la evaluación se realiza con decodificación greedy sobre entradas aplicadas con contraste estirado. El conjunto utiliza la división `cyttic/hhd-optionb-split`. Los archivos incluidos en el repositorio son `model.safetensors`, `results.json`, `test_predictions.tsv` y registros de entrenamiento.

## Capacidades
- Reconocimiento óptico de escritura manuscrita a nivel de línea (transcripción de imágenes a texto).
- Alineación automática mediante CTC, sin necesidad de segmentación previa de palabras o caracteres.
- Modelado bidireccional del contexto dentro de la línea gracias a la BiLSTM.
- Entrenado sobre documentos históricos manuscritos (corpus HHD).
- Aumentación de datos orientada a robustez frente a variaciones de estilo de escritura (habilitada durante el entrenamiento).
- No se declaran capacidades de tool calling, agentes, visión general, audio ni generación de texto libre.

## Casos de uso
- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de documentos de archivo, usando el modelo sobre recortes por línea generados por un sistema de detección previo. Su entrenamiento sobre HHD lo hace adecuado para manuscritos de estilo similar.
- Proyectos de humanidades digitales: generación de transcripciones iniciales que luego se corrigen manualmente, reduciendo el esfuerzo de transcripción con un CER de ~6,6%.
- Investigación en OCR de manuscritos: línea base para comparar metodologías (por ejemplo, técnicas de aumentación, inicialización mediante modelos LLM generadores como sugiere el nombre del checkpoint base).
- Pipeline de verificación documental: extracción de texto para indexación y búsqueda en colecciones de imágenes de documentos.
- Estudio de errores de reconocimiento: los archivos `test_predictions.tsv` y los logs incluidos en el repositorio permiten analizar patrones de error y ajustar el modelo o el preprocesado.
- Prototipado académico: modelo ligero (5,33M de parámetros) adecuado para experimentos rápidos en entornos con recursos limitados.

## Benchmarks y rendimiento
Los únicos datos publicados en la model card son los resultados sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0657 |
| WER | 0,2879 |
| Lineas de test | 955 |
| Decodificacion | greedy |
| Preprocesado | contraste estirado |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo es de OCR/HWR y no un modelo de lenguaje general. No se dispone de comparativas publicadas frente a otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente, pero con 5,33 millones de parámetros el peso en fp32 ocupa ~21 MB, por lo que cabe en cualquier GPU consumer (incluso integrada) y en CPU.
- GPU recomendadas: cualquier GPU moderna es sobrada; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en todas las actuales (por ejemplo, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: al ser un modelo de visión personalizado (CRNN+CTC estilo PyLaia), no utiliza formatos estándar como GGUF o llm.cpp. El despliegue requiere código compatible con el framework de entrenamiento usado (probablemente PyTorch y PyLaia). No se declara soporte de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño reducido del modelo se espera baja latencia en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el modelo es del mismo orden de tamaño que los sistemas CRNN+CTC clásicos para OCR de líneas manuscritas, pero no se han publicado métricas comparables en la fuente.

| Modelo | Parametros | Contexto | CER (HHD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42 | 5,33M | no disponible | 0,0657 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos explícitos; el modelo está entrenado sobre el corpus HHD, por lo que su rendimiento se degradará ante manuscritos con estilos, caligrafías o idiomas no representados en dicho corpus.
- Riesgo de alucinación: al ser un modelo CTC, no genera texto libre, pero puede producir transcripciones incorrectas con alta confianza; el WER de 0,2879 indica errores frecuentes a nivel de palabra.
- Limitaciones de contexto o idioma: no se declaran los idiomas soportados; el alcance se limita al dominio de documentos históricos manuscritos del corpus HHD.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir-igual; no es adecuada para productos comerciales sin permiso adicional.
- Caveats para producción: resultados evaluados con un preprocesado específico (contraste estirado) y decodificación greedy; cualquier cambio de pipeline puede afectar al rendimiento. El repositorio indica un tamaño de 0,0 GB en metadatos del Hub, lo que conviene verificar antes de descargar. El modelo tiene 0 descargas y 0 likes, por lo que no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42
- Conjunto de datos de división: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado como `cyttic/hhd-optionb-split`)
- Modelo inicial: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k (referenciado como `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
