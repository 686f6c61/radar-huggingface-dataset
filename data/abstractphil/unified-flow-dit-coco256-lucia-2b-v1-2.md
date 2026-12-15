# AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2` es un checkpoint de investigacion de difusion texto-a-imagen desarrollado por AbstractPhil (AbstractEyes) dentro de su libreria geometrica `geofractal`. Implementa un Diffusion Transformer (DiT) denominado `UnifiedFlowDiT` que opera con formulacion de rectified flow sobre latentes del VAE de FLUX.2-klein-4B, condicionado por el modelo de lenguaje Qwen3.5-2B con un LoRA especifico (`qwen3.5-2b-think-symbolic-image`).

El modelo esta entrenado sobre imagenes de COCO 2017 a resolucion 256x256 y su interes principal es experimental: introduce innovaciones como RoPE axial 2D con irracionales dorados (`GoldenIrrational`), atencion hibrida alternando mecanismos chordal y softmax (`Golden_HybridChordal`), cross-attention rotatoria `FIND` para control de bounding boxes, y un esquema de optimizacion con EMA (`pHEMA g=8`) y AdamW con alcance matricial. El checkpoint tiene 73.408.032 parametros en el trunk DiT y un repositorio de 0,3 GB.

Es relevante ahora porque documenta una ablacion causal sobre control espacial (bbox) con metricas medibles, y porque demuestra que es posible integrar componentes de FLUX.2 y Qwen3.5 en un pipeline DiT propio con soporte nativo de `AutoModel` via `trust_remote_code`. Su licencia CC BY-NC-SA 4.0 lo restringe a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow, 12 capas, d=512, h=8) |
| Parametros totales | 73.408.032 (trunk DiT; metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto via Qwen3.5-2B; no se especifica ventana) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 en entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (archivos .py) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El trunk es un `UnifiedFlowDiT` de 12 capas con dimension 512 y 8 cabezas de atencion (73.408.016 parametros). Emplea RoPE axial 2D con frecuencias basadas en irracionales dorados (`GoldenIrrational`) y alterna atencion chordal con softmax estandar (`Golden_HybridChordal`). La cross-attention incorpora un mecanismo rotatorio `FIND` ("Unit-Carrier Rotary FIND") aplicado en las capas `[1, 3, 5, 7, 9, 11]`, pensado para control espacial mediante fases de bounding box. El VAE es el de `black-forest-labs/FLUX.2-klein-4B` (latente 32x32x32, parches 2x2, 256 tokens de 128 dimensiones). El codificador de texto es `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (dimension de condicionamiento 2048).

El entrenamiento usa 12.000 pasos en 5.227,5 segundos sobre COCO 2017 (`detection-datasets/coco`) a 256x256. El optimizador es un AdamW de alcance matricial con weight decay 0,1 para transporte y readout, y 0,0 para normas, sesgos y puertas, combinado con EMA `pHEMA (g=8)`. Las GEMM se ejecutan en bf16 pero los logits de atencion se mantienen estrictamente en fp32. El muestreo de referencia usa un sampler Midpoint de 25 pasos con CFG=3,0. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 256x256 RGB mediante rectified flow.
- Condicionamiento textual a traves de Qwen3.5-2B con LoRA simbolico (dimension 2048).
- Control espacial de bounding boxes mediante cross-attention rotatoria `FIND` con fases emparejadas.
- Muestreo configurable con CFG (evaluado a CFG=1,0 y CFG=3,0) y sampler Midpoint de 25 pasos.
- Integracion nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)` de transformers.
- Decodificacion de latentes via `AutoencoderKLFlux2`.
- No dispone de tool calling, function calling, modo agente, vision de entrada, audio ni capacidades multilingues documentadas.

## Casos de uso

