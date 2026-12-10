# cokeadrink/h3-10eros-v1-hybrid-int8

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de cinco archivos de pesos empaquetados para la caché de modelos gestionada de Runpod. Lo mantiene el usuario `cokeadrink` bajo el identificador `h3-10eros-v1-hybrid-int8`, y su función es servir como snapshot inmutable que un worker de Runpod monta directamente en disco para evitar descargas en tiempo de ejecución. El contenido son pesos de difusión para generación de vídeo (y audio asociado), no un modelo de lenguaje.

El componente principal es el checkpoint de difusión `10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ.safetensors`, procedente de TenStrip, que a su vez deriva de la familia MiniMax-H3 e incorpora porciones identificadas como derivadas de Wan 2.2, LTX 2.3 y Krea 2. Lo acompañan un text encoder basado en Qwen3-VL de 32B cuantizado a 4 bits con protección selectiva, dos VAE (uno de vídeo en INT8 y otro de audio en FP32) y un upscaler latente 3D en FP16.

La relevancia es operativa, no algorítmica: el bundle fija versiones concretas y tamaños exactos (42.354.775.566 bytes en total) para que el worker valide la integridad antes de inicializar la GPU. Es material de despliegue reproducible, no una release de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de difusion para video/audio; familia MiniMax-H3 con porciones Wan 2.2, LTX 2.3 y Krea 2) |
| Parametros totales | no disponible (el text encoder Qwen3-VL es de 32B; el resto no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoint de difusion y VAE de video), W4G128 con capas protegidas W6 (text encoder), FP32 (VAE de audio), FP16 (upscaler latente 3D) |
| Idiomas soportados | no disponible |
| Licencia | other (MiniMax H3 Community License Agreement, Apache 2.0, LTX-2 Community License y Krea 2 Community License segun componente) |
| Formato de pesos | safetensors |
| Tamano del repo | 42,4 GB (42.354.775.566 bytes) |
| Pasos de muestreo | 8 (variante Turbo) |
| Descargas | 86 |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El paquete agrupa cinco artefactos independientes. El checkpoint de difusion es una variante "8stepTurbo" en INT8 de alta calidad, pensada para inferencia en 8 pasos, lo que reduce el coste de muestreo frente a schedulers de decenas de pasos. El text encoder es un Qwen3-VL de 32B cuantizado a 4 bits con granularidad de grupo 128 y capas seleccionadas protegidas a 6 bits (denominado `w6protected`), con un tamano resultante de 15,35 GB. Los VAE separan la decodificacion de video (INT8 con convoluciones rotadas) y de audio (FP32). El upscaler latente aplica una convolucion 3D en FP16 para aumentar la resolucion en el espacio latente.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens o de clips, ni sobre si hubo etapas de RLHF o ajuste por preferencias. El mantenimiento del bundle no implica entrenamiento: el autor declara explicitamente que no entreno, creo ni modifico los archivos, y que las modificaciones y cuantizaciones son atribuibles a las fuentes upstream enlazadas. La innovacion tecnica destacable es la composicion hibrida de linajes (MiniMax-H3 como base, con porciones de Wan 2.2, LTX 2.3 y Krea 2 identificadas por TenStrip) y el esquema de cuantizacion mixta del text encoder.

## Capacidades

- Generacion de video a partir de texto o de condiciones multimodales, mediante el checkpoint de difusion de 8 pasos.
- Generacion de audio asociado, mediante el VAE de audio en FP32.
- Codificacion de prompts e imagenes de referencia mediante el text encoder Qwen3-VL de 32B, que aporta comprension visio-linguistica.
- Aumento de resolucion en espacio latente mediante el upscaler 3D convolucional.
- Inferencia acelerada por pocos pasos (Turbo, 8 pasos), adecuada para cargas interactivas.
- Carga desde snapshot local con validacion de integridad (tamano de archivo) antes de inicializar la GPU.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; no es un modelo de lenguaje conversacional.

## Casos de uso

