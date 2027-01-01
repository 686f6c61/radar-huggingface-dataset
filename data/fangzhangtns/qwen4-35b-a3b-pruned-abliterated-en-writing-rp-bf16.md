# FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-BF16

## Resumen

Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-BF16 es un export en precision completa (BF16) de un modelo MoE derivado de la familia Qwen4-35B-A3B, publicado por FangZhangTNS y construido sobre el checkpoint de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated. El autor aplica poda de expertos (expert pruning) sobre un modelo previamente "abliterated" (con las capas de rechazo atenuadas) y lo orienta a escritura creativa en ingles y roleplay.

El checkpoint conserva 160 de los 256 expertos enrutados en cada una de las 40 capas principales y mantiene la activacion de 8 expertos por token, por lo que la capacidad de computo por token no cambia pero el footprint de pesos si se reduce respecto al modelo padre. El repositorio ocupa 88,9 GB (33 shards de safetensors en BF16), incluye el codificador de vision, la tabla de n-gramas completa del mecanismo de embedding posicional (PLE) y una cabeza MTP para decodificacion especulativa.

Su relevancia para desarrolladores es doble: por un lado es un ejemplo practico de poda selectiva de expertos en un MoE con exportacion a BF16 consistente con un GGUF equivalente; por otro, ofrece un checkpoint listo para experimentacion en generacion de ficcion y dialogo, si bien el propio autor advierte de regresiones potenciales en otros idiomas, codigo y razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas de atencion, capa MTP (multi-token prediction) y codificador de vision |
| Parametros totales | 44.433.615.507 segun metadatos del Hub |
| Parametros activos | No disponible (8 expertos activados de 160 retenidos por capa en 40 capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint de referencia); el autor menciona un GGUF equivalente (V4.4) no incluido en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 88,9 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un export BF16 de un MoE de tipo qwen4_moe con 40 capas principales. Cada capa retiene 160 expertos de los 256 originales y sigue activando 8 expertos por token, de modo que la poda reduce el numero de parametros almacenados sin reducir el computo por token. La capa MTP (multi-token prediction) reutiliza los indices de expertos retenidos de la ultima capa principal para mantener la coherencia de configuracion con el GGUF V4.4 del autor. Se incluye integra la tabla PLE (embedding posicional) y un codificador de vision, coherente con la etiqueta `image-text-to-text`.

No se documentan en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). El modelo es un fine-tune derivado del checkpoint abliterated de huihui-ai, sobre el que se aplica poda de expertos; el autor indica que el nombre del modelo fuente identifica la arquitectura base (Qwen/Qwen4-35B-A3B). No se han publicado evaluaciones de rendimiento de la decodificacion especulativa ni del ajuste fine-tuned de este checkpoint.

## Capacidades

- Generacion de texto en ingles orientada a narrativa, ficcion y dialogo de personajes.
- Soporte multilingue: solo ingles segun la model card; el autor advierte de posibles regresiones en otros idiomas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, codificador de vision incluido).
- Generacion de codigo y razonamiento general: presentes en la arquitectura base, pero el autor advierte de su posible regresion.
- Decodificacion especulativa mediante cabezal MTP (rendimiento no evaluado).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub) y plantilla de chat integrada para `apply_chat_template`.

## Casos de uso

- Escritura de ficcion en ingles: generacion de escenas y chapter drafts con `apply_chat_template`, aprovechando el fine-tune y la abliteracion para ampliar el rango estilistico.
- Roleplay y personajes: conversaciones multi-turno en las que la atenuacion de rechazo reduce las negativas a dialogos ficcionales.
- Edicion asistida de manuscritos: reescritura, continuaciones y propuestas de dialogo integradas en editores de texto.
- Generacion de guiones y dialogos para videojuegos: produccion de lineas de personaje y variantes en lote, con plantilla de chat para gestionar el estado de la escena.
- Prototipado de interfaces multimodales: al incluir codificador de vision, permite experiments de "imagen + prompt" para describir escenas o inspirar texto.
- Investigacion sobre poda de expertos: el analisis de 160/256 expertos por capa permite comparar comportamiento y calidad frente al modelo padre en tareas de generacion creativa.
- Despliegue con decodificacion especulativa: la cabeza MTP incluida facilita pruebas de aceleracion en servidores con soporte qwen4_moe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las comprobaciones cubren integridad de shards, layout de tensores y plantilla de chat, pero no se declara ningun benchmark end-to-end en BF16; las mediciones en versiones cuantizadas no son extrapolables al rendimiento en BF16.

## Requisitos de hardware

- VRAM estimada: al menos ~89 GB para cargar todo el checkpoint en BF16 (33 shards, 88,9 GB solo de pesos en disco); con overhead de activaciones y KV cache se recomienda 96 GB o mas para la carga completa.
- GPU recomendadas: configuraciones con 96 GB o mas por dispositivo (p. ej. A100 80 GB en paralelo multi-GPU o H100 80/141 GB) para inferencia BF16; no cabe en una unica GPU consumer.
- Cabe en consumer GPU: no en BF16. Para RTX 4090 / 24 GB seria necesario usar el GGUF V4.4 cuantizado equivalente que cita el autor (no incluido en este repo).
- Opciones de despliegue: `transformers` con soporte para `qwen4_moe` (requerido), servidores compatibles con endpoints; en el ecosistema llama.cpp/Ollama/vLLM solo a traves de los formatos cuantizados del autor, no del BF16.
- Latencia y throughput estimados: no disponibles; el rendimiento de la decodificacion especulativa MTP no ha sido evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-BF16 | 44,43 B totales (MoE, 160/256 expertos) | no disponible | apache-2.0 | en | Hugging Face, 0 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (modelo base) | no disponible | no disponible | apache-2.0 (segun el tag del fine-tune) | multilingue | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo fuente) | no disponible | no disponible | no disponible en la informacion | multilingue | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Poda de expertos: se descartan 96 de 256 expertos por capa y no se han evaluado los efectos; el autor advierte explicitamente de regresiones en otros idiomas, generacion de codigo y razonamiento general.
- Abliteracion: la atenuacion de capas de rechazo puede aumentar la probabilidad de contenido sensible; no hay filtros documentados ni evaluaciones de seguridad.
- Cobertura idiomatica: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Decodificacion especulativa: la cabeza MTP esta alineada con la configuracion, pero su rendimiento no ha sido evaluado.
- Evaluacion: no existe ningun benchmark end-to-end en BF16; las metricas de versiones cuantizadas no son aplicables a este checkpoint.
- Licencia: apache-2.0 en el repositorio, pero el autor remite a los archivos `LICENSE` y `NOTICE` para atribucion y terminos; conviene revisarlos antes de uso comercial.
- Tamanos y despliegue: 88,9 GB de pesos BF16 impiden el uso en GPUs consumer sin cuantizacion oriental al GGUF del autor.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta): falta validacion externa del comportamiento.
- Riesgo de alucinacion: no documentado; al ser un modelo de generacion creativa en ingles, cabe esperar contenido inventado y no verificado en prompts factuales.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-BF16
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo fuente (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
