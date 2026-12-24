# cyttic/hmt-trocrctc-photo3-s42

## Resumen

`cyttic/hmt-trocrctc-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura TrOCR con cabeza CTC, entrenado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado «htr-metrics-transfer» (oleada 1). El modelo corresponde a la variante de aumento `photo3` con semilla 42 y está especializado en escritura manuscrita en hebreo (`he`).

El problema que aborda es la transcripción automática de documentos manuscritos en hebreo, un caso de uso con poca oferta de modelos abiertos comparado con el inglés. El modelo se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores de desarrollo) y se evaluó sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo un CER de 0,1186 y un WER de 0,4752.

Por su tamaño (unos 87,3 millones de parámetros y un repositorio de 0,3 GB) es un modelo ligero, desplegable en GPU de consumo, pero con una licencia CC BY-NC-SA 4.0 que restringe el uso comercial. Su interés radica en ser un punto de referencia reproducible para estudios de aumento de datos en HTR hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (transformer encoder-decoder adaptado a CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `trocrctc` indica una arquitectura TrOCR (vision encoder transformer + decoder transformer) con decodificacion CTC en lugar de generacion autoregresiva, lo que permite reconocimiento sin modelo de lenguaje externo. El modelo tiene 87.279.756 parametros según los metadatos del Hub y se distribuye en safetensors en un repositorio de 0,3 GB.

El entrenamiento se realizó sobre la partición de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores reservados para desarrollo. La variante `photo3` corresponde a una estrategia de aumento de datos fotográficos (perturbaciones de tipo fotografia sobre las imagenes de entrada) dentro de la oleada 1 del estudio `htr-metrics-transfer`, con semilla 42 para reproducibilidad. No se documenta en la informacion disponible el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO (no aplicables en un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes de documento.
- Decodificacion CTC voraz sin modelo de lenguaje, lo que reduce dependencias en inferencia.
- Robustez a perturbaciones fotograficas de la imagen gracias al aumento `photo3`.
- Modelo de evaluacion reproducible por semilla fija (42) dentro del estudio de aumento.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe imagenes de documentos escaneados o fotografiados, aprovechando el aumento `photo3` para entradas con condiciones fotograficas variables.
- Investigacion en HTR: sirve como punto de comparacion controlado (semilla 42, misma particion) para medir el efecto transferido de tecnicas de aumento de datos sobre metricas CER/WER.
- Linea base en pipelines academicos de reconocimiento de escritura hebrea: su tamano de 87,3 M de parametros permite entrenar y evaluar variantes en una sola GPU.
- Preprocesado para motores de busqueda documental: transcripcion de lotes de manuscritos hebreos antes de indexacion, siempre en contextos no comerciales por la licencia.
- Prototipado de lectura de formularios y notas manuscritas en hebreo en entornos de investigacion o educativos.
- Evaluacion de robustez frente a ruido fotografico: comparar la variante `photo3` con otras variantes del estudio `htr-metrics-transfer` para cuantificar ganancias de CER y WER.

## Benchmarks y rendimiento

Resultados publicados en la model card (test HHD Option-B, decodificacion voraz, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0,1186 |
| WER | 0,4752 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (87,3 M de parametros), mas activaciones de imagen; alrededor de 1-2 GB en total segun resolucion de entrada.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; A100, H100, RTX 4090 o RTX 3060 son suficientes y sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 20xx/30xx/40xx) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: inferencia con PyTorch/Transformers y safetensors; no se documentan pesos GGUF, ONNX ni soporte directo en vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo3-s42 | 87,3 M | no disponible | CER 0,1186 / WER 0,4752 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes de `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (Microsoft) | ~334 M | 512 tokens (decoder) | no entrenado especificamente en hebreo | MIT (segun version publicada) | Hugging Face |

No se dispone de datos publicados de modelos comparables evaluados sobre el mismo test HHD Option-B en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- El WER de 0,4752 es alto, lo que indica errores frecuentes a nivel de palabra; el modelo es apto para investigacion pero no para transcripcion de calidad de produccion sin revision humana.
- Entrenado y evaluado unicamente en hebreo; no se garantiza comportamiento en otros idiomas.
- Evaluacion con decodificacion voraz y sin modelo de lenguaje: el rendimiento puede variar con otras estrategias de decodificacion o correccion post-proceso.
- Posible sesgo hacia los estilos de escritura y condiciones fotograficas representados en el conjunto HHD Option-B.
- Riesgo de alucinacion en caracteres cuando la imagen es ilegible o de baja resolucion.
- Sesgo hacia los estilos de escritura y condiciones fotograficas del conjunto HHD Option-B.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que implica ausencia de validacion comunitaria y de soporte.
- No se documentan datos de cuantizacion ni pipelines compatibles en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo3-s42
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Repositorio del estudio (referenciado como `htr-metrics-transfer`): no disponible
- Archivo de resultados (referenciado como `results.json`): no disponible
- Paper o blog asociado: no disponible
