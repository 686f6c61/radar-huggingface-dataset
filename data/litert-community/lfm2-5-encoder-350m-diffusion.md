# litert-community/LFM2.5-Encoder-350M-Diffusion

## Resumen

LFM2.5-Encoder-350M-Diffusion es un modelo de lenguaje encoder de 350 millones de parametros desarrollado por Liquid AI, especializado en generacion de texto mediante difusion enmascarada (masked diffusion) en lugar de decodificacion autorregresiva. El modelo original ha sido empaquetado por la comunidad litert-community en formato LiteRT (`.tflite`) para su despliegue en dispositivos de borde, incluyendo aceleracion por NPU en Qualcomm Snapdragon SM8850 y TPU en Google Tensor G6, con un 100% de offload en particion unica.

La arquitectura emplea `Lfm2BidirectionalModel` con 1024 dimensiones ocultas, 16 capas (10 de convolucion corta bidireccional y 6 de atencion GQA bidireccional completa) y una longitud de secuencia estatica de 128 tokens. El modelo esta disenado para desenmascaramiento paralelo iterativo basado en confianza, lo que permite generar multiples tokens simultaneamente en cada paso de denoising, una alternativa a la generacion token a token de los transformers autorregresivos.

La relevancia de esta publicacion radica en su enfoque en inferencia on-device: los paquetes `.tflite` precompilados para CPU (XNNPACK), NPU Qualcomm y TPU Google permiten ejecutar un modelo de difusion de 350M en hardware movil sin necesidad de infraestructura cloud. El repositorio incluye scripts de exportacion, compilacion y verificacion, asi como un runner C++ para Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2BidirectionalModel (10 capas conv corta bidireccional + 6 capas GQA bidireccional completa) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (secuencia estatica) |
| Tipos de cuantizacion | INT8 weight-only (CPU), precompilado NPU Qualcomm, precompilado TPU Google con truncacion fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.tflite` (LiteRT), tokenizer en formato Hugging Face (tokenizer.json) |
| Vocabulario | 65.536 tokens |
| Dimension oculta | 1024 |
| Capas | 16 |
| Pipeline | fill-mask |
| Tamano del repo | 1.2 GB |

## Arquitectura y entrenamiento

El modelo se basa en `Lfm2BidirectionalModel`, una variante bidireccional de la familia LFM2 de Liquid AI. La arquitectura combina 10 capas de convolucion corta bidireccional con 6 capas de atencion de grupos de consultas (GQA) tambien bidireccional, con 1024 dimensiones ocultas y un vocabulario de 65.536 tokens. A diferencia de los transformers autorregresivos, el modelo emplea difusion enmascarada: durante la inferencia, los tokens enmascarados se desenmascaran iterativamente de forma paralela segun puntuaciones de confianza, permitiendo generar varios tokens por paso de denoising.

El empaquetado LiteRT divide el grafo en dos etapas: un embedder INT8 de 4 operaciones (lookup de tabla directo sin `DEQUANTIZE`) y un backbone bidireccional con E/S en float que incluye `PlainRMSNorm`, reescalado de puntos seguro para fp16 (pre-escala `<= 16.602 << 65.504`), mascara de atencion con suelo `-3e4` y cero operaciones personalizadas o compuestas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto mediante desenmascaramiento paralelo iterativo (masked diffusion), con logits por posicion sobre un vocabulario de 65.536 tokens.
- Relleno de mascaras (fill-mask) con desenmascaramiento basado en confianza.
- Razonamiento basico de instrucciones: la model card menciona que es un encoder "instruction-tuned".
- Inferencia on-device con aceleracion por NPU (Qualcomm Hexagon HTP v81) y TPU (Google Tensor G6) con 100% de offload en particion unica.
- Ejecucion en CPU via XNNPACK con pesos INT8 (weight-only).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: vision, audio o modo thinking no disponibles.

## Casos de uso

- Clasificacion y rellenado de huecos en texto en ingles sobre dispositivo: el modelo puede completar mascaras en frases para tareas de NLP en el borde, como extraccion de entidades o correccion, gracias a su pipeline fill-mask y su ejecucion local sin cloud.
- Asistentes de texto embebidos en aplicaciones moviles Android: con los paquetes LiteRT para CPU, NPU Qualcomm SM8850 y TPU Tensor G6, se puede integrar generacion de respuestas cortas (hasta 128 tokens) directamente en la app, reduciendo latencia y preservando privacidad.
- Prototipado de generacion no autorregresiva en investigacion: el modelo permite experimentar con decodificacion por difusion enmascarada y desenmascaramiento paralelo en hardware de consumo, comparando latencia y calidad frente a modelos autorregresivos del mismo tamano.
- Tareas de autocompletado de formularios o plantillas: el desenmascaramiento por confianza es adecuado para rellenar campos enmascarados en documentos estructurados en ingles, con una ventana fija de 128 tokens que encaja en plantillas cortas.
- Educacion y demostraciones de IA on-device: el runner C++ para Android incluido en el repositorio permite desplegar el modelo en demos de inferencia local en movil, util para talleres y pruebas de concepto de NPU/TPU.
- Filtrado y preprocesamiento de texto en el borde: el modelo puede ejecutarse en CPU con XNNPACK en Linux, macOS o Android Termux para tareas de rellenado de mascaras en pipelines de preprocesamiento sin depender de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el core encoder CPU INT8 ocupa 359,1 MB; el embedder 67,9 MB; el paquete NPU Qualcomm 398,9 MB; el paquete TPU Tensor G6 362,7 MB. El repo completo pesa 1,2 GB.
- GPU recomendadas: no se mencionan GPU de escritorio; el enfoque es CPU, NPU movil y TPU movil.
- Consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: LiteRT (`ai-edge-litert-nightly`) con interpreter de Python, XNNPACK en CPU, Qualcomm Hexagon HTP v81 (SM8850), Google Tensor G6 TPU, y runner C++ para Android (`litert_encoder_runner.cc` con CMake).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-Diffusion (LiteRT) | 350M | 128 tokens | `.tflite` | LFM Open License v1.0 | Difusion enmascarada on-device |
| LiquidAI/LFM2.5-Encoder-350M-Diffusion | 350M | 128 tokens | safetensors (presumible) | LFM Open License v1.0 | Modelo base original |
| Modelos autorregresivos ~350M | ~350M | variable | varios | variable | Generacion token a token |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy limitada: secuencia estatica de 128 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un modelo encoder de difusion, no un generador autorregresivo conventional; su uso esta orientado a fill-mask y desenmascaramiento, no a generacion abierta de texto largo.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del archivo LICENSE para uso comercial, ya que la licencia se etiqueta como "other".
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a modelos de lenguaje entrenados con datos web.
- El modelo esta cuantizado a INT8 en CPU y truncado a fp16 en TPU, lo que puede introducir perdida de precision respecto al modelo base.
- Los paquetes NPU y TPU estan precompilados para hardware especifico (Snapdragon SM8850, Tensor G6); no son portables a otros SoC sin recompilacion.
- No hay soporte documentado de tool calling, agentes ni vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Diffusion
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Diffusion
- Licencia (LFM Open License v1.0): incluida en el repositorio como `LICENSE`
- Scripts de exportacion/compilacion/verificacion: carpeta `recipe/` del repositorio
- Runner C++ Android: `recipe/litert_encoder_runner.cc` y `recipe/CMakeLists.txt`
