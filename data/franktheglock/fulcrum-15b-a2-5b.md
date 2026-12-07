# franktheglock/Fulcrum-15B-A2.5B

## Resumen

Fulcrum-15B-A2.5B es un modelo de decisión desarrollado por el usuario franktheglock sobre el backbone MiniCPM5-15B-A2.5B de OpenBMB. A diferencia de un modelo generativo convencional, Fulcrum recibe un estado (texto o JSON) y un conjunto de preguntas tipadas, y devuelve probabilidades calibradas para cada respuesta en un único forward pass, sin generar tokens de salida. Está pensado para tareas de clasificación y enrutamiento donde se necesita una distribución de probabilidad fiable, no una cadena de texto.

El modelo combina un transformer MoE de 15.000 millones de parámetros totales con unos 2.500 millones activos por token, afinado mediante LoRA en todas las capas de atención, con una cabeza de decisión de estilo Clef de unos 109 millones de parámetros que lee los estados ocultos finales y los embeddings de salida de los tokens de cada opción. Soporta tres tipos de pregunta: sí/no, elección entre opciones nombradas y puntuación en niveles ordenados, con calibración por temperatura específica por tipo ajustada sobre datos sintéticos reservados.

Su relevancia reside en que ofrece un enfoque de "sistema uno" para decisiones estructuradas: una sola pasada, latencia baja (63-276 ms por caso según cuantización) y salidas probabilísticas calibradas, empaquetado en GGUF para ejecutarse en llama.cpp desde una GPU de 12 GB. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone MiniCPM5-15B-A2.5B) con cabeza de decisión Clef (~109M parámetros) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones por token |
| Longitud de contexto | 4K tokens por defecto (ampliable con FULCRUM_N_CTX) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en); centrado en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone) + safetensors/PyTorch (cabeza de decisión) |

## Arquitectura y entrenamiento

El backbone es un transformer con mezcla de expertos (MoE) de 15B parámetros totales y ~2,5B activos por token, sobre el que se aplicó un ajuste LoRA en las capas q/k/v/o de las 28 capas (19,3M parámetros entrenables) más una cabeza de decisión conjunta de esquema tipo Clef de ~109M parámetros. La cabeza lee los estados ocultos finales del backbone junto con los embeddings de salida de los tokens de cada opción, produciendo directamente una distribución sobre las respuestas posibles sin decodificación autoregresiva.

El entrenamiento usó 2 épocas con entropía cruzada sobre etiquetas suaves más pérdida Brier. Los datos públicos (solo con licencias permisivas) incluyen BoolQ, ARC, SNLI, GoEmotions, DBpedia-14, CommonsenseQA, HelpSteer2, Civil Comments, Banking77, CLINC150, trayectorias de SWE-agent, facturas de katanaml y correos de phishing, reformulados como preguntas de decisión tipadas. Se añadieron ~2.300 casos sintéticos de 60 flujos de trabajo empresariales, etiquetados como distribuciones de voto suave por DeepSeek V4.1 Flash (3 muestras) y parcialmente Qwen4-35B-A3B. La selección de checkpoint y la calibración usaron exclusivamente casos sintéticos reservados, nunca datos de benchmark.

## Capacidades

- Clasificación con probabilidades calibradas en un único forward pass (sin generación de tokens).
- Preguntas de tipo sí/no (`noul`) con probabilidad calibrada.
- Preguntas de elección (`choice`) entre opciones nombradas con distribución completa.
- Preguntas de puntuación (`score`) sobre niveles ordenados con valor esperado y confianza.
- Procesamiento de estados en texto libre o JSON.
- Múltiples preguntas tipadas simultáneas sobre el mismo estado.
- Enrutamiento y triaje (equipo, urgencia, categoría) en flujos de negocio.
- Ejecución en llama.cpp mediante GGUF, con API HTTP compatible con endpoints.
- Runtime Python con helper C++ nativo para streaming de estados ocultos.
- Capacidades multilingües limitadas: centrado en inglés.
- No dispone de tool calling generativo, agentes multi-paso ni visión; su función es la decisión estructurada.

## Casos de uso

- Triaje de tickets de atención al cliente: dado el texto del ticket, devuelve en una pasada la probabilidad de que sea una solicitud de reembolso, el equipo asignado y la urgencia (el ejemplo de la model card alcanza 0,96 en reembolso y 0,88 en asignación a facturación).
- Procesamiento de facturas: clasificación de documentos y campos con precisión reportada de 0,78 en el flujo de invoice processing, adecuada para pipelines de contabilidad automatizada.
- Enrutamiento de incidencias de seguridad: clasificación de alertas por severidad y tipo (0,71 de precisión en el flujo de security incidents) para priorizar la cola de respuesta.
- Moderación y clasificación de contenido: con datos de entrenamiento como Civil Comments y GoEmotions, puede puntuar toxicidad o emoción con probabilidades calibradas.
- Observabilidad de trazas de agentes: clasificación de trazas para detectar fallos o patrones (0,57 de precisión, el flujo más débil), útil como señal auxiliar en sistemas de monitorización.
- Clasificación de intenciones en asistentes conversacionales: con CLINC150 y Banking77 en el entrenamiento, permite etiquetar intenciones de usuario con distribución de probabilidad para desambiguación.
- Filtrado de correos de phishing: clasificación binaria de correos sospechosos con probabilidad calibrada, integrable en pasarelas de correo.
- Decisión de bajo coste en producción: al no generar tokens y correr en Q4_K_M sobre una GPU de 12 GB, permite clasificar miles de casos por hora en hardware de gama media.

