# cyttic/hmt-trocrctc-photo3-s43

## Resumen

`cyttic/hmt-trocrctc-photo3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR con cabeza CTC, publicado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo emplea la variante arquitectónica `trocrctc`, el pipeline de aumentos `photo3` y la semilla 43, y se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo.

Su relevancia es acotada y experimental: se trata de un punto de control de ablación (un experimento más dentro de una matriz de configuraciones), no de un modelo de propósito general. El objetivo declarado es medir la transferencia de métricas entre configuraciones de aumento sobre escritura manuscrita en hebreo, con decodificación voraz (greedy) y sin modelo de lenguaje, alcanzando CER 0,1176 y WER 0,4748 sobre el conjunto de test HHD Option-B.

Los pesos suman 87.279.756 parámetros en formato safetensors, con un repositorio de 0,3 GB, lo que lo sitúa en el rango de un TrOCR base/large clásico. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo TrOCR con cabeza CTC (variante `trocrctc`) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR (denominado `trocrctc` en la model card): un encoder de visión tipo ViT procesa la imagen de la línea de texto manuscrito y la salida se decodifica con una cabeza CTC en lugar de la decodificación autorregresiva clásica de TrOCR. Esta elección permite decodificación voraz paralela y elimina la dependencia de un decodificador autoregresivo durante la inferencia, a costa de renunciar a un modelo de lenguaje que corrija errores de secuencia.

El entrenamiento se realizó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` con exclusión de los escritores de desarrollo, aplicando el pipeline de aumentos `photo3` y semilla 43. No se dispone de información sobre el número exacto de tokens, la composición del dataset ni sobre si se aplicaron etapas de ajuste fino adicionales o técnicas de regularización. La evaluación reportada usa decodificación greedy sin modelo de lenguaje y obtiene CER 0,1176 y WER 0,4748 en el test HHD Option-B; los detalles completos se remiten a un archivo `results.json` no incluido en los metadatos consultados.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en imágenes de líneas de texto en hebreo.
- Decodificación CTC voraz (greedy) sin modelo de lenguaje, lo que produce salida determinista y rápida por línea.
- Salida a nivel de carácter/grafema alineada con el alfabeto hebreo, evaluada con CER y WER.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general de escenas, audio ni modo de pensamiento.
- No hay soporte multilingüe declarado: únicamente hebreo.
- El modelo está planteado como punto de control de un estudio de aumentación, por lo que su capacidad operativa fuera del dominio HHD no está validada.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: transcripción línea a línea de documentos históricos o administrativos escaneados, usando la salida CTC para obtener texto plano sin decodificación autoregresiva.
- Extracción de datos en formularios manuscritos en hebreo: segmentando previamente el formulario en líneas y pasando cada recorte por el modelo para obtener transcripciones utilizables en pipelines de ingestión documental.
- Procesamiento por lotes de corpus de investigación: al ser un modelo con decodificación greedy y sin LM, permite transcribir grandes volúmenes de imágenes sin coste de generación secuencial.
- Evaluación comparativa de aumentos de imagen: base para reproducir el estudio `photo3` frente a otras configuraciones del mismo autor y analizar la transferencia de CER/WER.
- Dataset de entrenamiento para modelos de lenguaje en hebreo: generación de transcripciones iniciales que luego requieren revisión humana antes de incorporarse a un corpus.
- Prototipado de sistemas OCR/HTR en entornos de investigación: integración sencilla en scripts de evaluación con métricas CER y WER sobre particiones reproducibles (HHD Option-B).

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,1176 | 0,4748 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se incluyen comparativas con otros puntos de control del mismo estudio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35-0,4 GB solo para pesos (87,3 M de parámetros), más activaciones del encoder de visión, que dependen de la resolución de entrada. En fp16/bf16 bajaría a unos 0,18-0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más, e incluso en CPU con latencias mayores.
- Opciones de despliegue: no se documentan integraciones oficiales; al publicarse en safetensors, es compatible con cargadores estándar de Hugging Face Transformers y con frameworks de inferencia genéricos. No se declaran formatos GGUF ni recetas para llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo3-s43 | 87,3 M | imagen de línea, longitud no disponible | CC BY-NC-SA 4.0 | Hub, 0 descargas |
| TrOCR base (referencia general) | ~334 M | imagen de línea, secuencia hasta 512 tokens (configuración típica) | MIT (según variante) | Hub |
| TrOCR large (referencia general) | ~558 M | imagen de línea, secuencia hasta 512 tokens (configuración típica) | MIT (según variante) | Hub |

La comparativa debe tomarse con cautela: los TrOCR de referencia no están especializados en hebreo manuscrito y no existe una tabla de benchmarks comparables en la información disponible. El punto de control de `cyttic` es un experimento aislado con 0 descargas y 0 likes, sin validación externa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia; no es apta para productos en producción sin permiso expreso.
- Ámbito lingüístico restringido a hebreo; cualquier uso con otros alfabetos o idiomas no está soportado.
- Ausencia de modelo de lenguaje en la decodificación: el WER de 0,4748 indica una tasa de error elevada a nivel de palabra, coherente con decodificación greedy sin corrección contextual.
- Riesgo de sobreajuste al dominio HHD: los escritores de desarrollo se excluyeron del entrenamiento, pero no hay evidencia de generalización a otros corpus.
- No se documentan sesgos ni evaluaciones de robustez frente a distintos tipos de degradación de imagen más allá del pipeline `photo3`.
- Sin soporte documentado para despliegue estándar, cuantización ni inferencia por lotes en frameworks concretos; el usuario debe construir el pipeline.
- El modelo es experimental y su uso en entornos de producción no está respaldado por métricas adicionales ni por una comunidad activa (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo3-s43
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (citado en la model card; no verificado)
