# Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`. El modelo aplica una cirugía de atención denominada `svd_llm_v2_attention` (descomposición SVD de las capas de atención con adaptadores LoRA de recuperación) sobre 18 de las 24 capas del decodificador Qwen2, dejando 6 capas de atención cuadrática intactas como anclas. Se distribuye únicamente como delta quirúrgico de pesos en FP16 (`attention_weights.safetensors`, 94,82 MB), no como checkpoint completo.

El autor lo etiqueta explícitamente como **resultado negativo / artefacto de diagnóstico**: tras una destilación offline por capas de corta duración (120,2 s, 274 pasos en una RTX 3090 de 24 GB), la precisión en ScienceQA (subconjunto STEM con imagen, validación) cae a 38,12 % frente al 63,75 % del profesor con atención completa, una pérdida de 25,63 puntos porcentuales. La perplejidad mejora de 11,61 (pre-KD) a 3,04 (post-KD), pero sigue muy por encima del 2,45 del profesor.

Su relevancia es, por tanto, metodológica y no de despliegue: sirve como caso de estudio reproducible de modos de fallo en compresión de atención multimodal y de cómo la destilación de corta duración puede reducir perplejidad sin recuperar capacidad de razonamiento visual. No debe usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas de atención sustituidas por `SVDLLMV2Attention` (esquema `hybrid_3_1`) |
| Parametros totales | No disponible de forma explícita; el modelo base es un VLM de ~0,5B en el decodificador. El artefacto guardado contiene 498 tensores y 94,82 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`weights_format=attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirúrgico `attention_weights.safetensors`, no checkpoint completo) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas de 64 dimensiones. La cirugía `svd_llm_v2_attention` factoriza las matrices de atención en buffers explícitos U, Sigma y V^H y añade adaptadores LoRA entrenables para recuperar capacidad. Se modifican 18 de las 24 capas del decodificador (`language_model.model.layers.{i}.self_attn`) más las layernorms del decodificador; quedan congelados la torre de visión, el proyector, los MLP y embeddings del decodificador, y 6 capas de atención cuadrática ancla en los índices [3, 7, 11, 15, 19, 23].

El entrenamiento consistió en destilación offline por capas en dos etapas (120 + 154 pasos, 274 en total) durante 120,2 s en una RTX 3090 de 24 GB, con un pico de VRAM de 17.252 MB, sobre el dataset `derek-thomas/ScienceQA`. No se documenta número de tokens, composición del dataset ni uso de RLHF o DPO. El resultado es un delta de pesos de 94,82 MB (498 tensores) frente a los 1,66 GB del base en FP16, una reducción del 94,4 % (17,94x más pequeño).

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`) y respuesta conversacional con plantilla de chat.
- Respuesta a preguntas visuales de tipo STEM (el dominio de evaluación es ScienceQA).
- Formato interleaved de imagen y texto heredado de LLaVA-Interleave.
- Capacidad de razonamiento visual severamente degradada: 38,12 % de precisión en ScienceQA frente al 63,75 % del profesor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, audio, visión adicional): no disponible.

## Casos de uso

- Estudio de modos de fallo en compresión de atención: el checkpoint permite reproducir la brecha de 25,63 pp entre atención SVD factorizada y atención completa, útil para investigar por qué la perplejidad baja mientras la precisión de razonamiento visual se estanca.
- Banco de pruebas de destilación por capas: sirve para comparar configuraciones de cirugía (`hybrid_3_1`, número de capas ancla, pasos de KD) en un entorno de 24 GB de VRAM con tiempos de 45-180 s por configuración.
- Auditoría de artefactos quirúrgicos: el `surgical_manifest.json` (schema `neuralops.surgery/v2`, 498 tensores) permite validar pipelines de carga de deltas parciales sobre el modelo base.
- Docencia y divulgación sobre SVD en transformers: ejemplo concreto de factorización U/Sigma/V^H con adaptadores LoRA en un VLM pequeño.
- Validación de infraestructura NeuralOps: el paquete completo (110,03 MB) sirve para probar la librería `neuralops` y su formato de manifiesto en un caso real.
- Referencia negativa en informes de evaluación: útil como línea base de "qué no hacer" al justificar presupuestos de destilación más largos o estrategias de recuperación distintas.
- No es adecuado para atención al cliente, generación de código, agentes ni ningún escenario de producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), tarea visual-question-answering sobre ScienceQA (subconjunto STEM con imagen, split validation):

| Metrica | Profesor (full_attention) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 37,50 | 38,12 | +0,62 |
| Perplejidad | 2,45 | 11,61 | 3,04 | -8,57 |

Telemetría de entrenamiento: 274 pasos (etapa 1: 120; etapa 2: 154), 120,2 s, pico de 17.252 MB de VRAM en RTX 3090, timestamp 2026-11-11T10:38:15Z. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el delta de pesos ocupa 94,82 MB en FP16, pero requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) más la torre SigLIP congelada para funcionar.
- GPU recomendadas: el autor usó una RTX 3090 de 24 GB para la destilación con pico de 17.252 MB; para inferencia de un VLM de 0,5B, cualquier GPU consumer con 8 GB o más debería ser suficiente (estimación, no dato del autor).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores (estimación).
- Opciones de despliegue: la librería declarada es `neuralops`, con manifiesto `surgical_manifest.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` | ~0,5B (decodificador) | No disponible | 38,12 % acc / 3,04 PPL | MIT | HF (263 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B (decodificador) | No disponible | 63,75 % acc / 2,45 PPL | No disponible en la información | HF |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el propio modelo base, que supera al checkpoint en 25,63 pp de precisión y 0,59 de perplejidad. No se dispone de datos de alternativas como SmolVLM o Qwen2-VL-2B en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el checkpoint está pensado como artefacto de diagnóstico, no como modelo de despliegue.
- Degradación severa de precisión: 38,12 % frente al 63,75 % del profesor (-25,63 pp) en ScienceQA; no debe usarse en tareas que requieran razonamiento visual fiable.
- La mejora de perplejidad (11,61 → 3,04) no se traduce en recuperación de capacidad, lo que puede inducir a error si solo se monitoriza PPL.
- Solo inglés; sin soporte multilingüe documentado.
- No es un checkpoint autónomo: requiere el modelo base y la librería `neuralops` para cargar el delta.
- Riesgo de alucinación: no evaluado; previsiblemente alto dado el bajo rendimiento en razonamiento visual.
- Sesgos conocidos: no documentados; hereda los del dataset ScienceQA y del modelo base.
- Licencia MIT permite uso comercial del artefacto, pero su calidad lo desaconseja en producción.
- Sin datos de longitud de contexto, cuantizaciones soportadas ni latencia; no apto para planificación de capacidad sin medir en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
