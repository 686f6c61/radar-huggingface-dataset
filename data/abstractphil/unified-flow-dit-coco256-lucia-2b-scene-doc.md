# AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc

## Resumen

`unified-flow-dit-coco256-lucia-2b-scene-doc` es un checkpoint de investigación de generación de texto a imagen publicado por el autor AbstractPhil dentro del proyecto geofractal / AbstractEyes. Se trata de un modelo de difusión basado en transformer (DiT) con flujo rectificado, entrenado sobre imágenes reales de 256×256 píxeles del dataset COCO, y empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`. Su nombre comercial interno es `coco256_lucia_2b_v12_scene_doc_v2` y forma parte del "Flagship Showdown" `C003` del ledger de investigación del autor.

El modelo combina un tronco `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas de atención, un VAE de `black-forest-labs/FLUX.2-klein-4B` que produce latentes de 32×32×32 con parches 2×2 (256 tokens de 128 dimensiones), y un codificador de texto `Qwen/Qwen3.5-2B` con un adaptador LoRA específico (`qwen3.5-2b-think-symbolic-image`) que proyecta a `cond_dim=2048`. A pesar del sufijo "2b" en el nombre del track, el recuento real de parámetros en safetensors es de 91.274.276 parámetros, es decir, aproximadamente 91 millones, lo que sugiere que el checkpoint publicado contiene únicamente el tronco DiT y no el VAE ni el codificador de texto completos.

Es relevante ahora como pieza de investigación reproducible: el autor documenta la configuración exacta, el optimizador auditado, el esquema de EMA (`pHEMA` con grupo 8) y las ablaciones visuales, aunque no publica métricas cuantitativas de calidad (FID, KID, CLIP Score aparecen como no disponibles). Está pensado para experimentación arquitectónica más que para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT`: transformer de difusión con flujo rectificado, 12 capas, `d=512`, `h=8`, RoPE axial 2D `GoldenIrrational`, atención alternante `[chordal, softmax]` (`Golden_HybridChordal`) y cross-attention rotatoria `FIND` en capas [1, 3, 5, 7, 9, 11] |
| Parametros totales | 91.274.276 (según safetensors del checkpoint publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto vía `Qwen3.5-2B` con LoRA, `cond_dim=2048`; longitud de tokens de imagen fija en 256 tokens latentes) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`, presumiblemente `bf16`/`fp32`; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 12 capas con anchura 512 y 8 cabezas, que opera sobre latentes de 32×32×32 producidos por el VAE de `FLUX.2-klein-4B` con parches 2×2, dando una secuencia de 256 tokens de 128 dimensiones. La atención alterna entre un mecanismo "chordal" y softmax estándar (`Golden_HybridChordal`), y la cross-attention hacia el texto usa "Unit-Carrier Rotary FIND" en las capas impares. El posicionamiento 2D axial emplea una codificación rotatoria basada en la proporción áurea (`GoldenIrrational`). El condicionamiento textual proviene de `Qwen/Qwen3.5-2B` con un LoRA específico (`qwen3.5-2b-think-symbolic-image`) proyectado a 2048 dimensiones.

El entrenamiento se realizó sobre el track `coco256_lucia_2b_v12_scene_doc_v2` (imágenes RGB de 256×256), con 4000 pasos y un tiempo de pared de 739,7 segundos. El optimizador es un `AdamW` con alcance matricial auditado (`F12`), con weight decay 0,1 para transporte y readout y 0,0 para normas, sesgos y compuertas. Se aplicó EMA `pHEMA` con grupo 8 y GEMMs en `bf16` manteniendo los logits de atención estrictamente en `fp32`. El muestreo documentado es un sampler Midpoint de 25 pasos con `CFG=3.0` (también se reporta `CFG=1.0`). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a COCO a 256×256.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución 256×256 píxeles.
- Generación condicionada por prompts de texto codificados mediante `Qwen3.5-2B` + LoRA simbólico-visual.
- Muestreo con classifier-free guidance configurable (se documentan `CFG=1.0` y `CFG=3.0`).
- Sampler Midpoint determinista de 25 pasos documentado en el ejemplo de inferencia.
- Ablaciones internas de "grounding" de caption, conmutación de facetas y comparación contra T5 (documentadas visualmente en la model card).
- Integración con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificación vía `AutoencoderKLFlux2`.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo "thinking" explícito (las etiquetas think aparecen solo en el nombre del LoRA de texto).

## Casos de uso

