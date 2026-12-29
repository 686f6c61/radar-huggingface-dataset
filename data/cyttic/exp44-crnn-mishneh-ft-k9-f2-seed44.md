# cyttic/exp44-crnn-mishneh-ft-k9-f2-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k9-f2-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) específico para hebreo sefardí del siglo XV. Lo publica el usuario `cyttic` como parte de la serie experimental `exp44`, que evalúa un método de entrenamiento con páginas no etiquetadas. El modelo es un lector CRNN (red convolucional recurrente) con capa CTC, afinado (*fine-tuning*) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k9-f2-seed44`, con semilla 44 y partición (*fold*) 2.

El dominio de aplicación es muy acotado: la transcripción automática de líneas del manuscrito *Mishneh Torah*, conservado en la British Library (Or. 10037, siglo XV, escritura sefardí). El entrenamiento utiliza 669 líneas transcritas procedentes de 9 páginas. Sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación voraz o *greedy*) el autor reporta CER 0.0308 y WER 0.1368.

Con 5,33 millones de parámetros es un modelo pequeño, pensado para investigación filológica e histórica más que para uso general. Su relevancia radica en demostrar el rendimiento de la metodología de *unlabelled-pages* en un dominio de bajos recursos, no en capacidades de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas individuales, no de secuencia larga) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | hebreo (manuscrito sefardí del siglo XV); no se declaran otros |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN clásico para HTR de líneas: extraye características con capas convolucionales, modela la secuencia con capas recurrentes y produce la salida mediante una cabeza CTC, que permite alinear secuencias de distinta longitud sin etiquetado a nivel de carácter. No es un transformer ni un modelo híbrido SSM; su ventana efectiva es la línea de imagen, no un contexto de texto.

El entrenamiento parte del checkpoint previo `cyttic/exp44-crnn-mishneh-pre-k9-f2-seed44` y aplica *fine-tuning* sobre 669 líneas transcritas de 9 páginas del manuscrito *Mishneh Torah* (British Library, Or. 10037), con semilla 44 en la partición 2. Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, CC BY-SA 4.0); las imágenes pertenecen al proyecto *Ktiv* de la British Library y la National Library of Israel. El autor no publica las imágenes de línea ni los conjuntos sintéticos usados en el entrenamiento, ni documenta el número total de tokens de imagen, la composición del dataset o si hubo técnicas de aumento adicionales. No se reporta RLHF ni DPO, algo esperable en un modelo de reconocimiento y no de generación.

## Capacidades

- Reconocimiento de texto manuscrito hebreo (escritura sefardí del siglo XV) a nivel de línea de imagen.
- Transcripción de secuencias de caracteres de longitud variable mediante decodificación CTC (voraz o *greedy* en la evaluación reportada).
- No tiene capacidades de generación de texto, razonamiento, código ni matemáticas: es un modelo de percepción.
- No soporta *tool calling* ni *function calling*.
- No está diseñado para agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del hebreo del corpus.
- No dispone de modo *thinking*, visión general ni audio: la única modalidad de entrada es imagen de línea de texto manuscrito.

## Casos de uso

