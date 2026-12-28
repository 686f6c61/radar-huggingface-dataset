# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen
SakThai Context 0.5B Tools SFT (v4) es un adaptador LoRA para la llamada de funciones (*tool calling*) y *function calling*, desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Está orientado a agentes ligeros que operan en tailandés e inglés y que necesitan seleccionar herramientas y construir argumentos válidos dentro de un presupuesto de memoria muy reducido (registro de 0,1 GB en Hugging Face).

El modelo se entrenó con SFT y TRL sobre el conjunto de datos privado Nanthasit/sakthai-combined-v13, empleando LoRA con rsLoRA, rango 16 y alpha 32, con `completion_only_loss=True` durante 2 épocas. La familia SakThai publica puntuaciones sobre su propio benchmark (sakthai-bench-v2) y sobre BFCL v3 Non-Live AST.

Un dato relevante es que la model card marca explícitamente esta versión como **deprecada**: el autor recomienda sustituirla por sakthai-context-0.5b-tools-sft-v8 (47,6 % BFCL v3 AST) o el checkpoint fusionado sakthai-context-0.5b-merged-v8. Aun así, sigue descargándose (470 descargas registradas) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (rsLoRA, r=16, lora_alpha=32, lora_dropout=0.05, proyecciones de atención y MLP) |
| Parametros totales | 0,5B en el modelo base (los parámetros del adaptador LoRA no se detallan) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos del adaptador se distribuyen en safetensors; el modelo base Qwen2.5-0.5B-Instruct soporta cuantizaciones estándar) |
| Idiomas soportados | Tailandés (`th`) e inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe un checkpoint fusionado en bfloat16 separado |

## Arquitectura y entrenamiento
El modelo consiste en un adaptador LoRA sobre un transformer decoder-only de 0,5B parámetros (Qwen2.5-0.5B-Instruct). La configuración del adaptador es rsLoRA con rango r=16, lora_alpha=32 y lora_dropout=0,05, aplicado a todas las proyecciones de atención y de la MLP. El entrenamiento se realizó con TRL y SFT durante 2 épocas sobre el conjunto Nanthasit/sakthai-combined-v13, usando `completion_only_loss=True` y el script de renderizado `sakthai_render.py` para mantener la paridad de formato ChatML.

El número de tokens de entrenamiento, la composición detallada del dataset y la existencia de fases de RLHF o DPO no están disponibles en la información proporcionada. Sí se indica que la familia publica un conjunto de evaluación sakthai-bench-v2 (variante multiset-selection-v2, 500 filas) y que el autor dispone de una evaluación externa BFCL v3 Non-Live AST de 1.240 filas.

## Capacidades
- Generación de texto y conversación multi-turno en formato ChatML.
- Llamada de funciones (*tool calling*) y *function calling*: selección de herramientas y generación de argumentos, incluida la llamada en paralelo a varias herramientas.
- Manejo de preguntas irrelevantes sin herramientas y de preguntas que requieren herramienta cuando no hay ninguna disponible.
- Generación y razonamiento básico propios de Qwen2.5-0.5B-Instruct (código y matemáticas elementales según el modelo base, aunque no se detallan evaluaciones específicas de esta adaptación).
- Capacidades multilingües limitadas al tailandés e inglés.
- No se indica soporte de modo de razonamiento con etiquetas think, visión ni audio en la información proporcionada.

## Casos de uso
- **Agente de atención al cliente en tailandés**: el adaptador puede decidir si la consulta del usuario requiere una herramienta (por ejemplo, consultar un pedido) o responder sin llamada a función, lo que encaja con el 92,7 % de selección en el subconjunto de preguntas irrelevantes publicado por el autor.
- **Despliegue en dispositivos con recursos mínimos**: con 0,5B parámetros y un adaptador de decenas de MB, es viable en placas tipo Raspberry Pi 5 o móviles, usando la llamada a funciones para invocar API ligeras.
- **Asistente de comandos para aplicaciones internas**: integración con herramientas corporativas expuestas como esquema JSON; el modelo genera los argumentos, aunque los tiempos de respuesta del autor indican que los thresholds estrictos de calidad de argumentos son bajos (45,7 % strict/args en bench-v2).
- **Enrutador de intenciones (intent classifier) en pipelines con LLM mayor**: el modelo decide qué herramienta invocar y delega el contenido complejo a un modelo mayor, reduciendo el coste total de manos.
- **Soporte de automatización de tareas de hogar o IoT**: para instrucciones en tailandés en un asistente de domótica con API local y latencia baja.
- **Prototipado de agentes en investigación**: sirve como banco de pruebas barato para estudiar formateo ChatML, llamadas paralelas y evaluación sobre BFCL v3 Non-Live AST antes de escalar a modelos de 1,5B o 3B.
- **Asistente para recuperación documental (RAG) ligero**: en consultas cortas, el adaptador puede elegir entre distintas herramientas de búsqueda (búsqueda léxica, vectorial, base de datos), aunque la calidad de argumentos limita su uso en producción sin validación.

