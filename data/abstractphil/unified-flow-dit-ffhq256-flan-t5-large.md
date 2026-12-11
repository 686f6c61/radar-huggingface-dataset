# AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large` es un checkpoint de investigación de generación de imágenes de texto a imagen (text-to-image) desarrollado por AbstractPhil dentro del linaje AbstractEyes / geofractal. Se trata de un modelo `UnifiedFlowDiT` (Diffusion Transformer con rectified flow) entrenado sobre el conjunto de datos FFHQ a resolución 256×256, acoplado al VAE de `black-forest-labs/FLUX.2-klein-4B` y al codificador de texto `google/flan-t5-large`. Forma parte del "C003 Flagship Showdown" del catálogo de investigación del autor.

El modelo es deliberadamente pequeño: 79.717.920 parámetros totales (de los cuales 67.110.416 corresponden al tronco DiT), lo que lo sitúa en la categoría de modelos de investigación ligeros más que en la de generadores de producción. Su interés técnico está en las innovaciones arquitectónicas que incorpora: RoPE axial bidimensional con frecuencias irracionales áureas (`GoldenIrrational`), atención híbrida alternando mecanismos cordales y softmax (`Golden_HybridChordal`), y cross-attention rotatoria "Unit-Carrier" `FIND` en capas alternas.

Es relevante ahora como artefacto de investigación reproducible: publica métricas de evaluación medibles (FID, KID, CLIP Score, MSE de velocidad), un especialista "Zero-Born" con mecanismo de abstención KL (`pHEMA`), y soporte nativo de `AutoModel` con `trust_remote_code=True`. No está pensado como modelo de producción sino como banco de pruebas de técnicas de flow matching y condicionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 79.717.920 (tronco DiT: 67.110.416) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto, sin ventana de contexto de tokens declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| VAE | `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 → 256 tokens × 128-d) |
| Codificador de texto | `google/flan-t5-large` (cond_dim=1024) |
| Resolucion de entrenamiento | 256×256 RGB (FFHQ) |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El tronco es un Diffusion Transformer de 12 capas con dimensión 512 y 8 cabezas de atención, que opera sobre latentes del VAE de FLUX.2-klein-4B (256 tokens de 128 dimensiones tras el parcheado 2×2). Incorpora tres innovaciones destacables: RoPE axial bidimensional con frecuencias irracionales áureas (`GoldenIrrational`), atención híbrida que alterna mecanismos cordales y softmax (`Golden_HybridChordal`), y cross-attention rotatoria "Unit-Carrier" `FIND` aplicada en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11]`). El condicionamiento textual proviene de `flan-t5-large` con dimensión 1024.

El entrenamiento emplea un optimizador AdamW con alcance matricial auditado (`F12`), con weight decay de 0.1 para transporte y readout y 0.0 para normas, sesgos y compuertas. Usa EMA `pHEMA (g=8)` y GEMMs en bf16 con logits de atención estrictamente en fp32. Se entrenó durante 10.000 pasos en 4.148,9 segundos. Incluye una etapa 2 de especialización "Zero-Born" (`E10`) sobre el tronco congelado para la clase "glasses", con un mecanismo de abstención Flow-KL que reduce la deriva fuera de dominio (MSE 0,000151 frente a 0,002281 del control sin abstención, 15,11× menor). El muestreo se realiza con un sampler Midpoint de 25 pasos.

## Capacidades

- Generación de imágenes de texto a imagen a resolución 256×256 sobre el dominio FFHQ (rostros).
- Condicionamiento textual mediante `flan-t5-large`, con caption grounding medido.
- Muestreo con classifier-free guidance (CFG) configurable (evaluado a CFG=1.0 y CFG=3.0).
- Especialización Zero-Born sobre tronco congelado para una clase concreta ("glasses"), con arranque exacto (Zero-Birth Max Err = 0.0) y desactivación limpia (Toggle-Off Max Err = 0.0).
- Mecanismo de abstención Flow-KL para limitar la deriva fuera de dominio en el especialista.
- Integración nativa con `AutoModel` de Hugging Face mediante `trust_remote_code=True`.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión, audio ni modo thinking.

## Casos de uso

