# amazeble/Amazeble-Qwen4-35B-A3B-GSQ-RCO-Pruned-145exp-Q4_K_S

## Resumen

Amazeble-Qwen4-35B-A3B-GSQ-RCO-Pruned-145exp-Q4_K_S es un modelo GGUF derivado de Qwen4-35B-A3B-GSQ-RCO, publicado por el usuario amazeble en Hugging Face. Se trata de una variante podada en expertos ("expert pruning") de un modelo de arquitectura mixta de expertos (MoE) denominada `qwen4exp`, que conserva 145 expertos por capa sobre los 256 originales, con capas de frontera protegidas sin podar y capas QSA con un límite máximo de poda del 10%.

El modelo está cuantizado en Q4_K_S y ocupa 15,4 GB en el repositorio, con 25.672.973.440 parámetros de pesos completos según los metadatos del Hub. La poda se realizó con los métodos de selección `msan` y `aimer` en modo `combine_score` (pesos 80%/20%), y el resultado presenta dimensiones de tensores de expertos no uniformes por capa, lo que requiere un loader con conciencia de capa que los builds estándar de llama.cpp para Qwen4Exp no soportan actualmente.

Su relevancia es limitada pero técnica: se trata de una variante experimental de investigación sobre poda de expertos en MoE, sin descargas ni likes en el momento de la ficha, sin licencia declarada y sin información sobre el modelo base más allá de la referencia a ISTA-DASLab. Es un artefacto útil para quienes estudian técnicas de pruning selectivo de expertos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4exp`), 40 bloques, con capas GDN y capas QSA recurrentes |
| Parametros totales | 25.672.973.440 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (un único archivo, `Amazeble-Qwen4-35B-A3B-GSQ-RCO-Pruned-145exp-Q4_K_S.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura `qwen4exp` con 40 bloques y 256 expertos enrutados por capa en el modelo original. La variante podada conserva 145 expertos por capa de forma global, pero con un diseño no uniforme: las capas de frontera `[0, 1, 2, 3, 37, 38, 39]` quedan totalmente excluidas de la poda (mantienen 256 expertos), las capas QSA `[7, 11, 15, 19, 23, 27, 31, 35]` tienen un límite máximo de poda del 10%, y las capas GDN intermedias usan una retención automática seleccionada por búsqueda de codo sobre la curva de soporte de score, con un valor base de 145 expertos.

La selección de expertos a eliminar combina dos métodos: `msan` (con exponente de frecuencia 0,85 y exponente de riesgo 1) y `aimer` (proyecciones gate, up y down, exponente de riesgo 1), con pesos configurados de 80%/20% respectivamente en modo `combine_score`. Se protegen los expertos de alta frecuencia (top 20% por capa) y los de bajo recuento (tokens enrutados < 10). El bloque MTP 40 se eliminó (`nextn_predict_layers=0`) y el tensor PLE permanece en el GGUF principal. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Arquitectura MoE con enrutamiento de expertos, apta para razonamiento y generación de código en la medida en que lo sea el modelo base Qwen4.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia compatible con GGUF, aunque el loader debe soportar dimensiones de expertos no uniformes por capa.

## Casos de uso

- Investigación en poda de expertos MoE: el modelo sirve como artefacto de estudio para evaluar el impacto de eliminar 111 expertos por capa en capas GDN intermedias, comparando la masa de enrutamiento retenida (mínimo 69,4%, media 82,0%, máximo 98,0%) frente al rendimiento del modelo original.
- Experimentos de cuantización y despliegue GGUF: permite probar el formato Q4_K_S en un MoE de 25,7 mil millones de parámetros y medir el efecto de la poda combinada con cuantización de 4 bits.
- Desarrollo de loaders con conciencia de capa: el archivo registra `qwen4exp.pruning.layer_keep_counts` y constituye un caso de prueba real para implementar soporte de dimensiones de expertos no uniformes en llama.cpp u otros runtimes.
- Evaluación de métodos de scoring de expertos: los JSON de keep-map y resumen permiten reproducir y comparar las selecciones de `msan` y `aimer` con distintas ponderaciones.
- Benchmarking de eficiencia de inferencia: al reducir el número de expertos por capa, el modelo es adecuado para medir latencia y throughput frente al original en el mismo hardware.
- Docencia y divulgación técnica: como ejemplo documentado de pipeline de pruning con protección de expertos de alta frecuencia y búsqueda automática de recuento de retención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_S ocupa 15,4 GB, por lo que se necesita al menos ~16 GB de VRAM para cargar los pesos completos, más overhead de contexto KV.
- GPU recomendadas: no disponible en la información; por tamaño, encajaría en GPUs de 24 GB o superiores (RTX 4090, A100, H100) con margen para contexto.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090, siempre que el loader soporte las dimensiones no uniformes de expertos.
- Opciones de despliegue: llama.cpp (requiere modificación del loader para Qwen4Exp con conciencia de capa), y potencialmente otros runtimes GGUF si implementan el mismo soporte. vLLM, Ollama y TGI no están confirmados en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazeble-Qwen4-35B-A3B-GSQ-RCO-Pruned-145exp-Q4_K_S | 25,7B (pesos) | no disponible | no disponible | no disponible | GGUF, 0 descargas |
| Qwen4-35B-A3B-GSQ-RCO (base, ISTA-DASLab) | no disponible | no disponible | no disponible | no disponible | GGUF, referenciado como fuente |
| Otros MoE podados de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa claramente comparable es el modelo fuente de ISTA-DASLab, del que este artefacto deriva mediante poda de expertos. No se dispone de datos de rendimiento ni de licencia de ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Incompatibilidad con llama.cpp estándar: el modelo tiene dimensiones de tensores de expertos no uniformes por capa y los builds actuales de llama.cpp para Qwen4Exp construyen las formas a partir de un único `n_expert`, por lo que requieren un loader con conciencia de capa.
- Calidad no medida: la retención de expertos se basa en una heurística de soporte de score (`retained_score_support_curve_knee` con fallback de punto medio), no en un óptimo de calidad medido; el propio autor lo advierte.
- Masa de enrutamiento retenida variable: en algunas capas se retiene solo el 69,4% de la masa de tokens enrutados, lo que puede degradar el comportamiento en dominios especializados.
- Eliminación del bloque MTP: `nextn_predict_layers=0`, por lo que no hay decodificación especulativa asociada.
- Sin datos de idiomas, contexto, sesgos ni alucinación: no disponibles en la información proporcionada.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de validación por la comunidad.
- Riesgo de alucinación: no evaluado; al ser una variante podada de un modelo base sin benchmarks publicados, no hay garantías de fidelidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/amazeble/Amazeble-Qwen4-35B-A3B-GSQ-RCO-Pruned-145exp-Q4_K_S
- Modelo fuente referenciado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-00001-of-00002.gguf
