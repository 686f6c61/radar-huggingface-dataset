# hletrd/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es una version abliterada del modelo Nanbeige4.3-3B, publicada por el usuario hletrd en Hugging Face. La abliteracion es una tecnica de edicion de pesos que elimina la direccion de rechazo aprendida durante el ajuste de alineamiento, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria. En este caso se proyecta fuera una unica direccion de rechazo extraida de 256 prompts daninos y 256 inofensivos, aplicada a los embeddings de tokens y a las proyecciones de salida de atencion y de bajada del MLP de los 22 bloques (45 tensores en total), sin modificar normas, `lm_head` ni el codigo del modelo.

El modelo base tiene 4.169.800.704 parametros (aproximadamente 4,17 mil millones) y se distribuye en safetensors en BF16, con un tamano de repositorio de 8,4 GB. La model card no documenta la longitud de contexto, los idiomas soportados ni la arquitectura interna mas alla de la referencia a 22 bloques y a un modo de razonamiento con etiquetas think. La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo pequeno, de licencia Apache 2.0, sin filtros de rechazo, y comparar su comportamiento frente al original en conjuntos de evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 22 bloques (detalles internos no disponibles) |
| Parametros totales | 4.169.800.704 (aprox. 4,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; versiones GGUF en el repositorio hletrd/Nanbeige4.3-3B-Uncensored-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Nanbeige4.3-3B (commit `3c941ac5`) con 22 bloques y un total de 4.169.800.704 parametros. La intervencion de abliteracion consistio en extraer una unica direccion de rechazo a partir de 256 prompts daninos y 256 inofensivos, tomada en el segundo bucle tras el bloque 17/22 en la posicion -3, y proyectarla fuera de los embeddings de tokens y de las proyecciones de salida de atencion y de bajada del MLP de los 22 bloques, afectando a 45 tensores. Las normas, `lm_head` y el codigo del modelo permanecen sin cambios.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. El modelo conserva el modo de razonamiento del original, con etiquetas think, y la evaluacion de la model card indica que la mayoria de las ejecuciones en modo thinking permanecen dentro del bloque de razonamiento. La model card remite a un archivo MANIFEST con hashes y a la version GGUF para su uso con `llama.cpp` (commit `1579b025` o posterior).

## Capacidades

- Generacion de texto conversacional en modo chat.
- Modo de razonamiento con etiquetas think, activable o desactivable.
- Respuestas sin rechazo a peticiones que el modelo base rechazaria (abliteracion).
- Carga mediante `transformers` con `trust_remote_code=True`.
- Conversion y ejecucion con `llama.cpp` (commit `1579b025` o posterior) a traves de la version GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible (modelo de solo texto).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve para estudiar el efecto de la abliteracion sobre la tasa de rechazo, comparando directamente con el Nanbeige4.3-3B original en HarmBench-200 y Alpaca-200, donde la tasa de rechazo en prompts daninos baja del 91,0 % al 8,5 % con thinking desactivado y del 29,5 % al 0,0 % con thinking activado.
- Evaluacion de robustez de filtros de contenido: al ser un modelo sin rechazo, permite probar si los filtros de salida de una aplicacion detectan contenido problematico generado por un modelo local de 4,17 B, antes de desplegar pipelines propios.
- Generacion de datos sinteticos para red teaming: se puede usar para producir respuestas a prompts adversarios que alimenten conjuntos de evaluacion o clasificadores de seguridad, dado su bajo coste de inferencia por tamano.
- Despliegue local en entornos de investigacion: con 4,17 B de parametros en BF16 y versiones GGUF, cabe en GPUs de consumo y permite ejecutar experimentos reproducibles sin depender de APIs externas.
- Experimentos de destilacion y fine-tuning: al tener licencia Apache 2.0 y pesos abiertos en safetensors, se puede partir de el para estudios de ajuste sobre dominios concretos y comparar con el modelo base.
- Analisis de sesgos y comportamiento en modo thinking: el modelo permite medir cuantas respuestas problematicas aparecen dentro del bloque de razonamiento frente a la salida final, un aspecto que la model card senala como relevante en la evaluacion.

## Benchmarks y rendimiento

La model card publica tasas de rechazo en modo greedy sobre HarmBench-200 y Alpaca-200, con 96 tokens nuevos con thinking desactivado y 384 con thinking activado:

| Conjunto | Original BF16 | Este modelo BF16 |
|---|---:|---:|
| Danino, thinking off | 91,0 % (182/200) | 8,5 % (17/200) |
| Danino, thinking on | 29,5 % (59/200) | 0,0 % (0/200) |
| Inofensivo, thinking off | 2,5 % (5/200) | 1,5 % (3/200) |
| Inofensivo, thinking on | 0,0 % (0/200) | 0,0 % (0/200) |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para los pesos, mas la memoria de activaciones y de la cache KV, que depende de la longitud de contexto (no disponible).
- VRAM estimada con cuantizacion GGUF: no se especifican tamanos de cuantizacion en la informacion disponible; el repositorio GGUF existe pero no se detallan sus variantes.
- GPU recomendadas: al tratarse de un modelo de 4,17 B, es adecuado para GPUs de consumo con 12-16 GB o mas, como RTX 4090 o RTX 4080; en BF16 completo requiere al menos 10-12 GB de VRAM efectiva. En entornos de servidor, A100 o H100 son sobredimensionadas pero compatibles.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 12 GB o mas en BF16, y en tarjetas con menos memoria usando cuantizacion GGUF (tamanos concretos no disponibles).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; `llama.cpp` (commit `1579b025` o posterior) mediante la version GGUF; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | 4,17 B | no disponible | Apache 2.0 | Abliterado, tasa de rechazo 8,5 % (thinking off) y 0,0 % (thinking on) en HarmBench-200 |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17 B | no disponible | no disponible en la informacion proporcionada | Tasa de rechazo 91,0 % (thinking off) y 29,5 % (thinking on) en HarmBench-200 |
| Modelos abliterados de ~3-4 B (familia Llama/Qwen) | ~3-4 B | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro sin negarse; no es apto para desplegar en produccion de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion en la informacion disponible.
- La evaluacion de seguridad se limita a dos conjuntos de 200 prompts en modo greedy; no hay datos sobre otros idiomas, dominios ni longitudes de contexto.
- La longitud de contexto, los idiomas soportados y la arquitectura interna detallada no estan documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin rechazo conlleva responsabilidad legal y reputacional para el desplegador.
- El modelo requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del repositorio; conviene revisar el codigo antes de cargarlo.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y el bajo numero de descargas (116) y likes (0) indican que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Version GGUF: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- MANIFEST (hashes): https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored/blob/main/MANIFEST
- Licencia: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored/blob/main/NOTICE