## Benchmarks y rendimiento

Resultados en el split de test de Typed Decisions (400 casos, 2.000 decisiones), zero-shot, sin entrenamiento ni calibración sobre esos datos:

| Modelo | Accuracy | KL desde gold ↓ | Brier ↓ | ECE ↓ |
|---|---|---|---|---|
| Amos 1 medium (9B) | 0,765 | 0,151 | – | – |
| Cloudflare Clef (27B) | 0,728 | 0,191 | 0,103 | 0,025 |
| Cloudflare Clef-Flash (9B) | 0,710 | 0,209 | 0,111 | 0,016 |
| Fulcrum-15B-A2.5B (BF16, PyTorch) | 0,698 | 0,228 | 0,120 | 0,035 |
| Qwen3.8-27B base | 0,661 | 0,590 | 0,214 | 0,143 |
| LiquidAI d1-2B | 0,637 | 0,282 | – | – |
| Prior | 0,470 | 0,347 | 0,189 | 0,088 |

Desglose por tipo de pregunta: sí/no 0,78, elección 0,67, puntuación 0,65. Por flujo: facturas 0,78, atención al cliente 0,73, incidentes de seguridad 0,71, observabilidad de trazas 0,57.

Rendimiento por cuantización (latencia p50 por caso completo de 5 preguntas, RTX PRO 6000, llama.cpp en proceso):

| Fichero | Tamaño | Accuracy | KL ↓ | Latencia p50 |
|---|---|---|---|---|
| BF16 | 30,0 GB | 0,694 | 0,226 | 276 ms |
| Q8_0 | 16,0 GB | 0,696 | 0,225 | 63 ms |
| Q6_K | 12,3 GB | 0,690 | 0,220 | 70 ms |
| Q5_K_M | 10,7 GB | 0,687 | 0,219 | 65 ms |
| Q4_K_M | 9,1 GB | 0,681 | 0,243 | 64 ms |

En una RTX 3060 con Q4_K_M: 0,685 de accuracy, 327 ms por caso completo y 103 ms para un ticket corto de una sola pregunta.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~9,1 GB (cabe en 12 GB), Q5_K_M ~10,7 GB, Q6_K ~12,3 GB, Q8_0 ~16,0 GB, BF16 ~30,0 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 o A100/H100 para Q8_0 y BF16; RTX PRO 6000 para las latencias de referencia.
- Cabe en GPU de consumo: sí, con Q4_K_M en una RTX 3060 12 GB (0,685 de accuracy, 327 ms por caso).
- Opciones de despliegue: llama.cpp (build b12966 o superior con soporte MiniCPM5 MoE), runtime Python propio con helper C++ nativo (`code/native/fulcrum_hidden.cpp`) y servidor `code/serve_fulcrum.py` con endpoint `/v1/decide`. No se menciona soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 63-70 ms por caso completo en Q8_0/Q5_K_M/Q4_K_M sobre RTX PRO 6000; 103 ms para un ticket corto de una pregunta en RTX 3060. Ajustar `FULCRUM_UBATCH` a 512 en GPUs pequeñas y `FULCRUM_N_CTX` para estados de más de 4K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (Typed Decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulcrum-15B-A2.5B | 15B totales / ~2,5B activos | 4K (ampliable) | 0,698 | Apache-2.0 | GGUF + cabeza PyTorch |
| Cloudflare Clef | 27B | no disponible | 0,728 | no disponible | no disponible |
| Cloudflare Clef-Flash | 9B | no disponible | 0,710 | no disponible | no disponible |
| Amos 1 medium | 9B | no disponible | 0,765 | no disponible | no disponible |
| Qwen3.8-27B base | 27B | no disponible | 0,661 | no disponible | no disponible |
| LiquidAI d1-2B | 2B | no disponible | 0,637 | no disponible | no disponible |

Fulcrum queda por debajo de Amos 1 medium y de los modelos Clef en accuracy, pero supera a Qwen3.8-27B base y a LiquidAI d1-2B, y ofrece la ventaja de ejecutarse en GGUF sobre hardware de consumo con licencia Apache-2.0.

## Limitaciones y advertencias

- Modelo centrado en inglés; el soporte multilingüe es limitado y no se garantiza calidad fuera del inglés.
- Riesgo de calibración degradada fuera de las distribuciones de entrenamiento; la calibración se ajustó solo sobre datos sintéticos reservados.
- El flujo de observabilidad de trazas de agentes es el más débil (0,57 de accuracy), por lo que no es fiable como decisor único en ese dominio.
- La accuracy global (0,698) queda por debajo de varios competidores; no es el modelo más preciso de su categoría.
- No genera texto ni soporta tool calling generativo, agentes multi-paso, visión o audio; su uso está restringido a decisión estructurada.
- Requiere compilar un helper C++ contra una build de llama.cpp con soporte MiniCPM5 MoE (b12966 o superior), lo que añade complejidad de despliegue.
- El contexto por defecto es de 4K tokens; estados más largos requieren ajustar `FULCRUM_N_CTX` con posible impacto en memoria.
- El repositorio tiene 79,1 GB y cero descargas y likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento imponen sus propias condiciones que conviene revisar.
- No se han publicado resultados de benchmarks en la información disponible más allá de Typed Decisions; no hay datos de MMLU, HumanEval ni GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/franktheglock/Fulcrum-15B-A2.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de evaluación Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
