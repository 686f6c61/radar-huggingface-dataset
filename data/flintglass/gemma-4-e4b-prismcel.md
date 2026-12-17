# flintglass/Gemma-4-E4B-PrismCEL

## Resumen

`flintglass/Gemma-4-E4B-PrismCEL` es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`. Su propósito es especializar un modelo de 4B en la síntesis de políticas escritas en Google Common Expression Language (CEL), orientadas a control de admisión en Kubernetes, políticas IAM, filtros de Envoy y policy-as-code en general. El adaptador se entrenó mediante LoRA SFT sobre el corpus `flintglass/PrismCEL-Hard-Corpus`, con verificación de ejecución en vivo mediante `celpy` sobre 12 payloads JSON por tarea (6 visibles y 6 ocultos).

La relevancia del modelo radica en que un adaptador de bajo rango sobre un modelo pequeño de 4B alcanza, según la model card, un 87,20 % de Pass@1 en el conjunto `hard_test` (500 tareas, 6.000 evaluaciones CEL en vivo), frente al 33,40 % del modelo base sin ajustar. Es decir, el ajuste aporta +53,80 puntos porcentuales en una tarea muy específica de generación de expresiones ejecutables y verificables, con una reducción del 18,6 % en tokens medios generados. El repo ocupa 0,6 GB y se distribuye bajo licencia Apache-2.0, con una variante GGUF publicada aparte para `llama.cpp` y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (el adaptador LoRA pesa 0,6 GB; el modelo base es de 4B según su denominación) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors; existe variante GGUF publicada en `flintglass/Gemma-4-E4B-PrismCEL-GGUF` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante SFT sobre el modelo base `google/gemma-4-e4b-it`. No se especifica en la información disponible el rango, el alpha ni qué módulos lineales del transformer se adaptan. El entrenamiento se realizó sobre `flintglass/PrismCEL-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test oculto (`hard_test`), lo que suma 48.000 ejecuciones CEL en vivo según la model card.

La innovación técnica principal es el bucle de verificación por ejecución: cada tarea se evalúa con el intérprete `celpy` sobre 12 payloads JSON adversariales (6 visibles y 6 ocultos), de modo que el criterio de aceptación no es la similitud textual sino que la expresión CEL generada sea válida y se evalúe correctamente. El checkpoint se seleccionó estrictamente por validación (mejor época: 1, con un 79,00 % de Pass@1 All-12 en validación). La model card advierte de que tanto el entrenamiento como el `hard_test` fueron sintetizados por el mismo pipeline oráculo de doble modelo con `celpy`, sobre dominios de seguridad y políticas estrictamente disjuntos, y que los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus.

## Capacidades

- Generación de expresiones Google CEL ejecutables para políticas de seguridad, admisión, IAM y policy-as-code.
- Verificación implícita de corrección sintáctica y semántica: el entrenamiento penaliza expresiones que no evalúan correctamente con `celpy`.
- Generación de texto conversacional heredada del modelo base `gemma-4-e4b-it`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de políticas de admisión para Kubernetes: el modelo produce expresiones CEL para `ValidatingAdmissionPolicy` a partir de una descripción en lenguaje natural y un esquema de recurso, y su entrenamiento con payloads JSON adversariales reduce el riesgo de expresiones que fallen en tiempo de admisión.
- Filtros y autorización en Envoy: síntesis de expresiones CEL para `RBAC` y `ext_authz` a partir de reglas de negocio, aprovechando que el modelo fue ajustado específicamente sobre este dominio.
- Políticas IAM condicionales: generación de condiciones CEL para roles y permisos (por ejemplo, restricciones por etiqueta, región o atributo de identidad) que deben evaluarse de forma determinista.
- Policy-as-code en pipelines CI/CD: integración del adaptador en un paso de validación que traduce requisitos de cumplimiento a CEL y los verifica con `celpy` antes de desplegar, usando el modelo como generador y el intérprete como oráculo.
- Asistencia a desarrolladores de plataforma: autocompletado y corrección de expresiones CEL existentes en repositorios de infraestructura, con una ventana de contexto suficiente para incluir el esquema del recurso y ejemplos previos (longitud exacta no disponible).
- Evaluación comparativa de motores de políticas: uso del adaptador como generador de referencia en pruebas diferenciales entre motores CEL (Kubernetes, Envoy, IAM) para detectar discrepancias de evaluación.
- Generación de casos de prueba adversariales: a partir de una política CEL dada, pedir al modelo payloads JSON que la ejerzan en sus ramas límite, aprovechando su exposición a payloads adversariales durante el entrenamiento.