## Benchmarks y rendimiento
Según la model card, no se han publicado resultados de benchmarks sobre BFCL v3 para este adaptador concreto. Sí se facilitan resultados sobre el checkpoint fusionado equivalente (`sakthai-context-0.5b-merged-v4`) en sakthai-bench-v2 y la comparación interna de la familia:

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---|---|---|---|---:|
| `sakthai-context-0.5b-merged-v4` | 93,6 % | 45,7 % | 93,3 % / 30,0 % | 92,7 % / 61,3 % | 92,7 % / 100,0 % | 90,2 % (37/41) | 0 |
| `sakthai-context-0.5b-merged` (baseline) | 91,4 % | 45,7 % | 93,3 % / 38,0 % | 84,7 % / 53,3 % | 93,3 % / 100,0 % | 90,2 % (37/41) | 0 |
| `sakthai-context-0.5b-merged-v3` (superseded) | 60,8 % | 14,7 % | 39,3 % / 14,7 % | 40,7 % / 14,7 % | 89,3 % / 100,0 % | 51,2 % (21/41) | 0 |

Referencias externas publicadas por el autor para versiones posteriores del mismo escalón 0,5B: `sakthai-context-0.5b-tools-sft-v8` (47,6 % BFCL v3 AST; 84,4 % bench-v2 selection; 32,0 % strict) y `sakthai-context-0.5b-tools-sft-v10` (44,4 % BFCL v3 AST; 83,6 % selection; 31,0 % strict, rechazada en 0,5B). No se publican datos de MMLU, HumanEval ni GSM8K para este adaptador.

## Requisitos de hardware
- **VRAM estimada para inferencia**: con el modelo base en bfloat16 (≈1 GB de pesos) más el adaptador, se requieren aproximadamente 1,5-2 GB de VRAM en FP16/BF16; en cuantización de 4 bits del modelo base (no publicada, pero habitual en Qwen2.5-0.5B) puede reducirse a ≲0,8 GB.
- **GPU recomendadas**: cualquier GPU consumer con ≥2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090) es suficiente; también es viable en CPU y en Apple Silicon.
- **Cabe en GPU consumer**: sí, en todas las GPU consumer modernas; también en dispositivos con 1-2 GB de memoria.
- **Opciones de despliegue**: transformers + peft (código de carga proporcionado en la model card), vLLM, llama.cpp/GGUF (solo si se fusiona el adaptador y se convierte), Ollama. El checkpoint fusionado `sakthai-context-0.5b-merged-v4` y la familia disponen de GGUF en algunos modelos (la flagship 3B lo indica; no confirmado para v4).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BFCL v3 AST / bench-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **SakThai Context 0.5B Tools SFT v4 (este)** | 0,5B + LoRA | No disponible | No disponibles en BFCL v3; 93,6 % selection / 45,7 % strict en merged-v4 | Apache 2.0 | Adaptador LoRA; deprecado |
| SakThai Context 0.5B Tools SFT v8 | 0,5B + LoRA | No disponible | 47,6 % BFCL v3 AST; 84,4 % selection; 32,0 % strict | Apache 2.0 | Adaptador LoRA; recomendado en 0,5B |
| SakThai Context 1.5B Tools SFT v7 | 1,5B + LoRA | No disponible | 65,6 % BFCL v3 AST; 90,6 % selection | Apache 2.0 | Adaptador LoRA |
| SakThai Context 3B Merged v8.1 | 3B (pesos completos) | No disponible | 86,5 % BFCL v3 AST; 86,0 % selection | No especificada en la información proporcionada | Pesos completos y GGUF |

No se dispone de resultados publicados de este adaptador frente a Qwen2.5-0.5B-Instruct sin ajuste u otros modelos de llamada de funciones en tailandés; el autor mantiene una clasificación comparativa interna en su *leaderboard* de Hugging Face Spaces.

## Limitaciones y advertencias
- **Deprecado**: la model card lo indica explícitamente y recomienda `sakthai-context-0.5b-tools-sft-v8` como sustituto; cualquier uso nuevo debería evaluar esa versión.
- **Calidad de argumentos baja**: la puntuación *strict* en sakthai-bench-v2 es del 45,7 % en el checkpoint fusionado equivalente, y las selecciones simples con argumentos bajaron al 30,0 %.
- **Riesgo de alucinación**: en un modelo de 0,5B, la probabilidad de seleccionar herramientas inexistentes o inventar parámetros en peticiones ambiguas es alta; el 0 % de degeneración reportado no implica corrección semántica.
- **Alcance de idioma**: solo tailandés e inglés según la model card; no se garantiza calidad en otros idiomas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribución; conviene verificar la licencia de Qwen2.5-0.5B-Instruct (licencia Apache 2.0 salvo excepciones documentadas por Alibaba).
- **Contexto**: la longitud de contexto no está documentada en la información proporcionada, lo que dificulta planificar agentes con historial largo.
- **Ajuste de formato**: depende del formato ChatML y del script `sakthai_render.py`; usar plantillas distintas puede degradar la selección de herramientas.

## Enlaces
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- https://huggingface.co/Nanthasit
