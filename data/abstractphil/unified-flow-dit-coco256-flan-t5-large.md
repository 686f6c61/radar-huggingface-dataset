# AbstractPhil/unified-flow-dit-coco256-flan-t5-large

## Resumen

`AbstractPhil/unified-flow-dit-coco256-flan-t5-large` es un checkpoint de investigación de generación de imagen a partir de texto desarrollado por AbstractPhil (AbstractEyes) dentro de la librería geométrica de difusión `geofractal`. Implementa una arquitectura `UnifiedFlowDiT` (Diffusion Transformer con rectified flow) de 12 capas, dimensión 512 y 8 cabezas de atención, con 67.110.432 parámetros totales, entrenada sobre imágenes de COCO 2017 a resolución 256×256.

El modelo combina un codificador de texto `google/flan-t5-large` (cond_dim=1024) con el VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 que producen 256 tokens de dimensión 128). Su innovación principal es el mecanismo `Golden_HybridChordal`: RoPE axial 2D con frecuencias irracionales áureas y atención alternante `[chordal, softmax]`, más una atención cruzada rotatoria `FIND` con portador unitario en las capas impares que permite control de bounding boxes.

Es relevante ahora porque explora alternativas geométricas a la atención softmax estándar en DiT y demuestra control espacial causal mediante fases rotatorias (`FIND_ON` frente a controles fallidos), con métricas publicadas de FID, KID y CLIP Score. Su uso es estrictamente de investigación: la licencia CC BY-NC-SA 4.0 y el entrenamiento sobre COCO (aproximadamente 69 % de imágenes con licencias no comerciales) impiden uso comercial de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 67.110.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, repo de 0,3 GB) |
| Idiomas soportados | No disponible (el codificador de texto es flan-t5-large, multilingüe por herencia, pero no se documenta) |
| Licencia | CC BY-NC-SA 4.0 para los pesos; Apache 2.0 para los archivos `.py` |
| Formato de pesos | safetensors (librería `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` consta de 12 capas con dimensión 512 y 8 cabezas. Emplea RoPE axial 2D con frecuencias irracionales áureas (`GoldenIrrational`) y atención alternante entre `chordal` y `softmax` (`Golden_HybridChordal`). La atención cruzada con el texto se realiza mediante `FIND` (Unit-Carrier Rotary) en las capas `[1, 3, 5, 7, 9, 11]`, que introduce un portador unitario rotatorio para el control espacial por fases asociadas a bounding boxes. El VAE proviene de `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`, latente 32×32×32, parches 2×2 que generan 256 tokens de dimensión 128) y la condición textual de `google/flan-t5-large` con `cond_dim=1024`.

