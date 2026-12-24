# cyttic/exp42-crnn-p3augft-aug-f0k12p

## Resumen
`cyttic/exp42-crnn-p3augft-aug-f0k12p` es el resultado de un experimento de reconocimiento óptico de caracteres manuscritos (HTR, Handwritten Text Recognition) denominado Pinkas pilot (exp42), ejecutado con la semilla 42. Desarrollado por el usuario de Hugging Face `cyttic`, el modelo es un lector CRNN con función de pérdida CTC, afinado a partir de un punto de control previo (`exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`) sobre 428 líneas reales del corpus Pinkas.

El modelo resuelve la transcripción de líneas manuscritas del Pinkas Dataset, un conjunto histórico de libros de la comunidad judía de la Edad Moderna. No es un modelo de lenguaje generativo, sino un lector especializado en texto manuscrito hebreo, con una ventana de contexto implícita en la arquitectura CRNN y un entrenamiento acompañado de aumentación de datos (rotación, contraste, etc.) implementada en `exp42_pinkas/pinkas_augment.py`.

Su relevancia reside en su carácter experimental y especializado: es un modelo muy pequeño (5,3 millones de parámetros) con una licencia no comercial y una métrica de error publicada en páginas de desarrollo (CER 0,0920; WER 0,3247), útil como referencia para tareas de HTR en corpus históricos concretos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en safetensors, sin cuantizaciones publicadas |
| Idiomas soportados | no disponible; orientado a texto manuscrito hebreo del corpus Pinkas |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un lector CRNN con CTC para líneas manuscritas, en la línea de los sistemas clásicos de transcripción de texto manuscrito. Se inicializó desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` y se afinó con 428 líneas reales del Pinkas Dataset, procedentes de 12 páginas de adaptación, con semilla 42.

El entrenamiento incluyó aumentación de datos (archivo `exp42_pinkas/pinkas_augment.py`), un pliegue de rotación (A1 rotation fold 0) y páginas reservadas para evaluación: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Los datos originales proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No consta información sobre RLHF, DPO ni otro tipo de alineación.

## Capacidades
- Reconocimiento de líneas de texto manuscrito (transcripción a nivel de línea) mediante CTC.
- Especialización en el dominio del corpus Pinkas (documentos históricos hebreos).
- Tolerancia a variaciones de contraste y rotación gracias a la aumentación de entrenamiento.
- No dispone de capacidades generativas de texto libre, razonamiento, matemáticas ni código.
- No consta soporte de tool calling, function calling ni agentes.
- Capacidades multilingües no confirmadas en la documentación(idiomas no disponibles).
- No hay modo de razonamiento (thinking) ni capacidades de visión o audio más allá de la lectura de imágenes por OCR.

## Casos de uso
- Transcripción de líneas manuscritas del corpus Pinkas: el modelo toma recortes de línea y produce la secuencia de caracteres mediante CTC, con un CER del 0,0920 en el conjunto de desarrollo indicado por el autor.
- Investigación académica en HTR histórico: sirve como punto de comparación para experimentos de transcripción de manuscritos hebreos de la Edad Moderna, dado que el checkpoint documenta semilla, páginas reservadas y métricas reproducibles.
- Pipelines de digitalización de archivos: puede integrarse como componente de reconocimiento de línea dentro de un flujo de segmentación + transcripción para fondos documentales históricos.
- Evaluación de estrategias de aumentación de datos: el experimento aísla el efecto del entrenamiento con aumentación (`pinkas_augment.py`) sobre un modelo base concreto.
- Estudio de rendimiento por página: los archivos `dev_predictions.tsv` y `results.json` permiten analizar errores por página y comparar el impacto de las páginas reservadas.
- Prototipado de sistemas de bajo coste: con 5,3 millones de parámetros, el modelo puede ejecutarse en entornos de pocos recursos para pruebas exploratorias de OCR especializado.

## Benchmarks y rendimiento
El autor reporta métricas en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy):

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | 108 | 0,0920 | 0,3247 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se ofrecen cifras comparativas con otros modelos en la documentación.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la documentación; por el tamaño (5,3 M de parámetros), la huella es muy reducida y cabe ampliamente en CPU o GPU de gama baja, aunque el dato no está cuantificado por el autor.
- GPUs recomendadas: no disponibles; el tamaño del checkpoint permite ejecución en cualquier GPU consumer actual.
- Cabe en GPU consumer: sí, según el recuento de parámetros (5,3 M), aunque el autor no publica una tabla de requisitos.
- Opciones de despliegue: no disponibles explícitamente; los pesos están en safetensors, lo que permite cargarlos con frameworks estándar. No hay conversiones publicadas a GGUF ni integración con Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La documentación no incluye comparativas con otros modelos de HTR del corpus Pinkas u otros sistemas CRNN-CTC, ni datos de rendimiento de alternativas.

## Limitaciones y advertencias
- Es un modelo experimental de investigación (experimento «exp42») y no un producto con soporte o garantías de mantenimiento.
- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial y exige atribución y compartir igual. No es apta para producción comercial sin revisión legal.
- El conjunto de desarrollo es muy pequeño (108 líneas en 3 páginas), lo que hace que las cifras de CER y WER tengan una varianza elevada.
- El WER (0,3247) es notablemente alto, lo que indica un número considerable de errores a nivel de palabra; el uso en digitalización en producción requeriría corrección posterior.
- No hay datos de sesgo ni de robustez fuera del dominio Pinkas; el modelo está ajustado a un corpus concreto y es probable que generalice mal a otros manuscritos o idiomas.
- Idiomas soportados no confirmados formalmente en los metadatos (campo de idiomas no disponible); la model card apunta al texto hebreo del Pinkas.
- No hay información sobre el pipeline declarado en el Hub ni sobre cuantizaciones, lo que puede complicar su integración con herramientas estándar de inferencia.
- Los archivos de resultados (`results.json`, `dev_predictions.tsv`) no están descritos con detalle en la model card, por lo que la reproducibilidad depende de revisar el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p
- Checkpoint base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` (referenciado en la model card, sin URL directa)
- Dataset original: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), sin URL directa en la model card
