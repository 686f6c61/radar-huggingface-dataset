# AbstractPhil/unified-flow-dit-coco256-flan-t5-xl

## Resumen

`AbstractPhil/unified-flow-dit-coco256-flan-t5-xl` es un checkpoint de investigación de generación de imágenes a partir de texto (text-to-image) a 256×256 píxeles, desarrollado por AbstractPhil dentro de la biblioteca geométrica de difusión AbstractEyes/geofractal. Se trata de un Diffusion Transformer (DiT) de flujo rectificado ("rectified flow") de 73,4 millones de parámetros, entrenado sobre las imágenes de COCO 2017 y acondicionado por el codificador textual `google/flan-t5-xl` (dimensión de condicionamiento 2048). El decodificador latente es el VAE de `black-forest-labs/FLUX.2-klein-4B`, que trabaja con latentes de 32×32×32 y parches 2×2, dando lugar a 256 tokens de dimensión 128.

El modelo destaca por su carácter experimental: implementa innovaciones como RoPE axial 2D con bases irracionales áureas (`GoldenIrrational`), atención híbrida alternando mecanismos cordales y softmax (`Golden_HybridChordal`), y una atención cruzada rotatoria con portador unitario llamada `FIND`, que permite control geométrico mediante cajas delimitadoras (bbox) en seis de las doce capas del tronco. El entrenamiento emplea AdamW con decaimiento de peso diferenciado, EMA con `pHEMA (g=8)` y GEMM en bf16 con logits de atención en fp32.

