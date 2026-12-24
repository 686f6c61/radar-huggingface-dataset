# Derekshiii/PocketRUA-0.8B

## Resumen

PocketRUA-0.8B es un checkpoint compacto de tipo Robot-Use Agent (RUA) desarrollado por Derekshiii y afinado a partir de Qwen/Qwen3.5-0.8B, un modelo multimodal de 852.985.920 pesos en precisión bf16. El modelo resuelve el problema de dotar de capacidades de percepción y accionamiento robótico a un checkpoint pequeño, mediante un bucle nativo de tool-calling y el marco `rua_harness`, que combina percepción 3D con un paradigma de "code-as-action".

Su relevancia actual radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede alcanzar un 65,77 % de éxito en el benchmark LIBERO-PRO de 16 suites (780 episodios) tras un pipeline de dos fases (SFT de razonamiento-acción y RL con GRPO), entrenado con dos RTX 4090. El contexto de longitud máxima no se indica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo `Qwen3_5ForConditionalGeneration`, imagen-texto-a-texto) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se entrena con el pipeline de dos fases PocketRUA. La fase 1 (SFT de razonamiento-acción) ejecuta 2 épocas sobre el dataset `Fast-RUA-SFT-Action-Reasoning`, con el codificador visual congelado, `enable_thinking=False` y pérdida de entropía cruzada solo sobre turnos del asistente. La fase 2 (RL de invarianza de grounding con presupuesto equilibrado por suite) realiza 50 actualizaciones sobre `trial_id 0–39` con `shuffle_candidates=true`, modo de contexto `fold_receipt` a `visual_limit=14, visual_keep=12`, `suite_min_share=0.15`, KL de baja varianza con β=0.001 y LR coseno de 2.5e-6 a 5e-7.

La innovación técnica principal es la combinación de un bucle nativo de tool-calling en modo no-pensante (`append_only`, sin reordenar candidatos) con el framework `rua_harness` derivado de Fast-RUA, que aplica percepción 3D (SAM3) y un paradigma de código-como-acción. El entrenamiento completo cabe en 2 × RTX 4090 (48 GiB).

## Capacidades

- Percepción visual y razonamiento multimodal orientado a manipulación robótica.
- Generación de acciones mediante código (code-as-action) sobre el entorno `rua_harness`.
- Tool-calling nativo en bucle conversacional no-pensante (`enable_thinking=false`).
- Razonamiento multi-turno: media de 13,09 turnos y 1.358,59 tokens generados por episodio en evaluación, con 0 fallos de parseo.
- Evaluación en 16 suites del benchmark LIBERO-PRO, con tareas de intercambio de objetos, ubicación, colocación y ejecución de tareas.
- Capacidad de grounding visual invariante aprendida mediante RL con GRPO.
- Idiomas y modo thinking no documentados en la información disponible.

## Casos de uso

- Automatización de manipulación en entornos simulados LIBERO-PRO: el modelo ejecuta episodios de hasta 13+ turnos con tool-calling y 0 % de fallos de parseo, adecuado para benchmarking reproducible en 2 × RTX 4090.
- Investigación en agentes robotizados de bajo coste computacional: sirve como línea base de 0.8B parámetros para comparar técnicas de RL (GRPO) frente a modelos de varios miles de millones, con entrenamiento factible en GPUs de consumo.
- Prototipado de código-como-acción: integración en pipelines de investigación que traduzcan observaciones visuales en llamadas a habilidades robóticas concretas mediante el framework `rua_harness`.
- Evaluación estandarizada en suites LIBERO-PRO (Swap, Object, Lan, Task) con partición de trial_id disjunta entre entrenamiento y prueba, útil para validar métodos de grounding invariante.
- Componente de agente multimodal en cadenas de tool-calling de contexto corto: su modo `append_only` y su perfil no-pensante encajan en sistemas que requieren respuestas deterministas y baja latencia.
- Extensión a tareas de percepción 3D con SAM3: sirve para segmentación de objetos y planificación de interacción en escenarios de investigación robótica.

## Benchmarks y rendimiento

Evaluación zero-leakage en LIBERO-PRO 16-Suite, 780 episodios (trial_id 45–49):

| Conjunto | Éxito | Episodios |
|---|---:|---:|
| Overall | 65,77 % (513/780) | 780 |
| Swap | 60,50 % (121/200) | 200 |
| Object | 68,21 % (133/195) | 195 |
| Lan | 73,50 % (147/200) | 200 |
| Task | 60,54 % (112/185) | 185 |

Métricas adicionales por episodio: media de 1.358,59 tokens generados, 13,09 turnos y 0 fallos de parseo.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 1,71 GB de pesos (852.985.920 × 2 bytes) más activaciones y KV cache.
- Entrenamiento de referencia en 2 × RTX 4090 (48 GiB), según la model card.
- Despliegue en GPU de consumo viable (RTX 4090, y previsiblemente GPUs con 8 GB o más en cuantizaciones reducidas, aunque la cuantización no está documentada).
- Compatible con stacks de inferencia de transformers para `Qwen3_5ForConditionalGeneration`; vLLM, llama.cpp, Ollama o TGI no se han verificado en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---:|---|---|
| PocketRUA-0.8B | 852.985.920 | No disponible | 65,77 % en LIBERO-PRO (780 episodios) | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | 852.985.920 | No disponible | No disponible | No disponible |
| Alternativas RUA de mayor tamaño | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio recién creado (2026-12-24) con 0 descargas y 0 likes: aún no existe validación externa de la comunidad.
- El rendimiento de 65,77 % corresponde exclusivamente a LIBERO-PRO; no hay evidencia de generalización a entornos robóticos reales ni a otras tareas.
- Es un modelo especializado en agentes robotizados; su utilidad en tareas generales de texto o visión sin el framework `rua_harness` no está documentada.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados y sesgos no documentados.
- Requiere dependencias externas (`rua_harness`, SAM3, LIBERO-PRO) para reproducir la evaluación.
- Verificación de integridad mediante `sha256sum -c SHA256SUMS`, conveniente en producción.
- Licencia Apache-2.0 permite uso comercial, pero los modelos base y frameworks derivados pueden tener sus propios términos no detallados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Derekshiii/PocketRUA-0.8B
- Repositorio PocketRUA: https://github.com/derekshiii/PocketRUA
- Fast-RUA (paper): https://arxiv.org/abs/2612.06021
- Fast-RUA (repo): https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
