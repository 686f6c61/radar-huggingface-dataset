# AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl` es un checkpoint de investigación de generación de imágenes texto-a-imagen desarrollado por AbstractPhil dentro del proyecto geofractal / AbstractEyes. Se trata de un Diffusion Transformer (DiT) de flujo rectificado (`UnifiedFlowDiT`) entrenado sobre el dataset de caras FFHQ a resolución 256×256, que combina un codificador de texto FLAN-T5-XL con el VAE de FLUX.2-klein-4B como autoencoder latente. El modelo forma parte de la "Flagship Showdown C003" del ledger de investigación del autor y se publica como catálogo reproducible más que como modelo de producción.

La arquitectura destaca por innovaciones poco habituales: RoPE axial 2D basado en proporciones irracionales ("GoldenIrrational"), atención híbrida que alterna capas con atención cordal y con softmax convencional, y una cross-attention rotatoria denominada FIND aplicada en capas alternas. Además incluye un especialista "zero-born" (E10) para la categoría "glasses" con mecanismo de abstención KL, lo que permite activar o desactivar el especialista sin degradar el tronco congelado.

Con 86 millones de parámetros totales y un repositorio de 0,3 GB, es un modelo compacto orientado a experimentación e investigación sobre dinámicas de flujo rectificado, especialización modular y arquitecturas híbridas de atención, no a la generación fotorrealista de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con flujo rectificado, RoPE axial 2D GoldenIrrational, atención híbrida chordal/softmax, cross-attention rotatoria FIND) |
| Parametros totales | 86.015.520 (tronco: 73.408.016) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto FLAN-T5-XL, `cond_dim=2048`; 256 tokens latentes de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto es FLAN-T5-XL, multilingüe en origen, pero no se documenta en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` consta de 12 capas con dimensión oculta `d=512` y 8 cabezas de atención. Utiliza RoPE axial 2D basado en proporciones irracionales ("GoldenIrrational") y alterna capas de atención cordal y softmax convencional (configuración `Golden_HybridChordal`). La cross-attention emplea un mecanismo rotatorio llamado FIND, activo en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11]`). El condicionamiento textual proviene de `google/flan-t5-xl` con dimensión 2048, y la imagen se codifica con el VAE de `black-forest-labs/FLUX.2-klein-4B`, que produce latentes de 32×32×32 que, tras parcheado 2×2, dan 256 tokens de 128 dimensiones.

