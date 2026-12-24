# cyttic/hmt-trocrscratchstem-elastic4-s42

## Resumen

`cyttic/hmt-trocrscratchstem-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR y entrenado específicamente para hebreo. Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos llamado «htr-metrics-transfer», en el que se evalúa cómo distintas estrategias de *augmentation* afectan a las métricas de transferencia. El modelo corresponde a la variante `trocrscratchstem` con aumento `elastic4` y semilla 42.

Con 24,9 millones de parámetros (pesos completos según los metadatos del Hub) y un repositorio de 0,1 GB, se trata de un modelo compacto, entrenado desde cero y con decodificación CTC, orientado a la transcripción de líneas de escritura manuscrita en hebreo. Su interés radica en que forma parte de un conjunto de experimentos reproducible (semillas, configuraciones de aumento y métricas registradas en `results.json`) que permite comparar sistemas HTR con y sin modelo de lenguaje.

En el conjunto de test «HHD Option-B», con decodificación greedy y sin modelo de lenguaje, obtiene CER 0,0981 (9,81 %) y WER 0,4111 (41,11 %). La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura más allá de denominar el modelo `trocrscratchstem` y usar cabeza CTC) |
| Parametros totales | 24.928.588 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del checkpoint (`trocrscratchstem`) indica que se trata de una arquitectura de la familia TrOCR entrenada desde cero (*from scratch*), con una head de reconocimiento que en este caso se etiqueta como CTC. El modelo tiene 24.928.588 parámetros en total según los metadatos del Hub, lo que lo sitúa en el rango de un modelo encoder-decoder compacto tipo TrOCR-base sin expansión. La model card no proporciona detalles sobre el backbone concreto, la resolución de entrada, ni la configuración del encoder/decoder.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los autores del conjunto de desarrollo (*dev writers*), con el aumento de datos `elastic4` y semilla 42. La evaluación se hace sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que permite medir el rendimiento puro del modelo sin el sesgo de un LM externo. No se informa del número de tokens, composición del dataset, ni de si se aplicaron etapas de RLHF o DPO (en HTR no es habitual). Los detalles del experimento se remiten a `results.json`, no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, a partir de imágenes.
- Decodificación CTC con salida greedy (`greedy decoding`), sin modelo de lenguaje.
- Entrenamiento/evaluación reproducible mediante configuración explícita de aumento (`elastic4`) y semilla (`s42`).
- Evaluación con métricas estándar de HTR: CER y WER.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, *thinking mode* ni audio.
- Capacidad multilingüe: no; el tag de idioma es únicamente `he`.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de texto si se le alimenta con recortes de línea, útil para proyectos de recuperación documental en colecciones históricas o administrativas.
- Estudio de aumentos de datos en HTR: al comparar los distintos checkpoints de la serie (distintas `augmentation`, semillas), se puede analizar el efecto de `elastic4` sobre CER/WER de forma controlada.
- Línea base de referencia sin LM para sistemas HTR en hebreo: sirve como baseline reproducible (CER 0,0981 / WER 0,4111 en HHD Option-B) contra la que evaluar modelos con decodificación asistida por LM.
- Evaluación de transferencia de métricas (`htr-metrics-transfer`): el modelo está diseñado para experimentos sobre cómo se transfieren las métricas de dev a test, por lo que encaja en pipelines de investigación.
- Prototipado de transcripción en entornos con cómputo limitado: con ~25 M de parámetros y pesos safetensors de 0,1 GB, el coste de inferencia es bajo para pruebas de concepto.
- Preprocesamiento para búsqueda documental: transcripción automática previa a indexación o PII, siempre que no haya uso comercial.
- Análisis de robustez de aumentos elásticos: permite medir el comportamiento del modelo frente a deformaciones geométricas elásticas, útil para diseñar mejoras de *data augmentation*.

## Benchmarks y rendimiento

Resultados proporcionados en la model card (conjunto HHD Option-B test, decodificación greedy, sin LM):

| Metrica | Valor |
|---|---|
| CER | 0,0981 (9,81 %) |
| WER | 0,4111 (41,11 %) |
| Conjunto de evaluacion | HHD Option-B test |
| Decodificacion | Greedy, sin LM |
| Configuracion de entrenamiento | `trocrscratchstem`, augmentation `elastic4`, seed 42 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 24.928.588 parámetros (~25 M), en fp32 serían ~100 MB, en fp16 ~50 MB, más el coste de activaciones y de la imagen de entrada, que la model card no especifica.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer con unos pocos GB de VRAM es candidata.
- Cabida en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible (no se indican integraciones con vLLM, llama.cpp, Ollama o TGI; el formato es safetensors, por lo que lo natural sería un entorno PyTorch/Transformers con una pipeline personalizada de HTR/CTC).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de la propia serie, este checkpoint debe compararse con los demás checkpoints de `cyttic` que comparten la base `trocrscratchstem` y varían en `augmentation` y semilla, pero los datos de esos checkpoints no están incluidos en la información proporcionada.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchstem-elastic4-s42` | 24.928.588 | No disponible | CER 0,0981 / WER 0,4111 (HHD Option-B, greedy sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros checkpoints de la serie `hmt-trocrscratchstem-*` | No disponible | No disponible | No disponible | No disponible | Hugging Face (no verificado) |
| Otros modelos HTR en hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial; además, obliga a compartir derivados bajo la misma licencia. Es un caveat crítico para producción.
- El modelo está entrenado exclusivamente para hebreo (`he`); no debe esperarse buen rendimiento en otros idiomas ni en texto manuscrito latino.
- La evaluación se realizó con decodificación greedy y sin LM; en producción, un sistema HTR real suele usar un LM, por lo que los números reportados pueden no reflejar el rendimiento de un pipeline completo.
- WER del 41,11 %: aunque el CER es bajo, la tasa de error a nivel de palabra es alta, lo que es habitual en hebreo sin LM y limita aplicaciones donde se necesite transcripción exacta de palabras.
- Sesgos: no documentados en la información disponible; al no indicarse composición del dataset más allá de HHD Option-B, no se puede evaluar el sesgo por autor o dominio.
- Riesgo de alucinación: en HTR con CTC no se documenta; las limitaciones son más de precisión de carácter que de generación libre.
- No se especifican requisitos de formato o preprocesado de las imágenes de entrada; habrá que consultar `results.json` y el código del autor.
- El tamaño del repo (0,1 GB) incluye los safetensors; no se publican ficheros cuantizados (GGUF, ONNX) que faciliten despliegue en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-elastic4-s42
- Dataset de entrenamiento referido en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL en la información disponible)
- Detalles del experimento: `results.json` (referido en la model card, no incluido en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
