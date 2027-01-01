# DerTraurigeHund/moss-image-base-furry-v1

## Resumen
`DerTraurigeHund/moss-image-base-furry-v1` es un ajuste fino completo (full fine-tune) de dos etapas del modelo de generación de imágenes `OpenMOSS-Team/MOSS-Image-Base`, publicado por el usuario DerTraurigeHund y orientado a la generación de ilustraciones antropomorfas (furry/anthro). Es un modelo de difusión por flow-matching con un transformer DiT de 5.000 millones de parámetros, un codificador de texto congelado Qwen3.5-9B y un VAE `AutoencoderKLFlux2` en FP32. El objetivo es producir imágenes de arte antropomorfo acabado con fidelidad de estilo y anatomía del personaje, algo que el modelo base generalista cubre solo de forma parcial.

El ajuste se ha entrenado sobre `DerTraurigeHund/furry-curated-50k`, un conjunto de 46.274 imágenes depuradas con OCR y recaptioned con un VLM, con una división equilibrada de 35 % SFW, 30 % cuestionable y 35 % explícito. El autor marca el repositorio como no apto para toda audiencia (`not-for-all-audiences`) y advierte de que el modelo puede generar contenido adulto explícito sin censura cuando se le solicita.

La relevancia actual es de nicho: demuestra una receta reproducible de full fine-tuning sobre un DiT de 5B con regularización por representación (CREPA), EMA en CPU e instantáneas verificadas cada 500 pasos, publicadas junto con hojas de validación. El repositorio ocupa 10,2 GB y se distribuye con licencia Apache 2.0, en ingestión solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (flow-matching); transformer de difusion MOSSImageTransformer con encoder de texto Qwen3.5-9B congelado y VAE AutoencoderKLFlux2 en FP32 |
| Parametros totales | 5.000 millones en el transformer (el modelo base se describe como 5B DiT); no se detalla el total con encoder y VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `tokenizer_max_length=4096` tokens para el encoder de texto |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni FP8) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (subcarpetas `transformer/` en BF16 EMA), libreria `diffusers` |

## Arquitectura y entrenamiento
La arquitectura hereda la del modelo base: un transformer de difusion (DiT) con formulacion flow-matching de 5.000 millones de parametros, sin destilacion, acoplado a un encoder de texto Qwen3.5-9B congelado y a un VAE `AutoencoderKLFlux2` que se ejecuta en FP32. El ajuste fino es completo (`model_type="full"`) sobre el transformer; el encoder de texto y el VAE no se entrenan.

El entrenamiento se hizo con SimpleTuner 5.3.0 en 2 GPU NVIDIA RTX 6000D con DDP (Blackwell `sm_120`), mezcla BF16 y VAE en FP32. Se aplico alineacion de representacion CREPA con `dinov2_vitg14` (`crepa_block_index=8`, `crepa_spatial_align=True`, lambda 0.5 en etapa 1 y 0.35 en etapa 2), EMA en CPU con decaimiento 0.999 actualizado cada 10 pasos, optimizador `adamw_bf16` con redondeo estocastico, `max_grad_norm=1.0` y `caption_dropout_probability=0.08`.

El plan es de dos etapas. La etapa 1 trabaja a 512 px por area preservando el aspect ratio: 3.000 pasos (unas 2,07 epocas), batch efectivo 32 y LR polinomial de 8e-6 a 2e-6 con 150 pasos de calentamiento. La etapa 2 refina a 1024 px nativos partiendo de la mejor EMA de la etapa 1: 1.500 pasos (unas 1,04 épocas), batch efectivo 32 y LR de 3e-6 a 1e-7 con 100 pasos de calentamiento. El dataset de 46.274 imagenes se depuro con hash perceptual, doble pasada de RapidOCR y recaptioning en lenguaje natural con `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF`.

