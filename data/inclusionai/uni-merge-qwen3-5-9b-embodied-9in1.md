# inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1

## Resumen

Uni-Merge-Qwen3.5-9B-Embodied-9in1 es un modelo multimodal de 9.000 millones de parámetros desarrollado por inclusionAI (Ant Group) que fusiona nueve especialistas de percepción visual y embodied AI sobre la arquitectura base Qwen3.5-9B. El modelo se obtiene mediante CalibFlow, una técnica de model merging que combina ocho checkpoints en BF16 completo y un adaptador LoRA PEFT sin reentrenamiento ni incremento de coste de inferencia. El resultado es un único checkpoint de 9B con capacidades reforzadas de percepción espacial 3D, affordance, grounding visual de alta precisión y razonamiento embodied.

La relevancia del modelo radica en que demuestra que la fusión de especialistas puede superar al modelo base en todas las dimensiones evaluadas sin degradar capacidades generales: la precisión media en 18 benchmarks unificados sube del 65,90 % al 71,92 % (+6,03 pp) con una retención del 102,87 % en benchmarks generales. Destacan mejoras de +19,1 puntos en RefSpatial-Bench, +17,2 en MMSI-Bench y +12,2 en RoboSpatial-Home. Se distribuye con pesos BF16 y cuantizaciones GGUF oficiales (Q8_0, Q4_K_M, mmproj-F16) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, pipeline image-text-to-text) |
| Parametros totales | 9B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos completos), GGUF Q8_0, GGUF Q4_K_M, mmproj-F16 (proyección visual sin pérdida) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9.000 millones de parámetros con capacidad de entrada imagen-texto. Sobre esa base se fusionan nueve especialistas entrenados de forma independiente: cuatro núcleos embodied (RynnBrain1.1-9B, Wall-Brain-9B-0930, entre otros) y cinco especialistas externos de percepción (SpatialASM-Qwen3.5-9B, phyjudge-9B, Video-ORA-9B, ZoomGain-9B, Evidence-RL-9B, WeMM-Ecom-9B, VISTA-9B). Ocho de los especialistas son checkpoints BF16 completos y uno es un adaptador LoRA PEFT.

La fusión se realiza mediante CalibFlow con los parámetros `λ_gen=1.0`, `with-vision` y `exclude_text_only`, una variante de model merging calibrada que preserva la capacidad generativa general mientras integra las habilidades de percepción visual de cada especialista. No hay reentrenamiento ni sobrecoste de inferencia: el modelo resultante tiene exactamente la misma arquitectura y tamaño que el base. Los especialistas se seleccionaron mediante un cribado sistemático D1–D6 antes de la fusión, y se emplea una métrica anti-atajo (`MM-Gain = Full − Blind`) que resta la precisión con imagen ablacionada para verificar que las mejoras provienen de la percepción visual real y no de atajos lingüísticos.

## Capacidades

- Generación de texto e imagen-texto (pipeline image-text-to-text).
- Percepción espacial 3D y razonamiento espacial (RefSpatial-Bench, EmbSpatial, MMSI-Bench).
- Detección de affordance y razonamiento embodied (RoboSpatial-Home).
- Grounding visual de alta precisión 2D, incluido ScreenSpot-Pro para agentes GUI.
- Percepción de detalle en alta resolución (HR-Bench-4K) y zoom activo (ZoomBench).
- Búsqueda visual (vstar) y reducción de alucinación visual (HallusionBench).
- Razonamiento multimodal general (MMMU, MMStar, MMBench-EN).
- Seguimiento de instrucciones (IFEval) y razonamiento (BBH, ARC-Challenge).
- Multilingüe: inglés y chino, con soporte multilingüe adicional.
- Capacidad de agente GUI y percepción embodied (etiquetas del modelo: gui-agent, embodied-perception, spatial-reasoning).

## Casos de uso