- Investigación en arquitecturas DiT: servir como referencia reproducible para estudiar atención híbrida chordal/softmax y RoPE basado en proporción áurea en modelos de difusión de pequeño tamaño.
- Prototipado rápido de pipelines text-to-image a baja resolución: útil para validar preprocesado, tokenización y decodificación VAE antes de escalar a modelos mayores.
- Experimentos de ablación controlada: el checkpoint incluye muestras de comparación con/sin grounding de caption y con/sin facetas, lo que permite reproducir análisis de sensibilidad al condicionamiento textual.
- Benchmarking de codificadores de texto en difusión: al usar `Qwen3.5-2B` + LoRA, permite comparar el efecto del codificador textual frente a alternativas como T5 en tareas de generación simbólica.
- Docencia y divulgación: su tamaño reducido (≈91 M de parámetros en el tronco) y su licencia MIT lo hacen adecuado para demostraciones en cursos sobre modelos generativos.
- Base para fine-tuning sobre dominios específicos a 256×256: al ser un checkpoint pequeño y con licencia permisiva, se puede adaptar a datasets propios de baja resolución (iconos, sprites, bocetos) con coste computacional bajo.
- Validación de infraestructura de despliegue: sirve para probar integraciones con `transformers`, `AutoModel` y decodificación `AutoencoderKLFlux2` antes de migrar a modelos de producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocity MSE en validación retenida (↓) | no disponible |
| FID con `CFG=1.0` (↓) | no disponible |
| FID con `CFG=3.0` (↓) | no disponible |
| KID con `CFG=3.0` (↓) | no disponible |
| CLIP Score con `CFG=1.0` (↑) | no disponible |
| CLIP Score con `CFG=3.0` (↑) | no disponible |
| Caption Grounding (`own - shuffled`, `CFG=3.0`) (↑) | no disponible |
| Pasos de entrenamiento | 4000 |
| Tiempo de pared de entrenamiento | 739,7 s |

No se han publicado resultados de benchmarks cuantitativos en la información disponible; la model card muestra únicamente muestras visuales cualitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 91,3 M de parámetros en el tronco y pesos en `bf16`, el tronco ocuparía del orden de 0,2 GB, pero hay que sumar el VAE `FLUX.2-klein-4B` y el codificador `Qwen3.5-2B`, que dominan el consumo (varios GB en total, sin cifra oficial).
- GPU recomendadas: no documentadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 12 GB o superior) debería poder alojar el pipeline completo en `bf16`, aunque no hay confirmación oficial.
- Cabe en GPU consumer: probablemente sí, pero no confirmado; depende del VAE y del codificador de texto cargados simultáneamente.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusión en este formato).
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (4000 pasos en 739,7 s), que no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc` | 91,3 M (tronco) | 256×256, 256 tokens latentes | MIT | Hugging Face, `transformers` con `trust_remote_code` |
| `black-forest-labs/FLUX.2-klein-4B` (VAE usado) | ~4 B (modelo completo) | alta resolucion | no disponible en esta ficha | Hugging Face |
| `Qwen/Qwen3.5-2B` (codificador usado) | ~2 B | contexto amplio de texto | no disponible en esta ficha | Hugging Face |

No se dispone de benchmarks comparativos publicados en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. No se identifican en la información alternativas directamente comparables de la misma categoría (DiT de investigación a 256×256 con atención híbrida chordal).

## Limitaciones y advertencias

- No se publican métricas cuantitativas de calidad (FID, KID, CLIP Score, caption grounding); la evaluación es únicamente visual y cualitativa.
- Resolución limitada a 256×256 píxeles; no está pensado para generación de alta resolución.
- El checkpoint publicado contiene solo el tronco DiT (≈91 M de parámetros); requiere descargar el VAE `FLUX.2-klein-4B` y el codificador `Qwen3.5-2B` + LoRA por separado, con las licencias y condiciones de esos terceros.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; revisar `example_inference.py` y el código de `geofractal` antes de usarlo en entornos sensibles.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del codificador `Qwen3.5-2B` y no está validado.
- Riesgo de alucinación visual y de desalineación prompt-imagen no cuantificado; sin benchmarks no se puede estimar la fidelidad al prompt.
- Sesgos del dataset COCO (composición demográfica y de escenas sesgada) probablemente heredados; no documentados explícitamente por el autor.
- Licencia MIT para el checkpoint, pero el uso comercial del pipeline completo queda condicionado por las licencias del VAE y del codificador de texto de terceros.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni soporte.
- No se documentan cuantizaciones (GGUF, AWQ, etc.) ni optimizaciones de despliegue para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc
- Repositorio del código fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Ledger de investigación: `AbstractEyes/gemini-mind` (referencia `C003`)
- VAE utilizado: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA del codificador: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Script de inferencia: `example_inference.py` dentro del repositorio del modelo
