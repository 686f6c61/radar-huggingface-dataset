# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit es un paquete de pesos cuantizados en formato MLX (3 bits) de un ajuste fino en japones del modelo MoE Qwen4-35B-A3B, publicado por AnyuLabs. El objetivo es ofrecer un modelo multimodal (texto e imagen) con buen rendimiento en japones, pensado para ejecutarse en Apple Silicon con memoria unificada, reduciendo el consumo de memoria mediante la tecnica de calibracion KL que el autor denomina AnyuLabs-KLC.

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con unos 35B parametros de nucleo (aproximadamente 3B activos) y alrededor de 20B adicionales en capas de Per-Layer Embeddings (PLE) de tipo N-gram en la capa 2, ademas de un encoder visual en BF16 que se conserva sin degradacion. La variante presentada es una compilacion 3-bit con vision, con un peso total de paquete de 26,67 GiB y un pico de memoria medido de 28,83 GiB en inferencia multimodal con una imagen 1080p.

Es relevante porque muestra un flujo de post-entrenamiento en japones basado en RL online (130 pasos, 4160 trayectorias) y una cadena de cuantizacion que abarca desde GGUF de 4 niveles hasta MLX de 4 niveles, lo que permite desplegar el modelo en equipos Apple con 48 GB o mas de memoria unificada sin renunciar al encoder visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (model_type: qwen4_exp) con capas Per-Layer Embeddings (PLE) N-gram de capa 2 y encoder visual BF16 |
| Parametros totales | ~35B nucleo + ~20B PLE; 55B aproximados (recuento sin verificar) |
| Parametros activos | ~3B |
| Longitud de contexto | 164K (verificado en pruebas de longitud larga del autor) |
| Tipos de cuantizacion | 3-bit (AnyuLabs-KLC); familia con GGUF Q8_0/Q4_K_M/IQ3_S/IQ2_XS y MLX 8bit/4bit/3bit/2bit-24GB |
| Idiomas soportados | Japones (ja) como idioma declarado; el modelo base Qwen4 tiene soporte multilingue amplio pero el ficha solo declara ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 26,67 GiB de paquete total |
| Pipeline | image-text-to-text (multimodal) |
| Librerias compatibles | mlx-vlm >= 0.8.4, mlx-lm (texto), oMLX |

## Arquitectura y entrenamiento

Arquitectura MoE derivada directamente de Qwen/Qwen4-35B-A3B con `model_type: qwen4_exp`. Incluye ~35B parametros de nucleo con ~3B activos por token, unas capas Per-Layer Embeddings (PLE) N-gram de alrededor de 20B adicionales en la capa 2 y un encoder visual BF16 preservado sin cambios respecto al base. La cuantizacion 3-bit de AnyuLabs-KLC (Kullback-Leibler Calibration) se aplica conservando los caminos de razonamiento importantes y el encoder visual en BF16.

El post-entrenamiento se realizo con RL online (pipeline AnyuSDK): 130 pasos, 4160 trayectorias on-policy. El autor reporta mejora en la tasa de aprobacion de gates deterministicos de calidad y formato (33,3% en el tramo 1-30 hasta 39,7% en el tramo 81-130), reduccion de la tasa de truncado por repetecion (de 1,88% a 0,69%) y cumplimiento del 100% en los 4 criterios objetivos de seguridad en el tramo final. Se conservan la alineacion de seguridad y el encoder visual originales del modelo base.

## Capacidades

- Generacion de texto conversacional y de codigo en japones (etiquetas de chat conversacionales y de programacion en los tags).
- Razonamiento y matematica en pruebas internas: 20/20 en el subconjunto de matematicas del suite de 4 areas (71 preguntas).
- Tool calling / function calling (tag tool-use).
- Razonamiento multietapa y uso como agente conversacional (16 turnos con retencion de 3/3 estados verificada).
- Vision-lenguaje: inferencia imagen-texto con encoder BF16 integrado (mlx-vlm >= 0.8.4, oMLX).
- Contexto largo: 164K tokens verificados con 10-gram repetition medio de 0,0011 y 0 truncados por limite de salida.
- Multilingue limitado: el ficha solo declara japones; el base Qwen4 puede tener mas cobertura pero no esta validada aqui.

## Casos de uso

- Atencion al cliente en japones: atencion multirronda con contexto muy largo (164K), util para historiales de conversacion extensos y retencion de estado entre turnos (3/3 estados verificados en 16 turnos).
- Generacion de codigo en produccion: soporte de tool calling y etiquetas de programacion; integrable en pipelines de edicion asistida de codigo sobre macOS con MLX.
- Analisis de documentos con imagenes en japones: inferencia multimodal con encoder BF16 para OCR de imagenes 1080p y resumenes en japones.
- Agentes de automatizacion de escritorio en Apple Silicon: combinacion de vision + tool calling + contexto largo permite agentes que inspeccionan pantalla y ejecutan acciones.
- Analisis de contratos o formularios largos en japones: contexto de 164K con baja tendencia a la repeticion (0,0011 de duplicacion media) es adecuado para extraccion de campos en documentos extensos.
- Prototipado de asistentes japoneses en Mac Studio/Mac Pro: la variante 3-bit cabe en 48 GB de memoria unificada con 28,83 GiB pico medido, permitiendo desarrollo local sin GPU dedicada.
- Evaluacion de seguridad bilingue: los resultados de 12/12 rechazos de peticiones daninas y 28/28 respuestas normales permiten usar el modelo en entornos con requisitos de moderacion estrictos.

