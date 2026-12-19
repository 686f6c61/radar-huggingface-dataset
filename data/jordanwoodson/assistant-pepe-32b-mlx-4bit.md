# jordanwoodson/Assistant-Pepe-32B-mlx-4bit

## Resumen

Assistant-Pepe-32B-mlx-4bit es una cuantizacion en formato Apple MLX de 4 bits del modelo Assistant_Pepe_32B, desarrollado por SicariusSicariiStuff y derivado a su vez de Qwen/Qwen3-32B. La ficha la publica el usuario jordanwoodson en Hugging Face y su proposito principal es permitir la ejecucion del modelo de 32B parametros en equipos Apple Silicon con memoria unificada, reduciendo el peso de los pesos a 18,43 GB repartidos en 4 shards.

El modelo conserva la arquitectura Qwen3 (transformer denso) y el pipeline de generacion de texto conversacional. La cuantizacion se realizo con mlx-lm 0.32.2 sobre mlx 0.33.0, con group_size=64 y modo affine, lo que da aproximadamente 4,50 bits por peso. Es relevante para desarrolladores que trabajan en macOS y quieren ejecutar un modelo de 32B de forma local sin depender de GPUs NVIDIA ni de servicios en la nube.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base, los datos utilizados ni los resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, model_type `qwen3`) |
| Parametros totales | 32B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64, ~4,50 bpw); existe tambien version 8-bit publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4 shards, 18,43 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3, un transformer denso de 32B parametros. El modelo original Assistant_Pepe_32B es un ajuste de Qwen/Qwen3-32B realizado por SicariusSicariiStuff, orientado a generacion de texto conversacional. La cuantizacion MLX aplicada por jordanwoodson emplea cuantizacion affine de 4 bits con group_size=64, lo que produce un peso medio de aproximadamente 4,50 bits por parametro y un total de 18,43 GB en 4 shards.

La conversion incluye un parche de RoPE para compatibilidad con Transformers v5: se elevaron `rope_theta` (valor 1000000) y, cuando aplica, `rope_scaling` desde `rope_parameters` en `config.json`, manteniendo `rope_parameters` intacto para que mlx-lm use las frecuencias RoPE previstas en lugar de los valores por defecto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados de la base Qwen3-32B (no documentados especificamente en la model card).
- Soporte de etiquetas think si el modelo base las emplea (no confirmado en la informacion disponible).
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.
- Capacidades multilingues: no disponibles en la documentacion.
- Tool calling, function calling y uso como agente: no documentados en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse en un Mac con 32 GB o mas de memoria unificada usando mlx-lm, lo que permite mantener conversaciones privadas sin enviar datos a servicios externos.
- Prototipado de aplicaciones de chat en Apple Silicon: desarrolladores que quieran integrar un modelo de 32B en una app de escritorio pueden cargarlo con la API de Python de mlx-lm y aplicar la plantilla de chat del tokenizer.
- Evaluacion de calidad de cuantizacion: la version 4-bit permite comparar el impacto de la cuantizacion frente a la version 8-bit publicada por el mismo autor y frente al modelo original en fp16/bf16.
- Generacion de codigo en entornos sin GPU NVIDIA: al estar en formato MLX, puede usarse en portatiles Apple para tareas de autocompletado o generacion de scripts sin depender de CUDA.
- Experimentacion academica con modelos de 32B: investigadores con equipos Apple pueden reproducir experimentos de generacion de texto sin infraestructura de centro de datos.
- Despliegue de bajo coste en estaciones de trabajo Mac: el peso de 18,43 GB permite cargar el modelo en memoria unificada de 32 GB o superior, reduciendo la huella frente a la version sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 32 GB o mas de memoria unificada recomendados por el autor para la version 4-bit (pesos de 18,43 GB mas overhead de ejecucion).
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 32 GB o superior (por ejemplo, Mac Studio o MacBook Pro con chip M-series de gama alta). No aplica a GPUs NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada; no es compatible con CUDA.
- Opciones de despliegue: mlx-lm (CLI y API de Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordanwoodson/Assistant-Pepe-32B-mlx-4bit | 32B (4-bit, ~4,50 bpw) | no disponible | MLX safetensors (18,43 GB) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| jordanwoodson/Assistant-Pepe-32B-mlx-8bit | 32B (8-bit) | no disponible | MLX safetensors | apache-2.0 | Hugging Face (mismo autor) |
| SicariusSicariiStuff/Assistant_Pepe_32B | 32B | no disponible | safetensors (formato original) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-32B | 32B | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion respecto al modelo original en fp16/bf16; no hay benchmarks publicados que cuantifiquen esa perdida.
- El modelo solo es ejecutable con mlx-lm en Apple Silicon; no es compatible con CUDA, vLLM ni llama.cpp en su formato actual.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-32B y del ajuste Assistant_Pepe_32B por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su calidad o estabilidad en produccion.
- El recuento de parametros de 32B procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card no documenta la plantilla de chat, los ajustes de muestreo recomendados ni el modo de razonamiento; se remite a la ficha del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/jordanwoodson/Assistant-Pepe-32B-mlx-4bit
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_32B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-32B
- Version 8-bit: https://huggingface.co/jordanwoodson/Assistant-Pepe-32B-mlx-8bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
