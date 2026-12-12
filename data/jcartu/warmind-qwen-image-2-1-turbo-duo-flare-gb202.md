# jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202 es un core de difusion para generacion de imagenes derivado del modelo Qwen/Qwen-Image-2.1-Turbo y empaquetado por el usuario jcartu para el runtime Flare de NVIDIA. No es un modelo entrenado desde cero, sino un artefacto de despliegue compilado que contiene los pesos del modelo base en un formato optimizado para GPUs Blackwell SM120 (arquitectura gb202), con soporte de grafo CUDA y decodificacion RGBA nativa.

Su rasgo distintivo es la incorporacion de WARMIND DUO, un mecanismo de steering por subespacio ortogonal de rango 1 aplicado sobre las capas 16-18 y 23-27 del text encoder Qwen3-VL. Esto permite alternar por peticion entre una generacion "Stock" (identica bit a bit al core original) y una generacion "steered", controlando un parametro `steering_scale` en el rango [0.0, 1.0] sin recargar el modelo ni consumir VRAM adicional.

El modelo resuelve el problema de servir una variante estilistica o de comportamiento sobre un mismo core cargado, manteniendo determinismo estricto por semilla y aislamiento entre peticiones. Por su naturaleza (formato Flare propietario, requisito de GPU Blackwell, licencia de investigacion) esta orientado a entornos de investigacion y despliegue controlado, no a uso general en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT QwenImage21Transformer2DModel + VAE AutoencoderKLQwenImage21 + text encoder Qwen3-VL) |
| Parametros totales | 12.000.691 (segun safetensors del repo; el DiT backbone es de 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos del core); 8-bit indicado en tags |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | safetensors, core Flare v0.7.4 |
| Tamano en disco | 27,85 GiB (repo: 29,9 GB) |
| VRAM cargada en GPU | 39,12 GiB |
| Arquitectura objetivo | Blackwell SM120 (sm_120, gb202-tp1) |
| Runtime minimo | Flare 0.7.4 |
| Resoluciones soportadas | 1024x1024 (por defecto), 1536x1024, 1024x1536 |
| Pasos de inferencia | 8 (FlowMatch Euler, sin CFG) |
| Parametro nativo | `steering_scale` (FP32, por defecto 0.0, rango [0.0, 1.0]) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion de texto a imagen compuesto por tres bloques: un text encoder Qwen3-VL (36 capas antes de la normalizacion final, que descarta 14 tokens de sistema, en BF16), un backbone DiT QwenImage21Transformer2DModel de 7B parametros (32 capas, atencion 32x128, RoPE de 3 ejes) y un decodificador VAE AutoencoderKLQwenImage21 con decodificacion 2D de fotograma unico y salida nativa RGBA de 8 bits. El scheduler es un FlowMatch Euler de 8 pasos destilado sin classifier-free guidance.

El entrenamiento original corresponde a Qwen/Qwen-Image-2.1-Turbo; este artefacto no documenta datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO. La innovacion tecnica anadida es el steering WARMIND DUO: un subespacio ortogonal de rango 1 inmune al efecto BOS-sink, calibrado en bucle cerrado (reduccion del 30,74% del subespacio de rechazo, coseno minimo inofensivo de 0,9804), aplicado sobre 8 capas activas del text encoder durante `DIFFUSION_ENCODE`. El core usa `causal_condition=True` para precalcular las K/V del prefijo en t=0 y ejecutar los 8 pasos de denoising solo sobre el objetivo. El ruido es determinista mediante Philox4x32-10 capturado en grafo y ligado a la semilla de la peticion.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones 1024x1024, 1536x1024 y 1024x1536.
- Salida RGBA nativa con soporte de PNG y WebP transparentes y JPEG RGBX automatico.
- Steering por peticion mediante `steering_scale` continuo en [0.0, 1.0], con modo Stock (0.0) bit a bit identico al core original.
- Determinismo estricto por semilla (Philox4x32-10) y aislamiento total entre peticiones (sin sangrado de estado en secuencias 0.0 -> 1.0 -> 0.0).
- Generacion en 8 pasos sin CFG, con latencia en caliente de aproximadamente 2,8 s a 1024x1024 en SM120.
- Servicio HTTP compatible con el endpoint `/v1/images/generations` y anuncio del parametro nativo via `GET /v1/models`.
- Sin dependencia de runtime Python en el momento de servir.

