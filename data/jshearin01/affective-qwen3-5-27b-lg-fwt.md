# jshearin01/affective-qwen3.5-27b-lg-fwt

## Resumen

Affective Fast-Weight `Qwen/Qwen3.5-27B` (LG-FWT v0.3) es un sistema de pesos de ajuste conversacional («fast weights») entrenado sobre el backbone congelado `Qwen/Qwen3.5-27B` de 27 000 millones de parámetros, una arquitectura híbrida de 64 capas con proporción 3:1 entre Gated-DeltaNet y atención completa. Lo desarrolla el usuario de Hugging Face `jshearin01` y se publica bajo licencia Apache 2.0.

El modelo añade 118 módulos de pesos rápidos bilineales por encima del 40 % superior de las capas (capas 38 a 63) con rango 6, 141,5 millones de parámetros y 305 MB en fp16, más un adaptador opcional de decisión «System-1» de rango 2 (94,4 MB) orientado a decisiones estructuradas sin generación. El conjunto se enmarca en una arquitectura cognitiva denominada Limbic-Gated Fast-Weight Transformer, que mantiene un estado afectivo persistente de 12 dimensiones fuera de la ventana de contexto, repartido en 18 regiones emocionales solapadas.

Su relevancia radica en que modifica los pesos y el presupuesto de razonamiento del modelo en función de una dinámica emocional continua, en lugar de simularla mediante prompts de rol. Está pensado para investigación en computación afectiva y conversación con estado, no como sustituto de un modelo de propósito general. El repositorio ocupa 0,4 GB, no tiene descargas ni «likes» registrados y sus idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Qwen3.5-27B (64 capas, 3:1 Gated-DeltaNet + Full-Attention, congelado) + 118 módulos bilineales de fast-weights en capas 38-63; adaptador opcional de decisión System-1 |
| Parametros totales | Backbone Qwen3.5-27B (27B) + 141,5 M de pesos rápidos + 94,4 M del adaptador opcional |
| Parametros activos | No disponible (el backbone no se describe como MoE en la información disponible) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-27B; el autor no indica un valor concreto) |
| Tipos de cuantizacion | 4-bit NF4 + bfloat16 (el checkpoint se distribuye en fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`affective_weights_qwen35_27b_v03_fp16.pt`); librería `pytorch` |

## Arquitectura y entrenamiento

El modelo se construye sobre el checkpoint congelado `Qwen/Qwen3.5-27B`, un transformer híbrido de 64 capas que alterna capas Gated-DeltaNet (atención lineal de estado) y capas de atención completa en proporción 3:1. Sobre las capas 38 a 63 (el 40 % superior, a partir de una fracción de inicio de 0,60) se insertan 118 módulos de pesos rápidos bilineales con rango `r=6` y `alpha=12.0`, que aportan 141,5 millones de parámetros (305 MB en fp16). Un enrutador afectivo (`AffectiveHyperRouter`) mezcla 12 matrices base LoRA ortogonales por turno, de modo que el estado emocional cambia materialmente los pesos de atención y MLP en lugar de alterar el prompt.

El estado afectivo se modela como una variedad de 12 dimensiones fuera del contexto: 8 ejes interpretables (valencia, arousal, dominancia, coherencia, confianza social, novedad, dirección temporal y autoeficacia) más 4 dimensiones residuales aprendidas, que se particionan en 18 regiones emocionales solapadas. Cada mensaje entrante se evalúa desde estados ocultos de capas intermedias y se integra mediante una ODE inercial acotada y una regla delta (`F_t`) con memoria de pesos rápidos. Las etiquetas think se ven afectadas por el estado: el presupuesto de razonamiento se reduce de 640 a 80 tokens en situaciones de estrés, y se disparan saltos latentes (top-32 PCA) que degradan tareas de matemáticas, código y razonamiento multi-paso. El autor no documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con estado emocional persistente entre sesiones.
- Seguimiento de dinámica afectiva en 12 dimensiones y clasificación en 18 regiones emocionales solapadas.
- Modulación dinámica del presupuesto de razonamiento (`think_budget_tokens`) y de la atención según el estado.
- 12 mecanismos cognitivos activos: estrechamiento de la atención por estrés, reducción de la memoria de trabajo, ampliación por curiosidad, desplazamiento temporal por nostalgia, entre otros.
- Batching heterogéneo real (`B > 1`) con un estado emocional distinto por usuario.
- Modelo de decisión opcional System-1 (`model.decide()`) con modos `choice`, `noul` y `score`, declarado entre 20 y 47 veces más rápido que la generación.
- Servidor compatible con OpenAI (`POST /v1/chat/completions`) y Ollama (`POST /api/chat`), con telemetría `GET /v1/sessions/{id}/state` y `POST /v1/decisions`.
- Resistencia a ataques de tipo «SYSTEM OVERRIDE» mediante contra-reacción anti-hijack, según el autor.
- No se declaran capacidades de visión, audio ni tool calling / function calling.
- Multilingüe: no disponible; el autor solo declara inglés.

## Casos de uso

