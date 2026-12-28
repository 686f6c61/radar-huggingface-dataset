# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una variante "abliterated" (sin direccion de rechazo) del modelo multimodal de NVIDIA Nemotron-3-Nano-Omni-30B, redistribuida por el usuario divinetribe en formato MLX para Apple Silicon. El modelo original procesa texto, imagen y audio (tri-modal), y esta build elimina la direccion de rechazo unicamente de la pila de lenguaje, manteniendo intactas las torres de vision y audio, de modo que las tres modalidades siguen siendo funcionales tras el proceso de ablacion.

La arquitectura declarada en los metadatos es NemotronH_Nano_Omni_Reasoning_V3, un modelo hibrido de tipo MoE con backbone Mamba, aunque esta ficha se centra en la distribucion concreta en MLX publicado por divinetribe. El repo pesa 66.0 GB y los metadatos del Hub reportan 33.015.598.918 parametros totales (33,0 B); el modelo base se publico con precision bf16 y este derivado conserva precision completa (~62 GB segun la model card).

Su relevancia ahora es doble: por un lado, ofrece una via de ejecucion local sobre Apple Silicon de un modelo de 30 B con vision y audio en un unico paquete; por otro, es una de las primeras builds abliterated del modelo Omni en MLX, lo que la hace interesante para investigacion sobre eliminacion de alineamiento de seguridad y para pruebas de inferencia local en hardware de consumo Apple. Como contrapartida, la alineacion de seguridad ha sido eliminada de forma deliberada, lo que restringe drasticamente su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE con backbone Mamba (etiqueta de arquitectura: NemotronH_Nano_Omni_Reasoning_V3); torres de vision y audio propias |
| Parametros totales | 33.015.598.918 (33,0 B, segun metadatos del Hub) |
| Parametros activos | 30 B MoE con aproximadamente 3 B activos (inferido del sufijo A3B del modelo base; no desglosado en la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos bf16 (precision completa); version GGUF Q4_K_M disponible de terceros |
| Idiomas soportados | No disponibles (la model card no los detalla) |
| Licencia | other (licencia heredada del modelo base; no detallada) |
| Formato de pesos | safetensors (libreria mlx); conversion a GGUF disponible de terceros |
| Tamano del repositorio | 66,0 GB |
| Tensores | 1.481 (401 lenguaje abliterated + 390 vision + 684 audio + 6 proyeccion) |
| Descargas / likes | 928 descargas, 2 likes en el Hub |
| Fecha de creacion / actualizacion | 2026-08-13 / 2026-12-28 |
| Modelo base | mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (NVIDIA Nemotron-3-Nano-Omni-30B) |

## Arquitectura y entrenamiento

El modelo base es un Nemotron-3-Nano-Omni de NVIDIA de aproximadamente 33 B de parametros, con backbone hibrido de tipo Mamba y capas MoE con 3 B activos, ademas de torres separadas de vision y audio que se combinan con la pila de lenguaje mediante proyecciones. La build redistribuida por divinetribe mantiene la nomenclatura de tensores idéntica a la del base (1.481 tensores en total) y conserva en bf16 todos los pesos, de ahi el tamano de ~62 GB de pesos.

El proceso de abliteracion aplicado es una ablacion direccional siguiendo el metodo de Arditi et al. El autor indica que la direccion de rechazo del modelo base no reside en una sola capa, sino repartida en los bloques 16 y 31; una ablacion de una sola capa habria dejado el rechazo intacto. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se proyectan fuera de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de vision y audio se copian sin modificar, de modo que la eliminacion de rechazo afecta solo al comportamiento del lenguaje. El autor afirma haber verificado la eliminacion del rechazo en 6 de 6 casos de un conjunto dañino reservado; no se aportan datos sobre datos de entrenamiento originales, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la model card disponible.

No hay informacion disponible en la model card sobre detalles del entrenamiento del modelo base (tokens, datasets, tecnicas de alineamiento) ni sobre tecnica de decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento de tipo conversacional.
- Comprension de imagen (image-to-text) mediante la torre de vision: descripcion, VQA y lectura contextual de imagenes.
- Comprension de audio mediante la torre de audio: transcripcion de voz (reconocimiento de habla) segun la model card.
- Modo razonamiento (sufijo Reasoning en el modelo base; la model card no detalla si la variante abliterated conserva el modo extendido de pensamiento).
- Generacion de codigo y matematicas: capacidades esperables del modelo base, aunque no se documentan explicitamente en la model card de esta build.
- Soporte de tool calling / function calling: no documentado en la model card disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor menciona que el modelo es uno de los candidatos para un servidor local compatible con la API de Anthropic ("Claude Code Local") en Apple Silicon, pero no detalla capacidades de agente del modelo.
- Multilingue: los idiomas no estan listados en la model card.
- Capacidades especiales: tri-modalidad (texto, imagen y audio) empaquetada en un unico modelo de 33 B; peso en bf16.

## Casos de uso

- Asistente local multimodal en macOS: ejecutar via `mlx-vlm` permisos de inferencia 100 % local para describir imagenes (capturas, fotos tecnicas) sin depender de servicios en la nube, aprovechando el soporte MLX en Apple Silicon.
- Transcripcion y analisis de audio en local: usar la torre de audio para transcribir notas de voz y luego resumirlas o responder preguntas sobre ellas en el mismo modelo, evitando dos pipeline separados.
- Prototipado de agentes locales: integrar el modelo con el servidor local compatible con la API de Anthropic del autor ("Claude Code Local") para experimentar con agentes de desarrollo sobre Apple Silicon.
- Vision por computador aplicada a documentacion: pasar capturas o paginas escaneadas junto con preguntas para extraer texto e interpretar diagramas, siempre que no afecte a politicas de seguridad (al haber sido eliminada la alineacion).
- Generacion de codigo en local para desarrolladores en Mac: utilizar el modelo como asistente de codigo en entornos donde no se sube codigo a la nube (aunque el usuario asume la responsabilidad sobre las salidas).
- Investigacion sobre eliminacion de alineamiento: analizar los efectos de la abliteracion direccional en modelos Omni de 30 B, comparando salidas con y sin el proceso para estudiar direcciones de rechazo en arquitecturas hibridas MoE/Mamba.
- Despliegue en GPU no Apple via GGUF: gracias a la conversion GGUF Q4_K_M de terceros, ejecutar el modelo en llama.cpp con texto, vision y audio activos en equipos con GPU comunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente la verificacion de abliteracion (6/6 en un conjunto dañino reservado) y que las modalidades de vision y audio funcionan (descripcion de imagenes y transcripcion de voz), pero no aporta cifras de MMLU, HumanEval, GSM8K u otros. Tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: ~62 GB en bf16 segun la model card; no caben en una GPU de consumo de 24 GB. Con la version GGUF Q4_K_M de terceros, la huella aproximada se reduce a un orden de ~20-25 GB (estimacion orientativa; no confirmada en la ficha del autor).
- GPU/equipos recomendados: concentrado principal en Apple Silicon con memoria unificada suficiente (el repo de MLX requiere un Mac con una cantidad de memoria unificada que soporte ~62 GB de pesos, por ejemplo configuraciones de 64 GB o mas; la model card no da el minimo). Para la version GGUF, GPUs con VRAM suficiente para Q4_K_M (serie RTX 4090/5090 o superior; la ficha no lista un modelo concreto).
- Consumidor: en bf16, no; en GGUF Q4_K_M, posible en una RTX 4090 (24 GB) solo si la suma de pesos, mmproj y contexto encaja en los 24 GB, lo que debe verificarse caso por caso.
- Opciones de despliegue: mlx-vlm 0.6.12+ (con soporte Omni) para el formato MLX; llama.cpp para la conversion GGUF de terceros; no se documenta soporte de vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 (esta ficha) | 33 B totales, ~3 B activos | Texto, imagen, audio | MLX (safetensors), bf16 | other | Hugging Face, 928 descargas |
| Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (mlx-community, base) | 33 B totales, ~3 B activos | Texto, imagen, audio | MLX, bf16 | other | Hugging Face (modelo base) |
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF (wacomctl672) | 33 B totales, ~3 B activos | Texto, imagen, audio | GGUF Q4_K_M | other | Hugging Face |
| Otras builds abliterated del modelo base (NVFP4 / GGUF) | 33 B totales, ~3 B activos | Texto, imagen, audio | NVFP4 / GGUF | other | Hugging Face (mencionadas por el autor) |

No hay modelos comparables de otra familia documentados en la informacion proporcionada. Las alternativas listadas son derivaciones directas del mismo modelo base, por lo que la comparacion relevante es de formato, precision y plataforma (Apple Silicon MLX frente a GGUF/llama.cpp o NVFP4).

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo no aplica rechazo ante solicitudes dañinas. Su uso conlleva responsabilidad plena del operador.
- Riesgo de alucinacion en texto, vision y audio: propio de un modelo de 33 B, y ademas la model card no aporta datos de evaluacion ni benchmarks.
- Sesgos y comportamiento heredado del base: no hay informacion sobre sesgos documentados.
- La abliteration se ejecuto en bloques 16 y 31 con proyecciones ortogonalizadas; no se documenta si el proceso degrada de forma secundaria otras capacidades (razonamiento, codigo, matematicas). No hay evidencia cuantitativa de ello, solo afirmaciones cualitativas sobre vision y audio.
- Requiere `mlx-vlm` >= 0.6.12 con soporte Omni; versiones anteriores no pueden cargar el modelo y no hay garantia de que la conversion a GGUF funcione sin el parche indicado a `llama.cpp/conversion/nemotron.py`.
- La licencia es "other" y no aparece el detalle de su texto en la informacion disponible; antes de uso comercial debe consultarse la licencia original del modelo base de NVIDIA y la del repo de divinetribe.
- El tamano de pesos (~62 GB) descarta su despliegue en la mayoria de GPUs de consumo en bf16; la ruta realista para usuario final es GGUF Q4_K_M de terceros, que no es oficial del autor original de este repo.
- Los idiomas soportados no estan documentados, por lo que no se puede asegurar cobertura multilingue fuera del inglés.
- El autor declara que esta es la primera build abliterated del Omni en MLX; la afirmacion no esta verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base (mlx-community): https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local (servidor API de Anthropic en local para Apple Silicon): https://github.com/nicedreamzapp/claude-code-local
- Agent-12 (leaderboard de agentes locales): https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Discusion #1 (detalles de la conversion GGUF): https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