## Benchmarks y rendimiento

Resultados en `hard_test` (n = 500 tareas, 6.000 evaluaciones CEL en vivo, decodificación greedy con temperatura 0,0), según la model card:

| Modelo | All-12 Pass@1 | CEL válido | Visible 6/6 | Oculto 6/6 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismCEL` (ajustado) | 87,20 % | 99,60 % | 93,60 % | 87,80 % | 159,6 |
| `google/gemma-4-e4b-it` (base) | 33,40 % | 86,40 % | 36,40 % | 34,80 % | 196,1 |
| `Qwen3.8-27B` | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| `Gemma-4-31B-IT` | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| `DeepSeek-V3.2` | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| `GPT-OSS-120B` | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| `Qwen3.6-35B-A3B` | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 4B, la huella vendrá determinada por el modelo base y la cuantización elegida, no por el adaptador (0,6 GB en safetensors).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; existe una variante GGUF pensada para `llama.cpp` y Ollama, lo que sugiere despliegue en hardware de consumo, pero no se detallan requisitos.
- Opciones de despliegue: PEFT sobre el modelo base (biblioteca `peft`), y `llama.cpp` u Ollama mediante el repo `flintglass/Gemma-4-E4B-PrismCEL-GGUF`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismCEL` | 4B (base) + adaptador LoRA | No disponible | 87,20 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| `google/gemma-4-e4b-it` | 4B | No disponible | 33,40 % | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | 31B | No disponible | 88,80 % | No disponible en la información | Hugging Face |
| `Qwen3.6-35B-A3B` | 35B (MoE, 3B activos) | No disponible | 71,80 % | No disponible en la información | Hugging Face |
| `GPT-OSS-120B` | 120B | No disponible | 75,60 % | No disponible en la información | Hugging Face |

La comparativa se limita a la tarea CEL del corpus `hard_test`; no hay datos de benchmarks generales para contextualizar el rendimiento fuera de dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo está entrenado únicamente en inglés y sobre un corpus sintético generado por un pipeline oráculo.
- Riesgo de alucinación: el 0,40 % de expresiones CEL inválidas en `hard_test` (99,60 % válidas) indica que una fracción pequeña de salidas no evalúa correctamente; en producción conviene validar siempre con `celpy` o el motor CEL destino antes de aplicar una política.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: el adaptador se publica como Apache-2.0, pero el uso comercial está sujeto también a la licencia del modelo base `google/gemma-4-e4b-it`, que no se detalla en la información disponible y debe verificarse.
- Caveat de distribución sintética: entrenamiento y `hard_test` provienen del mismo pipeline oráculo sobre dominios disjuntos, por lo que el 87,20 % puede no transferir íntegramente a políticas CEL reales fuera de esa distribución; los baselines frontier se evaluaron zero-shot sin ajuste, lo que hace la comparación favorable al adaptador en dominio pero no implica superioridad general.
- El checkpoint se seleccionó en la época 1 por validación (79,00 % All-12), lo que sugiere un ajuste temprano y un margen limitado para mejorar con más épocas sin sobreajuste.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCEL
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCEL-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Modelo base: `google/gemma-4-e4b-it` (referenciado en la model card; sin URL explícita en la información disponible)
