# Hamburg3rr/krea2-dragon-girl-lora

## Resumen

Krea2 Dragon Girl LoRA (`gpt_dragon_girl`) es un adaptador LoRA de un solo personaje para el modelo base de generacion de imagen `krea/Krea-2-Raw`, desarrollado por el usuario Hamburg3rr. Resuelve un problema muy concreto de los flujos de trabajo con modelos de difusion: fijar de forma consistente la identidad visual de un personaje anime original (pelo blanco, cuernos, ojos lavanda, orejas de elfo, alas translucidas y cola escamada) sin perder flexibilidad en vestuario, pose, iluminacion y escenario.

El adaptador se entrena sobre una arquitectura DiT/UNet con objetivo flow matching y se distribuye en formato `safetensors` compatible con la libreria `diffusers` y con ComfyUI. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un LoRA de rango bajo (`rank = 16`, `alpha = 16`) sobre el bloque difusor, sin entrenamiento del text encoder.

Su relevancia practica radica en que esta disenado para inferencia rapida en 8 pasos con `Krea-2-Turbo` (incluidos checkpoints GGUF cuantizados como `krea2_turbo_bf16-Q5_1.gguf`) y con un peso recomendado de 0,60, lo que permite integrarlo en pipelines ligeros de generacion de imagen en consumidor. No es un modelo de lenguaje: no tiene parametros de LLM, contexto de texto ni capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16) sobre bloque difusor DiT/UNet de `krea/Krea-2-Raw`; objetivo flow matching |
| Parametros totales | No disponible (repo de 0,1 GB; LoRA de rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; sin ventana de contexto) |
| Tipos de cuantizacion | Compatible con checkpoints base en bf16, fp8_scaled y GGUF (por ejemplo `krea2_turbo_bf16-Q5_1.gguf`); el LoRA se distribuye en safetensors |
| Idiomas soportados | No disponibles; las instrucciones de prompt se recomiendan en ingles natural |
| Licencia | krea-2-community-license (licencia "other"; enlace a la licencia en el repo del modelo base) |
| Formato de pesos | safetensors (`krea2_dragon_girl.safetensors`), cargable con `LoraLoaderModelOnly` en ComfyUI o con diffusers |
| Modelo base | krea/Krea-2-Raw |
| Trigger word | `gpt_dragon_girl` |
| Fuerza recomendada del LoRA | 0,60 (rango util 0,55-0,75) |
| Text encoder recomendado | `qwen3vl_4b` (tipo CLIP configurado como `krea2`) |
| VAE recomendado | `qwen_image_vae.safetensors` |
| Ajustes de muestreo (Turbo) | 8 pasos, CFG = 1,0 |
| Resolucion de entrenamiento | 1024 px, con bucketing por relacion de aspecto |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado unicamente al bloque difusor (`train_unet: true`, `train_text_encoder: false`). El modelo base, `krea/Krea-2-Raw`, emplea una arquitectura de difusion con objetivo flow matching y tipo de timestep lineal (`flowmatch`, `timestep_type: linear`), segun la configuracion de entrenamiento declarada. El adaptador se entrena con `ostris/ai-toolkit` bajo el perfil `arch: krea2`.

El dataset de entrenamiento consta de 17 imagenes curadas de un unico personaje, con captions en ingles natural generadas con `Qwen3-VL-4B-Instruct`. El entrenamiento se ejecuta durante 1500 pasos a 1024 px con bucketing por relacion de aspecto, usando el optimizador `adamw8bit` con `lr = 1e-4` y `weight_decay = 1e-4`. No se documenta el numero total de tokens de imagen procesados, ni si hubo tecnicas de regularizacion adicionales, ni el detalle de la composicion del dataset mas alla de las 17 imagenes.

## Capacidades

- Generacion text-to-image de un personaje anime especifico mediante la trigger word `gpt_dragon_girl`.
- Fijacion de atributos de identidad: pelo blanco, cuernos, ojos lavanda, orejas de elfo, alas translucidas lavanda y cola escamada.
- Flexibilidad de vestuario, pose, iluminacion y escenario al operar en el rango de fuerza 0,55-0,75.
- Compatibilidad con `Krea-2-Turbo` para inferencia en 8 pasos con CFG 1,0.
- Compatibilidad con checkpoints cuantizados GGUF (`UnetLoaderGGUF`) y fp8_scaled en ComfyUI.
- Integracion con diffusers y con `LoraLoaderModelOnly` (LoRA solo sobre DiT/UNet).
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision de entrada ni audio: no es un modelo de lenguaje.

## Casos de uso

