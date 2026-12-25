# buckmazzta/cerebro-models

## Resumen

`cerebro-models` (CerebroCortex-RS) es un paquete de codificadores neuronales y puentes isométricos entre modalidades publicado por buckmazzta bajo licencia MIT. No es un modelo generativo de texto, sino un conjunto de encoders de extracción de características (pipeline `feature-extraction`) orientados a construir una memoria predictiva omni-modal para agentes de IA autónomos. Incluye dos codificadores de texto de la familia JEPA (33M y 109M parámetros), un codificador de audio log-mel, un codificador de series temporales multivariantes y 17 puentes ortogonales de tipo Procrustes en formato `.cjep`.

La propuesta técnica se apoya en los principios de alineación latente Platonic / Good-View de Balestriero y LeCun (LeJEPA, con regularización isotrópica gaussiana SIGReg mediante la función característica de Epps–Pulley de 17 puntos) y en rotaciones Stiefel ortogonales de forma cerrada ($Q^\top Q = I_d$). Todos los pesos se empaquetan en `.safetensors` con cuantización Q8_0 alineada a 64 bytes y se ejecutan mediante `mmap` desde Rust, sin dependencias de PyTorch ni ONNX Runtime en inferencia. El repositorio ocupa aproximadamente 0,2 GB.

Su relevancia radica en dos aspectos: por un lado, permite recuperación cruzada entre modalidades (texto, imagen CLIP, audio, telemetría) con puentes de matriz cerrada y sin entrenamiento adicional; por otro, demuestra paridad numérica entre CPU SIMD, Vulkan UMA y CUDA Blackwell (RTX 5090), lo que lo hace adecuado para despliegues heterogéneos que van de una Raspberry Pi 5 a una estación de trabajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Text-JEPA (transformer de 12 capas) con proyección Stiefel; ViT 16x16 para audio (128-bin log-mel) y series temporales (RevIN); puentes Procrustes ortogonales `.cjep` |
| Parámetros totales | 33M (texto, 12L x 384d) y 109M (texto, 12L x 768d); audio y time-series no disponibles en detalle; repo total ~212 MiB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (Separated Q8_0, alineación de 64 bytes); pesos F32 de referencia para paridad |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (Q8_0) y `.cjep` (puentes Stiefel) |

## Arquitectura y entrenamiento

Los codificadores de texto son transformers de 12 capas en dos escalas (384d y 768d) entrenados con el objetivo JEPA (Joint Embedding Predictive Architecture) en su variante LeJEPA. La regularización SIGReg impone una distribución isotrópica gaussiana sobre los embeddings mediante la función característica de Epps–Pulley evaluada en 17 puntos, lo que evita el colapso representacional sin necesidad de pares negativos. Sobre los embeddings centrados en cono se aplica una rotación Stiefel ortogonal de forma cerrada (Procrustes ortogonal, $Q^\top Q = I_d$), plegada directamente en los pesos `encoder.out_proj.{weight,bias}` del modelo de 33M. El modelo de 109M incorpora una rotación PCA espectral de tipo Matryoshka que concentra el 99,07% de la varianza total de 768d en las coordenadas 0..384.

El corpus de entrenamiento comprende 144.802 tuplas multi-vista Good-View: 5.303 pares AST de Rust `(doc-contract <-> signature+body)` de licencia permisiva y 118.287 escenas COCO 2017 con 5 captions cada una. La evaluación se realizó sobre 5.000 fotos de COCO `val2017`, 2.000 grabaciones `.wav` de ESC-50 a 16 kHz y 12.000 trayectorias de telemetría somática RevIN. El entrenamiento se ejecutó en 2x NVIDIA GeForce RTX 5090 (`sm_120`). No se especifica el número total de tokens ni si hubo fases de RLHF o DPO (no aplica a un encoder). La innovación destacable es el "zero-bridge": la rotación Stiefel plegada en `out_proj` permite recuperación directa entre el modelo de 33M en 384d y la rebanada 0..384 del modelo de 109M sin matriz de puente en tiempo de ejecución.

## Capacidades

