# andyzhang232/ajev-gemma4-12b-lora5

## Resumen

AJev lora5 es un adaptador LoRA de tipo "modelo de decisión tipado" construido sobre `google/gemma-4-12B-it`. Lo desarrolla el usuario andyzhang232 y su función no es generar texto, sino devolver probabilidades calibradas para preguntas cerradas: sí/no (`noul`), elección única (`choice`, hasta 255 opciones) u ordinales (`score`). Dada una `state` (texto o JSON) y una pregunta tipada, el modelo ejecuta una pasada forward por pregunta y produce una distribución de probabilidad sobre las etiquetas de las opciones.

El adaptador tiene 131M parámetros entrenables con rango 32 y alfa 64, aplicado sobre todas las proyecciones de atención y MLP del modelo base. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0. Soporta inglés y chino, y las temperaturas de calibración por tipo de pregunta viven en `ajev_lm_config.json`.

Es relevante porque propone un paradigma distinto al de los LLM generativos: en lugar de producir texto parseable, entrega directamente una probabilidad calibrada por opción, con una sola pasada forward y reutilización de caché KV entre preguntas que comparten estado. En el Jev Decision Index 0.2.1 obtiene 52.22, por encima de Winnow-12B (50.02) y Jev-Omni (40.53), aunque por debajo de Surogate Rune 26B-A4B v3 (57.44).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 12B) con adaptador LoRA |
| Parametros totales | no disponible (base Gemma 4 12B + 131M entrenables en el adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens de estado en entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alfa | 32 / 64 |
| Librería | peft |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder Gemma 4 de 12B parámetros. Cada pregunta se convierte en un prompt de chat con una línea de instrucción fija, el estado, la pregunta, una pista de una línea sobre el tipo de pregunta y las opciones etiquetadas `A`, `B`, … (tras `Z`, códigos de dos letras de un solo token como `AB`, hasta 255 opciones). Los logits del siguiente token de las etiquetas (token desnudo y con prefijo de espacio) se combinan, se dividen por una temperatura ajustada por tipo de pregunta sobre datos held-out y se pasan por softmax. Una pasada forward por pregunta; las preguntas que comparten estado pueden reutilizar la caché KV.

El entrenamiento usó 64.819 decisiones durante una época, combinando datasets públicos de clasificación, NLI, preferencia y seguridad en inglés y chino; bev-decision (políticas largas, trampas, numéricas, contrafactuales); typed-decisions; casos de reglas de negocio generados programáticamente (reembolsos, facturas, contratos, aprobaciones, SLA, uso de herramientas, enrutado de chat, logs de seguridad, RRHH, triaje); y splits de train de benchmarks públicos relacionados con el leaderboard (HellaSwag, WinoGrande, GSM8K, MMLU auxiliary train, RAGTruth, ContractNLI, Humicroedit, NLI4CT, iSarcasm, ACOS, New Yorker, ANLI R1/R2, phishing), además de BANKING77/CLINC150 con todas las clases y datos de preferencia When2Call. Se aplicó descontaminación contra los datos de evaluación del leaderboard (coincidencia exacta de texto y oraciones compartidas de ≥60 caracteres), eliminando 508 ítems; solo se usaron splits de train.

El objetivo combina entropía cruzada sobre los logits de etiqueta (label smoothing 0,05), un término de probabilidad ordenada para preguntas `score` y un término de consistencia entre órdenes de opciones. Configuración: LoRA r 32 / α 64 sobre todas las proyecciones de atención y MLP, lr 3e-5 con decaimiento coseno, 32 decisiones por paso, estados hasta 16.384 tokens, una RTX PRO 6000 (96 GB) durante unas 13 horas. El código de entrenamiento no es público.

## Capacidades

- Clasificación tipada con probabilidad calibrada por opción: sí/no (`noul`), elección única (`choice`) y niveles ordenados (`score`).
- Respuesta en una sola pasada forward por pregunta, sin generación de texto.
- Reutilización de caché KV entre preguntas que comparten el mismo estado.
- Soporte de estados en texto libre o JSON de hasta 16K tokens.
- Calibración por tipo de pregunta mediante temperaturas ajustadas en `ajev_lm_config.json`.
- Capacidad multilingüe limitada a inglés y chino.
- Integración con vLLM como servidor con formato de cable Jev (`POST /v1/systemone`), con batching concurrente.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido generativo; es un clasificador de decisiones.

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de un ticket y metadatos (por ejemplo, `tier`), el modelo devuelve la probabilidad de cada categoría (`billing`, `delivery`, `account`) y la probabilidad de escalado a un humano, todo en una sola pasada por pregunta. El ejemplo de la model card lo ilustra con un ticket de doble cobro.
- Triaje de seguridad y logs: clasificación de eventos de seguridad en categorías predefinidas con probabilidades calibradas, útil para priorizar alertas y reducir falsos positivos.
- Cumplimiento de reglas de negocio: evaluación de reembolsos, facturas, contratos, aprobaciones y SLA contra políticas largas (hasta 16K tokens), devolviendo probabilidad de cada resultado posible.
- Moderación y clasificación de seguridad: uso de las capacidades de clasificación entrenadas con datasets de seguridad y preferencia para etiquetar contenido con confianza cuantificada.
- Enrutado de conversaciones: selección de la siguiente acción o rama en un chatbot (hasta 255 opciones) con probabilidad por opción, aprovechando la reutilización de caché KV cuando el estado es compartido.
- Evaluación de preferencias y NLI: clasificación de relaciones entre pares de textos (implicación, contradicción, neutralidad) con calibración, útil en pipelines de control de calidad de datos.
- Decisión ordinal con niveles: preguntas `score` para asignar niveles ordenados (por ejemplo, severidad o prioridad) con distribución de probabilidad sobre los niveles.

## Benchmarks y rendimiento

Resultados del Jev Decision Index 0.2.1 (suite completa, sin truncación ni poda de opciones, 150.317 peticiones puntuables, HLE incluido):

| Modelo | Base | Decision Index |
|---|---|---:|
| Jev (TypeSafe, hosted) | — | 57,91 |
| Surogate Rune 26B-A4B v3 | Gemma 4 26B | 57,44 |
| **AJev lora5 (este modelo, ejecución propia)** | **Gemma 4 12B** | **52,22** |
| reflex 27B | Qwen 27B | 52,16 |
| Winnow-12B | Gemma 4 12B | 50,02 |
| Jev-Omni | Gemma 4 12B | 40,53 |

Áreas corregidas por azar: Knowledge & Reasoning 37,6; Language Understanding 57,9; Retrieval & Classification 56,1; Tools & Automation 68,8; Arts & Human Taste 37,1. Índice bruto sin corrección: 63,24. Mejores benchmarks: GSM8K 89,4; HellaSwag 90,3; BPoMP 85,7; When2Call 83,6; New Yorker 70,4 (habilidad corregida por azar, 0 = aleatorio, 100 = perfecto). Los más débiles relativos al leaderboard: CRUXEval, VAST, API-Bank, HoVer y MMLU-Pro.

Precisión en conjuntos de test held-out (estado hasta 16K tokens, calibrado; zero-shot = mismo modelo base y prompt):

| Conjunto de test | Tamaño | Zero-shot Gemma 4 12B | AJev lora5 |
|---|---:|---:|---:|
| typed-decisions (decisiones de negocio) | 2.000 | 0,696 | **0,791** |
| JevBench público | 231 | 0,848 | **0,853** |
| Kev transfer v9 | 1.264 | 0,745 | **0,771** |
| eikos-decisions heldout (en/es/pt) | 1.190 | 0,928 | **0,931** |

Calibración (ECE): en typed-decisions baja de 0,280 (zero-shot) a 0,142; en Kev v9 de 0,204 a 0,060.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; requiere cargar el modelo base Gemma 4 12B completo para inferencia.
- VRAM estimada: no disponible en la información proporcionada; depende de la cuantización del modelo base y del tamaño de la caché KV para estados de hasta 16K tokens.
- GPU de entrenamiento: una RTX PRO 6000 (96 GB) durante unas 13 horas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el modelo base de 12B requiere comprobar la VRAM según cuantización.
- Despliegue: transformers ≥ 5.17 con PEFT, o vLLM con `LoRARequest` y el servidor `ajev.serve_vllm` (puerto configurable, batching concurrente).
- Advertencia de despliegue: cargar el adaptador como LoRA (PEFT o vLLM) o fusionarlo en memoria; un checkpoint fusionado guardado con transformers 5.17 y recargado produce salidas distintas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Decision Index | Licencia | Disponibilidad |
|---|---|---:|---|---|
| AJev lora5 | Gemma 4 12B | 52,22 | Apache 2.0 | Adaptador público en HF |
| Surogate Rune 26B-A4B v3 | Gemma 4 26B | 57,44 | no disponible | Leaderboard #1 |
| reflex 27B | Qwen 27B | 52,16 | no disponible | no disponible |
| Winnow-12B | Gemma 4 12B | 50,02 | no disponible | no disponible |
| Jev-Omni | Gemma 4 12B | 40,53 | no disponible | no disponible |

## Limitaciones y advertencias

- El tier difícil de JevBench queda en 0,703; el modelo tiene margen de mejora en tareas de razonamiento complejo.
- Rendimiento débil relativo al leaderboard en CRUXEval, VAST, API-Bank, HoVer y MMLU-Pro.
- El índice 52,22 es una ejecución propia del autor, no una reproducción del mantenedor del leaderboard.
- Idiomas limitados a inglés y chino; el conjunto eikos incluye es/pt pero no se declara soporte oficial de español.
- Es un clasificador de decisiones: no genera texto, no soporta tool calling ni razonamiento multi-paso generativo.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- El código de entrenamiento no es público, lo que limita la reproducibilidad del ajuste.
- Requiere transformers ≥ 5.17; versiones anteriores tokenizan Gemma 4 de forma distinta.
- Guardar y recargar un checkpoint fusionado produce salidas diferentes; debe usarse el adaptador como LoRA o fusionarse en memoria.
- Existen versiones más recientes del autor (lora7 con 55,06 y 26B-A4B lora1 con 57,42) que superan a este adaptador; lora5 se mantiene solo para reproducir su envío al leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andyzhang232/ajev-gemma4-12b-lora5
- Versión más reciente lora7: https://huggingface.co/andyzhang232/ajev-gemma4-12b-lora7
- Versión 26B-A4B lora1: https://huggingface.co/andyzhang232/ajev-gemma4-26b-a4b-lora1
- Código de inferencia: https://github.com/cmzy/ajev-infer
- Jev Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Kit oficial del Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
