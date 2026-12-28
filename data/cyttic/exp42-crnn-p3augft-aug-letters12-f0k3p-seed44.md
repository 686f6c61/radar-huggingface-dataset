# cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-letters12-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) histórico basado en una red convolucional recurrente (CRNN) con capa de pérdida CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (finetune) sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, entrenado con 108 líneas reales del corpus manuscrito Pinkas distribuidas en tres páginas de adaptación y con aumento de datos activado.

El modelo pertenece a la familia de pilotos de investigación `exp42` orientados a la lectura automática de manuscritos históricos hebreos del dataset Pinkas. Con 5.329.926 parámetros y pesos en formato `safetensors` bajo licencia MIT, su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un componente especializado de transcripción de líneas manuscritas que reporta un CER de 0,1276 y un WER de 0,4403 sobre el conjunto de desarrollo (tres páginas, 108 líneas, con estiramiento de contraste y decodificación voraz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito histórico hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, es decir, una red neuronal convolucional que extrae características de la imagen de la línea manuscrita seguida de capas recurrentes y una pérdida CTC para alinear secuencias sin segmentación previa a nivel de carácter. El modelo es un ajuste fino del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` con semilla 44, entrenado sobre 108 líneas reales del corpus Pinkas procedentes de tres páginas de adaptación.

El entrenamiento empleó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación A1 y pliegue (*fold*) 0. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo consta de tres páginas y 108 líneas, evaluadas con estiramiento de contraste y decodificación voraz (*greedy*). Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante transcripción secuencia a secuencia con CTC.
- Entrada de imagen de línea y salida de secuencia de caracteres sin segmentación explícita previa.
- Lectura de manuscrito histórico hebreo del dominio Pinkas, con páginas de adaptación específicas.
- Aumento de datos aplicado durante el entrenamiento (rotación A1), lo que aporta cierta robustez a variaciones de orientación.
- Decodificación voraz (*greedy*) validada en evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está especializado en un único dominio manuscrito.

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo transcribe líneas del corpus Pinkas, útil para proyectos de preservación documental que necesitan texto plano a partir de imágenes de página.
- Creación de conjuntos de entrenamiento a gran escala: al ser un checkpoint ajustado con aumento de datos, puede usarse para preetiquetar líneas manuscritas que luego se revisan manualmente.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla 44, pliegue 0) para comparar estrategias de aumento y ajuste fino en manuscritos hebreos.
- Evaluación de pipelines de reconocimiento de escritura: sus métricas de desarrollo (CER 0,1276, WER 0,4403) permiten monitorizar mejoras frente a checkpoints anteriores de la familia `exp42`.
- Extracción de entidades en documentos históricos: combinado con un postprocesado léxico, las transcripciones pueden alimentar búsquedas de nombres o fechas en registros comunitarios.
- Integración en visores de archivo: como componente de transcripción línea a línea dentro de una herramienta de consulta de manuscritos digitalizados, siempre con corrección humana posterior.
- Prototipado académico de bajo coste: con 5,3 millones de parámetros, puede ejecutarse en CPU para experimentos de OCR sin infraestructura de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.1276 | Dev: 3 paginas, 108 lineas, contraste estirado |
| WER (greedy) | 0.4403 | Dev: 3 paginas, 108 lineas, contraste estirado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (5,3 millones de parametros, menos de 25 MB en FP32); no disponible un valor medido.
- GPU recomendadas: no disponible; por su tamano, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sería sobrada, e incluso es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: no disponible de forma explícita; al usar `safetensors` y una CRNN personalizada, requeriría cargar el checkpoint con el código de entrenamiento del autor, no con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER reportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p-seed44 | 5.329.926 | no disponible | CER 0.1276 / WER 0.4403 (dev Pinkas) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos OCR de la familia exp42 | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para una comparativa con modelos OCR fuera del repositorio del autor.

## Limitaciones y advertencias

- Modelo muy especializado: solo está ajustado sobre filas manuscritas del corpus Pinkas; no debe esperarse buen rendimiento en otros dominios, idiomas o tipografías.
- Sesgos potenciales derivados de un conjunto de entrenamiento muy pequeño (108 líneas reales en tres páginas de adaptación).
- Riesgo alto de sobreajuste a las páginas de adaptación y a la semilla 44; no se han publicado métricas sobre otros conjuntos externos.
- El WER de 0,4403 es elevado, por lo que las transcripciones requieren revisión humana en usos de producción.
- La evaluación usa estiramiento de contraste y decodificación voraz; el rendimiento puede variar con preprocesados distintos.
- Longitud de contexto de texto y contratos de entrada/salida no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero los datos de origen (Pinkas Dataset) están bajo CC-BY-4.0 y exigen atribución a Rabaev, Kurar Barakat y El-Sana.
- Sin descargas ni likes en el Hub, el modelo no cuenta con validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019, CC-BY-4.0): referencia citada en la model card sin URL explícita; no disponible el enlace directo en la información proporcionada.