- Investigación en flow matching: banco de pruebas reproducible para comparar rectified flow frente a difusión estándar, con métricas de velocidad MSE y FID publicadas.
- Estudio de atención híbrida: evaluación del esquema `Golden_HybridChordal` (alternancia cordal/softmax) frente a atención softmax pura en tareas de generación condicionada.
- Experimentos de especialización con tronco congelado: la etapa Zero-Born permite añadir una clase nueva sin reentrenar el tronco, útil para estudiar adaptación eficiente.
- Validación de mecanismos de abstención: el contraste con el control sin abstención (λ=0) sirve para medir deriva fuera de dominio en especialistas.
- Reproducción de resultados del catálogo C003: el checkpoint permite replicar las métricas publicadas (FID 81.128 a CFG=3.0, KID 0.00652) con el script `example_inference.py`.
- Docencia y divulgación: modelo pequeño (0,3 GB) y de licencia MIT que cabe en hardware modesto para demostrar pipelines text-to-image con VAE externo y codificador T5.
- Prototipado de condicionamiento textual: estudio de cómo `flan-t5-large` con cond_dim=1024 afecta al caption grounding (0.1156 own-shuffled a CFG=3.0).

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE ↓ | 0.88788 |
| FID (CFG=1.0) ↓ | 82.522 |
| FID (CFG=3.0) ↓ | 81.128 |
| KID (CFG=3.0) ↓ | 0.00652 |
| CLIP Score (CFG=1.0) ↑ | 21.325 |
| CLIP Score (CFG=3.0) ↑ | 24.702 |
| Caption Grounding (own - shuffled, CFG=3.0) ↑ | 0.1156 |
| Training Steps / Wall Time | 10.000 / 4.148,9 s |

Etapa 2 — especialista Zero-Born `E10` (glasses):

| Metrica | Con abstención Flow-KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Zero-Birth Max Err | 0.0 | 0.0 |
| Toggle-Off (scale=0) Max Err | 0.0 | 0.0 |
| In-Domain v_MSE (Trunk → Spec) ↓ | 0.85149 → 0.85119 | 0.85149 → 0.85267 |
| Off-Domain Drift MSE ↓ | 0.000151 (15,11× menor) | 0.002281 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco DiT (67,1 M parámetros) y el total (79,7 M) son muy pequeños; en bf16 el modelo ocupa del orden de 160 MB, pero hay que sumar el VAE de FLUX.2-klein-4B y el codificador flan-t5-large, que dominan el consumo. Estimación total no disponible con precisión.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el VAE de FLUX.2-klein-4B; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8-16 GB, aunque el VAE de FLUX.2-klein-4B es el factor limitante; no confirmado en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusión).
- Latencia y throughput: no disponibles; el muestreo es de 25 pasos Midpoint, lo que implica 25 evaluaciones del DiT por imagen.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas en la información proporcionada. Como referencia categórica, se puede situar frente a otros generadores text-to-image pequeños de investigación, pero no se aportan métricas cruzadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unified-flow-dit-ffhq256-flan-t5-large | 79,7 M | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre FFHQ a 256×256 (rostros), por lo que la generalización fuera de ese dominio es limitada.
- Resolución baja: 256×256, insuficiente para la mayoría de aplicaciones de producción.
- Modelo de investigación: no está pensado ni validado para uso comercial en producción pese a la licencia MIT.
- Riesgo de alucinación y artefactos: FID de ~81 es alto en términos absolutos, lo que indica calidad de imagen limitada.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar.
- Dependencia de componentes externos: necesita el VAE de FLUX.2-klein-4B y flan-t5-large, con sus propias licencias y requisitos.
- Idiomas: no se documentan idiomas soportados; el condicionamiento depende de flan-t5-large, pero no se declara cobertura multilingüe.
- Sesgos: no documentados; el entrenamiento sobre FFHQ puede heredar sesgos demográficos del dataset.
- Sin datos de cuantización ni de despliegue en producción: no se ofrecen GGUF ni recetas de servido.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large
- Repositorio fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Ledger de investigación: `AbstractEyes/gemini-mind` (C003)
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/google/flan-t5-large
- Script de inferencia: `example_inference.py` (en el repositorio del modelo)
