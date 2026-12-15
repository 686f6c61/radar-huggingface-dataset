# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2` es un checkpoint de investigacion de generacion de imagen a texto (text-to-image) desarrollado por AbstractPhil dentro de la libreria geometrica de difusion AbstractEyes/geofractal. Se trata de un Diffusion Transformer (DiT) de flujo rectificado (`UnifiedFlowDiT`) entrenado sobre imagenes reales de COCO 2017 a resolucion 256x256, que combina un VAE de FLUX.2-klein-4B con un codificador de texto derivado de Qwen3.5-0.8B.

El modelo destaca por su arquitectura hibrida de atencion (`Golden_HybridChordal`, alternando atencion chordal y softmax) con RoPE axial 2D de fase irracional dorada, y por un mecanismo de control de bounding boxes mediante cross-attention rotatoria (`FIND`) que permite condicionar la generacion a fases de caja delimitadora. Es relevante como pieza de investigacion abierta sobre control geometrico en difusion, no como modelo de produccion: sus metricas FID (152.783 con CFG=3.0) son propias de un checkpoint de investigacion de bajo presupuesto de entrenamiento (12.000 pasos, 5.081 segundos de wall time).

Con 67.110.432 parametros en el trunk DiT y un repositorio de 0,3 GB, es un modelo compacto pensado para experimentacion reproducible en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer de flujo rectificado), 12 capas, d=512, h=8 |
| Parametros totales | 67.110.432 (trunk DiT); el codificador de texto Qwen3.5-0.8B y el VAE FLUX.2 se cargan como componentes separados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto via Qwen3.5-0.8B, cond_dim=1024) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, entrenamiento en bf16 con logits de atencion en fp32) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 para los pesos; Apache 2.0 para los ficheros de codigo `*.py` |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El trunk es un `UnifiedFlowDiT` de 12 capas con dimension 512 y 8 cabezas de atencion, entrenado con flujo rectificado (rectified flow) sobre latentes del VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32x32x32, parches 2x2 que producen 256 tokens de 128 dimensiones). La atencion alterna entre atencion chordal y softmax (`Golden_HybridChordal`), con RoPE axial 2D de fase irracional dorada (`GoldenIrrational`). La cross-attention utiliza Unit-Carrier Rotary `FIND` en las capas `[1, 3, 5, 7, 9, 11]`, que permite inyectar fases de bounding box para control espacial.

El condicionamiento de texto proviene de `Qwen/Qwen3.5-0.8B` con un LoRA (`AbstractPhil/qwen3.5-0.8b-think-symbolic-image`) que produce un vector de condicionamiento de dimension 1024. El entrenamiento uso el dataset `detection-datasets/coco` (COCO 2017) a 256x256 RGB, con optimizador Scoped Matrix AdamW (weight decay 0.1 en transporte/readout, 0.0 en normas, sesgos y puertas), `pHEMA (g=8)`, GEMMs en bf16 y logits de atencion estrictamente en fp32. Se ejecutaron 12.000 pasos en 5.081,4 segundos de wall time, con EMA. No se menciona RLHF ni DPO; el entrenamiento es puramente de difusion supervisada.

## Capacidades

- Generacion de imagen a texto (text-to-image) a resolucion 256x256 RGB.
- Flujo rectificado con muestreo Midpoint de 25 pasos y guiado por clasificador (CFG configurable, evaluado a CFG=1.0 y CFG=3.0).
- Control espacial mediante bounding boxes con el mecanismo `FIND` (fases de caja delimitadora en cross-attention).
- Condicionamiento de texto via Qwen3.5-0.8B + LoRA con dimension de condicionamiento 1024.
- Integracion nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Decodificacion de latentes a PNG mediante `AutoencoderKLFlux2`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada.

## Casos de uso