- Investigacion en difusion geometrica: el checkpoint sirve como referencia reproducible para estudiar el efecto de RoPE axial con irracionales dorados y atencion hibrida chordal/softmax en DiT, comparando directamente contra las ablaciones publicadas (`FIND_ON`, `FIND_OFF`, `WRONG_PHASE`).
- Estudio de control espacial por bounding box: las fases del mecanismo `FIND` permiten condicionar la posicion de objetos en la imagen; util para experimentos academicos sobre grounding espacial en generacion.
- Prototipado de pipelines texto-a-imagen con VAE de FLUX.2: al reutilizar `AutoencoderKLFlux2` y Qwen3.5-2B, permite integrar el trunk DiT en arquitecturas existentes sin reentrenar el VAE ni el codificador.
- Evaluacion comparativa de samplers y CFG: el modelo documenta metricas a CFG=1,0 y CFG=3,0 con sampler Midpoint de 25 pasos, lo que facilita reproducir barridos de hiperparametros.
- Docencia y formacion en modelos de difusion: el codigo en `src/geofractal/model/unified_flow_dit/` y el script `example_inference.py` permiten explicar el flujo completo de codificacion, muestreo y decodificacion.
- Benchmarking academico de FID/KID/CLIP sobre COCO 256: al entrenarse sobre COCO 2017 y reportar FID, KID, CLIP Score y caption grounding, es adecuado como linea base en estudios academicos no comerciales.
- Ablaciones de EMA y optimizacion: la configuracion `pHEMA (g=8)` y el AdamW con alcance matricial permiten estudiar el impacto de esquemas EMA en estabilidad de entrenamiento de DiT.

## Benchmarks y rendimiento

Evaluacion medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0,97805 |
| FID CFG=1,0 (↓) | 195,303 |
| FID CFG=3,0 (↓) | 148,642 |
| KID CFG=3,0 (↓) | 0,00817 |
| CLIP Score CFG=1,0 (↑) | 20,108 |
| CLIP Score CFG=3,0 (↑) | 22,485 |
| Caption Grounding (own - shuffled, CFG=3,0) (↑) | 0,0902 |
| Pasos de entrenamiento / tiempo | 12.000 / 5.227,5 s |

Ablacion causal del control por bounding box con `FIND`:

| Condicion | Velocity MSE (↓) | BBox CLIP Grounding (↑) |
|---|---:|---:|
| FIND_ON (fases de bbox emparejadas) | 0,97805 | 0,0984 |
| FIND_OFF (control fallido) | 0,98516 | 0,0578 |
| WRONG_PHASE (control fallido) | 0,98218 | 0,074 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB y el trunk tiene 73,4 M de parametros, por lo que cabe holgadamente en GPUs consumer. El VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B dominan el consumo, pero no se documentan cifras.
- GPU recomendadas: no especificadas; por tamano del trunk, cualquier GPU con >=8 GB deberia poder ejecutar inferencia a 256x256, aunque el VAE y el text encoder pueden requerir mas memoria segun precision.
- Cabe en GPU consumer: si, segun el tamano del trunk (73,4 M parametros); no se detalla la VRAM exacta con VAE + Qwen3.5-2B cargados.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificacion; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reporta tiempo total de entrenamiento (5.227,5 s para 12.000 pasos).

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencias del ecosistema, el checkpoint reutiliza componentes de:

| Modelo | Rol en este checkpoint | Parametros | Licencia |
|---|---|---|---|
| black-forest-labs/FLUX.2-klein-4B | VAE (subfolder "vae") | 4B (modelo completo; VAE no especificado) | Apache 2.0 |
| Qwen/Qwen3.5-2B | Codificador de texto | 2B | Apache 2.0 |
| AbstractPhil/qwen3.5-2b-think-symbolic-image | LoRA de condicionamiento | no disponible | no disponible |

No se dispone de datos de FID, KID ni CLIP de estos modelos sobre COCO 256 para establecer una comparativa cuantitativa directa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohibido el uso comercial. El autor justifica esta restriccion porque aproximadamente el 69 % de las imagenes de COCO 2017 tienen licencias Creative Commons no comerciales.
- Entrenado sobre COCO 2017, con las limitaciones de sesgo, composicion y resolucion de ese dataset; las imagenes de COCO estan sujetas a los terminos de uso de Flickr.
- Resolucion fija de 256x256; no se documenta soporte para otras resoluciones.
- FID de 148,642 a CFG=3,0: calidad de imagen moderada, coherente con un checkpoint de investigacion de 12.000 pasos y 73 M de parametros, no apto para produccion de imagen de alta fidelidad.
- Riesgo de alucinacion visual y de fallo en el grounding de captions: caption grounding de 0,0902 y BBox CLIP Grounding de 0,0984 en la mejor condicion.
- El control por bounding box depende del mecanismo `FIND`; con `FIND_OFF` o fases incorrectas el grounding cae a 0,0578 y 0,074 respectivamente.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo Python del autor (licenciado Apache 2.0).
- Idiomas soportados no documentados; el condicionamiento depende de Qwen3.5-2B y del LoRA simbolico, sin garantia multilingue.
- No dispone de tool calling, agentes, vision de entrada ni otras capacidades de los modelos de lenguaje base.
- Solo 70 descargas y 0 likes en el Hub en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2
- Libreria fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