Es relevante ahora porque documenta una ablación causal medida del mecanismo `FIND` sobre fotografías reales multiobjeto, con métricas de validación publicadas (FID, KID, CLIP Score y "caption grounding"), y porque su empaquetado nativo con `AutoModel` y `trust_remote_code=True` facilita la reproducción de experimentos. La licencia CC BY-NC-SA 4.0 restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con flujo rectificado); 12 capas, d=512, h=8; RoPE axial 2D GoldenIrrational; atención híbrida [chordal, softmax]; cross-attention rotatoria FIND en capas [1, 3, 5, 7, 9, 11] |
| Parametros totales | 73.408.032 (73,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por flan-t5-xl, cond_dim=2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 (pesos); Apache 2.0 para los ficheros de código |
| Formato de pesos | safetensors (repo de 0,3 GB) |
| VAE | black-forest-labs/FLUX.2-klein-4B (subfolder="vae"; latente 32×32×32, parches 2×2 → 256 tokens × 128-d) |
| Codificador de texto | google/flan-t5-xl (cond_dim=2048) |
| Dataset de entrenamiento | detection-datasets/coco (COCO 2017, 256×256 RGB) |
| Pipeline | text-to-image |
| Libreria | transformers (custom_code, trust_remote_code=True) |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` es un transformer de difusión de 12 capas con dimensión 512 y 8 cabezas de atención. Incorpora RoPE axial 2D con bases irracionales áureas (`GoldenIrrational`) para codificar posiciones, y alterna capas de atención cordal y softmax (`Golden_HybridChordal`). La atención cruzada hacia la condición textual (flan-t5-xl, 2048 dimensiones) emplea un mecanismo rotatorio con portador unitario denominado `FIND`, activo en las capas impares [1, 3, 5, 7, 9, 11], que permite inyectar fases de cajas delimitadoras para control geométrico.

El entrenamiento se realizó sobre COCO 2017 a 256×256 RGB durante 12.000 pasos en 5.221,6 segundos. Se usó AdamW con decaimiento de peso diferenciado (wd=0,1 para transporte y readout; wd=0,0 para normas, sesgos y compuertas), EMA con `pHEMA (g=8)` y GEMM en bf16 manteniendo logits de atención estrictamente en fp32. El muestreo de evaluación emplea un sampler Midpoint de 25 pasos con guidance classifier-free (CFG).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución 256×256 píxeles.
- Flujo rectificado (rectified flow) con muestreo Midpoint de 25 pasos.
- Guidance classifier-free (CFG) configurable (evaluado a CFG=1.0 y CFG=3.0).
- Control geométrico mediante cajas delimitadoras (bbox) a través del mecanismo `FIND` en atención cruzada.
- Acondicionamiento textual mediante `flan-t5-xl` (2048 dimensiones).
- Decodificación latente con el VAE de `FLUX.2-klein-4B` (latente 32×32×32, parches 2×2).
- Carga nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Capacidades multilingües: no disponibles (no se documentan).
- Tool calling, agentes, razonamiento multi-paso, visión, audio: no disponibles (no es un modelo de lenguaje general).

## Casos de uso

- Investigación en difusión geométrica: el modelo sirve como banco de pruebas reproducible para estudiar mecanismos de atención híbrida (chordal/softmax) y RoPE con bases irracionales, comparando ablaciones con el mismo checkpoint.
- Control condicionado por cajas delimitadoras: gracias a `FIND`, se puede condicionar la generación a la posición de objetos mediante fases de bbox, útil en experimentos de grounding espacial y composición multiobjeto.
- Ablación causal de mecanismos de atención: el autor publica una comparación `FIND_ON` frente a `FIND_OFF` y `WRONG_PHASE` sobre fotografías reales de COCO, lo que permite reproducir estudios de causalidad en cross-attention.
- Evaluación de métricas de generación a baja resolución: con FID, KID y CLIP Score publicados a 256×256, sirve como referencia para validar pipelines de evaluación de text-to-image en entornos con recursos limitados.
- Prototipado de pipelines de flujo rectificado: al ser un modelo de 73 M de parámetros y repo de 0,3 GB, permite iterar rápidamente sobre samplers (Midpoint, 25 pasos) y configuraciones de CFG.
- Docencia y divulgación técnica: su tamaño compacto y su empaquetado con `AutoModel` lo hacen adecuado para explicar arquitecturas DiT, cross-attention y flujo rectificado en cursos o talleres.
- Reproducción de experimentos de la librería geofractal: el código fuente está en `AbstractEyes/geofractal` (Apache 2.0), lo que facilita extender o modificar el modelo para nuevos datasets.

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE ↓ | 0,97695 |
| FID (CFG=1.0) ↓ | 194,786 |
| FID (CFG=3.0) ↓ | 144,705 |
| KID (CFG=3.0) ↓ | 0,00611 |
| CLIP Score (CFG=1.0) ↑ | 20,402 |
| CLIP Score (CFG=3.0) ↑ | 23,159 |
| Caption Grounding (own − shuffled, CFG=3.0) ↑ | 0,1015 |
| Pasos de entrenamiento / tiempo | 12.000 pasos / 5.221,6 s |

Ablación causal de control bbox con `FIND` sobre fotografías reales multiobjeto:

| Condicion | Held-Out Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases bbox emparejadas) | 0,97695 | 0,1111 |
| FIND_OFF (control fallido) | 0,98382 | 0,0595 |
| WRONG_PHASE (control fallido) | 0,98157 | 0,0781 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 73,4 M de parámetros del tronco más el VAE de FLUX.2-klein-4B y el codificador flan-t5-xl, el consumo dominante proviene del VAE y del codificador de texto, no del DiT.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repo (0,3 GB) sugiere que el checkpoint es manejable en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificación con `AutoencoderKLFlux2`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo pertenece a la categoría de DiT de flujo rectificado a 256×256 condicionado por texto; no se dispone de datos de otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso restringido a fines no comerciales. Los pesos se entrenaron sobre COCO 2017, donde aproximadamente el 69 % de las fotos tienen licencias Creative Commons no comerciales.
- Los ficheros de código (`*.py`) tienen licencia Apache 2.0, distinta de la de los pesos; hay que respetar ambas.
- Resolución fija de 256×256 píxeles: no se documenta soporte para resoluciones superiores.
- Calidad de generación limitada: FID de 144,705 a CFG=3.0 y CLIP Score de 23,159 indican un modelo de investigación, no un generador de producción.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir objetos inexistentes o composiciones incoherentes; no se documentan mecanismos de mitigación.
- Sesgos: entrenado sobre COCO 2017, hereda los sesgos de composición y representación de ese dataset; no se documenta análisis de sesgos.
- Idiomas soportados: no disponibles; el acondicionamiento depende de flan-t5-xl, pero no se especifica cobertura lingüística.
- Dependencia de `trust_remote_code=True`: la carga requiere ejecutar código personalizado del repositorio, lo que implica revisión de seguridad en producción.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Advertencia de uso: el checkpoint está orientado a investigación y reproducción de experimentos, no a despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-flan-t5-xl
- Librería fuente (geofractal): https://github.com/AbstractEyes/geofractal
- Modelo base (VAE): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base (codificador de texto): https://huggingface.co/google/flan-t5-xl
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` (en el repositorio de Hugging Face)