- Ilustracion de personaje consistente para proyectos de narrativa visual: aplicar `gpt_dragon_girl` con fuerza 0,60 y prompts en ingles describiendo escena y vestuario permite generar variantes coherentes del mismo personaje a 1024 px en 8 pasos con Krea-2-Turbo.
- Creacion de assets para juegos indie o novelas visuales: el LoRA mantiene rasgos faciales, alas y cola entre distintas poses y expresiones, reduciendo el trabajo manual de retoque de consistencia.
- Prototipado rapido de portadas y banners para capitulos: la combinacion de trigger word al inicio del prompt y descripciones naturales de escenario (santuario con cerezos, biblioteca, calle nevada) cubre composiciones editoriales con coste computacional bajo.
- Generacion de variaciones de vestuario estacional: el rango 0,55-0,75 permite cambiar kimono, rebeca o abrigo sin perder la identidad del personaje, util para calendarios o merchandising.
- Flujos de trabajo en ComfyUI con checkpoints cuantizados GGUF: el LoRA se carga con `LoraLoaderModelOnly` sobre `krea2_turbo_bf16-Q5_1.gguf`, lo que facilita despliegue en equipos con VRAM limitada.
- Generacion de imagenes de referencia para artistas: sirve como base para bocetos y direccion de arte, con prompts que especifican pose, iluminacion y localizacion.
- Experimentacion en investigacion de personalizacion de modelos de difusion: el repositorio documenta hiperparametros completos (rank, alpha, LR, pasos, optimizador), lo que lo convierte en un caso reproducible para estudiar LoRA de personaje con datasets pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra generadas con fuerza 0,60 y Krea-2-Turbo en 8 pasos, sin metricas cuantitativas (FID, CLIP score, similitud de identidad ni comparativas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del checkpoint base seleccionado; con `krea2_turbo_bf16-Q5_1.gguf` (GGUF Q5_1) el consumo es inferior al de bf16 completo, pero no se publican cifras.
- GPU recomendadas: no disponible. El autor menciona ejecucion en ComfyUI con GGUF y fp8_scaled, lo que sugiere compatibilidad con GPU de consumo, sin modelos concretos indicados.
- Cabe en consumer GPU: no confirmado; la disponibilidad de checkpoints GGUF Q5_1 y fp8_scaled apunta a que si es viable en GPU de consumo, pero no hay datos de VRAM.
- Opciones de despliegue: ComfyUI (`UnetLoaderGGUF`, `LoraLoaderModelOnly`), diffusers, y checkpoints base en safetensors fp8_scaled o GGUF.
- Latencia y throughput estimados: no disponibles. La inferencia se recomienda en 8 pasos con CFG 1,0, lo que reduce el coste frente a configuraciones de 20-30 pasos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea2 Dragon Girl LoRA (`gpt_dragon_girl`) | LoRA de personaje sobre Krea-2-Raw | No disponible (repo 0,1 GB, rank 16) | No aplica | Sin benchmarks publicados | krea-2-community-license | Hugging Face (0 descargas, 1 like) |
| Krea-2-Raw (`krea/Krea-2-Raw`) | Modelo base text-to-image | No disponible | No aplica | No disponible | krea-2-community-license | Hugging Face (modelo base) |
| Krea-2-Turbo | Variante destilada para pocos pasos del base | No disponible | No aplica | No disponible | krea-2-community-license (segun base) | Checkpoints GGUF y fp8_scaled referenciados en la model card |

No se dispone de datos de benchmarks ni de comparativas con otros LoRA de personaje para establecer diferencias cuantitativas. La comparativa se limita a la relacion con el modelo base y su variante Turbo.

## Limitaciones y advertencias

- Dataset muy pequeno (17 imagenes): riesgo de sobreajuste a poses, angulos y composiciones presentes en el entrenamiento, con posible degradacion de la identidad fuera de esas condiciones.
- Solo se entrena el bloque difusor; el text encoder no se ajusta, por lo que la fidelidad depende del prompt y del modelo base.
- La fuerza recomendada es 0,60 (rango 0,55-0,75); valores superiores pueden rigidizar la composicion y valores inferiores perder los rasgos del personaje.
- Prompting en ingles natural: no hay soporte documentado para otros idiomas.
- Licencia `krea-2-community-license`: es una licencia "other" con condiciones especificas del modelo base; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente en manos, texto en imagen y detalles finos de alas o escamas.
- Sin benchmarks publicados ni validacion cuantitativa de consistencia de identidad.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes: es exclusivamente un adaptador text-to-image.

## Enlaces

- Hugging Face: https://huggingface.co/Hamburg3rr/krea2-dragon-girl-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia (referenciada en el modelo base): https://huggingface.co/krea/Krea-2-Raw
- Trainer utilizado: `ostris/ai-toolkit` (no se proporciona URL en la informacion disponible)
