# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantización del modelo Qwen3.6-35B-A3B de Qwen Team, adaptada específicamente para ejecutarse en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publica el usuario hletrd bajo el paraguas del proyecto Xylolabs, que mantiene el código de cuantización tensix-bfp-gptq. El modelo base es un transformer MoE de 35.951.822.704 parámetros totales con 3.000 millones de parámetros activos por token, según indica el sufijo A3B del nombre.

El problema que resuelve es la falta de pesos optimizados para el hardware de Tenstorrent: en lugar de depender de formatos genéricos como GGUF o AWQ, ofrece tensores cuantizados en formato block floating point bfloat4_b (BFP4) que la NPU puede consumir directamente mediante ttnn, con una carpeta adicional empaquetada en tiles de Tensix. Esto permite desplegar un modelo de 35B en aceleradores Tensix con un coste de memoria muy inferior al de BF16.

La relevancia actual es doble: por un lado, demuestra que el ecosistema de cuantización se está diversificando hacia aceleradores no-GPU; por otro, la model card reporta una divergencia media de KL de 0,05013 frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano, lo que da una medida concreta de la pérdida de calidad. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal DeltaNet, segun los nombres de tensores de la model card |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (deducido del sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; resto en BF16. Variantes: bfp4/ (sin empaquetar) y bfp4-packed/ (tiles de Tensix) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp4-packed/), con metadatos quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas de atencion con capas de atencion lineal DeltaNet, tal como revelan los nombres de tensores citados en la model card (`linear_attn.in_proj_a.weight`). La cuantizacion de Xylolabs aplica block floating point de 4 bits a las matrices de atencion, a DeltaNet y a los expertos enrutados y compartidos, mientras que el resto de pesos se mantiene en BF16. La carpeta `bfp4/` ocupa 20,991 GB empaquetada y la carpeta `bfp4-packed/` 23,586 GB, esta ultima almacenada directamente como bytes de tiles de Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta ficha es el pipeline de cuantizacion: el repositorio tensix-bfp-gptq genera pesos en formato bfloat4_b que ttnn puede cargar como tensores de dispositivo, y la model card incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar tensor a tensor. La verificacion reportada confirma que `bfp4-packed/` reproduce los valores de `bfp4/` salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno mediante `apply_chat_template`.
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada.
- Razonamiento y codigo: la cita del blog del modelo base se titula "Agentic Coding Power, Now Open to All", lo que sugiere enfasis en codigo agentico.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: inferido del enfoque "agentic coding" del modelo base, sin detalles tecnicos en esta ficha.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano, pero no se detalla la lista completa de idiomas.
- Inferencia en NPUs Tensix mediante ttnn, con demos en tt-metal (v0.81.1) y soporte de decodificacion trazada a 128 tokens.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar `bfp4-packed/` con tensix-runner o ttnn para servir un modelo de 35B en Wormhole o Blackhole, aprovechando que los pesos ya estan en formato de tile y no requieren conversion en el arranque.
- Prototipado multimodal en hardware no-GPU: usar el pipeline image-text-to-text para tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos donde no hay GPUs NVIDIA disponibles.
- Evaluacion de cuantizacion de 4 bits: emplear el modelo como referencia para medir el impacto de BFP4 frente a BF16 con la metrica KL reportada (0,05013 sobre 8.188 posiciones), util para equipos que investigan formatos de bloque.
- Generacion de codigo asistida: integrar el modelo en un asistente de programacion dentro de un entorno Tensix, aprovechando el enfasis agentico del modelo base, siempre que se valide el soporte real de tool calling.
- Investigacion en atencion lineal: estudiar el comportamiento de las capas DeltaNet cuantizadas a 4 bits comparando sus salidas con las del modelo base en BF16.
- Educacion y demos de hardware abierto: ejecutar el demo `text_demo.py` de tt-metal para mostrar inferencia de un MoE de 35B en silicio de Tenstorrent con un presupuesto de memoria de aproximadamente 21 GB.
- Servicio de chat multilingue: atender conversaciones en ingles y coreano, los dos idiomas cubiertos por la evaluacion de calidad reportada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (bfp4/) | 0,05013 |
| Divergencia KL media vs BF16 (bfp4-packed/) | 0,05013 |
| Posiciones evaluadas | 8.188 (WikiText-2 test y Wikipedia en coreano) |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado bfp4/ | 20,991 GB |
| Tamano empaquetado bfp4-packed/ | 23,586 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa con rivales, pero ese contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: aproximadamente 21 GB para `bfp4/` y 23,6 GB para `bfp4-packed/`, segun los tamanos empaquetados reportados.
- Hardware objetivo: NPUs Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. Requiere definir la variable `MESH_DEVICE` en el entorno Tensix.
- GPU consumer: no es el objetivo del modelo; la carga con transformers y `device_map="auto"` en BF16 requeriria del orden de 70 GB, fuera del alcance de GPUs consumer habituales.
- Opciones de despliegue: ttnn (con `ttnn.open_device` y `ttnn.as_tensor`), tensix-runner (commit 1cd8d64 o posterior) y el demo de tt-metal v0.81.1 (`models/demos/blackhole/qwen36/demo/text_demo.py`). Tambien es cargable con transformers en BF16 para verificacion.
- Latencia y throughput: no disponibles. La model card solo menciona un test trazado de 128 tokens (`traced_128`) sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 | 35,95B totales / 3B activos | no disponible | BFP4 + BF16 | Apache 2.0 | Hugging Face, 330 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La model card menciona una referencia Q4_K_M como linea base para el limite de KL, pero no identifica el modelo concreto ni aporta sus especificaciones. No se dispone de datos suficientes para comparar rendimiento en tareas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,05013 frente a BF16; aunque el autor la situa por debajo de 1,5 veces la referencia Q4_K_M, implica perdida de fidelidad en las salidas.
- El modelo esta disenado para NPUs Tensix; fuera de ese hardware pierde su ventaja principal y requiere cargar los pesos en BF16 con un coste de memoria muy superior.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion agresiva a 4 bits en atencion y expertos.
- La lista completa de idiomas soportados no esta disponible; la evaluacion de calidad solo cubre ingles y coreano.
- El soporte de tool calling y de razonamiento agentico no esta confirmado en la informacion de esta ficha, aunque el modelo base lo promocione.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero NOTICE, segun indica la model card.
- El repositorio ha cambiado de nombre y de estructura de carpetas en varias fechas (2026-11-27 renombrado, 2026-12-11 anadida la carpeta empaquetada), lo que puede romper rutas en scripts existentes.
- La verificacion tensor a tensor solo garantiza equivalencia entre `bfp4/` y `bfp4-packed/`, no frente al modelo original en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Benchmarks completos (referenciado, no incluido): BENCHMARKS.md en el repositorio del modelo