El entrenamiento usó el optimizador Scoped Matrix AdamW (weight decay 0,1 en transporte y readout; 0,0 en normas, sesgos y puertas), EMA `pHEMA (g=8)`, GEMM en `bf16` y logits de atención estrictamente en `fp32`. Se entrenó durante 12.000 pasos con un tiempo de pared de 5.081,2 s sobre COCO 2017 (`detection-datasets/coco`) a 256×256. El muestreo publicado usa un sampler Midpoint de 25 pasos con CFG=3.0.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 256×256 píxeles RGB.
- Control espacial mediante bounding boxes a través de la atención cruzada rotatoria `FIND` con fases emparejadas.
- Condicionamiento textual mediante `flan-t5-large` (cond_dim=1024).
- Muestreo con classifier-free guidance (CFG configurable, evaluado en 1.0 y 3.0).
- Sampler Midpoint de 25 pasos con rectified flow.
- Carga nativa vía `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Decodificación de latentes mediante `AutoencoderKLFlux2`.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni modo de razonamiento.

## Casos de uso

- Investigación en arquitecturas de atención alternativa: permite comparar atención `chordal` frente a `softmax` en un DiT con el mismo presupuesto de parámetros y datos, usando las métricas de velocidad MSE y FID publicadas.
- Estudio de control espacial por fases rotatorias: el mecanismo `FIND` con fases de bounding box emparejadas sirve para validar si la atención cruzada rotatoria mejora el anclaje de objetos (`BBox CLIP Grounding` 0,105 con `FIND_ON` frente a 0,0615 con `FIND_OFF`).
- Reproducción de experimentos de rectified flow: el checkpoint y el script `example_inference.py` permiten reproducir el muestreo Midpoint de 25 pasos con CFG=3.0 y verificar FID/KID/CLIP Score.
- Benchmarking de VAEs ligeros: al usar el VAE de `FLUX.2-klein-4B` con latentes 32×32×32, sirve para evaluar la calidad de decodificación en resolución 256×256.
- Docencia y prototipado de DiT: con 67 M de parámetros y un repo de 0,3 GB, es un modelo manejable para demostrar el funcionamiento interno de un Diffusion Transformer con RoPE 2D y atención híbrida.
- Ablaciones de condicionamiento textual: al estar acoplado a `flan-t5-large`, permite estudiar el efecto de distintos codificadores de texto sobre el anclaje de captions (`Caption Grounding` 0,096 con CFG=3.0).

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0,97716 |
| FID CFG=1.0 (↓) | 197,955 |
| FID CFG=3.0 (↓) | 148,298 |
| KID CFG=3.0 (↓) | 0,00785 |
| CLIP Score CFG=1.0 (↑) | 20,178 |
| CLIP Score CFG=3.0 (↑) | 22,796 |
| Caption Grounding (own - shuffled, CFG=3.0) (↑) | 0,096 |
| Pasos de entrenamiento / tiempo de pared | 12.000 / 5.081,2 s |

Ablación de control de bounding boxes con `FIND`:

| Condicion | Held-Out Velocity MSE (↓) | BBox CLIP Grounding (↑) |
|---|---:|---:|
| `FIND_ON` (fases de BBox emparejadas) | 0,97716 | 0,105 |
| Control fallido `FIND_OFF` | 0,98427 | 0,0615 |
| Control fallido `WRONG_PHASE` | 0,98139 | 0,0761 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 67 M de parámetros en `bf16` (unos 134 MB de pesos) más el VAE de `FLUX.2-klein-4B` y el codificador `flan-t5-large`, el consumo queda dominado por los componentes auxiliares, no por el DiT.
- GPU recomendadas: no disponible; el tamaño reducido del tronco sugiere que cualquier GPU consumer con suficiente memoria para el VAE y el text encoder es viable.
- Cabe en GPU consumer: previsiblemente sí, aunque no se documentan requisitos mínimos concretos.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles; el muestreo publicado usa 25 pasos Midpoint con CFG=3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-coco256-flan-t5-large` | 67.110.432 | No disponible | DiT rectified flow, atención híbrida chordal/softmax, control FIND | CC BY-NC-SA 4.0 (pesos) | Hugging Face, `transformers` con `custom_code` |
| `black-forest-labs/FLUX.2-klein-4B` | No disponible en la información | No disponible | Modelo base del que se toma el VAE | Apache 2.0 | Hugging Face |
| `google/flan-t5-large` | No disponible en la información | No disponible | Codificador de texto T5 afinado con instrucciones | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento (FID, KID, CLIP) frente a otros DiT de resolución 256×256 en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe el uso comercial; el propio autor indica que aproximadamente el 69 % de las imágenes de COCO 2017 tienen licencias Creative Commons no comerciales.
- Entrenado sobre COCO 2017: las imágenes están sujetas a los términos de uso de Flickr y las anotaciones a CC BY 4.0, lo que añade restricciones de atribución y uso.
- Resolución fija de 256×256: no se documenta soporte para resoluciones mayores.
- Calidad de generación limitada: FID de 148,298 con CFG=3.0 y CLIP Score de 22,796 indican un modelo de investigación, no un generador listo para producción.
- Riesgo de alucinación visual y sesgos heredados de COCO (distribución de objetos, escenas y demografía del dataset).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor.
- Idiomas soportados no documentados; el comportamiento multilingüe depende de `flan-t5-large` y no está evaluado.
- Sin datos de cuantización ni de despliegue optimizado; no se documentan requisitos de hardware ni latencias.
- El control espacial `FIND` depende de fases de bounding box emparejadas: con fases incorrectas (`WRONG_PHASE`) el anclaje cae de 0,105 a 0,0761.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-flan-t5-large
- Librería fuente `geofractal`: https://github.com/AbstractEyes/geofractal
- Ruta del código del modelo: `src/geofractal/model/unified_flow_dit/`
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto upstream: https://huggingface.co/google/flan-t5-large
- Dataset de entrenamiento: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` (en el repositorio del modelo)
