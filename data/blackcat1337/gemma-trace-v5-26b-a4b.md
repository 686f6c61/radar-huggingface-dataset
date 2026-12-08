# BlackCat1337/gemma-trace-v5-26b-a4b

## Resumen

Gemma-TRACE v5 es un ajuste fino (post-entrenamiento) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario independiente BlackCat1337. El objetivo declarado es dotar al modelo base de capacidades de razonamiento espacial 3D condicionado por evidencia, revisión de creencias entre vistas (cross-view belief revision) y abstención ante oclusión, orientadas a robótica y embodied AI. Se distribuye como un checkpoint fusionado en `bfloat16` listo para usar con transformers.

El modelo conserva la arquitectura del base: un transformer multimodal de tipo Mixture of Experts con 25.805.936.206 parámetros totales y aproximadamente 4B activos (según la nomenclatura A4B del nombre), con procesamiento de imagen mediante 560 soft tokens visuales por imagen. El entrenamiento se realizó con LoRA restringido a atención sobre el modelo de lenguaje, manteniendo congelado el codificador visual, y posteriormente fusionado mediante WiSE-FT.

Es relevante para quienes trabajan en percepción robótica y razonamiento espacial, ya que propone un pipeline de evaluación reproducible y un dataset propio con verificación de calidad. Sin embargo, es un modelo recién publicado (diciembre de 2026) sin descargas ni validación externa, y su licencia Apache-2.0 permite uso comercial aunque hereda las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture of Experts (MoE), basado en Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un transformer multimodal MoE con 26B parámetros totales y ~4B activos, que procesa cada imagen como 560 soft tokens visuales. El ajuste fino se aplicó exclusivamente al modelo de lenguaje mediante LoRA de solo atención (`r=32`, `alpha=64`, sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`), entrenado durante una época completa (381 pasos, `seed=43`, `lr=1.5e-5`, 6.094 filas). El codificador visual y el proyector permanecieron congelados y verificados por hash SHA-256.

La fusión se realizó con WiSE-FT con visión congelada y `lambda=0.70`, produciendo un checkpoint standalone en `bfloat16`. Los datos de entrenamiento provienen del dataset `BlackCat1337/gemma-trace-v5-train`, que incluye escenas contrafactuales renderizadas con Blender 4.2.3 Cycles CUDA (certificadas por QA100 dual-blind con 93/100 y 94/100 de acuerdo y 0 contradicciones graves), anclas de dos vistas de BOP HomebrewedDB/LINEMOD y replay conciso filtrado contra fugas entre splits. La inspiración conceptual es el trabajo SPATIALUNCERTAIN (Zhang et al., 2026, arXiv:2605.30557v2), sin reutilización de datos ni código.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text).
- Razonamiento espacial 3D condicionado por evidencia.
- Revisión de creencias entre múltiples vistas de una misma escena.
- Abstención explícita ante oclusión (el modelo puede declarar incertidumbre en lugar de alucinar).
- Comprensión de imágenes con 560 soft tokens visuales por imagen.
- Plantilla de pensamiento vacío compatible con Gemma 4 (etiquetas think).
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Robótica de manipulación con oclusión: el modelo puede razonar sobre la posición de objetos parcialmente ocultos en escenas 3D y abstenerse cuando la evidencia visual es insuficiente, lo que reduce errores de agarre en entornos reales.
- Navegación embodied con múltiples vistas: integrado en un agente que recibe imágenes de varias cámaras, el modelo revisa sus creencias sobre la disposición espacial al acumular nuevas vistas, útil en robots móviles de interior.
- Verificación de escenas sintéticas en pipelines de simulación: dado que fue entrenado con escenas Blender Cycles, puede emplearse para validar que un render simulado es coherente con la geometría esperada antes de entrenar políticas.
- Anotación asistida de datasets de percepción: el modelo puede generar descripciones espaciales y relaciones objeto-objeto sobre pares de imágenes, reduciendo el coste de etiquetado manual en proyectos de visión.
- Evaluación de robustez ante contrafactuales: su dataset de entrenamiento incluye escenas contrafactuales, por lo que sirve para probar si un sistema de percepción mantiene coherencia al cambiar atributos de la escena.
- Investigación en calibración de incertidumbre: la capacidad de abstención ante oclusión lo hace adecuado para estudiar cómo un VLM expresa incertidumbre espacial en tareas de pregunta-respuesta visual.
- Reproducción de experimentos: el autor publica un suite de evaluación (`gemma-trace-v5-eval`) ejecutable con un comando, lo que facilita replicar resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una suite de evaluación propia (`BlackCat1337/gemma-trace-v5-eval`) reproducible con `python -m gemma_trace.eval.run_step_d_suite --mode both`, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni métricas espaciales en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 52 GB solo para pesos (25,8B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- El tamaño del repositorio es de 51,6 GB, coherente con el checkpoint en `bfloat16`.
- GPU recomendadas para `bfloat16`: A100 80GB, H100 80GB, o múltiples GPU con tensor parallelism.
- No cabe en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) en `bfloat16`; requeriría cuantización a 8 bits o 4 bits, cuyos artefactos no se distribuyen en el repo.
- Opciones de despliegue: transformers (formato nativo), potencialmente vLLM o TGI si soportan la arquitectura Gemma 4 MoE; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-TRACE v5 | 25,8B totales / ~4B activos | no disponible | Razonamiento espacial 3D y embodied AI | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | VLM generalista multimodal | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de razonamiento espacial | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en razonamiento espacial no está disponible en la información proporcionada. El principal punto de referencia es el modelo base, del que este checkpoint hereda arquitectura y licencia pero añade un ajuste específico sin evaluación pública comparativa.

## Limitaciones y advertencias

- Modelo recién publicado (8 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación externa ni reportes de la comunidad.
- No se han publicado benchmarks objetivos; las afirmaciones de mejora en razonamiento espacial provienen únicamente del autor.
- El ajuste se limita a LoRA de atención sobre el LM; el codificador visual está congelado, por lo que las capacidades perceptivas no se han modificado.
- Riesgo de alucinación inherente a los VLM; la abstención ante oclusión es una capacidad entrenada, no garantizada en todos los casos.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe tras el ajuste.
- Longitud de contexto no documentada en la información disponible.
- El uso comercial está permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base de Google y de los datasets de entrenamiento (el autor declara licencias permisivas y verificación anti-fugas).
- El dataset de entrenamiento es sintético en su mayoría (escenas Blender), lo que puede limitar la generalización a imágenes reales fuera de la distribución de BOP.
- No se distribuyen cuantizaciones GGUF ni artefactos para hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackCat1337/gemma-trace-v5-26b-a4b
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Suite de evaluación: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-eval
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de inspiración conceptual (SPATIALUNCERTAIN, Zhang et al., 2026): https://arxiv.org/abs/2605.30557
