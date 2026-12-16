# MonkeyMagic100/localboy-sam3.1-int8

## Resumen

`MonkeyMagic100/localboy-sam3.1-int8` es una conversión no oficial del checkpoint SAM 3.1 Multiplex de Meta a un formato mixto INT8/FP16, publicada por el usuario MonkeyMagic100 y derivada de `Comfy-Org/sam3` (revisión `7bb8374780a725b4353ed31f3a9395c9742b5621`, archivo `sam3.1_multiplex_fp16.safetensors`). No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización de pesos orientada a reducir el espacio de almacenamiento en Apple Silicon.

El checkpoint incluye el detector, el codificador de texto y el tracker SAM 3.1 Multiplex, con resolución interna de 1008x1008 y sin reducción de frames ni del historial temporal. El archivo ocupa 957.880.192 bytes frente a los 1.745.546.848 bytes del FP16 original, lo que supone un ahorro de 787.666.656 bytes (45,12 %).

Su relevancia es acotada: es un experimento de cuantización con validación local limitada en un Apple M5 Pro, no una release oficial de Meta ni un checkpoint estándar de ComfyUI, y requiere un loader que soporte explícitamente el formato mixto INT8/FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3.1 Multiplex (detector + codificador de texto + tracker temporal); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixto: INT8 simétrico con signo por fila de salida para 487 matrices de pesos, cada una con tensor de escala FP32 por fila; 1.103 tensores restantes en FP16 |
| Idiomas soportados | no disponible |
| Licencia | SAM License (`sam-license`, licencia "other") |
| Formato de pesos | Formato mixto propietario INT8/FP16 en un único archivo de 957.880.192 bytes (no safetensors estándar ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye una conversión de pesos del checkpoint SAM 3.1 Multiplex FP16 de `Comfy-Org/sam3`. La cuantización aplica INT8 simétrico con signo por fila de salida a 487 matrices, cada una acompañada de un tensor de escala FP32 por fila; la reconstrucción se define como `q.float() * scale[:, None]`. Los 1.103 tensores restantes se conservan exactamente en FP16 desde el checkpoint fuente.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que el modelo subyacente es de Meta y esta ficha solo cubre la conversión. La innovación técnica destacable es el propio formato mixto: el ahorro de almacenamiento del 45,12 % proviene de las matrices cuantizadas, mientras que en la validación local la mayor mejora de velocidad se atribuye al despacho fusionado de atención (large-attention routing y kernels Metal personalizados), no a los pesos INT8. El camino tensorial personalizado también cuantiza a INT8 activaciones seleccionadas de visión.

## Capacidades

- Segmentación y seguimiento de objetos en vídeo mediante el tracker SAM 3.1 Multiplex incluido en el checkpoint.
- Detección de objetos y selección por prompts de texto mediante el codificador de texto incluido.
- Procesamiento a resolución interna de 1008x1008, sin reducción de frames ni del historial temporal por la conversión.
- Soporte de prompts de clic y pintura (click/paint prompts) según la descripción del modelo, aunque no validados en esta conversión.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y razonamiento multi-paso: no aplicable / no disponible (modelo de visión, no de lenguaje).
- Modo thinking, audio y otras capacidades especiales: no disponibles.

## Casos de uso

- Segmentación de objetos en vídeo en local sobre Apple Silicon: el formato mixto reduce el peso en disco un 45,12 % respecto al FP16, lo que facilita cargar el checkpoint en equipos con almacenamiento y memoria unificada limitados, siempre que se use un loader compatible con el formato.
- Selección de personas o rostros en clips cortos: en la validación del autor, tres casos de selección de 48 frames sobre dos clips se resolvieron en 20,09–20,24 s en un M5 Pro, con IoU medio de máscara umbralizada de 99,65 % para un rostro y 99,96–99,97 % para dos casos de selección de personas frente a la implementación FP16 actual.
- Prototipado de pipelines de edición de vídeo con SAM 3.1 Multiplex: al incluir detector, codificador de texto y tracker, permite experimentar con prompts de texto y seguimiento temporal sin descargar el checkpoint FP16 completo.
- Investigación sobre cuantización de modelos de visión: el repositorio documenta el esquema exacto (`q.float() * scale[:, None]`), el SHA256 del archivo y un `manifest.json`, lo que sirve como referencia reproducible para estudiar el impacto de INT8 por fila en modelos de segmentación.
- Integración en flujos ComfyUI personalizados: aunque un loader estándar de ComfyUI o Meta no consume el archivo, un nodo o script propio que implemente la reconstrucción descrita puede cargarlo para tareas de segmentación dentro de un pipeline de generación de vídeo.
- Evaluación comparativa de rendimiento en Metal: el autor reporta 20,09–20,24 s frente a 63,74–66,43 s del runtime actual en los mismos casos, lo que permite usar el checkpoint como banco de pruebas de kernels Metal y despacho de atención fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son mediciones locales del autor en un Apple M5 Pro:

| Metrica | Valor |
|---|---|
| Tiempo, 3 casos de selección de 48 frames (2 clips) | 20,09–20,24 s con routing de atención grande y kernels Metal personalizados |
| Tiempo, mismos casos en el runtime actual | 63,74–66,43 s |
| IoU medio de máscara umbralizada vs. FP16 actual (rostro) | 99,65 % |
| IoU medio de máscara umbralizada vs. FP16 actual (2 casos de persona) | 99,96–99,97 % |
| Ahorro de almacenamiento vs. FP16 original | 787.666.656 bytes (45,12 %) |

El autor advierte que estas son mediciones limitadas de acuerdo, no de precisión frente a ground truth, y que no constituyen una garantía general de velocidad.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. El archivo de pesos ocupa 957.880.192 bytes (~0,96 GB); el consumo total de memoria en inferencia no se detalla.
- GPU recomendadas: no disponible. La única plataforma validada es Apple M5 Pro con Python, PyTorch y Metal.
- Cabe en GPU de consumo: no confirmado. El tamaño del archivo sugiere que podría caber en GPUs consumer con suficiente VRAM, pero no hay validación publicada en NVIDIA, AMD ni otras plataformas.
- Opciones de despliegue: no es compatible con loaders estándar de ComfyUI o Meta; requiere una implementación que soporte explícitamente el formato mixto INT8/FP16. El repositorio no proporciona un runtime SAM sin Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 20,09–20,24 s para tres casos de selección de 48 frames en Apple M5 Pro con kernels Metal personalizados; 63,74–66,43 s en el runtime actual. No hay datos para otras plataformas, clips largos ni múltiples objetos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonkeyMagic100/localboy-sam3.1-int8 | no disponible (archivo de ~0,96 GB) | no disponible | Validación local limitada en M5 Pro; IoU 99,65–99,97 % vs. FP16 | SAM License | Hugging Face, 0 descargas, 0 likes |
| Comfy-Org/sam3 (checkpoint fuente FP16) | no disponible (archivo de 1.745.546.848 bytes) | no disponible | Referencia FP16 del autor; 63,74–66,43 s en los mismos casos | SAM License | Hugging Face, checkpoint `sam3.1_multiplex_fp16.safetensors` |
| SAM 3.1 Multiplex oficial de Meta | no disponible | no disponible | no disponible | SAM License | Distribución oficial de Meta (no verificada en esta búsqueda) |

No se dispone de datos de benchmarks públicos ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de Meta ni un checkpoint estándar de ComfyUI; Meta suministra el modelo subyacente y este repositorio solo la conversión.
- Compatibilidad restringida: un loader estándar de ComfyUI o Meta no puede consumir directamente el archivo; las aplicaciones que esperan el checkpoint FP16 no lo cargarán automáticamente.
- Validación muy limitada: solo se probaron tres casos de selección de 48 frames sobre dos clips en un Apple M5 Pro. No se han validado otras chips, clips largos, múltiples objetos, prompts de clic/pintura ni salida completa de vídeo editado.
- Las métricas de IoU son mediciones de acuerdo con la implementación FP16 actual, no de precisión frente a ground truth.
- La mejora de velocidad observada se atribuye principalmente al despacho fusionado de atención y a kernels Metal personalizados, no a los pesos INT8; no debe extrapolarse a otras plataformas.
- Licencia SAM: se aplican las condiciones de redistribución y uso de la SAM License a estos pesos derivados; es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial.
- Sin datos de sesgos, alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.
- Riesgo de alucinación: no aplicable directamente a un modelo de segmentación, pero no hay evaluación de falsos positivos o negativos en máscaras.

## Enlaces

- Hugging Face: https://huggingface.co/MonkeyMagic100/localboy-sam3.1-int8
- Checkpoint base Comfy-Org/sam3 (revisión): https://huggingface.co/Comfy-Org/sam3/tree/7bb8374780a725b4353ed31f3a9395c9742b5621
- Manifiesto de integridad: https://huggingface.co/MonkeyMagic100/localboy-sam3.1-int8/blob/main/manifest.json
- Licencia SAM: https://huggingface.co/MonkeyMagic100/localboy-sam3.1-int8/blob/main/LICENSE