- Extracción de embeddings de texto en inglés (384d y 768d, con rebanada Matryoshka 384d de alta fidelidad espectral).
- Extracción de embeddings de audio a partir de `.wav` de 16 kHz (log-mel de 128 bins, ViT 16x16).
- Extracción de embeddings de series temporales multivariantes con normalización RevIN.
- Recuperación cruzada entre modalidades mediante 17 puentes Procrustes ortogonales `.cjep`: CLIP 1536d/512d a texto, audio JEPA 512d a texto, telemetría 256d a texto, y entre niveles de texto (33M <-> 109M, 33M/109M <-> BAAI/bge-small-en-v1.5).
- Inferencia nativa en Rust con `mmap` y cuatro niveles SIMD: AVX512_VNNI (`VPDPBUSD`), AVX2+FMA, ARM64 NEON y escalar.
- Aceleración GPU mediante CubeCL: Vulkan para GPUs UMA y CUDA para NVIDIA discretas y unificadas.
- Integración con MCP (Model Context Protocol) según las etiquetas del repositorio.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Búsqueda semántica de código Rust: indexar pares `(doc-contract, signature+body)` con el encoder de 33M o 109M y recuperar implementaciones a partir de descripciones en lenguaje natural, aprovechando que el entrenamiento incluyó 5.303 pares AST reales.
- Recuperación texto-imagen sin reentrenamiento: proyectar embeddings CLIP de 1536d al espacio Platonic de 109M mediante `Q_vis_clip_1536_to_platonic_109m_768.cjep` y consultar un índice de texto con el encoder de texto, con 50,1% R@1 y 81,1% R@5 en COCO val2017 a 1.000 vías.
- Memoria acústica para agentes: codificar grabaciones de 16 kHz con `audio-jepa-v1` y alinearlas al espacio de texto con `Q_aud_jepa_512_*` para recuperación de eventos sonoros (ESC-50) desde consultas textuales.
- Monitorización de telemetría industrial: codificar trayectorias multivariantes con `mts-jepa-v1` (RevIN) y usar `Q_soma_jepa_256_*` para buscar patrones anómalos descritos en lenguaje natural.
- Despliegue en borde con sincronización de índice: ejecutar el modelo de 33M en Raspberry Pi 5 (ARM64 NEON) y el de 109M en estación de trabajo, con recuperación cruzada directa del 97,0% R@1 a 200 vías sin puente en tiempo de ejecución.
- Servicio de embeddings sin stack Python: integrar `cerebro-infer` en un binario Rust con `mmap` sobre `~/.cache/cerebro-models/` para eliminar ONNX Runtime y PyTorch del camino de inferencia en producción.
- Enrutamiento multimodal en agentes MCP: usar los puentes `.cjep` para llevar consultas de audio, imagen y telemetría a un único espacio de 384d compatible con `bge-small-en-v1.5`, simplificando la lógica de recuperación.

## Benchmarks y rendimiento