## Casos de uso

- Investigacion sobre steering en modelos de difusion: permite comparar en A/B la misma semilla y prompt con `steering_scale` 0.0 y 1.0 sobre un unico core cargado, aislando el efecto del subespacio ortogonal sin recargar pesos.
- Generacion de assets con transparencia: la salida RGBA nativa sirve para producir sprites, recortes y elementos de interfaz con canal alfa directamente desde el pipeline, sin postproceso de enmascarado.
- Prototipado de estilos controlados: un valor intermedio de `steering_scale` permite desplazar el comportamiento del modelo de forma continua para explorar variaciones estilisticas manteniendo la coherencia del prompt.
- Servicio de baja latencia en hardware Blackwell: con 2,8 s por imagen a 1024x1024 y 8 pasos, es adecuado para demos interactivas y herramientas internas donde la respuesta casi en tiempo real importa.
- Evaluacion de robustez y calibracion: los receipts de calibracion (reduccion del subespacio de rechazo, coseno minimo inofensivo) permiten reproducir experimentos de seguridad y alineacion sobre el text encoder.
- Reproducibilidad en pipelines de investigacion: el determinismo por semilla y la identidad SHA-256 byte a byte del modo Stock facilitan la verificacion de resultados y la comparacion entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor proporciona metricas internas de comparacion A/B y latencia:

| Metrica | Valor |
|---|---|
| Latencia en caliente (1024x1024, 8 pasos, SM120) | 2,79 s (scale=0.0) / 2,82 s (scale=1.0) |
| Identidad Stock (scale=0.0 vs core original) | 100% SHA-256 byte-identical (543caf40161558ab...) |
| Aislamiento entre peticiones (0.0 -> 1.0 -> 0.0) | 100% SHA-256 byte-identical |
| MAE A/B (prompt estandar) | 4,00 |
| MAE A/B (prompt limite) | 3,49 |
| PSNR A/B (prompt estandar) | 27,27 dB |
| PSNR A/B (prompt limite) | 29,29 dB |
| Pixeles modificados (prompt estandar) | 98,65% |
| Pixeles modificados (prompt limite) | 88,78% |

## Requisitos de hardware

- VRAM cargada: 39,12 GiB para el core completo en BF16, segun el autor.
- GPU obligatoria: arquitectura Blackwell SM120 (gb202), es decir, gama RTX 50 o equivalentes profesionales; no funciona en arquitecturas anteriores.
- No cabe en GPUs de consumo de generaciones previas por requisito de arquitectura y por el volumen de VRAM.
- Despliegue exclusivamente mediante el runtime Flare 0.7.4 o superior (`flare inspect`, `flare run`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia en caliente de aproximadamente 2,8 s por imagen a 1024x1024 y 8 pasos; el throughput no esta documentado.
- El repo ocupa 29,9 GB en disco (core de 27,85 GiB), por lo que se necesita espacio de almacenamiento suficiente para la descarga y la cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202 | 12.000.691 (DiT 7B) | no disponible | 2,8 s/imagen a 1024x1024 en SM120 | qwen-research | Flare 0.7.4, GPU Blackwell |
| Qwen/Qwen-Image-2.1-Turbo (base) | no disponible | no disponible | no disponible | qwen-research | Hugging Face |
| jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202 (Stock companion) | no disponible | no disponible | 2,79 s/imagen a 1024x1024 en SM120 | qwen-research | Flare 0.7.4, GPU Blackwell |

Las alternativas comparables de la misma categoria (difusion texto-a-imagen) no estan documentadas en la informacion proporcionada; los unicos modelos relacionados disponibles son el base y el core Stock del mismo autor.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- Requiere hardware Blackwell SM120 y el runtime Flare 0.7.4 o superior; no es portable a otras GPUs ni a otros motores de inferencia.
- El formato de pesos es un core Flare propietario, no un checkpoint safetensors estandar cargable por bibliotecas genericas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El steering WARMIND DUO modifica el comportamiento del text encoder; los receipts de calibracion son del autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Los idiomas soportados no estan documentados; la calidad multilingue de los prompts no se puede garantizar.
- El determinismo depende de la semilla y del hardware; los hashes SHA-256 reportados corresponden a ejecuciones concretas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Core Stock companion: https://huggingface.co/jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