- Despliegue serverless de generacion de video en Runpod: el worker monta el snapshot fijado por commit y arranca sin descargar pesos, lo que elimina la latencia de arranque en frio asociada a 42 GB de transferencia.
- Pipelines de produccion con versiones inmutables: al fijar un commit concreto del bundle, se garantiza que el checkpoint, el text encoder y los VAE no cambien entre despliegues, lo que facilita la reproducibilidad de resultados.
- Prototipado rapido de clips cortos: la variante Turbo de 8 pasos permite iterar sobre prompts con un coste de muestreo bajo, adecuado para exploracion creativa.
- Generacion de video con audio sincronizado: la combinacion del VAE de video y el de audio en el mismo bundle permite producir ambas modalidades en una sola pasada de pipeline.
- Reescalado de material generado: el upscaler latente 3D permite subir resolucion sin volver a muestrear desde el checkpoint base, ahorrando computo.
- Evaluacion comparativa de linajes de difusion: al reunir pesos de MiniMax-H3, Wan 2.2, LTX 2.3 y Krea 2, el bundle sirve para estudiar el comportamiento de la mezcla en tareas controladas.
- Investigacion sobre cuantizacion mixta: el text encoder W4G128 con capas W6 protegidas es un caso practico para medir la perdida de calidad frente a FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, el conjunto de pesos ocupa 42,4 GB en disco; con overhead de activaciones y buffers de difusion, se requiere una GPU con al menos 48 GB para cargar el bundle completo sin offloading.
- GPU recomendadas: A100 80 GB, H100 80 GB y variantes equivalentes de 48-80 GB. No se dispone de datos de rendimiento especificos para este bundle.
- GPU de consumo: el bundle completo no cabe en RTX 4090 (24 GB) sin offloading a RAM o carga parcial por componentes; el text encoder solo (15,35 GB) si cabria, pero no el checkpoint de difusion junto con los VAE.
- Opciones de despliegue: worker de Runpod con model cache (metodo previsto por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un pipeline de difusion.
- Latencia y throughput: no disponibles. La variante Turbo de 8 pasos sugiere un regimen de inferencia corto, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cokeadrink/h3-10eros-v1-hybrid-int8 | no disponible (text encoder 32B) | no disponible | other (multiple) | Hugging Face, 86 descargas | Bundle de cache para Runpod, no modelo nuevo |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (upstream) | Modelo base del checkpoint de difusion |
| TenStrip/10Eros-Max | no disponible | no disponible | other (multiple) | Hugging Face (upstream) | Checkpoint original del componente principal |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (upstream) | Fuente de los VAE de video y audio |

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: es un empaquetado de archivos existentes. Citar este repositorio como origen del modelo seria incorrecto.
- La licencia es una mezcla de cuatro acuerdos (MiniMax H3 Community License, Apache 2.0, LTX-2 Community License y Krea 2 Community License). El uso comercial exige revisar cada uno por separado y puede requerir condiciones de nombrado o restricciones de redistribucion.
- El autor declara no tener derechos sobre los pesos y no otorgar ninguna licencia nueva; la responsabilidad de cumplimiento recae en el usuario.
- El bundle esta pensado para el worker compatible de Runpod y valida tamanos de archivo; otros entornos de despliegue no estan soportados de forma documentada.
- No hay informacion sobre sesgos, tasas de alucinacion ni calidad cualitativa de los videos generados.
- No se declaran idiomas soportados ni evaluaciones multilingues.
- El numero de descargas (86) y la ausencia de likes indican una adopcion muy limitada; no hay validacion comunitaria del bundle.
- Riesgo de obsolescencia: al fijar un commit concreto, las mejoras upstream no se heredan automaticamente.

## Enlaces

- Repositorio del bundle: https://huggingface.co/cokeadrink/h3-10eros-v1-hybrid-int8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Checkpoint de difusion original (TenStrip): https://huggingface.co/TenStrip/10Eros-Max/blob/86b73ae46fe21a583d142b6d41d3889ad324d5ee/10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ.safetensors
- Model card de TenStrip: https://huggingface.co/TenStrip/10Eros-Max/blob/86b73ae46fe21a583d142b6d41d3889ad324d5ee/README.md
- Text encoder (LokkenJP): https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/6f06a909eb447438a2f29c18f44226e8bb381371/text_encoder
- VAE de video y audio (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3/tree/54472221d27c695fca9621b0c3ed52f06c4af707/vae
- Upscaler latente 3D (LBH-123-AI): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/tree/85a0187096046badc0a71ab6bd6be182ab06c0f4/minimax_h3_latent_upscaler_3d_conv_v1
- Model card del upscaler: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/85a0187096046badc0a71ab6bd6be182ab06c0f4/README.md
- Bundle previo (Beta 7): https://huggingface.co/cokeadrink/h3-10eros-beta7-fix1-int8/tree/8c0b3ed5aa3cde2e490e4d08776743e6de4b8248
- Documentacion de model caching de Runpod: https://docs.runpod.io/serverless/endpoints/model-caching
- Wan 2.2 (licencia): https://github.com/Wan-Video/Wan2.2#license-agreement
