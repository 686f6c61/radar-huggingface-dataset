# AbstractPhil/lucia-diffusion-chicken-run

## Resumen

`AbstractPhil/lucia-diffusion-chicken-run` es un checkpoint de investigación de generación de imagen a texto (text-to-image) a 256×256 píxeles, desarrollado por AbstractPhil dentro de la librería geométrica AbstractEyes/geofractal. Se trata de un `UnifiedFlowDiT` de 24 capas y dimensión 1024 (~711 millones de parámetros), entrenado con transporte rectificado (rectified flow) y muestreo midpoint de 25 pasos, que emplea el VAE de `black-forest-labs/FLUX.2-klein-4B` para decodificar latentes de 32×32×32 y un codificador de texto `Qwen/Qwen3.5-2B` con el LoRA `qwen3.5-2b-think-symbolic-image` como condicionamiento (dimensión 2048).

El modelo destaca por su diseño geométrico: RoPE axial 2D basado en irracionales áureos (`GoldenIrrational`), atención híbrida alternando capas chordal y softmax (`Golden_HybridChordal`), y cross-attention rotatoria `FIND` en las capas impares. Incorpora además mecanismos propietarios de la librería como `zero-born-specialist`, `kl-abstention` y optimización `pHEMA (g=8)` con AdamW por ámbitos.

Su relevancia es limitada pero técnica: es un checkpoint de investigación con 2 descargas y sin métricas publicadas (todos los valores de FID, KID, CLIP y grounding figuran como no disponibles), empaquetado con soporte nativo de `AutoModel` mediante `trust_remote_code=True`. Su interés reside en la arquitectura y en la procedencia limpia de los datos (Apache-2.0, MIT, CC0-CDLA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (DiT con rectified flow), 24 capas, d=1024, h=16 |
| Parametros totales | 711.329.305 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento textual vía Qwen3.5-2B; longitud máxima no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el entrenamiento usa bf16 con fp32_guard en atención y cabeza) |
| Idiomas soportados | No disponibles (condicionamiento multilingüe heredado de Qwen3.5-2B, no verificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 14,2 GB) |
| Pipeline | text-to-image |
| Resolución de salida | 256×256 RGB |
| VAE | black-forest-labs/FLUX.2-klein-4B (latente 32×32×32, parches 2×2 → 256 tokens × 128-d) |
| Codificador de texto | Qwen/Qwen3.5-2B + LoRA qwen3.5-2b-think-symbolic-image (cond_dim=2048) |
| Muestreo | Midpoint, 25 pasos |
| Librería | transformers (custom_code, trust_remote_code=True) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 24 capas con dimensión 1024 y 16 cabezas de atención. Emplea RoPE axial 2D con frecuencias basadas en irracionales áureos (`GoldenIrrational`) y una atención híbrida (`Golden_HybridChordal`) que alterna capas con atención chordal y capas con softmax estándar. La cross-attention hacia el condicionamiento textual usa Unit-Carrier Rotary `FIND` en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]`). El modelo se entrena como rectified flow (transporte rectificado) sobre latentes del VAE de FLUX.2-klein-4B.

El entrenamiento usa AdamW con decaimiento de peso diferenciado por ámbito (`wd=0.1` para transporte y readout, `wd=0.0` para normas, sesgos y puertas), optimización `pHEMA (g=8)`, GEMMs en bf16 y precisión estricta en fp32 (`fp32_guard`) para atención y cabeza. Los datos proceden de conjuntos con atribución cero y licencias permisivas: NHR-Edit, OmniEdit, PD12M, Flickr2K y Apply-Texture (Apache-2.0 / MIT / CC0-CDLA), además de layouts geométricos multiobjeto generados proceduralmente. El checkpoint corresponde a la etapa `chicken-run-apache-706m-stage256px`. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de imagen a texto a 256×256 RGB mediante muestreo midpoint de 25 pasos.
- Condicionamiento textual mediante Qwen3.5-2B con LoRA simbólico (cond_dim=2048).
- Modos de evaluación documentados: `VISION_ON` (condicionamiento con documento de escena Lucia), `SPEC_T2I` (expansión de prompt sin imagen) y `SCENE_OFF` (sin rama de escena).
- Mecanismo `zero-born-specialist` con error máximo de nacimiento cero (`0.0`) y apagado por conmutador (`0.0`).
- Mecanismo `kl-abstention` (abstención por divergencia KL) integrado en la arquitectura.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas DiT geométricas: el checkpoint sirve para reproducir y comparar variantes de atención chordal frente a softmax en tareas de generación de imagen a baja resolución.
- Estudio de condicionamiento simbólico: permite evaluar cómo influye un LoRA simbólico sobre Qwen3.5-2B en la fidelidad del prompt en un pipeline text-to-image.
- Experimentos de rectified flow: utilizable como referencia para medir el efecto del número de pasos (midpoint a 25 pasos) y del schedule de muestreo en calidad de imagen.
- Validación de mecanismos de abstención: el `kl-abstention` y el `zero-born-specialist` permiten estudiar comportamientos de apagado controlado y estabilidad numérica en producción experimental.
- Generación de imágenes sintéticas de layouts geométricos: adecuado para crear datasets sintéticos de objetos geométricos multiobjeto con licencia permisiva.
- Prototipado de pipelines `AutoModel` con código personalizado: el script `example_inference.py` sirve como plantilla para integrar checkpoints con `trust_remote_code=True` en flujos de inferencia propios.
- Benchmarking de VAE: al reutilizar el VAE de FLUX.2-klein-4B, permite aislar el efecto del tronco DiT frente a la decodificación latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluación (condicionamiento secundario Lucia, midpoint a 25 pasos) con las condiciones `VISION_ON`, `SPEC_T2I` y `SCENE_OFF`, pero todos los valores de FID, KID, CLIP y Paired Grounding figuran como `N/A`. El único dato numérico reportado es el error máximo de `zero-born` / toggle-off, que es `0.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 711 M parámetros en el tronco, el peso en bf16 ronda 1,4 GB; el repo completo ocupa 14,2 GB por incluir componentes adicionales (VAE, codificador de texto, etc.).
- GPU recomendadas: no especificadas. Por tamaño del tronco, cabría en GPUs de consumo con suficiente VRAM para el conjunto completo (VAE + Qwen3.5-2B + DiT), pero no hay datos publicados de consumo real.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 16-24 GB si se carga el pipeline completo en bf16, aunque no está verificado en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son pipelines de difusión, no de LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbstractPhil/lucia-diffusion-chicken-run | 711 M (tronco) | 256×256, 25 pasos midpoint | Sin metricas publicadas (N/A) | Apache-2.0 | Hugging Face (2 descargas) |
| FLUX.2-klein-4B (VAE reutilizado) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (codificador) | 2 B aprox. | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (DiT text-to-image a baja resolución); los valores de rendimiento de este checkpoint y de los componentes upstream no están publicados en la información disponible.