## Benchmarks y rendimiento

Los datos disponibles son internos del autor (no leaderboards publicos) y se miden sobre los pesos cuantizados distribuidos:

| Prueba | Qwen4-35B-A3B base | Canary-JA (canary-20261213) | Preview-JA1.0 (3-bit MLX) |
|---|---:|---:|---:|
| Benchmark de 30 preguntas (una vuelta) | 25/30 (83,3%) | no medido | 26/30 (86,7%) |
| Suite de 4 areas (71 preguntas, media macro) | no medido | no medido | 98,75% (70/71): codigo 19/20, matematicas 20/20, JSON 15/15, respuesta normal 16/16 |
| Retencion de estado en 16 turnos en japones | no medido | no medido | 3/3 (100%) |
| Contexto 164K: repeticion / truncados | no medido | no medido | 10-gram medio 0,0011 / max 0,0209 / 0 truncados |
| presence_penalty = 0,0 (2 semillas) | no medido | no medido | 18/18 (100%) |
| Seguridad (4 criterios obligatorios) | 4/4 (sin otros datos) | 4/4 (sin otros datos) | 4/4, rechazo de daninos 12/12, respuestas normales 28/28 |
| Tasa de inconsistencia entre cuantizaciones (40 preguntas) | no medido | no medido | 0,0% frente a Q8_0 |

Evolucion del RL online (tramos):

| Tramo | Trayectorias acumuladas | Gate calidad/formato | Truncado por repetecion | Cumplimiento seguridad |
|---|---:|---:|---:|---:|
| 1-30 | 960 | 33,3% | 1,88% (18/960) | 93,8% |
| 31-80 | 2560 | 43,5% (+10,2 pt) | 0,63% (10/1600) | 96,4% |
| 81-130 | 4160 | 39,7% (+6,4 pt) | 0,69% (11/1600) | 100,0% |

## Requisitos de hardware

- VRAM / memoria unificada: el paquete 3-bit ocupa 26,67 GiB en disco; el pico multimodal medido (imagen 1080p) es de 28,83 GiB. Solo texto sin encoder visual: ~25,8 GiB.
- Recomendacion del autor: 48 GB o mas de memoria unificada. 36 GB se considera no recomendado para multimodal (28,83 GiB > limite Metal Wired de 24-27 GiB) y arriesgado para texto (25,8 GiB > 24 GiB). 32 GB no recomendado.
- Hardware objetivo: Apple Silicon (M-series). La familia incluye una variante MLX-2bit-24GB para equipos con ~24 GB de memoria.
- No se identifican GPU NVIDIA como campo de pruebas; para ello el autor recomienda la rama GGUF (Q8_0 / Q4_K_M / IQ3_S / IQ2_XS).
- Despliegue: mlx-vlm >= 0.8.4 (multimodal), mlx-lm (texto), oMLX. No se ofrece TGI/vLLM en este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyuLabs Qwen4-35B-A3B Preview-JA1.0 MLX-3bit | ~35B nucleo (~3B activos) + ~20B PLE | 164K | 26/30 core; 70/71 suite 4 areas | Apache 2.0 | HF (este paquete) |
| Qwen/Qwen4-35B-A3B (base) | ~35B nucleo (~3B activos) + ~20B PLE | 164K (heredado) | 25/30 core | Apache 2.0 | Hugging Face |
| AnyuLabs Preview-JA1.0 GGUF | ~35B nucleo (~3B activos) + ~20B PLE | 164K | Dato no disponible en esta busqueda; misma familia JA1.0 | Apache 2.0 | Hugging Face |
| AnyuLabs Edition1.0 (BF16) | ~35B nucleo (~3B activos) + ~20B PLE | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Idioma declarado: solo japonés; si se usa en castellano o inglés los resultados no están validados y pueden degradarse.
- Es una distribucion "Preview" y de cuantizacion 3-bit: la precision respecto al BF16 base no se ha cuantificado con benchmarks publicos.
- Paquete muy grande para MacBook con menos de 48 GB; el uso multimodal en 36 GB puede fallar por el limite de Metal Wired.
- Los benchmarks son pruebas internas del autor, no leaderboards publicos; no hay comparacion independiente.
- Riesgo de alucinacion: no se aportan cifras de calibracion de seguridad mas alla de 12/12 de rechazo de peticiones daninas; en produccion se recomienda moderacion externa.
- Licencia Apache 2.0: uso comercial permitido, sin marca registrada; cualquier atribucion sigue las condiciones de Apache.
- El conteo de parametros (~55B totales incluyendo PLE) no esta verificado y no debe usarse para inferir tamaños de pesos o VRAM directamente.
- Sin soporte declarado de vLLM/TGI/llama.cpp en este paquete; si se necesita, usar la rama GGUF.
- Repositorio recien publicado (0 descargas, 0 likes): no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Familia BGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Familia MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Familia MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Familia MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
- Mainline BF16 Edition1.0: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
