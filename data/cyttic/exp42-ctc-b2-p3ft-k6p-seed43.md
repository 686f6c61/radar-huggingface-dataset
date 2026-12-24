# cyttic/exp42-ctc-b2-p3ft-k6p-seed43

## Resumen

`exp42-ctc-b2-p3ft-k6p-seed43` es un modelo de reconocimiento de texto manuscrito (lector CTC) desarrollado por el autor `cyttic` como parte de una serie de experimentos denominada "Pinkas pilot" (exp42). Se trata de un ajuste fino (seed 43, variante `b2_k6_s43`) del modelo previo `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`, entrenado sobre 136 lineas reales del dataset Pinkas distribuidas en 6 paginas de adaptacion.

El modelo resuelve la transcripcion automatica de lineas manuscritas del corpus Pinkas (documentos historicos en hebreo/aljamiado, segun la fuente citada). Su relevancia es acotada: es un artefacto de investigacion experimental con 0 descargas y 0 likes, orientado a validar la estrategia de adaptacion con pocas muestras sobre un backbone preentrenado, no a un uso generalista.

Con 87,3 millones de parametros y un repositorio de 0,3 GB, el modelo emplea una cabeza CTC sobre un backbone de vision no detallado en la informacion disponible. Los resultados reportados por el autor en el conjunto de desarrollo son CER 0,3255 y WER 0,8379 en decodificacion greedy sobre 108 lineas y 3 paginas con estiramiento de contraste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (lector CTC; backbone no detallado en la informacion proporcionada) |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/OCR por lineas, no de texto autoregresivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un lector CTC ("vit CTC reader"), lo que sugiere un backbone de tipo Vision Transformer con una cabeza de Classification Token Connectionist Temporal Classification para transcripcion de secuencias visuales. El modelo no incluye detalles sobre profundidad, numero de cabezas, resolucion de entrada ni funcion de perdida mas alla de la referencia a CTC.

El entrenamiento consiste en un ajuste fino desde `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` con semilla 43, empleando 136 lineas reales del dataset Pinkas en 6 paginas de adaptacion. El dataset de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifica el numero total de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de OCR). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) por lineas sobre documentos del corpus Pinkas.
- Transcripcion con decodificacion greedy (reportada en la evaluacion de desarrollo).
- Ajuste fino con pocas muestras (136 lineas) sobre un modelo base preentrenado.
- No consta soporte de tool calling, function calling, agentes, multi-step reasoning ni modo thinking.
- No consta soporte multilingue explicito (idiomas: no disponibles).
- No consta vision generalista, audio ni otras modalidades.
- Capacidad de generacion de texto en lenguaje natural: no disponible (modelo discriminativo CTC).

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas del corpus Pinkas, permitiendo convertir imagenes de paginas en texto indexable para archivos y bibliotecas digitales.
- Investigacion en reconocimiento de escritura historica: sirve como punto de partida para experimentos de adaptacion con pocas muestras (fine-tuning sobre 100-150 lineas) y para reproducir la linea de trabajo "Pinkas pilot".
- Evaluacion comparativa de estrategias de adaptacion: al provenir de un modelo base concreto y fijar la semilla 43, permite comparar variantes de datos y preprocesado en condiciones controladas.
- Generacion de conjuntos de datos etiquetados asistida: las predicciones sobre paginas nuevas pueden servir como preetiquetado para revision humana en corpus manuscritos.
- Analisis de sensibilidad a preprocesado: el autor reporta resultados con estiramiento de contraste, lo que permite estudiar el impacto de tecnicas de mejora de imagen en el CER/WER.
- Prototipos de transcripcion en entornos de investigacion: con 87,3 M de parametros y 0,3 GB de repo, es ligero para ejecutarse en estaciones de trabajo academicas sin infraestructura GPU de gran escala.
- Reproducibilidad academica: la inclusion de `results.json`, `dev_predictions.tsv` y el log de entrenamiento facilita auditoriar y reproducir el experimento.

## Benchmarks y rendimiento

El autor proporciona unicamente metricas de desarrollo (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3255 |
| WER (dev) | 0,8379 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares por parte del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros en precision completa (fp32) serian aproximadamente 0,35 GB de pesos, mas el coste de activaciones del backbone de vision (no detallado). En fp16 rondaria 0,18 GB de pesos.
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no hay datos medidos en la informacion proporcionada.
- Opciones de despliegue: no disponibles documentadas; el formato safetensors es compatible con frameworks de PyTorch/Hugging Face, pero no se confirma carga directa con vLLM, llama.cpp, Ollama ni TGI (modelo OCR no generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k6p-seed43 | 87,3 M | No disponible | CER dev 0,3255; WER dev 0,8379 | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros lectores CTC sobre Pinkas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de OCR manuscrito de referencia (por ejemplo TrOCR o modelos especificos de escritura historica), por lo que la comparativa queda limitada al modelo base declarado.

## Limitaciones y advertencias

- Rendimiento modesto en el propio conjunto de desarrollo: CER 0,3255 y WER 0,8379 implican un alto porcentaje de errores por linea, insuficiente para transcripcion automatica sin revision humana.
- Evaluacion muy limitada: solo 3 paginas y 108 lineas de desarrollo, con estiramiento de contraste y decodificacion greedy; no hay conjunto de test independiente reportado.
- Riesgo de sobreajuste a las 6 paginas de adaptacion: el fine-tuning se hizo con 136 lineas reales, por lo que la generalizacion a otras manos, formatos o condiciones de captura es incierta.
- Sesgos conocidos: no disponibles, aunque el corpus Pinkas esta restringido a un tipo documental historico concreto, lo que introduce sesgo de dominio.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la atribucion y el compartir igual; no apto para productos o servicios comerciales.
- El dataset de origen (Pinkas, CC-BY-4.0) impone obligaciones de atribucion adicionales.
- Idiomas soportados no declarados en la informacion del Hub.
- Artefacto de investigacion con 0 descargas y 0 likes: sin senales de mantenimiento ni soporte comunitario.
- No se documenta el pipeline de inferencia ni requisitos de version de las librerias, lo que dificulta su reproduccion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p-seed43
- Modelo base declarado: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica: *The Pinkas Dataset*, Zenodo, 2019.
- Otros enlaces (paper, blog, repositorio, demo): no disponibles.