- Investigacion en difusion geometrica: el checkpoint sirve para reproducir y extender los experimentos de atencion chordal y RoPE irracional descritos en la model card, comparando ablaciones `FIND_ON`, `FIND_OFF` y `WRONG_PHASE` sobre el mismo conjunto de validacion de COCO.
- Estudio de control por bounding boxes: los datos de la ablacion (BBox CLIP Grounding 0.0856 con FIND_ON frente a 0.0553 con FIND_OFF) permiten evaluar tecnicas de condicionamiento espacial en modelos de difusion pequenos, utiles para tareas de composicion controlada en investigacion.
- Generacion de imagenes sinteticas de bajo coste para experimentos academicos: con 67 millones de parametros en el trunk y 0,3 GB de repositorio, se puede ejecutar en una GPU de consumo para generar lotes de 256x256 en entornos de laboratorio.
- Prototipado de pipelines text-to-image con `transformers`: el script `example_inference.py` sirve como plantilla para integrar un DiT de flujo rectificado con VAE externo y codificador de texto LoRA en un pipeline propio.
- Benchmarking de metricas de evaluacion generativa: las cifras publicadas (FID, KID, CLIP Score, Caption Grounding, Velocity MSE) permiten usar el modelo como linea base en estudios comparativos de metricas de difusion.
- Docencia y formacion en modelos generativos: al ser un checkpoint pequeno con arquitectura documentada y codigo Apache 2.0, es adecuado para explicar el funcionamiento interno de un DiT con flujo rectificado y atencion hibrida en cursos o talleres.
- Ablaciones de mecanismos de atencion: la alternancia chordal/softmax y el `FIND` rotatorio permiten disenar experimentos controlados sobre el impacto de cada componente en la fidelidad de generacion.

## Benchmarks y rendimiento

Evaluacion medida con `pHEMA g=8` y muestreador Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0.97845 |
| FID (CFG=1.0) (↓) | 198.746 |
| FID (CFG=3.0) (↓) | 152.783 |
| KID (CFG=3.0) (↓) | 0.01049 |
| CLIP Score (CFG=1.0) (↑) | 19.791 |
| CLIP Score (CFG=3.0) (↑) | 21.992 |
| Caption Grounding (`own - shuffled`, CFG=3.0) (↑) | 0.0808 |
| Pasos de entrenamiento / wall time | 12.000 pasos / 5.081,4 s |

Ablacion de control por bounding boxes (fotos reales multiobjeto):

| Condicion | Held-Out Velocity MSE (↓) | BBox CLIP Grounding (↑) |
|---|---:|---:|
| FIND_ON (fases de BBox emparejadas) | 0.97845 | 0.0856 |
| FIND_OFF (control fallido) | 0.98615 | 0.0553 |
| WRONG_PHASE (control fallido) | 0.98256 | 0.0658 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB y el trunk DiT tiene 67 millones de parametros, por lo que el peso en bf16 del trunk es de aproximadamente 134 MB, mas el VAE FLUX.2 y el codificador Qwen3.5-0.8B (alrededor de 1,6 GB en bf16).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusion).
- Latencia y throughput estimados: no disponibles; solo se conoce el tiempo de entrenamiento (5.081,4 s para 12.000 pasos), no el de inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en componentes de `black-forest-labs/FLUX.2-klein-4B` (VAE) y `Qwen/Qwen3.5-0.8B` (codificador de texto), pero no se han facilitado metricas de esos modelos ni de alternativas comparables en la misma categoria (DiT de difusion de ~67M parametros sobre COCO 256x256). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: restringe el uso comercial. El autor indica que aproximadamente el 69% de las fotos de COCO 2017 tienen licencias Creative Commons no comerciales, por lo que los pesos son solo para investigacion y uso no comercial.
- Los ficheros de codigo `*.py` tienen licencia Apache 2.0, pero los pesos y el modelo derivado quedan sujetos a CC BY-NC-SA 4.0.
- Calidad de generacion propia de un checkpoint de investigacion: FID de 152.783 con CFG=3.0, lejos de modelos de produccion; no debe usarse como generador de imagen de calidad final.
- Riesgo de alucinacion visual y de composicion deficiente: el modelo esta entrenado con solo 12.000 pasos sobre COCO a 256x256, por lo que la fidelidad a prompts complejos y la coherencia de objetos multiples son limitadas.
- Resolucion fija de 256x256 RGB; no se documenta soporte para otras resoluciones ni para aspect ratios distintos.
- Sesgos de COCO 2017: el dataset presenta sesgos conocidos de Flickr en cuanto a distribucion de escenas, objetos y demografia, que se trasladan al modelo.
- Idiomas soportados no disponibles: el condicionamiento depende de Qwen3.5-0.8B con LoRA, pero no se especifica el rendimiento multilingue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; debe revisarse antes de desplegar en entornos sensibles.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte para despliegue en motores de inferencia estandar distintos de `transformers`.
- El modelo es un checkpoint de investigacion (`Real-image research checkpoint`), sin garantias de estabilidad ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2
- Repositorio de la libreria: https://github.com/AbstractEyes/geofractal
- Modelo base (codificador de texto): https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2/blob/main/example_inference.py