El entrenamiento se realizó durante 10.000 pasos (4.261 segundos de wall time) con el optimizador AdamW con ámbitos diferenciados (`wd=0.1` para transporte y readout, `wd=0.0` para normas, sesgos y compuertas), EMA con `pHEMA (g=8)` y GEMMs en `bf16` manteniendo logits de atención en `fp32` estricto. Sobre el tronco congelado se entrena un especialista zero-born `E10` para la categoría "glasses" con abstención KL, que preserva la identidad del tronco cuando el especialista está desactivado (`scale=0`). No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset más allá de FFHQ a 256×256.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 sobre dominio de caras (FFHQ).
- Muestreo por flujo rectificado con sampler Midpoint de 25 pasos y clasificador libre de guía (CFG) configurable.
- Condicionamiento textual mediante FLAN-T5-XL, con capacidad multilingüe heredada del codificador (no verificada en la model card).
- Especialización modular "zero-born": activación de un experto en gafas sin alterar el tronco congelado.
- Abstención KL para control de deriva fuera de dominio del especialista.
- Integración nativa con `transformers` mediante `AutoModel.from_pretrained` con `trust_remote_code=True`.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en dinámicas de flujo rectificado: el checkpoint permite reproducir el entrenamiento y evaluar el efecto de variantes arquitectónicas (RoPE irracional, atención híbrida, FIND) sobre la MSE de velocidad en validación.
- Estudio de especialización modular zero-born: sirve para analizar cómo un experto añadido a un tronco congelado mejora la MSE en dominio (0,85405 → 0,85395) sin degradar el rendimiento fuera de dominio gracias a la abstención KL.
- Benchmark de mecanismos de abstención: comparar la deriva fuera de dominio con y sin abstención (0,000164 frente a 0,00226, una reducción de 13,78×) en tareas de control de especialistas.
- Reproducibilidad de pipelines texto-a-imagen con VAE de FLUX.2: útil para validar la integración de `AutoencoderKLFlux2` en flujos de investigación con `transformers`.
- Docencia y experimentación con DiT de pequeño tamaño: sus 86 M de parámetros y 0,3 GB de repositorio permiten entrenar y muestrear en una única GPU de consumo.
- Generación de caras sintéticas a baja resolución para prototipado de pipelines de aumento de datos o pruebas de sistemas de detección, siempre con las cautelas éticas propias de FFHQ.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MSE de velocidad en validación (held-out) ↓ | 0,88955 |
| FID (CFG=1.0) ↓ | 82,24 |
| FID (CFG=3.0) ↓ | 83,003 |
| KID (CFG=3.0) ↓ | 0,00709 |
| CLIP Score (CFG=1.0) ↑ | 21,592 |
| CLIP Score (CFG=3.0) ↑ | 24,843 |
| Anclaje de caption (propio - barajado, CFG=3.0) ↑ | 0,1154 |
| Pasos de entrenamiento / tiempo | 10.000 / 4.261 s |
| Especialista E10: MSE en dominio (tronco → especialista) ↓ | 0,85405 → 0,85395 |
| Especialista E10: deriva fuera de dominio (con abstención) ↓ | 0,000164 |
| Especialista E10: deriva fuera de dominio (sin abstención, λ=0) ↓ | 0,00226 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco tiene 86 M de parámetros; en `bf16` ocupa aproximadamente 0,17 GB solo en pesos. Sumando el VAE de FLUX.2-klein-4B y el codificador FLAN-T5-XL, el consumo total puede situarse en el rango de 3-10 GB según precisión y framework; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería bastar para el conjunto completo en `bf16`; una RTX 3060, RTX 4060 o superiores son suficientes. A100/H100 no son necesarias para inferencia, aunque pueden acelerar el muestreo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía oficial documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusión, estos motores de inferencia de LLM no aplican directamente.
- Latencia y throughput: no disponibles. El muestreo documentado es de 25 pasos con sampler Midpoint y CFG=3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl | 86 M (tronco 73,4 M) | 256×256, cond. FLAN-T5-XL | FID 83,0 (CFG=3,0), KID 0,00709 | MIT | Hugging Face |
| DiT (Peebles & Xie, 2022) | ~33 M (DiT-S) a ~675 M (DiT-XL) | 256×256 / 512×512, cond. clase | FID 2,27 en ImageNet 256 (DiT-XL/2) | MIT (código) | GitHub / pesos por publicación |
| PixArt-α | ~600 M | 256×256 a 1024×1024, cond. texto T5 | FID cercano a 7,32 en COCO 256 | OpenRAIL++-M | Hugging Face |
| Stable Diffusion 1.5 | ~860 M UNet | 512×512, cond. texto CLIP | FID ~8-12 en COCO | CreativeML OpenRAIL-M | Hugging Face |

La comparación es orientativa: el checkpoint de AbstractPhil está entrenado exclusivamente sobre FFHQ (caras) y no sobre datasets generales, por lo que sus métricas no son directamente equiparables a las de modelos texto-a-imagen de propósito general.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo sobre FFHQ a 256×256; no se espera generalización a escenas, objetos u otras resoluciones.
- Calidad limitada: FID de 82-83 en validación held-out indica una fidelidad muy inferior a la de modelos de producción como SDXL o FLUX; es un checkpoint de investigación.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir caras inexistentes con artefactos; no hay evaluación de sesgos demográficos publicada.
- Sesgos: FFHQ tiene una distribución demográfica conocida; no se documenta ningún análisis de sesgo ni mitigación.
- Idiomas: no se documenta el comportamiento multilingüe del condicionamiento FLAN-T5-XL en este checkpoint; el entrenamiento probablemente se realizó con captions en inglés.
- Licencia MIT: permite uso comercial, pero el VAE subyacente (`black-forest-labs/FLUX.2-klein-4B`) y el codificador (`google/flan-t5-xl`) tienen sus propias licencias que deben respetarse por separado.
- `trust_remote_code=True`: requiere ejecutar código personalizado del autor; auditar antes de usar en producción.
- Sin soporte documentado de tool calling, agentes ni integración con motores de inferencia estándar para difusión.
- Fecha de creación del repositorio: 2026-12-11 (posterior a la fecha actual de muchas herramientas; verificar disponibilidad real).
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl
- Repositorio del código fuente: https://github.com/AbstractEyes/geofractal
- VAE base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/google/flan-t5-xl
- Ledger de investigación: `AbstractEyes/gemini-mind` (C003) — no se proporciona URL directa en la información disponible.
- Script de inferencia: `example_inference.py` dentro del repositorio de Hugging Face.