## Capacidades
- Generacion de imagenes texto-a-imagen con prompts descriptivos largos (hasta 4096 tokens de entrada en el encoder).
- Generacion de ilustraciones antropomorfas en multiples acabados: cel anime 2D, pintura digital, semirrealista, render 3D, toon occidental y tradicional finalizado.
- Preservacion de estilo y consistencia anatomica del personaje gracias al ajuste completo del transformer.
- Soporte de prompt negativo (parametro `negative_prompt` del pipeline).
- Control de resolucion y pasos de inferencia (validado a 1024x1024 con 40 pasos y `guidance_scale=3.0`).
- Generacion de contenido adulto explicito sin filtros cuando se solicita, ademas de contenido SFW y cuestionable.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso
- Ilustracion de personajes antropomorfos para ficcion personal: prompts largos con descripcion de especie, ropa e iluminacion aprovechan el recaptioning detallado del dataset y el contexto de 4096 tokens del encoder.
- Creacion de arte conceptual para proyectos de tematica furry: el modelo cubre varios estilos finalizados, por lo que sirve para explorar direcciones visuales antes de encargar arte definitivo.
- Generacion de avatares y retratos de personaje a 1024x1024: la etapa 2 esta pensada para resolucion nativa y produce piezas listas para perfiles o cabeceras.
- Produccion de material para comunidades de arte adulto con etiquetado claro: el reparto 35/30/35 permite pedir contenido explicito o seguro segun la necesidad, con la advertencia de que el usuario debe aplicar su propio filtrado.
- Linea base de investigacion en fine-tuning de DiT: las instantaneas EMA cada 500 pasos y las hojas de validacion publicadas sirven para estudiar la evolucion del ajuste y comparar recetas con CREPA.
- Integracion en pipelines `diffusers` existentes de MOSS-Image: el transformer se sustituye directamente en el pipeline base, lo que simplifica desplegar la variante tematica en una infraestructura ya montada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se documenta de forma explicita. Con pesos BF16 y un transformer de 5B (unos 10 GB solo en pesos), mas el encoder Qwen3.5-9B congelado y el VAE en FP32, se espera necesitar del orden de 24-40 GB para inferencia comoda a 1024x1024, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion del autor. El entrenamiento se realizo en 2 GPU NVIDIA RTX 6000D (Blackwell, `sm_120`).
- GPU de consumo: no hay datos que confirmen que quepa en tarjetas como RTX 4090; el tamano del transformer y el encoder hacen probable que requiera offloading agresivo o cuantizacion no publicada.
- Opciones de despliegue: pipeline `DiffusionPipeline` de `diffusers` con `trust_remote_code=True`; se carga el modelo base y se sustituye `transformer` por los pesos ajustados. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican o no estan soportados para este formato).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| `DerTraurigeHund/moss-image-base-furry-v1` | 5B DiT + Qwen3.5-9B congelado | 4096 tokens de prompt | apache-2.0 | Arte furry/anthro, incluye NSFW | Hugging Face, 10,2 GB |
| `OpenMOSS-Team/MOSS-Image-Base` | 5B DiT + Qwen3.5-9B | 4096 tokens de prompt | no disponible en la informacion facilitada | Generacion texto-a-imagen generalista | Hugging Face (modelo base) |
| Alternativas tematicas furry | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa es con el modelo base, del que hereda arquitectura, encoder y pipeline; la diferencia reside en el ajuste completo sobre 46.274 imagenes antropomorfas y en la distribucion de instantaneas de entrenamiento.

## Limitaciones y advertencias
- Contenido para adultos: el dataset tiene un 35 % de imagenes explicitas y el modelo puede generar NSFW sin censura; el repositorio esta marcado como `not-for-all-audiences`. Requiere filtrado y controles de acceso en cualquier despliegue publico.
- Idiomas: solo ingles; los prompts en castellano no estan soportados por el propio modelo y deberian traducirse o validarse con imagineria de muestra.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir manos, marcas o texto ilegibles y anatomias inconsistentes, especialmente en composiciones complejas.
- Sesgos: el dataset procede de arte de la comunidad furry y puede sobrerrepresentar especies, paletas y epocas concretas.
- Licencia: Apache 2.0 en el repositorio del ajuste, pero conviene revisar la del modelo base y los derechos de las imagenes del dataset antes de uso comercial productivo, dado que no se documentan cadenas de procedencia de las obras originales.
- Estado de entrenamiento: la model card indica que la etapa 1 estaba en curso (paso 1000 en sincronizacion) y la etapa 2 planificada, por lo que las instantaneas posteriores a 500 pueden no estar finalizadas o verificadas.
- Reproducibilidad: el modelo requiere `trust_remote_code=True` y reemplazo manual del submodulo `transformer`; no hay paquete provisional listo para un despliegue simple.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DerTraurigeHund/moss-image-base-furry-v1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Dataset: https://huggingface.co/datasets/DerTraurigeHund/furry-curated-50k
