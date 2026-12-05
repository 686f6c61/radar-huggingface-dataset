# AIHeikki/brainsurged-open-jev-qwen3.5-4b

## Resumen

Brainsurged Open-Jev Qwen3.5-4B es un ajuste fino del modelo base Qwen/Qwen3.5-4B (4.326.350.848 parámetros reales según safetensors, aunque la model card cita 4.659.865.088), desarrollado por AIHeikki como parte de un estudio de ingeniería de cinco rondas sobre pesos abiertos. El objetivo es adaptar un modelo de propósito general de 4B a tareas de decisión con salida JSON restringida, empleando una combinación de LoRA sintética de rango 16, calibración de pesos sin gradiente y un stack de serving personalizado sobre llama.cpp con decodificación Jump-Forward.

La intervención técnica se divide en dos etapas: primero un entrenamiento LoRA de rango 16 sobre 1.320 ejemplos sintéticos contrafactuales (166 pasos AdamW, 27,9M de escalares de adaptador, 0,6113% del total), y después una calibración "Roof" sin gradiente que aplica resta de prior nulo (alpha_prior = 0,45) y escalado de temperatura inversa (beta_temp = 0,85). El artefacto principal es un GGUF Q4_K_M de 2,59 GiB, distribuido con licencia Apache-2.0 y compatible con Ollama y llama.cpp estándar.

Su relevancia actual radica en el enfoque de "weight-space programming" aplicado a un modelo pequeño para tareas de decisión estructurada, con verificación explícita de bucles de etiquetas think (0,0% de bucles sin cerrar en las comprobaciones de calibración). El repositorio incluye parches safetensors, fuentes de serving C++/CUDA e informes internos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); la model card menciona componentes GatedDeltaNet y conv1d en el stack de serving |
| Parametros totales | 4.326.350.848 (safetensors); la model card cita 4.659.865.088 para el base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (artefacto principal); parches safetensors para las variantes v1-v4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (parches delta LoRA/surgical) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.300 millones de parámetros. La model card menciona en el stack de serving la presencia de componentes GatedDeltaNet, conv1d y KV en la gestión híbrida de VRAM, lo que sugiere una arquitectura híbrida en el base, aunque no se detalla la composición exacta de capas. La intervención de AIHeikki se aplica sobre los pesos del base mediante dos etapas consecutivas.