- Robótica y agentes embodied: el modelo puede interpretar escenas 3D, estimar affordances y responder preguntas espaciales (RoboSpatial-Home, RefSpatial-Bench) para planificar manipulaciones y navegación en entornos físicos.
- Automatización de agentes GUI: con ScreenSpot-Pro en 49,72 puntos, puede localizar elementos de interfaz en capturas de pantalla de alta resolución y ejecutar acciones multi-paso en flujos de escritorio.
- Inspección visual de alta resolución: HR-Bench-4K (78,62) permite analizar documentos, planos o imágenes satelitales con detalle fino mediante zoom activo (ZoomBench 52,84).
- Razonamiento espacial multi-vista: MMSI-Bench (43,10, +17,2 sobre base) lo hace adecuado para tareas que requieren integrar varias perspectivas de una misma escena, como reconstrucción o verificación de objetos.
- Atención al cliente con soporte visual: el modelo acepta imagen y texto, por lo que puede atender consultas que incluyan capturas, fotos de producto o documentos, manteniendo capacidades generales de conversación (MMBench-EN 91,50).
- Verificación anti-alucinación en pipelines de visión: HallusionBench (76,34) y la métrica MM-Gain permiten usarlo como verificador visual en sistemas donde la precisión perceptual es crítica.
- Despliegue en local con cuantización: las builds GGUF Q4_K_M y Q8_0 permiten ejecutarlo en llama.cpp, Ollama o LM Studio para prototipado de agentes embodied sin infraestructura de servidor.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| CV-Bench (D1/D4 2D+3D) | 87,26 | 89,65 | +2,39 |
| BLINK (14 tareas visuales) | 62,91 | 69,23 | +6,32 |
| RoboSpatial-Home (D3 affordance) | 53,84 | 66,06 | +12,22 |
| RefSpatial-Bench (D3 referring) | 47,29 | 66,43 | +19,14 |
| MMSI-Bench (D2 multi-vista) | 25,90 | 43,10 | +17,20 |
| EmbSpatial (D1 egocéntrico 3D) | 70,50 | 81,30 | +10,80 |
| Media 6 benchmarks embodied | 57,95 | 69,30 | +11,35 |
| ScreenSpot-Pro (grounding 2D) | 41,43 | 49,72 | +8,29 |
| HR-Bench-4K (detalle alta res.) | 72,12 | 78,62 | +6,50 |
| ZoomBench (zoom activo) | 48,46 | 52,84 | +4,38 |
| vstar (búsqueda visual) | 81,15 | 85,34 | +4,19 |
| HallusionBench (alucinación visual) | 74,24 | 76,34 | +2,10 |
| MMStar | 66,80 | 69,27 | +2,47 |
| MMBench-EN | 89,90 | 91,50 | +1,60 |
| MMMU | 58,11 | 61,11 | +3,00 |
| IFEval | 82,44 | 85,03 | +2,59 |
| C-Eval | 77,19 | 79,49 | +2,30 |
| ARC-Challenge | 94,20 | 94,80 | +0,60 |
| BBH | 52,44 | 54,81 | +2,37 |
| Media general 7 benchmarks (retención) | 74,44 | 76,57 | +2,13 (102,87 %) |

Media global en 18 benchmarks unificados: 65,90 % → 71,92 % (+6,03 pp). La métrica MM-Gain (Full − Blind) sube de +32,75 a +38,40 en CV-Bench y de +25,25 a +30,51 en BLINK, y pasa de −4,90 a +11,10 en MMSI-Bench.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB de pesos (9B × 2 bytes), más overhead de activaciones y contexto.
- VRAM estimada en GGUF Q8_0: en torno a 10 GB de pesos; en Q4_K_M, en torno a 5-6 GB.
- GPU profesionales recomendadas: A100 40/80 GB, H100, L40S para BF16 con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado; en Q4_K_M puede ejecutarse en GPUs de 8-12 GB (RTX 3080/4070).
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio mediante las builds GGUF oficiales; endpoints compatibles según etiquetas del repo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el tamaño del repo (36,6 GB) incluye pesos BF16 y cuantizaciones GGUF; no debe inferirse VRAM directamente de ese dato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Percepción embodied | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-Embodied-9in1 | 9B | No disponible | Media embodied 69,30; global 71,92 | Apache 2.0 | Hugging Face, GGUF oficial |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Media embodied 57,95; global 65,90 | Apache 2.0 | Hugging Face |
| RynnBrain1.1-9B | 9B | No disponible | Especialista individual (3D, affordance) | No disponible | Hugging Face |
| SpatialASM-Qwen3.5-9B | 9B | No disponible | Especialista individual (razonamiento espacial) | No disponible | Hugging Face |

La comparativa directa con otros modelos de la misma categoría (VLM 9B con foco embodied) no está disponible en la información proporcionada; los especialistas listados son los componentes del merge y no se reportan sus métricas individuales completas.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al heredar de Qwen3.5-9B y de nueve especialistas, puede arrastrar sesgos de los datasets originales de cada componente.
- Riesgo de alucinación: HallusionBench se sitúa en 76,34, lo que indica una mejora pero no elimina el riesgo de alucinación visual; la métrica MM-Gain negativa en MMSI-Bench del base (−4,90) sugiere que el modelo puede confiar en atajos lingüísticos en tareas espaciales complejas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se centra en inglés y chino, sin garantías para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los nueve modelos base fusionados, no todas detalladas en la información disponible.
- Caveat de producción: el recuento de parámetros no está verificado y el tamaño del repo (36,6 GB) incluye múltiples formatos; el modelo no añade capacidades de tool calling ni agentes más allá de las heredadas del base.
- Al ser un merge sin reentrenamiento, las capacidades están acotadas por la intersección de los especialistas; no se reportan mejoras en razonamiento puro (BBH +2,37) ni en matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1
- GGUF (carpeta): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1/tree/main/gguf
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