| Modelo / puente | Benchmark | Resultado | Ortogonalidad / paridad |
|---|---|---|---|
| `cerebro-platonic-text-109m` (rebanada 0..384) | Retención de varianza espectral (144,8k tuplas) | 99,07% de varianza | 0,999997 CUDA RTX 5090 vs. CPU SIMD |
| `Q_tier_384_to_768.cjep` (33M -> 109M) | Recuperación cruzada retenida a 1.000 vías | 99,6% R@1 / 100,0% R@5 | cos = 0,99995; sigma = 0,0095; $\|Q^\top Q - I\|_F = 6,8 \times 10^{-7}$ |
| Zero-Bridge 33M <-> 109M[0..384] | Similitud coseno directa a 200 vías (Q8_0 plegado) | 97,0% R@1 / 100,0% R@5 | Paridad Q8_0 vs. F32 de 0,999862 |
| `Q_vis_clip_1536_to_platonic_109m_768.cjep` | COCO val2017 (5.000 fotos, 1.000 vías) | 50,1% R@1 / 81,1% R@5 | +7,6% R@1 sobre `bge-small` (42,5%) |
| `Q_vis_clip_1536_to_platonic_33m_384.cjep` | COCO val2017 (5.000 fotos, 1.000 vías) | 49,3% R@1 / 79,4% R@5 | heldout_cos = 0,87497; sigma = 0,55337 |
| `audio-jepa-v1` + `Q_aud_jepa_512_*` | ESC-50 (2.000 grabaciones) | No disponible (dato truncado en la model card) | No disponible |

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 del paquete completo ocupan ~212 MiB; el modelo de texto de 33M pesa 45,9 MiB y el de 109M, 137,7 MiB. La inferencia cabe en cualquier GPU con más de 1 GB de VRAM libre.
- GPU recomendadas: NVIDIA RTX 5090 (`sm_120`, CUDA 13.5) verificada con paridad cos = 0,999917..1,000000; AMD Radeon 840M UMA vía Vulkan con `llvmpipe` como salvaguarda y paridad bit-exacta (cos = 1,000000).
- GPU de consumo: sí cabe en cualquier GPU consumer moderna; el modelo de 33M funciona incluso en CPU pura.
- CPU: AVX512_VNNI, AVX2+FMA, ARM64 NEON (Raspberry Pi 5 validado) y fallback escalar.
- Opciones de despliegue: `cerebro-infer` (crates Rust) con `mmap`; `--features vulkan` para GPUs UMA; `--features cuda` para NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.q8.safetensors` y `.cjep` es propio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cerebro-platonic-text-33m` | 33M (12L x 384d) | No disponible | 97,0% R@1 zero-bridge a 200 vías | MIT | Hugging Face |
| `cerebro-platonic-text-109m` | 109M (12L x 768d) | No disponible | 99,07% varianza en 0..384; 50,1% R@1 COCO vía puente CLIP | MIT | Hugging Face |
| `BAAI/bge-small-en-v1.5` | ~33M (384d) | 512 tokens (referencia del modelo) | 42,5% R@1 en COCO val2017 a 1.000 vías (según la model card) | MIT | Hugging Face |
| CLIP ViT-L/14 (como fuente de embeddings) | ~428M | 77 tokens | Base de los puentes `Q_vis_clip_*`; no es comparable directamente | MIT (variantes abiertas) | Hugging Face |

La comparativa directa más relevante es con `bge-small-en-v1.5`: el puente CLIP->Platonic 109M supera su R@1 en 7,6 puntos en recuperación texto-imagen, aunque se trata de tareas distintas (texto-imagen frente a texto-texto). No hay datos de benchmarks estándar (MMLU, GLUE, MTEB) para los encoders de texto.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, con fecha de creación 2026-12-25; no hay validación externa ni comunidad que respalde los resultados publicados.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- No es un modelo generativo: no sirve para chat, generación de código, razonamiento ni tool calling por sí mismo.
- Los benchmarks son de recuperación (R@1/R@5) sobre conjuntos propios y COCO; no hay resultados en MTEB, MMLU ni otras suites estándar.
- Los datos de audio y time-series en los benchmarks aparecen truncados en la model card ("E..."), por lo que no se pueden verificar sus cifras.
- La cuantización Q8_0 introduce una pérdida mínima pero medible (paridad 0,999862 frente a F32); para aplicaciones sensibles conviene validar con pesos F32.
- El formato `.cjep` y el runtime `cerebro-infer` son propios; la interoperabilidad con ecosistemas estándar (sentence-transformers, FAISS nativo, etc.) requiere conversión manual.
- Aunque la licencia es MIT, el entrenamiento usó COCO 2017 y ESC-50, cuyos términos de uso pueden imponer restricciones adicionales sobre modelos derivados en contextos comerciales.
- El soporte Vulkan está marcado como "llvmpipe-guarded"; en GPUs UMA sin esa salvaguarda puede haber problemas de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/buckmazzta/cerebro-models
- Repositorio GitHub: https://github.com/buckster123/CerebroCortex-RS
- Showcase en vivo: https://buckster123.github.io/CerebroCortex-RS/
- Referencia teórica LeJEPA / SIGReg (Balestriero & LeCun): no disponible como enlace directo en la información proporcionada
- Paper de Procrustes ortogonal / Stiefel: no disponible como enlace directo en la información proporcionada
