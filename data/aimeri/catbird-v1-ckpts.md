# aimeri/catbird-v1-ckpts

## Resumen

catbird-v1-ckpts es un repositorio de checkpoints intermedios de entrenamiento publicados por el usuario aimeri en Hugging Face. No se trata de un modelo final ni de una release evaluada, sino de una coleccion de instantaneas de un proceso de fine-tuning supervisado (SFT) de parametros completos sobre el modelo base google/gemma-4-26B-A4B. El autor indica explicitamente que el entrenamiento sigue en curso y que los checkpoints no han sido evaluados.

El modelo base, gemma-4-26B-A4B, es un modelo de la familia Gemma 4 de Google con nomenclatura MoE (26B parametros totales y 4B activos, segun el identificador). El fine-tuning se realiza sobre la totalidad de los parametros, no mediante adaptadores LoRA ni tecnicas de bajo rango, lo que implica requisitos de hardware considerables.

La relevancia de este repositorio es limitada para produccion: su interes es principalmente para investigadores que quieran inspeccionar la evolucion del entrenamiento, reanudar desde un checkpoint concreto o comparar estados intermedios. Cada carpeta ckpt-<step> es un modelo completo y cargable con plantilla de chat ChatML (etiquetas im_start e im_end), exportado cada 50 pasos desde el paso 250, mas un checkpoint final en el paso 904.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base google/gemma-4-26B-A4B; el identificador sugiere Mixture of Experts) |
| Parametros totales | 26B (segun identificador del modelo base) |
| Parametros activos | 4B (segun identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (cada carpeta ckpt-<step> es un modelo completo y cargable) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base google/gemma-4-26B-A4B, cuya ficha tecnica no se detalla en la informacion proporcionada. El identificador sugiere una configuracion de mezcla de expertos con 26 mil millones de parametros totales y 4 mil millones activos por token, pero no se dispone de confirmacion documental en los datos disponibles.

El proceso de entrenamiento descrito es un SFT de parametros completos (full-parameter SFT) sobre dicho modelo base, ejecutado por el autor aimeri y aun en curso en el momento de la publicacion. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases posteriores de RLHF o DPO. Los checkpoints se exportan cada 50 pasos a partir del paso 250, con un checkpoint final etiquetado como ckpt-904-final, lo que indica que el entrenamiento alcanzo al menos 904 pasos en el momento de la ultima exportacion. Cada checkpoint incorpora una plantilla de chat ChatML con las etiquetas im_start e im_end.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla ChatML.
- Al ser un fine-tuning del modelo base Gemma 4, hereda las capacidades del mismo, si bien no se documentan explicitamente en la informacion disponible.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales (modo thinking, vision, audio) en la informacion proporcionada.
- Los checkpoints no han sido evaluados, por lo que el estado real de sus capacidades es desconocido.

## Casos de uso

- Investigacion de dinamica de entrenamiento: cargar checkpoints en distintos pasos (250, 300, 350... hasta 904) para estudiar como evolucionan las representaciones y la calidad de generacion a lo largo del SFT.
- Reanudacion de entrenamiento: partir de un checkpoint intermedio concreto para continuar el fine-tuning con otro dataset o hiperparametros, aprovechando que cada carpeta es un modelo completo.
- Comparacion de estados intermedios: evaluar divergencias entre checkpoints tempranos y tardios para detectar sobreajuste o degradacion.
- Experimentacion con plantillas de chat: probar la plantilla ChatML incluida en tareas de conversacion para validar su comportamiento antes de un despliegue definitivo.
- Fine-tuning posterior: usar el checkpoint final como punto de partida para tareas especificas de dominio, dado que ya ha pasado por un SFT general.
- Docencia y divulgacion: ilustrar el proceso de entrenamiento de un modelo de gran tamano mostrando artefactos intermedios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los checkpoints no han sido evaluados y que no constituyen una release.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 26B parametros totales, la inferencia en precision completa (fp16/bf16) requeriria del orden de 52 GB solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion a 8 bits podria situarse en torno a 26-30 GB y a 4 bits en torno a 14-16 GB, aunque estas cifras son estimaciones genericas no confirmadas para este modelo concreto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 26B en bf16 encajaria en A100 80GB o H100; en consumer, solo configuraciones multi-GPU o cuantizacion agresiva.
- Compatibilidad con GPU de consumo: no confirmada; probablemente solo con cuantizacion de 4 bits y suficiente VRAM (por ejemplo, RTX 4090 24GB en cuantizacion baja, sin garantia).
- Opciones de despliegue: no documentadas. Al ser un modelo con pesos completos, seria compatible en principio con frameworks estandar (vLLM, TGI, llama.cpp, Ollama) si se generan los formatos adecuados, pero no hay confirmacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| aimeri/catbird-v1-ckpts | 26B totales / 4B activos (segun base) | no disponible | apache-2.0 | Checkpoints intermedios, sin evaluar |
| google/gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | no disponible | Modelo base de referencia |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Los checkpoints no han sido evaluados; su calidad y comportamiento son desconocidos.
- No es una release: el autor lo indica explicitamente y el entrenamiento estaba en curso en el momento de la publicacion.
- Riesgo de alucinacion y sesgos: no documentados, pero inherentes a cualquier modelo de lenguaje sin evaluacion.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia apache-2.0 declarada, lo que en principio permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base google/gemma-4-26B-A4B, que no se detalla en la informacion proporcionada.
- Uso en produccion desaconsejado: al tratarse de artefactos intermedios sin evaluacion, no deberian desplegarse en entornos productivos.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimeri/catbird-v1-ckpts
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