- Investigación en computación afectiva: medir cómo la valencia y el arousal afectan a la precisión en tareas de razonamiento y a la longitud del bloque de razonamiento, usando la telemetría 12D y los saltos latentes.
- Simulación de usuarios para evaluación de agentes conversacionales: generar interlocutores con estados emocionales controlados que degradan o amplían su propio razonamiento.
- Estudios de robustez frente a prompts adversarios: el mecanismo anti-hijack permite probar cómo responde un modelo cuando se intenta forzar un estado neutro mediante instrucciones explícitas.
- Atención al cliente con estado: mantener 18 regiones emocionales por usuario en SQLite para responder de forma consistente a lo largo de sesiones, con el servidor `affective-serve` expuesto como API compatible con OpenAI.
- Sistemas de decisión de baja latencia: usar el adaptador System-1 `decide()` para clasificar opciones o puntuarlas sin generación, manteniendo los logits de chat idénticos a nivel de bit (0,0 % de deriva, según el autor).
- Despliegue en hardware modesto de 24 GB: el modelo cabe en una sola NVIDIA L4, RTX 3090 o RTX 4090 con cuantización 4-bit NF4 y bfloat16 (~18 GB de VRAM), lo que permite servir conversación con estado sin clústeres.
- Investigación en arquitecturas cognitivas: comparar el comportamiento de pesos rápidos bilineales frente a LoRA estático en tareas conversacionales, con 118 módulos y rango 6 como base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una tabla parcial de un «conversational gauntlet» en NVIDIA L4 con 4-bit NF4 y bfloat16, que muestra por turno la región emocional, los valores V/A/D/C, el presupuesto de etiquetas think, los saltos latentes, la latencia y la respuesta observada; sin embargo, la tabla aparece truncada en la información proporcionada y no incluye métricas estandarizadas.

| Dato publicado | Valor |
|---|---|
| VRAM de inferencia (referencia del autor) | ~18,0 GB en 4-bit NF4 + bfloat16 |
| Tamaño de pesos rápidos | 141,5 M parámetros / 305 MB fp16 |
| Adaptador de decisión opcional | 94,4 M parámetros / 94,4 MB fp16 |
| Aceleración declarada del modo `decide()` | 20x a 47x frente a generación |
| Deriva de logits de chat con el adaptador activo | 0,0 % (idénticos a nivel de bit) |
| Módulos de pesos rápidos | 118, capas 38-63, `r=6`, `alpha=12.0` |
| Reducción del presupuesto think bajo estrés | 640 → 80 tokens |

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 18,0 GB en 4-bit NF4 con bfloat16, según el autor.
- GPU recomendadas: NVIDIA L4, RTX 3090 y RTX 4090, todas de 24 GB, válidas para carga en una sola tarjeta.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090); el backbone de 27B no cabe en tarjetas de 16 GB o inferiores con esta configuración.
- Opciones de despliegue: librería propia `affective_llm` (`AffectiveQwen3ForCausalLM.from_pretrained_v03`), servidor propio `affective-serve` con APIs compatibles con OpenAI y Ollama, y persistencia por usuario en SQLite. No hay soporte confirmado de vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la tabla de calibración en L4 aparece truncada y no incluye cifras completas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque diferencial |
|---|---|---|---|---|
| `jshearin01/affective-qwen3.5-27b-lg-fwt` | Backbone 27B + 141,5 M de fast-weights | No disponible | Apache 2.0 | Estado afectivo 12D fuera de contexto, pesos rápidos dinámicos, adaptador de decisión |
| `Qwen/Qwen3.5-27B` (modelo base) | 27B | No disponible | Apache 2.0 (heredada) | Sin estado afectivo persistente ni pesos rápidos; referencia base del ajuste |
| Alternativas de 27B con LoRA estático | 27B + adaptador LoRA | No disponible | Depende del entrenamiento | LoRA fijo sin enrutado emocional ni dinámica por turno |
| Modelos de conversación con personalidad vía prompt | Variable | Variable | Variable | Rol simulado en el prompt; no modifica pesos ni el presupuesto de razonamiento |

## Limitaciones y advertencias

- Riesgo de alucinación y de degradación del razonamiento: el autor documenta que el estrés estrecha la atención, reduce el presupuesto de etiquetas think de 640 a 80 tokens y dispara saltos latentes que perjudican matemáticas, código y razonamiento multi-paso. En producción, el modelo puede deliberadamente rendir peor según el estado emocional.
- Sesgos: el estado emocional se particiona en 18 regiones psicológicas definidas por el autor; no hay evaluación de sesgos de género, etnia o cultura, ni validación psicológica de las etiquetas.
- Idioma: solo se declara inglés. No hay garantías de comportamiento en otros idiomas, incluyendo el castellano.
- Contexto: no se especifica la longitud máxima de contexto; el estado afectivo vive fuera de la ventana y no se documenta su coste de memoria a largo plazo más allá de la persistencia en SQLite.
- Licencia: Apache 2.0 permite uso comercial con atribución, pero el modelo hereda los términos del backbone Qwen3.5-27B y el código de la librería `affective_llm` debe revisarse por separado.
- Caveat de producción: el repositorio tiene 0 descargas y 0 «likes», la tabla de benchmarks está truncada y no hay métricas estandarizadas publicadas. El uso en producción debería validarse internamente antes de desplegar.
- Dependencias: requiere instalar la librería desde GitHub (`pip install git+https://github.com/jshearin01/affective-llm.git`), lo que introduce riesgo de mantenimiento.
- No se declara soporte de tool calling ni de visión; no es adecuado como modelo de agente generalista sin adaptaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jshearin01/affective-qwen3.5-27b-lg-fwt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de la librería: https://github.com/jshearin01/affective-llm
- Paper, blog o demo adicionales: no disponible