La primera etapa consiste en un LoRA de rango 16 entrenado sobre 1.320 ejemplos sintéticos contrafactuales de estado/objetivo, con 2 épocas y 166 pasos AdamW, generando 27,9M de escalares de adaptador (0,6113% del total). El entrenamiento se ejecutó en 13,3 minutos sobre una NVIDIA A100-40GB en modalidad Spot, dentro de una campaña de 33,2 minutos que abarcó tanto el modelo de 0,8B como el de 4B. La segunda etapa es una calibración "Roof" sin gradiente (torch.set_grad_enabled(False)) que aplica resta de prior de esqueleto nulo (alpha_prior = 0,45), escalado de temperatura inversa (beta_temp = 0,85) y verificación de bucles de etiquetas think, con 0,0% de bucles sin cerrar en las comprobaciones. No se documenta el volumen total de tokens de entrenamiento del base ni la composición de su dataset original.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Qwen3.5-4B.
- Salida JSON estructurada y restringida mediante json_schema y response_format, orientada a tareas de decisión.
- Modo "System-1" con razonamiento desactivado (enable_thinking: false / --reasoning-budget 0) para respuestas directas en JSON.
- Modo "Micro-Blink" con presupuesto de razonamiento compacto (--reasoning-budget 128).
- Decodificación Jump-Forward con Token-Trie BPE canónico en el stack serving_v5, que restringe la generación al esquema JSON solicitado.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI de llama-server (endpoints_compatible).
- Gestión de slots de prefijo inmutables (6 slots) en el serving_v5 para reutilización de contexto.
- Capacidad de razonamiento verificada con etiquetas think y control explícito de bucles.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de atención al cliente: el modelo recibe el texto de un cliente y devuelve un JSON estricto con campos como buying_intent, urgency y team, usando json_schema con additionalProperties: false. El ejemplo de la model card ilustra este caso con una factura duplicada y amenaza de cancelación.
- Enrutamiento de tickets en sistemas de soporte: integrado en un pipeline que clasifica cada mensaje entrante en categorías cerradas (sales, support, billing, other) con temperatura 0 para reproducibilidad.
- Despacho de microrredes (Microgrid dispatch): la model card menciona casos de evaluación con referencia exacta de programación dinámica, aptos para decisiones de asignación de recursos con restricciones.
- Motores de decisión embebidos: despliegue en Ollama o llama.cpp estándar para clasificación binaria y multiclase en tiempo real sobre hardware modesto, gracias al GGUF Q4_K_M de 2,59 GiB.
- Extracción de campos estructurados en pipelines de datos: el modo System-1 con reasoning-budget 0 permite generar JSON válido sin coste de tokens de razonamiento, adecuado para procesamiento por lotes.
- Agentes con tool calling: al ser compatible con endpoints OpenAI, puede integrarse en orquestadores de agentes que requieran function calling con salidas validadas por esquema.
- Serving de baja latencia en cloud: el stack serving_v5 con Keep-Alive HTTP/1.1, TCP_NODELAY y clonación de slots de prefijo está pensado para despliegues en Cloud Run con NVIDIA L4.
- Evaluación de ajedrez (variante v5 Chessmaster): el artefacto derivado brainsurged-chessmaster-qwen3.5-4b aplica decodificación Branch-and-Bound con 80,83% en Holdout-Chessmaster-120, útil como caso de estudio de decodificación restringida en dominios de búsqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Holdout-Chessmaster-120 | 80,83% | Variante v5 (Chessmaster), decodificador Exact-Leaf Branch-and-Bound |
| Stockfish 18 local pilot | 9/34 vs 10/34 giveaways | Variante v5, comparación local |
| Cloud Run L4 rematch vs Jev 1.13.0 | 1½–½ a favor (24. Rb1#) | Variante v5, partida en vivo |
| Bucles think sin cerrar | 0,0% | Comprobaciones de calibración de la etapa Roof (v4) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a evaluaciones internas del autor y a la variante Chessmaster (v5), no al artefacto principal v4.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,59 GiB en disco; con overhead de contexto y KV cache, se estima un uso de VRAM en el rango de 3 a 4 GiB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA A100-40GB para entrenamiento (usada en el estudio); NVIDIA L4 para serving en Cloud Run (usada en las pruebas de la ronda 5); cualquier GPU consumer con al menos 4-6 GiB de VRAM para inferencia en Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores; también en configuraciones con 6-8 GiB.
- Opciones de despliegue: Ollama (ollama run hf.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b), llama.cpp estándar (llama-server con --jinja y --reasoning-budget), y el stack personalizado serving_v5 (libjev_jump.so + fast_gateway.py) con Docker.
- Latencia y throughput: no se proporcionan cifras oficiales de latencia para Ollama o llama.cpp local; las mediciones de la ronda 5 corresponden al stack serving_v5 en Cloud Run L4 y no son comparables con despliegues locales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Brainsurged Open-Jev Qwen3.5-4B | 4,33B | no disponible | Apache-2.0 | Ajuste LoRA + calibración para JSON de decisión |
| Qwen/Qwen3.5-4B (base) | 4,66B (según model card) | no disponible | Apache-2.0 | Modelo generalista de propósito general |
| Brainsurged Chessmaster Qwen3.5-4B (v5) | 4,33B (derivado) | no disponible | Apache-2.0 | Especialización en ajedrez con Branch-and-Bound |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, Qwen2.5-3B, Llama-3.2-3B o Phi-3.5-mini) en la información proporcionada. La comparación más directa es con el modelo base Qwen3.5-4B, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; al derivar de un modelo generalista, hereda los sesgos del base.
- Riesgo de alucinación: presente como en cualquier LLM; el uso de json_schema con additionalProperties: false y temperatura 0 mitiga la desviación de formato, pero no garantiza la veracidad del contenido.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; no se debe asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los evaluados.
- Los resultados de benchmarks corresponden a evaluaciones internas del autor, con posibles sesgos de selección y sin auditoría externa.
- La comprobación de contaminación se limitó a coincidencias exactas de cadena contra 214 cadenas de holdout; el propio autor advierte que no es una auditoría semántica ni de preentrenamiento.
- El stack serving_v5 (libjev_jump.so, fast_gateway.py) es código personalizado no auditado; para producción conviene usar llama.cpp estándar u Ollama.
- Las cifras de coste (0,84 USD por la ejecución A100-40GB y ~15 USD en total) corresponden a ejecuciones Spot concretas y no representan el coste de reproducción completo.
- El modelo está orientado a tareas de decisión con JSON restringido; su rendimiento en generación libre de texto no está evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante Chessmaster: https://huggingface.co/AIHeikki/brainsurged-chessmaster-qwen3.5-4b
- Parches y atestaciones: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b/tree/main/patches_and_attestations
- Fuentes de serving v5: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b/tree/main/serving_v5
- Informes internos: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b/tree/main/reports
- Evaluaciones Jevlab/Microgrid: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b/tree/main/reports/jevlab_evaluations
