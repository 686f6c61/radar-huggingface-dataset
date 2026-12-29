# cyttic/exp44-crnn-mishneh-ft-k9-f2-seed43

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k9-f2-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés) basado en una red neuronal recurrente convolucional (CRNN) con función de coste CTC, publicado por el autor cyttic. No es un modelo de lenguaje generativo: su tarea es transcribir imágenes de líneas manuscritas a texto, en concreto manuscrito hebreo sefardí de la *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV).

El modelo es un ajuste fino (*fine-tune*) del checkpoint `cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43`, entrenado con la semilla 43 sobre el *fold* 2 de un experimento (exp44) que evalúa un método de entrenamiento con páginas sin etiquetar. El conjunto de entrenamiento emplea 669 líneas transcritas procedentes de 9 páginas. Sobre 2 páginas de desarrollo (152 líneas, decodificación voraz) el autor reporta un CER de 0,0358 y un WER de 0,1602.

Su relevancia es acotada pero concreta: documenta un resultado reproducible de HTR para hebreo manuscrito histórico, un dominio con escasez de datos etiquetados, y libera los pesos bajo licencia MIT. Con 5.329.926 parámetros es un modelo muy pequeño, pensado para inferencia sobre recortes de línea, no para despliegue como LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con salida CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles en metadatos; el dominio de entrenamiento es hebreo manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificación CTC: las capas convolucionales extraen características de la imagen de la línea manuscrita, las capas recurrentes modelan la secuencia y la cabeza CTC permite entrenar sin alineamiento carácter a carácter entre imagen y transcripción. El identificador del experimento (`crnn-mishneh-ft-k9-f2-seed43`) indica que se trata de un ajuste fino sobre el checkpoint previo `exp44-crnn-mishneh-pre-k9-f2-seed43`, con semilla 43 y *fold* 2.

El entrenamiento utiliza 669 líneas transcritas de 9 páginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardí). Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo (coordinado por Bianca Plattner), publicadas en `HTR-School-Vienna/2025-hebrew` bajo CC BY-SA 4.0, y las imágenes proceden de la British Library y la National Library of Israel (proyecto Ktiv). El método exp44 se describe como un enfoque de entrenamiento con páginas sin etiquetar; no se detallan en la model card la composición exacta de los conjuntos sintéticos, el número de épocas, el optimizador ni si hubo aumentos de datos.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas, en escritura hebrea sefardí.
- Salida de transcripción en secuencia mediante decodificación CTC (el autor reporta resultados con decodificación voraz).
- Operación sobre recortes de línea, no sobre páginas completas ni sobre documentos con maquetación compleja.
- No dispone de generación de texto abierta, razonamiento, tool calling, function calling, agentes, visión general ni modo *thinking*.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a hebreo manuscrito de un único manuscrito.

## Casos de uso

- Transcripción de manuscritos hebreos históricos en proyectos de humanidades digitales: el modelo está ajustado a un códice sefardí del siglo XV y puede servir como línea base para transcribir líneas segmentadas de ese mismo fondo documental.
- Comparación metodológica de experimentos de HTR: al estar liberado con semilla y *fold* explícitos, sirve para reproducir y contrastar el método exp44 frente a otros entrenamientos con datos no etiquetados.
- Etiquetado asistido de líneas manuscritas: con un CER de 0,0358 en el conjunto de desarrollo (152 líneas), la transcripción puede usarse como preanotación para corrección humana.
- Investigación en modelos ligeros de OCR/HTR: con 5,3 millones de parámetros, es un punto de partida asequible para estudiar el efecto del ajuste fino y de la semilla en la variabilidad de resultados.
- Integración dentro de un pipeline de OCR histórico: combinado con un segmentador de líneas, puede transcribir lotes de recortes de línea ya segmentados antes de una fase de posprocesado y validación.
- Docencia y formación en HTR: el modelo y su model card documentan el flujo completo (transcripciones de la HTR Winter School 2025, datos Ktiv, métricas CER/WER) como ejemplo reproducible en cursos de humanidades digitales.

## Benchmarks y rendimiento

El único dato publicado por el autor en la model card es la evaluación sobre páginas de desarrollo del mismo manuscrito:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0358 | 2 páginas de desarrollo, 152 líneas, decodificación voraz |
| WER | 0,1602 | 2 páginas de desarrollo, 152 líneas, decodificación voraz |

No se han publicado resultados de benchmarks adicionales (MLU, HumanEval, GSM8K u otros) en la información disponible, y las métricas anteriores no son directamente comparables con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: con 5,33 millones de parámetros, los pesos en safetensors ocupan aproximadamente 21 MB en fp32 (unos 11 MB en fp16). La VRAM efectiva vendrá dominada por la caché de activaciones del codificador convolucional y por el tamaño del lote de líneas, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se documentan requisitos oficiales.
- Cabe en GPU de consumo (gama GTX/RTX, incluso portátiles), y previsiblemente también en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan en la model card; el formato safetensors exige un entorno de inferencia propio (PyTorch u ONNX) y no se publican exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para una CRNN CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-ft-k9-f2-seed43 | 5.329.926 | HTR hebreo (CRNN CTC) | no aplica | MIT | Hugging Face, sin descargas ni likes | CER 0,0358 / WER 0,1602 (dev, 2 páginas) |
| cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43 | no disponible | HTR hebreo (CRNN CTC) | no aplica | no disponible | checkpoint base citado por el autor | no disponible |
| Otros modelos HTR de hebreo | no disponible | HTR | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre alternativas comparables de HTR para hebreo manuscrito en la información proporcionada; la comparativa queda por tanto limitada al par de checkpoints del propio autor.

## Limitaciones y advertencias

- El entrenamiento se realizó sobre un único manuscrito (*Mishneh Torah*, Or. 10037) y 9 páginas (669 líneas), por lo que la generalización a otros codices, manos o estilos está sin demostrar.
- La evaluación se hizo con 2 páginas y 152 líneas de desarrollo, un conjunto muy reducido; las métricas (CER 0,0358, WER 0,1602) tienen alta incertidumbre.
- Las métricas corresponden a decodificación voraz; no se documentan resultados con búsqueda de haz u otras variantes.
- No se publican las imágenes ni los conjuntos sintéticos de entrenamiento en el repositorio, lo que dificulta la reproducción exacta del experimento.
- El modelo espera imágenes de línea ya segmentadas; errores de segmentación degradan la transcripción.
- Riesgo de alucinación: aunque no es un modelo generativo en el sentido habitual, una salida CTC puede emitir caracteres incorrectos en zonas de degradación o manchas; no hay puntuación de confianza documentada.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma más allá del dominio hebreo sefardí entrenado.
- La licencia de los pesos es MIT, pero las transcripciones de origen están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library y la National Library of Israel (proyecto Ktiv); cualquier uso debe atender a esas condiciones.
- Repositorio sin descargas ni likes y publicado el 2026-12-29; no hay evidencia de validación externa ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f2-seed43
- Checkpoint previo citado: `cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43` (no disponible URL directa en la información proporcionada)
- Transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes): no disponible URL directa en la información proporcionada
