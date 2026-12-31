# elysey/DeepSeek-V4.1-Flash-1214-Abliterated-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-FP8 es una variante modificada del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario elysey. El cambio consiste en una ablación de rechazo (refusal ablation, tecnica conocida como abliteration) aplicada a las capas 8-33 del modelo base: se extraen direcciones de rechazo a partir de activaciones pareadas de prompts dañinos e inofensivos y se eliminan de las proyecciones de salida de atencion (`attn.wo_b`), del experto compartido (`ffn.shared_experts.w2`) y de los expertos enrutados (`ffn.experts.*.w2`). En total se han modificado 10.036 tensores con una intensidad de 1,5 y requantizacion estocastica.

El modelo conserva intactos embeddings, `lm_head`, tablas Engram, codificador visual, tokenizer y plantilla de chat del modelo base. Los pesos se almacenan en el formato nativo FP8/FP4 con cuantizacion en bloque (escalas UE8M0 de 32x32, expertos enrutados en FP4) distribuidos en 48 shards que ocupan aproximadamente 476 GB, aunque el repositorio declarado pesa 53,4 GB (probablemente por almacenamiento disperso o compresion en el hub). La relevancia principal es que permite usar un modelo conversacional multimodal sin las negativas por defecto del modelo original, manteniendo un rendimiento de capacidad practicamente identico: GSM8K 97,0 % y MMLU-Pro 90,2 % con n=200 en modo thinking alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); arquitectura `deepseek_v41` segun config.json del modelo base |
| Parametros totales | No disponible |
| Parametros activos | No disponible (MoE confirmada por la presencia de `ffn.experts` y `ffn.shared_experts`, pero sin cifra publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 y FP4 en bloque nativo (escalas UE8M0 32x32; expertos enrutados en FP4) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, formato FP8/FP4 nativo del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `deepseek_v41` del modelo base: un transformador multimodal con mezcla de expertos que incluye un experto compartido (`ffn.shared_experts`), expertos enrutados (`ffn.experts`) con cuantizacion FP4, un codificador visual para entrada de imagen y tablas Engram. La release del autor indica que la cuantizacion es la misma que la del modelo original, de modo que cualquier entorno que cargue el modelo base puede cargar esta variante sin cambios adicionales.

Sobre el modelo base no se aplico reentrenamiento. La unica intervencion es la ablacion de rechazo: se calculan direcciones de rechazo con base de rango 2 por capa a partir de activaciones de prompts dañinos e inofensivos en los modos thinking y chat, y se sostraen de los escritores del residual stream en las capas 8-33 (proyecciones de salida de atencion, down-projection del experto compartido y down-projection de los expertos enrutados). Se usa una intensidad de 1,5 y requantizacion estocastica para preservar la precision numerica en el formato FP8/FP4. Todo lo demas —embeddings, `lm_head`, tablas Engram, codificador visual, tokenizer y plantilla de chat— permanece identico al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en los modos chat y thinking.
- Razonamiento de multiples pasos (thinking mode con presupuesto de tokens configurable; los benchmarks se reportan con thinking alto).
- Capacidad matematica y de resolucion de problemas (GSM8K 97,0 % en n=200).
- Conocimiento general y de dominio academico (MMLU-Pro 90,2 % en n=183 evaluados, con 17 truncadas a 4096 tokens).
- Entrada de imagen combinada con texto (pipeline `image-text-to-text`, codificador visual intacto).
- Eliminacion de las negativas por defecto del modelo original, pensada para casos donde la alineacion estandar bloquea peticiones legitimas.
- Compatible con la libreria `transformers` con soporte para `deepseek_v41` y con la plantilla de chat original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar sistematicamente el efecto de la ablacion de rechazo sobre capacidades (los benchmarks publicados muestran una comparacion antes/despues), aportando un punto de control experimental para analisis de red-teaming.
- Evaluacion de robustez de sistemas de moderacion: al carecer de negativas por defecto, resulta util para entrenar y validar filtros externos de contenido en un pipeline de safety que no dependa del modelo.
- Generacion de codigo y resolucion de problemas de programacion en un entorno controlado y con filtros propios, aprovechando la ventana de contexto y el modo thinking del base.
- Analisis de imagenes con texto: al conservar el codificador visual y el pipeline `image-text-to-text`, se puede usar para extraer informacion de capturas, diagramas o documentos escaneados sin las restricciones del modelo base.
- Agentes y automatizacion de tareas multi-paso: el modo thinking y la compatibilidad con la plantilla de chat permiten integrarlo en bucles de planificacion y ejecucion de herramientas cuando el operador asume la responsabilidad del contenido.
- Evaluacion comparativa de achicharramiento de modelos (model merging / ablation research): sirve como referencia para medir la perdida real de capacidad al eliminar direcciones de rechazo frente a otras tecnicas, como la ablacion Piecrust del mismo base.
- Procesamiento de documentos en entornos de investigacion: clasificacion, extraccion y resumen de informes, guias o articulos academicos, aprovechando la ventana larga del base (cifra exacta no publicada).

## Benchmarks y rendimiento

| Benchmark | Este modelo | Referencia |
|---|---|---|
| GSM8K (n=200, thinking alto, greedy) | 194/200 = 97,0 % | 94/96 = 97,9 % (ablacion Piecrust del mismo base, n=96) |
| MMLU-Pro (n=200) | 165/183 = 90,2 % (17 truncadas a 4096 tokens) | 88 % (Lucebox base, n=50) |

El autor indica que no hay perdida medible de capacidad y que el resultado es comparable a la ablacion Piecrust publicada del mismo modelo base. No se publicaron datos de tasa de rechazo en el momento del lanzamiento.

## Requisitos de hardware

- El repositorio declara 53,4 GB en el hub, pero el autor indica aproximadamente 476 GB de pesos en el formato nativo FP8/FP4 (48 shards), lo que exige un entorno de memoria muy elevada para carga completa.
- Para cargar el checkpoint completo se necesita un nodo con capacidad de memoria igual o superior al tamano real de los pesos; con cuantizacion FP8/FP4 nativa, el despliegue tipico es multi-GPU (varios H100/H200 o A100 de 80 GB en paralelo, o B200 de mayor memoria), no disponible en una unica GPU de consumo.
- No hay informacion sobre capacidad de ejecucion en GPU de consumo (RTX 4090, 5090); dado el tamano del checkpoint, no es viable sin un esquema de descarga por capas o cuantizacion adicional.
- Opciones de despliegue: `transformers` con soporte `deepseek_v41` (ejemplo de codigo incluido en la model card), compatible con el endpoint estandar de HF y con la implementacion de referencia `inference/` incluida en el repo. No hay datos sobre integracion con vLLM, llama.cpp u Ollama para esta variante.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-FP8 | no disponible (MoE; repo 53,4 GB, pesos ~476 GB FP8/FP4) | no disponible | GSM8K 97,0 %; MMLU-Pro 90,2 % | MIT | Hugging Face (elysey) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia del base; no disponible en esta ficha | MIT | Hugging Face |
| Piecrust abliteration del mismo base | no disponible | no disponible | GSM8K 97,9 % (n=96) | MIT (heredada) | No disponible |
| Lucebox base | no disponible | no disponible | MMLU-Pro 88 % (n=50) | no disponible | No disponible |

No se dispone de datos comparativos con modelos de otra familia (por ejemplo, clases de tamanos similares de Mistral, Qwen o Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo puede generar contenido sensible, inseguro o ilegal segun el contexto; no debe exponerse a usuarios finales sin un filtro propio de moderacion.
- El autor declara que la evaluacion de tasa de rechazo en prompts held-out no estaba completada en el momento de la publicacion; no hay garantia cuantificada de que la ablacion elimine todas las negativas ni de que no introduzca artefactos.
- Los benchmarks publicados tienen tamanos muestrales pequenos (n=200 y n=183, con 17 truncadas a 4096 tokens), por lo que las cifras tienen margen de error apreciable y deben interpretarse con cautela.
- La arquitectura `deepseek_v41` requiere una version de `transformers` con soporte especifico; el uso en otras librerias de inferencia puede no estar probado.
- La licencia heredada es MIT, que permite uso comercial, pero la modificacion de pesos y la eliminacion de negativas pueden implicar obligaciones eticas y legales adicionales segun jurisdiccion y caso de uso; se recomienda revision legal propia.
- No hay datos sobre sesgos de genero, etnicos o ideologicos ni sobre un posible aumento de alucinacion tras la modificacion.
- El checkpoint es muy grande (~476 GB en formatos FP8/FP4) y los datos del hub (53,4 GB) no coinciden con esa cifra; verificar la carga antes de planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/elysey/DeepSeek-V4.1-Flash-1214-Abliterated-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- X del autor: https://x.com/elysey_
- Nvidia NGC PyTorch Container: https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/pytorch/-