- Transcripción de manuscritos hebreos sefardíes del siglo XV: el modelo convierte imágenes de líneas de la *Mishneh Torah* (Or. 10037) en texto, con CER 0.0308 en el conjunto de desarrollo, lo que permite acelerar la labor filológica sustituyendo transcripción manual.
- Asistencia en proyectos de humanidades digitales: integrar el modelo en un pipeline de HTR para procesar lotes de líneas segmentadas y generar transcripciones que el investigador corrige manualmente.
- Etiquetado de corpus históricos para entrenar modelos mayores: el output del CRNN puede servir como preetiquetado inicial sobre colecciones del proyecto *Ktiv*, reduciendo el coste de anotación.
- Búsqueda y alineación sobre fondos manuscritos: combinando el reconocimiento de líneas con un motor de búsqueda textual para localizar pasajes en obras hebreas digitalizadas.
- Evaluación comparativa de metodologías de HTR: este checkpoint forma parte de la serie `exp44`, de modo que se usa como punto de medida en experimentos de *unlabelled-pages* frente a supervisión clásica.
- Documentación filológica de variantes ortográficas: al operar a nivel de carácter con CTC, conserva detalles de la escritura que modelos linguísticamente normalizados podrían perder, útil para estudiar grafías sefardíes.
- Prototipado de HTR de bajo coste: con 5,3 millones de parámetros puede ejecutarse en hardware modesto para pruebas iniciales de segmentación y transcripción antes de desplegar modelos mayores.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor | Notas |
|---|---|---|---|
| Desarrollo (2 páginas, 152 líneas) | CER | 0.0308 | decodificación voraz (*greedy*) |
| Desarrollo (2 páginas, 152 líneas) | WER | 0.1368 | decodificación voraz (*greedy*) |

No se han publicado resultados de benchmarks comparativos con otros modelos HTR en la información disponible.

## Requisitos de hardware

- Con 5,33 millones de parámetros (unos 21 MB en fp32, del orden de 10 MB en fp16 y menos en int8), el modelo cabe holgadamente en cualquier GPU de consumo.
- VRAM estimada para inferencia: inferior a 1 GB, incluyendo el lote de imágenes de línea; no se detalla el tamaño de lote usado en la evaluación.
- GPU recomendadas: cualquier GPU de consumo (por ejemplo RTX 3060/4090) o incluso CPU; para procesar grandes lotes son preferibles GPUs de gama media o superior.
- Cabe en consumer GPU: sí, con amplio margen.
- Opciones de despliegue: exportación a los formatos habituales de PyTorch safetensors; no se documenta integración con vLLM, llama.cpp, Ollama o TGI, que son infraestructuras orientadas a modelos de lenguaje generativos y no se aplican a un CRNN CTC.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k9-f2-seed44 | 5,33 M | no disponible (línea de imagen) | CER 0.0308 / WER 0.1368 en desarrollo | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-k9-f2-seed44 | 5,33 M (checkpoint base) | no disponible | no disponible | MIT | Hugging Face (referencia del autor) |
| Otros modelos HTR de hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de referencia, por lo que la comparativa se limita al checkpoint previo de la misma serie. El autor tampoco aporta comparación con sistemas HTR comerciales o académicos.

## Limitaciones y advertencias

- Dominio extremadamente acotado: entrenado con 669 líneas de 9 páginas de un único manuscrito; no hay evidencia de generalización a otras obras, manos o épocas.
- Sesgo de script: especializado en escritura sefardí del siglo XV; el rendimiento en escritura hebrea ashkenazí, oriental o moderna no está documentado.
- Riesgo de alucinación estructural: como todo modelo CTC entrenado con pocos datos, puede producir sustituciones de caracteres plausibles; el WER de 0.1368 indica que aproximadamente uno de cada siete caracteres a nivel de palabra se transcribe mal en el conjunto de desarrollo.
- Evaluación muy pequeña: dos páginas y 152 líneas en decodificación voraz; no hay métricas con decodificación por haz (*beam*) ni con corrección de lengua.
- Restricciones de datos: el autor no publica imágenes de línea ni conjuntos sintéticos, lo que impide reproducir el entrenamiento.
- Licencia MIT para el modelo, pero las transcripciones de origen son de la HTR Winter School 2025 bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library y a la National Library of Israel; hay que revisar los términos de esas fuentes antes de redistribuir derivados o usos comerciales.
- El repositorio figura con 0 GB y 0 descargas: no hay evidencia de que los pesos estén disponibles o verificados.
- No adecuado para tareas de propósito general: sin generación, sin *tool calling*, sin capacidades lingüísticas más allá de la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f2-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto *Ktiv* (imágenes de la British Library / National Library of Israel): no se proporciona URL específica en la información disponible.
- Paper o blog del modelo: no disponible.
