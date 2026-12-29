# cyttic/exp45-vit-pinkas-ft-k3p-p2-old

## Resumen

`exp45-vit-pinkas-ft-k3p-p2-old` es un modelo de reconocimiento de texto manuscrito (OCR de linea completa, lectura CTC) desarrollado por el usuario `cyttic` y alojado en Hugging Face. Se trata de un ajuste fino (*fine-tune*) del modelo base `cyttic/exp45-vit-pinkas-pre-k3p-p2`, entrenado con seed 42 sobre 83 lineas reales del corpus Pinkas (texto manuscrito historico hebreo). Pertenece a la serie experimental "exp42" del piloto Pinkas.

El modelo resuelve la transcripcion de lineas manuscritas en imagenes, empleando una arquitectura Vision Transformer (ViT) con decodificacion CTC. Sus metadatos del Hub indican 88.496.664 parametros y un tamano de repositorio de 0.4 GB en formato safetensors. La relevancia actual radica en su aplicacion a la digitalizacion de manuscritos historicos, un caso de uso con datos escasos donde el ajuste fino sobre corpus especificos (Pinkas) aporta valor frente a OCR generico.

Sus resultados en el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy) son CER 0,2237 y WER 0,6702. El modelo se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de lectura CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponibles (entrenado sobre corpus Pinkas, texto manuscrito hebreo segun la fuente del dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en Vision Transformer: codifica la imagen de la linea manuscrita y decodifica la secuencia de caracteres mediante Connectionist Temporal Classification. No es un modelo de lenguaje generativo ni MoE; la salida es una transcripcion directa de la imagen de entrada.

El entrenamiento parte del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p2` y aplica un ajuste fino (run `ft_k3p_P2_old_s42`, seed 42) sobre 83 lineas reales correspondientes a 3 paginas adaptadas del corpus Pinkas. Se activo aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se documentan en la informacion disponible datos sobre numero total de tokens, composicion del dataset, ni uso de RLHF/DPO (no aplicable en un modelo CTC de vision). El corpus fuente es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (transcripcion secuencia a secuencia via CTC).
- Lectura de manuscritos historicos del dominio Pinkas (texto hebreo, segun la fuente del dataset).
- Procesamiento de paginas completas segmentadas en lineas (3 paginas adaptadas en desarrollo).
- No soporta tool calling ni function calling (no es un modelo de lenguaje conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el dominio de entrenamiento es especifico del corpus Pinkas.
- Capacidades especiales: decodificacion CTC con mayor robustez ante estiramiento de contraste en imagenes de entrada.

## Casos de uso

- Digitalizacion de manuscritos historicos: transcripcion linea a linea de corpus Pinkas para archivos y proyectos de humanidades digitales, aprovechando el ajuste fino sobre 83 lineas reales del dominio.
- Pipeline de OCR para documentos hebreos manuscritos: integracion como modulo de lectura de lineas dentro de un sistema mayor de segmentacion y transcripcion.
- Investigacion en reconocimiento de escritura historica: linea base reproducible (seed 42, dev set documentado) para comparar tecnicas de aumento de datos y ajuste fino.
- Extraccion de texto para busqueda y catalogacion: convertir imagenes de paginas en texto indexable con las metricas de error conocidas (CER 0,2237 en dev).
- Evaluacion de robustez ante preprocesado de imagen: el checkpoint se evaluo con estiramiento de contraste, lo que lo hace util en experimentos de normalizacion de imagen.
- Reproduccion y auditoria experimental: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para reproducir el punto de partida del run.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,2237 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,6702 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no son aplicables a un modelo OCR CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP16 (88,5 M de parametros), mas el espacio de activaciones de las imagenes de entrada; puede ejecutarse en GPU consumer con holgura.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna.
- Opciones de despliegue: PyTorch/Hugging Face Transformers; no se documentan variantes GGUF/llama.cpp ni soporte vLLM/TGI (el modelo no es un LLM). Ollama no es aplicable directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados comparativos con otros modelos OCR CTC (por ejemplo, TrOCR o modelos de lectura de lineas de la serie Kraken/Hugging Face) ni datos de rendimiento de alternativas en el mismo corpus.

## Limitaciones y advertencias

- Conjunto de desarrollo muy pequeno (3 paginas, 108 lineas): las metricas (CER 0,2237, WER 0,6702) tienen alta varianza y no garantizan generalizacion.
- WER elevado (0,6702) refleja que un tercio o menos de las palabras se transcriben exactamente; el modelo no es apto para produccion sin revision humana o postprocesado.
- Dominio restringido: entrenado sobre 83 lineas reales del corpus Pinkas; el rendimiento fuera de ese dominio (otra caligrafia, otro idioma, impresos) es desconocido.
- Entrenamiento con aumento de datos activo; el comportamiento sin ese preprocesado puede diferir del reportado.
- Riesgo de alucinacion: aunque un CTC no genera texto libre, puede producir transcripciones incorrectas ante imagenes fuera de distribucion.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, pero el corpus fuente Pinkas es CC-BY-4.0 y exige atribucion.
- No se documentan sesgos especificos, pero el modelo hereda los sesgos de caligrafia y vocabulario del corpus de entrenamiento.
- Checkpoint con 0 descargas y 0 likes en el Hub: sin validacion externa ni comunidad que reporte fallos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p2-old
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p2
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): enlace no disponible en la informacion proporcionada
- Paper / blog / repositorio adicionales: no disponibles
