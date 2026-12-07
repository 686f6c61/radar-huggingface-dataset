# A7J1-1BxH/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una variante "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario A7J1-1BxH y atribuida en la model card al proyecto huihui-ai. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen3.5, con 27.781.427.952 parámetros totales (unos 27,8 mil millones) almacenados en safetensors, y un repositorio de 55,6 GB.

La modificacion consiste en una abliteracion aplicada unicamente a las capas 18 a 51; las 15 primeras capas se conservan sin ablacionar para preservar mejor el rendimiento original del modelo base. Los modulos MTP (multi-token prediction) y visual no han sido modificados. El objetivo declarado es eliminar los rechazos del modelo sin recurrir a TransformerLens, con una implementacion que el autor describe como "cruda" y de prueba de concepto.

Es relevante para desarrolladores e investigadores que necesiten un modelo multimodal de ~28B sin comportamiento de rechazo para experimentacion, evaluacion de robustez o generacion de contenido que el modelo base filtraria. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5, con modulos MTP y visual |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe version Ollama del proyecto huihui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.8-27B, que pertenece a la familia Qwen3.5 y procesa entradas de imagen y texto (pipeline image-text-to-text). Incluye modulos MTP (multi-token prediction) y un modulo visual, ambos intactos segun la model card. La modificacion aplicada no es un reentrenamiento: es una abliteracion, una tecnica de edicion de pesos que identifica y suprime direcciones de activacion asociadas al comportamiento de rechazo, sin usar TransformerLens en esta implementacion.

El detalle tecnico mas relevante es que solo se ablacionaron las capas 18 a 51, manteniendo las 15 primeras capas sin tocar. Segun el autor, esto ayuda a retener mas del rendimiento original. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni proceso de alineacion posterior, ya que la abliteracion no requiere entrenamiento adicional. Existe una revision anterior del repositorio (d42ca89) en la que las primeras 15 capas si se ablacionaron.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Procesamiento de imagenes junto con texto (image-text-to-text), heredado del modelo base Qwen3.8-27B.
- Razonamiento y generacion de codigo, presumiblemente heredados del modelo base; no se detallan en la model card.
- Modo de razonamiento con etiquetas think, segun se deduce del codigo de ejemplo del streamer que detecta el cierre de dichas etiquetas.
- Generacion sin rechazos: la abliteracion elimina el comportamiento de negativa a responder del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion de capas concretas (18-51) afecta al comportamiento de rechazo y a la calidad general, comparandolo con el modelo base sin modificar.
- Evaluacion de robustez de filtros y salvaguardas: util para red teams que necesiten un modelo que no se niegue a generar contenido para probar sistemas de moderacion aguas abajo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas que el modelo base rechazaria, usando la ventana de contexto del modelo Qwen3.8 subyacente.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y describir contenido de capturas, diagramas o documentos escaneados en pipelines internos.
- Despliegue local con Ollama: la model card referencia la variante huihui_ai/Qwen3.8-abliterated en Ollama, lo que facilita pruebas en estaciones de trabajo sin infraestructura de servidor.
- Base para fine-tuning posterior: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos de dominio sin las restricciones de rechazo del modelo original.
- Analisis de conversaciones multi-turno: su naturaleza conversacional permite construir asistentes internos para entornos controlados donde se requiere que el modelo no derive la conversacion hacia negativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8B parametros, en bfloat16 se necesitan aproximadamente 55,6 GB de VRAM (coincide con el tamano del repo); en cuantizacion de 8 bits, unos 28 GB; en 4 bits, unos 14-16 GB (estimaciones estandar, no publicadas por el autor).
- GPU recomendadas: A100 80GB o H100 para bfloat16 sin cuantizar; A100 40GB o dos RTX 4090 para 8 bits; una RTX 4090 (24 GB) o RTX 3090 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs de 24 GB; en bfloat16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers (segun la model card), Ollama (variante oficial del proyecto huihui referenciada), llama.cpp/vLLM/TGI no confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated | ~27,8B | no disponible | imagen+texto | Apache 2.0 | Abliteracion parcial (capas 18-51) |
| Qwen/Qwen3.8-27B (base) | ~27,8B | no disponible | imagen+texto | Apache 2.0 | Modelo original con rechazos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | texto o multimodal | segun variante | Proyecto huihui-ai mantiene varias |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion puede degradar capacidades del modelo base; el autor solo conserva sin ablacionar las 15 primeras capas y los modulos MTP y visual, pero no aporta mediciones de la perdida de calidad.
- Riesgo elevado de generar contenido danino, sesgado o inexacto al haberse eliminado el comportamiento de rechazo; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la edicion de pesos puede afectar a la calibracion del modelo.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Longitud de contexto no indicada; debe consultarse la model card del Qwen3.8-27B base.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin rechazos conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-07); se trata de una publicacion muy reciente y sin validacion de la comunidad.
- La model card original esta atribuida a huihui-ai, mientras que el repositorio lo publica el usuario A7J1-1BxH; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- La implementacion se describe como "prueba de concepto cruda", lo que sugiere ausencia de validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/A7J1-1BxH/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la tecnica de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante en Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Releases de Ollama: https://github.com/ollama/ollama/releases