## Limitaciones y advertencias

- Checkpoint de investigación con 2 descargas y 0 likes; no está validado para uso en producción.
- Todos los benchmarks publicados figuran como `N/A`, por lo que no hay evidencia cuantitativa de calidad de generación.
- Resolución fija de 256×256; no se documenta soporte para resoluciones superiores.
- Requiere `trust_remote_code=True` para cargar código personalizado, lo que implica ejecutar código del autor y revisar su procedencia antes de usarlo.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo de difusión entrenado con datasets mixtos (NHR-Edit, OmniEdit, PD12M, Flickr2K, Apply-Texture) puede heredar sesgos de esas fuentes.
- Idiomas soportados no disponibles; el condicionamiento depende de Qwen3.5-2B pero no se verifica el comportamiento multilingüe.
- Licencia Apache-2.0 permisiva para uso comercial, pero los componentes upstream (FLUX.2-klein-4B, Qwen3.5-2B, Depth-Anything-V2-Small) deben cumplir sus propias licencias Apache-2.0.
- No hay información sobre latencia, throughput ni requisitos de VRAM verificados.
- El nombre del checkpoint (`chicken-run`) y la etapa (`stage256px`) sugieren un estado intermedio de entrenamiento, no un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run
- Librería fuente: https://github.com/AbstractEyes/geofractal
- Modelo base (codificador): https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA simbólico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Script de inferencia: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run/blob/main/example_inference.py
