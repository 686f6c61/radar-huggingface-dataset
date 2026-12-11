# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Mac es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por el equipo Qwen. La cuantizacion la desarrolla Micrinf (autor guswns531) y aplica un esquema trellis de aproximadamente 5,2 bits por peso en las capas de expertos, manteniendo el resto de capas en INT8. El objetivo es ofrecer una version del modelo base mas cercana al original BF16 que la variante por defecto de 3,8 bits del mismo autor, a cambio de un mayor consumo de memoria.

El modelo esta pensado para ejecutarse en Apple Silicon, concretamente en Macs con chip M5 y 48 GB de memoria unificada o mas, mediante el motor propietario Micrinf v0.2.1 o superior. No es un formato generico: no se abre en LM Studio, Ollama ni llama.cpp, lo que restringe su uso al ecosistema Micrinf.

La relevancia de esta ficha radica en que documenta una cuantizacion especializada para hardware Apple, con metricas de divergencia KL frente al original y una comparativa directa con la variante de 3,8 bits. Es texto unicamente, soporta coreano e ingles, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis ~5,2 bits en expertos; INT8 en capas dense, lm_head y MTP; tabla n-gram en FP8 |
| Idiomas soportados | Coreano (ko), ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Micrinf (no GGUF, no safetensors estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, con 35B parametros totales y aproximadamente 3B activos por token. Esta cuantizacion conserva esa estructura y aplica compresion trellis de aproximadamente 5,2 bits por peso en las capas de expertos, mientras que las capas dense, lm_head, la tabla n-gram FP8 y el modulo MTP (multi-token prediction) se mantienen en INT8 o FP8. El resultado ocupa 22,17 GB en el almacen de expertos y 26,5 GB para el cuerpo del modelo sin la tabla n-gram, con una descarga total de aproximadamente 47 GB.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada. La model card unicamente documenta el proceso de cuantizacion y las metricas de fidelidad frente al BF16 original, medidas en un Jetson Thor con documentos en coreano, ingles y codigo, ademas de WikiText-2 (16 ventanas de 2K tokens). Respecto a la variante de 3,8 bits, esta version reduce la divergencia KL un 28 % en coreano, un 35 % en ingles y un 40 % en codigo.

## Capacidades

- Generacion de texto en coreano e ingles, con bloqueo explicito de tokens en chino y japones.
- Razonamiento y generacion de codigo, con mejor fidelidad al original en tareas de codigo (KL 0,007 frente a 0,012 de la variante de 3,8 bits).
- Prediccion multi-token (MTP) integrada en el motor Micrinf, que acelera la decodificacion.
- Tabla n-gram en FP8 para mejorar la coherencia en la generacion.
- Ejecucion local en Apple Silicon sin dependencia de servicios en la nube.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistencia de escritura en coreano e ingles en local: el modelo permite redactar y revisar textos en ambos idiomas sin enviar datos a la nube, gracias a su ejecucion en Mac con memoria unificada.
- Generacion de codigo en un portatil o estacion de trabajo Apple: con KL de 0,007 en codigo frente al BF16, es adecuado para autocompletado y generacion de fragmentos en entornos de desarrollo locales.
- Prototipado de aplicaciones NLP en coreano: util para equipos que necesitan un modelo de 35B con buen rendimiento en coreano sin infraestructura GPU dedicada.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de esquemas trellis de 5,2 bits frente a 3,8 bits en modelos MoE.
- Traduccion y adaptacion de contenido entre coreano e ingles en flujos editoriales locales.
- Evaluacion de motores de inferencia alternativos: permite comparar el rendimiento del motor Micrinf frente a otras soluciones en hardware Apple.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en un Mac, los datos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta divergencia KL frente al modelo original BF16:

| Metrica (KL, menor es mejor) | 3,8 bits | 5,2 bits |
|---|---|---|
| Coreano | 0,048 | 0,035 |
| Ingles | 0,028 | 0,018 |
| Codigo | 0,012 | 0,007 |
| WikiText-2 | 0,044 | 0,032 |

## Requisitos de hardware

- Memoria recomendada: 48 GB o mas de memoria unificada en Apple Silicon (chip M5).
- En Macs de 32 GB no arranca con la configuracion por defecto; solo es posible con MTP desactivado, contexto corto y la opcion `--skip-checks`, lo que el autor no recomienda.
- GPU recomendadas: Apple M5 con 48 GB o superior. Existe una variante para Linux (CUDA) publicada como 5.2bit-Cuda.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) en este formato, ya que el motor es exclusivo de Apple Silicon y el formato no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Opciones de despliegue: exclusivamente el motor Micrinf v0.2.1 o superior, con el comando `micrinf download --repo Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-5.2bit-Mac | 35B (3B activos) | no disponible | Micrinf | Apache 2.0 | Apple M5, 48 GB+ |
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B (3B activos) | no disponible | Micrinf | Apache 2.0 | Apple, 32 GB+ |
| Qwen4-35B-A3B-Trellis-5.2bit-Cuda | 35B (3B activos) | no disponible | Micrinf | Apache 2.0 | Linux CUDA |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B (3B activos) | no disponible | safetensors | Apache 2.0 | GPU con VRAM suficiente |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de benchmarks que permitan comparar con modelos de otros autores.

## Limitaciones y advertencias

- Formato propietario: no es compatible con LM Studio, Ollama, llama.cpp, vLLM ni TGI; solo funciona con el motor Micrinf.
- Requiere hardware especifico: Apple M5 con 48 GB o mas de memoria unificada.
- Solo texto: no soporta vision, audio ni otras modalidades.
- Solo coreano e ingles: los tokens de chino y japones se bloquean en la salida, lo que limita su uso multilingue.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Micrinf puede condicionar el despliegue en produccion.
- La cuantizacion introduce divergencia respecto al BF16 original (KL de 0,035 en coreano, 0,018 en ingles y 0,007 en codigo), por lo que no es equivalente al modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 3,8 bits para Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Variante de 5,2 bits para CUDA: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Repositorio del motor Micrinf: https://github.com/Micrinf/micrinf
- Perfil del autor: https://github.com/guswns531
