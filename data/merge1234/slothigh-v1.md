# Merge1234/slothigh-v1

## Resumen

`Merge1234/slothigh-v1` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `black-forest-labs/flux-3-image-klein-base`, un modelo de difusion texto-a-imagen de la familia Flux 3. Lo publica el usuario Merge1234 en Hugging Face y su funcion es especializar el modelo base en un concepto visual concreto, activado mediante el token desencadenante `zvkq`, tal como se aprecia en el prompt de validacion (un par de guantes de boxeo rojos sobre fondo blanco).

El adaptador se entreno con SimpleTuner durante 2000 pasos, con rango LoRA 32 y alpha 32, sobre un conjunto de 80 imagenes de entrenamiento a 512x512 y tres conjuntos de regularizacion sintetica de 834 imagenes cada uno. El pipeline declarado es texto-a-imagen, con soporte tambien de imagen-a-imagen, y el repositorio ocupa 0,5 GB.

Es relevante como ejemplo de flujo de personalizacion ligero sobre modelos Flux de tercera generacion: no requiere reentrenar el modelo base ni el codificador de texto, solo cargar los pesos LoRA adicionales sobre el checkpoint de Flux 3 Image Klein Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion Flux 3 Image; prediccion flow matching |
| Parametros totales | No disponible (rango LoRA 32, alpha 32,0; tamano de repo 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificada por el autor; el codigo de inferencia menciona cuantizacion opcional del transformer con `optimum.quanto` en `qint8` |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | Pesos LoRA compatibles con diffusers y SimpleTuner (no se detalla safetensors en la informacion) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32,0 con dropout 0,0 e inicializacion estandar, acoplado a `black-forest-labs/flux-3-image-klein-base`. El entrenamiento usa prediccion de tipo flow matching con el planificador `FlowMatchEulerDiscreteScheduler` en inferencia. El codificador de texto no se entreno: se reutiliza el del modelo base.

Los hiperparametros de entrenamiento son: 2000 pasos, learning rate 1e-4 con planificador `constant_with_warmup` y 25 pasos de warmup, max grad norm 1,0, batch efectivo 2 (micro-batch 2, sin acumulacion), checkpointing de gradientes activado, optimizador `adamw_bf16`, precision de parametros entrenables BF16 pura, precision del modelo base `no_change` y probabilidad de caption dropout del 0,0 %. El dataset principal (`training-512`) contiene 80 imagenes con 99 repeticiones a 0,262144 megapixeles; los tres conjuntos de regularizacion (`synthetic-regularisation-512-512x512`, `512-384x672` y `512-672x384`) aportan 834 imagenes cada uno con 3 repeticiones. El entrenamiento se realizo en una unica GPU.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con el modelo base Flux 3 Image Klein Base.
- Edicion o transformacion imagen-a-imagen (image-to-image) segun los tags del repositorio.
- Especializacion en un concepto o estilo concreto activado por el token `zvkq`.
- Inferencia condicionada con prompt negativo y escala de guiado (CFG 3,5 en la validacion).
- Reutilizacion del codificador de texto del modelo base, sin necesidad de ajustarlo.
- Compatibilidad con el ecosistema diffusers y con pesos LoRA cargables mediante `load_lora_weights`.
- No dispone de capacidades de texto, codigo, razonamiento ni tool calling: es un modelo generativo de imagen.

## Casos de uso

- Personalizacion de marca o producto: con 80 imagenes de entrenamiento y un token desencadenante, el adaptador genera variaciones de un objeto concreto (por ejemplo, guantes de boxeo rojos) bajo prompts diferentes, ideal para catalogos o mockups.
- Generacion de activos aislados sobre fondo neutro: el prompt de validacion muestra un objeto limpio sobre fondo blanco, util para e-commerce y banners.
- Prototipado rapido de estilos o conceptos: al ser LoRA (0,5 GB), se puede cargar y descartar sobre el mismo base sin coste de almacenamiento de checkpoints completos.
- Flujos de como-series con un personaje u objeto consistente: el token desencadenante permite mantener coherencia visual entre distintas generaciones de una misma campana.
- Investigacion de personalizacion de modelos Flux: el repositorio incluye todos los hiperparametros y datasets con repeticiones, lo que sirve de referencia reproducible con SimpleTuner.
- Integracion en pipelines de generacion con diffusers: el codigo de ejemplo permite encadenar el LoRA con el modelo base en un servicio de inferencia GPU, con cuantizacion opcional a qint8 si falta VRAM.
- Experimentacion con imagen-a-imagen y control de composicion: el tag image-to-image y la configuracion de resolucion fija (512x512) permiten probar transformaciones sobre imagenes de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio LoRA pesa 0,5 GB; la VRAM real la determina el modelo base Flux 3 Image Klein Base cargado en BF16. No se proporciona cifra de VRAM del base en la ficha.
- El codigo de inferencia sugiere cuantizar el transformer a `qint8` con `optimum.quanto` si falta memoria, indicando que no hace falta para reconstruir el resultado de entrenamiento.
- GPU recomendadas: no disponible en la informacion; el ejemplo usa CUDA con fallback a MPS y CPU, lo que sugiere direccionamiento a GPU consumer con cuantizacion o a Apple Silicon.
- Cabe en GPU consumer: si, al menos con la cuantizacion opcional indicada; no se concretan modelos de tarjeta.
- Opciones de despliegue: diffusers con `Flux3ImagePipeline` de SimpleTuner y `load_lora_weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. La validacion usa 50 pasos de inferencia con CFG 3,5 a 512x512.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Merge1234/slothigh-v1` | `flux-3-image-klein-base` | LoRA rango 32 (0,5 GB) | no aplica | no disponible (sin benchmarks) | other | Hugging Face, 0 descargas, 0 likes |
| `black-forest-labs/flux-3-image-klein-base` | propio | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Otros LoRA sobre Flux 3 | `flux-3-image-klein-base` | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El tag `not-for-all-audiences` indica que el autor advierte contenido para todos los publicos, por lo que puede producir material sensible; conviene filtrar en produccion.
- La licencia es `other` sin texto completado en la informacion: hay que revisar el documento de licencia en el repositorio antes de uso comercial.
- El codificador de texto no se entreno, asi que el control semantico fino del concepto depende del prompt y del token `zvkq`.
- El entrenamiento se hizo con captions a probabilidad de dropout 0,0 % y solo 80 imagenes reales, con regularizacion sintetica: existe riesgo de sobreajuste al concepto y de baja generalizacion fuera de la distribucion de entrenamiento.
- La resolucion de entrenamiento y validacion es 512x512 (0,262144 megapixeles): el uso a resoluciones mayores no esta validado.
- El modelo tiene 0 descargas y 0 likes, y no hay benchmarks ni evaluaciones de calidad en la informacion; no hay evidencia publica de rendimiento.
- Los datos de idioma, contexto y cuantizacion no estan documentados, lo que dificulta planificar despliegues a escala.
- Al ser un adaptador LoRA, requiere siempre el modelo base y una carga adicional; no es un checkpoint autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Merge1234/slothigh-v1
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
