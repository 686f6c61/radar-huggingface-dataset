# abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo Smaug-Qwen4-35B-A3B-Faithful, desarrollado por Abacus.AI. A su vez, ese modelo base es Qwen/Qwen4-35B-A3B con un fichero DIAL (Dynamic Inference-Time Activation Levels) fusionado en sus pesos: un mecanismo que modifica el comportamiento del modelo en tiempo de inferencia sin necesidad de fine-tuning, adaptadores ni prompts de sistema.

El modelo es multimodal (pipeline image-text-to-text), de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura. Su principal reclamo es la reduccion de alucinaciones medidas con el evaluador HHEM de Vectara: la tasa pasa del 5,49 % en el modelo base al 0,60 % con el DIAL activado en los pesos bf16, y al 0,80 % en esta build MLX de 8 bits (8 de 1006 casos).

Es relevante porque demuestra un enfoque alternativo a las tecnicas habituales de mitigacion de alucinaciones en modelos abiertos, y porque ofrece despliegue local en Macs con Apple silicon mediante la libreria mlx-vlm, con una build de 59,88 GB de pesos. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con encoder de vision | 
| Parametros totales | 35B segun nomenclatura del modelo (recuento sin verificar; no se infiere de este dato el tamano de pesos ni la VRAM) |
| Parametros activos | 3B segun nomenclatura del modelo (sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines (affine), group size 64; encoder de vision en bf16; existe build de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm) |
| Tamano de pesos | 59,88 GB (8 bits); build de 4 bits: 32,14 GB |
| Libreria / runtime | mlx-vlm 0.8.6, MLX 0.33.0 |
| Plataforma objetivo | Apple silicon (Mac); probado por el autor en Linux con GPU NVIDIA, no en Mac |

## Arquitectura y entrenamiento

El modelo base Smaug-Qwen4-35B-A3B-Faithful parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con cabeza de prediccion multi-token (multi-token-prediction). Sobre esos pesos se fusiona un fichero DIAL de niveles de activacion por capa, desarrollado por Abacus.AI, que modula la conducta del modelo en inferencia sin cambiar la arquitectura. Esta build elimina la cabeza de prediccion multi-token y mantiene el encoder de vision en bf16.

No se dispone en la informacion disponible de detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). La cuantizacion se realizo desde los pesos bf16 del repositorio principal con 8 bits afines y group size 64. El tokenizador proviene del repositorio principal (`tokenizer-compat`), sin necesidad de codigo remoto.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento multimodal: acepta imagenes junto al prompt (image-text-to-text) mediante mlx-vlm.
- Modo de razonamiento activable o desactivable (parametro `enable-thinking`); el autor indica que los numeros principales de HHEM se obtienen con el modo thinking desactivado.
- Soporte de llamadas a herramientas (tool calling), verificado en las pruebas del autor.
- Reduccion de alucinaciones especificamente optimizada mediante el fichero DIAL fusionado (HHEM de Vectara: 0,60 % en bf16, 0,80 % en esta build de 8 bits).
- Servidor compatible con la API de OpenAI (`mlx_vlm.server`).

## Casos de uso

- Generacion con citas fieles a contexto: el autor ejemplifica el prompt "Summarize using only the passage: ...", escenario en el que la tasa de alucinacion baja a 0,60 %/0,80 % en HHEM, adecuado para resumenes documentales en Mac con Apple silicon.
- Descripcion y analisis de imagenes desde terminal o servidor local: `mlx_vlm.generate --image photo.jpg --prompt "Describe this image."`, util en prototipado de pipelines multmodales sin depender de APIs externas.
- Integracion en entornos con API OpenAI: `mlx_vlm.server --port 8080` expone un endpoint compatible con OpenAI, lo que permite sustituir clientes existentes por un modelo local en Mac.
- Fine-tuning o evaluacion de DIAL: al ser open-weights (Apache 2.0) y publicarse el modelo base, sirve como punto de partida para comparar el comportamiento con y sin thinking en tareas sensibles a alucinaciones.
- Asistentes de usuario en equipos Apple silicon: despliegue local sin GPU NVIDIA, aprovechando el backend Metal/MLX, con pesos de 32,14 GB (4 bits) o 59,88 GB (8 bits) segun memoria disponible.
- Agentes con tool calling: la verificacion de llamada a herramienta en las pruebas del autor lo hace apto para experimentos de agentes multi-paso locales.
- Vision + texto en servidor interno: pipeline image-text-to-text con opcion de thinking desactivado para reducir latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| HHEM (Vectara public set), base bf16 sin DIAL | 5,49 % | Datos del autor sobre bf16 del repo principal |
| HHEM, modelo principal con DIAL | 0,60 % | Modo thinking off; runs propios del autor |
| HHEM, esta build MLX 8-bit | 0,80 % (8 de 1006) | Medido en el repo principal bf16? No: dato del autor para esta build |
| Memoria pico en prueba corta (Linux + NVIDIA) | 60,797 GB | Expectativa de mayor consumo con entradas largas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Mac con Apple silicon (MLX). Tamanos de pesos: 59,88 GB (8 bits) y 32,14 GB (4 bits).
- Memoria pico medida por el autor en una prueba corta en Linux con GPU NVIDIA: 60,797 GB, sin contar entradas largas.
- No cabe en GPUs consumer de gama media; en RTX 4090 (24 GB) solo cabria la build de 4 bits si se reduce el contexto, extremo no contrastado.
- Despliegue recomendado: mlx-vlm 0.8.6 con MLX 0.33.0 (instalacion via `pip install -U mlx-vlm`); build alternativa GGUF en Smaug-Qwen4-35B-A3B-Faithful-GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia del autor: esta build no se ha probado en Mac despite ser su plataforma objetivo; las pruebas se hicieron en Linux con GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit | 35B (3B activos) | no disponible | MLX safetensors | Apache 2.0 | 59,88 GB; HHEM 0,80 % |
| Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit | 35B (3B activos) | no disponible | MLX safetensors | Apache 2.0 | 32,14 GB; menor memoria, precision no detallada |
| Smaug-Qwen4-35B-A3B-Faithful-GGUF | 35B (3B activos) | no disponible | GGUF | Apache 2.0 | Para llama.cpp/Ollama/LM Studio |
| Smaug-Qwen4-35B-A3B-Faithful (bf16) | 35B (3B activos) | no disponible | safetensors | Apache 2.0 | Base con DIAL; HHEM 0,60 % |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | safetensors | no disponible en la informacion | Modelo origen sin DIAL |

Datos de contexto y benchmarks de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos evaluados.
- Alucinacion: aunque la tasa HHEM baja a 0,60 %/0,80 % en el conjunto publico de Vectara, se trata de una metrica especifica de fidelidad a contexto; no garantiza ausencia de errores factuales en otros dominios.
- La cabeza de prediccion multi-token no esta incluida en esta build, por lo que no se puede aprovechar la decodificacion especulativa nativa del modelo base.
- La cuantizacion a 8 bits introduce una pequena perdida de fidelidad: 0,80 % frente a 0,60 % en bf16.
- La build no fue probada en Mac por el autor, a pesar de estar disenada para MLX sobre Apple silicon; el consumo de memoria con entradas largas puede superar con holgura los 60,8 GB observados.
- Requiere mlx-vlm 0.8.6 y MLX 0.33.0; versiones distintas pueden no ser compatibles.
- No se detallan idiomas soportados ni contexto maximo.
- Licencia Apache 2.0; el autor remite a `LICENSE` y `NOTICE` del repositorio principal para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Build 4 bits: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit
- Build GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Abacus.AI: https://abacus.ai
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
