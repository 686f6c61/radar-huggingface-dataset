# HarleyCooper/Substrate-Spinor-9.8M-HVAC

## Resumen

Substrate Spinor 9.8M · HVAC es un modelo experimental de predicción de bytes a nivel de byte (byte-level), de tipo causal y recurrente, con 9.802.784 parámetros. Lo desarrolla el autor HarleyCooper como parte de una rama de desarrollo del proyecto Substrate, y su implementación interpreta un borrador de "spinor loop transformer" de diciembre de 2026. No es un modelo conversacional ni de instrucciones: es un predictor de bytes entrenado sobre un corpus muy específico y pequeño.

El entrenamiento se realizó sobre texto OCR limpio de los capítulos 4 y 5 del manual de entrenamiento de la Armada estadounidense *Utilities Man 1 & C* de 1959, con 727 párrafos de entrenamiento y 80 de validación, excluyendo preguntas de test y clave de respuestas. El modelo se entrenó desde cero con un único seed, cuatro pasadas sobre 132.575 bytes, 260 pasos de AdamW, batch 4 y secuencia de 512 bytes en una NVIDIA H100 de 80 GB.

Su relevancia es fundamentalmente de investigación: explora arquitecturas recurrentes con bucle iterativo (loop) y lectura causal de bytes, con resultados medidos en bits por byte (bits per byte) y precisión de predicción del siguiente byte. No está destinado a uso en producción ni a tareas de razonamiento o generación de texto coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle iterativo (spinor loop), núcleo de 3 bloques de 384 de ancho entre preludio y coda independientes; parches de 4 bytes con lectura causal estricta de bytes |
| Parametros totales | 9.802.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 bytes (ventanas de 512 bytes; también evaluado a 64 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo byte-level, sin idiomas declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente con bucle iterativo: un núcleo de tres bloques de 384 de ancho se sitúa entre un preludio y una coda independientes. La entrada se procesa en parches de 4 bytes con una lectura causal estricta de bytes. En cada paso se muestrean entre 2 y 7 ciclos (loops) y se diferencia a través de los dos últimos, con un ancla viva posterior al preludio. El modelo coincide con el recuento E2 de Huginn (9.801.825 parámetros) y es una implementación independiente del borrador spinor de diciembre de 2026, con calibración de atención y parametrización de puente propias, AdamW en lugar de MP-2S, ventanas más cortas y datos distintos.

El entrenamiento usó una única semilla (42), cuatro pasadas sobre 132.575 bytes de entrenamiento (727 párrafos), 260 pasos de AdamW, batch 4 y secuencia de 512 bytes, en una H100 80 GB spot de Prime Intellect con PyTorch 2.8.0+cu128. Cada dominio parte de cero. El checkpoint final se evaluó una sola vez por profundidad, sin early stopping ni selección de modelo sobre datos de test. No se menciona RLHF ni DPO.

## Capacidades

- Predicción causal del siguiente byte a nivel de byte (byte-level), no de tokens.
- Procesamiento de fragmentos de hasta 512 bytes por ventana.
- Ejecución con número variable de ciclos (loops) por paso, con evaluación a 1, 3, 6 y 12 loops.
- Inferencia en CPU (el código de test corre en CPU; se verificó una repetición en Raspberry Pi con diferencia de 1,5e-07 bits por byte).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos de instrucciones.
- No tiene capacidades multilingües declaradas ni modo thinking, visión o audio.
- La salida puede ser UTF-8 inválida (es predicción de bytes, no de texto).

## Casos de uso

- Investigación en arquitecturas recurrentes con bucle: el modelo sirve para reproducir y comparar el comportamiento de un spinor loop transformer frente a implementaciones de referencia, midiendo bits por byte a distintas profundidades de bucle.
- Estudio de modelos byte-level: permite analizar cómo un predictor de bytes de ~9,8 M de parámetros modela texto OCR ruidoso sin tokenizador, útil para experimentos de tokenización alternativa.
- Benchmark de eficiencia en hardware modesto: al ejecutarse en CPU y en Raspberry Pi con diferencias mínimas (1,5e-07 bits por byte), es adecuado para validar reproducibilidad de inferencia en dispositivos de bajo consumo.
- Docencia y divulgación de transformers recurrentes: el código de ejemplo mínimo (carga de safetensors y una pasada con `loops=3`) facilita explicar el flujo de un modelo causal byte-level en un curso o taller.
- Pruebas de infraestructura de entrenamiento: el pipeline (fit script con carpeta `hvac`, dependencias torch, numpy y safetensors) sirve como caso de prueba para validar entornos de entrenamiento reproducibles con una sola semilla.
- Análisis de dominio histórico: puede usarse para estudiar la estructura estadística de texto técnico de 1959 (manual HVAC) y cómo un modelo pequeño captura patrones locales de bytes, siempre sin usar sus salidas para operar equipos.

## Benchmarks y rendimiento

Resultados en validación (predicción teacher-forced de bytes):

| Bytes por ventana × loops | Bits per byte ↓ | Precisión siguiente byte |
|---|---:|---:|
| 512x1 | 3.02160 | 41.29% |
| 512x3 | 2.99121 | 41.79% |
| 512x6 | 2.99188 | 41.89% |
| 512x12 | 2.99304 | 41.84% |
| 64x3 | 3.05091 | 40.61% |
| 64x6 | 3.05286 | 40.64% |

La repetición en CPU (Raspberry Pi) a 512 bytes y tres loops difirió en 1,5e-07 bits por byte respecto a la ejecución de referencia (ver `verified.json`). Son predicciones de bytes con teacher forcing; no hay datos de MMLU, HumanEval, GSM8K ni benchmarks de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,8 M de parámetros en safetensors, el peso ocupa del orden de decenas de MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en NVIDIA H100 80 GB, pero la inferencia de test corre en CPU.
- Cabe en GPU consumer: sí, por tamaño (9,8 M de parámetros), aunque no hay cifras publicadas de VRAM.
- Opciones de despliegue: carga directa con PyTorch y safetensors (`load_file("model.safetensors")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se reporta ejecución en CPU y en Raspberry Pi con coincidencia numérica, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Substrate Spinor 9.8M · HVAC | 9.802.784 | 512 bytes | Byte-level recurrente con bucle | no disponible | Hugging Face (repo del autor) |
| Referencia E2 Huginn (citada) | 9.801.825 | no disponible | Spinor loop transformer | no disponible | no disponible |
| Modelos byte-level pequeños genéricos | no disponible | no disponible | Predictor de bytes | no disponible | no disponible |

La model card cita el recuento E2 de Huginn (9.801.825 parámetros) como referencia de tamaño y menciona que los resultados reportados por los autores originales son separados. No se dispone de comparativas adicionales con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: no debe inferirse capacidad de seguir instrucciones ni precisión factual.
- La salida es predicción de bytes y puede ser UTF-8 inválida.
- Entrenado sobre un corpus muy pequeño (132.575 bytes, 727 párrafos) y un único dominio (manual HVAC de 1959), por lo que su generalización es muy limitada.
- Sesgos conocidos: no disponibles de forma explícita; el material histórico puede contener información obsoleta o peligrosa.
- Riesgo de alucinación: alto en el sentido de que no modela hechos; el autor advierte explícitamente de no usar las salidas para operar, diagnosticar o reparar equipos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones asociadas.
- Idiomas no declarados; al ser byte-level no hay cobertura lingüística garantizada.
- Un solo seed (42) y sin selección de modelo sobre test; los resultados tienen una única evaluación por profundidad.
- Implementación independiente con decisiones propias (calibración de atención, parametrización de puente, AdamW, ventanas más cortas); no es una reproducción exacta del borrador original.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/Substrate-Spinor-9.8M-HVAC
- Demo interactiva: https://huggingface.co/spaces/HarleyCooper/Substrate-Spinor-Books
- Rama de desarrollo Substrate: https://github.com/HarleyCoops/Substrate/tree/dev/spinor-books-98m/10-spinor-loop-pi5/books
- Fuente del corpus (volume2gym): https://github.com/HarleyCoops/volume2gym/tree/7f11ebd208ab0b02d1348b749b428f5a1e8bc363/volumes/ac-repair-1959-v0
- Borrador spinor (diciembre 2026): https://github.com/evaccorp/spinor_loop_transformer/tree/0430bbc2ae9c56a2e8de5e0813cb010916cd4782
