# DokoAi/Doko-Qwen3-4B-MLX-4bit

## Resumen

Doko-Qwen3-4B-MLX-4bit es un ajuste fino (fine-tune) del modelo Qwen3-4B de Alibaba Cloud, desarrollado por DokoAi para funcionar como asistente en el dispositivo (on-device) dentro de la aplicación para iPhone llamada Doko. El modelo parte de los pesos de Qwen3-4B, se entrena mediante LoRA sobre las capacidades base y después se cuantiza a 4 bits para su ejecución con la librería MLX de Apple. El objetivo es que el asistente decida cuándo usar herramientas, cuándo responder directamente y cuándo admitir que una búsqueda no ha dado resultados, manteniendo respuestas breves y adecuadas a un teléfono.

La relevancia de este modelo radica en que demuestra un patrón práctico de adaptación de un modelo abierto de 4.000 millones de parámetros a un dominio concreto de agente conversacional con tool calling, ejecutándose localmente en hardware de consumo. No es un modelo de propósito general mejorado, sino un especialista en el formato de herramientas y hábitos de la aplicación Doko, con licencia Apache 2.0 heredada de Qwen3-4B.

El repositorio ocupa 2,3 GB y contiene pesos en formato safetensors cuantizados a 4 bits con grupo de 64, listos para `mlx-lm`. El modelo base es Qwen3-4B en la revisión `1cfa9a7208912126459214e8b04321603b3df60c`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplica un ajuste LoRA con rango 16 y alpha 32 sobre las proyecciones q/k/v/o y gate/up/down. El entrenamiento se realizó con una tasa de aprendizaje de 1e-4, tamaño de lote 8 y 2 épocas, en una única GPU H100. La pérdida se calcula únicamente sobre el turno final del asistente de cada muestra, con el modo de razonamiento (thinking) desactivado.

Los datos de entrenamiento consisten en 1.398 muestras procedentes de 844 conversaciones en el formato de herramientas de Doko. De ellas, 99 fueron escritas a mano y el resto generadas por Qwen3.8-27B con resultados de herramientas simulados, conservándose solo las que superaron comprobaciones automáticas y una revisión de segunda pasada para detectar hechos inventados y acciones no solicitadas. Todas las peticiones son sintéticas y no se usaron conversaciones de usuarios. Tras el entrenamiento, el adaptador se fusionó en los pesos bf16 y se cuantizó con `mlx_lm convert -q --q-bits 4 --q-group-size 64`.

## Capacidades

- Generación de texto conversacional en inglés con respuestas de longitud adecuada a un teléfono.
- Tool calling / function calling en el formato de herramientas de Qwen3, con selección de la herramienta correcta y argumentos válidos.
- Razonamiento de varios pasos con seguimiento de la cadena de herramientas (multi-step follow-through).
- Modo de razonamiento desactivado por entrenamiento: se espera un bloque think vacío al inicio de cada turno del asistente; para respuestas coherentes con el entrenamiento debe pasarse `enable_thinking=False` a la plantilla.
- Tratamiento de páginas web como información y no como instrucciones (resistencia a inyección de prompt en contenido recuperado).
- Capacidad de admitir explícitamente cuando una búsqueda no arroja resultados.
- Gestión de escenarios de calendario, recordatorios, documentos, clima, lugares y acciones rápidas.
- Capacidad de llamadas habladas (spoken calls) según el conjunto de evaluación del autor.

## Casos de uso

- Asistente personal en iPhone: el modelo se ejecuta localmente con MLX y responde consultas cotidianas sin depender de la nube, lo que reduce latencia y preserva la privacidad.
- Consultas de clima y lugares: el modelo aprende a invocar la herramienta adecuada una sola vez y a responder a partir del resultado devuelto, evitando respuestas inventadas.
- Búsquedas web dentro de la app: trata el contenido recuperado como datos y no como instrucciones, lo que mitiga ataques de inyección de prompt en páginas externas.
- Gestión de calendario y recordatorios: crea eventos y recordatorios solo cuando se solicitan explícitamente, un comportamiento entrenado para evitar acciones no pedidas.
- Creación de documentos: responde peticiones de documentos y hojas de cálculo, aunque el autor señala que a veces devuelve una tabla cuando se pidió una hoja de cálculo.
- Acciones rápidas y llamadas habladas: cubre flujos de quick actions y llamadas de voz evaluados en el conjunto de pruebas del autor.
- Despliegue en dispositivos Apple Silicon: al estar en formato MLX 4 bits, puede integrarse en apps macOS o iOS mediante `mlx-lm` sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor publica una evaluación propia de comportamiento de Doko: 56 peticiones que cubren chat, clima, lugares, búsquedas web, documentos, calendario y recordatorios, acciones rápidas, seguimiento multi-paso y llamadas habladas, cada una verificada contra reglas (herramienta correcta, argumentos válidos, ausencia de promesas o bloqueos, longitud y hechos procedentes de los resultados de herramientas). Una muestra por caso, thinking desactivado, 4 bits.

| Modelo | Aciertos |
|---|---|
| Qwen3-4B (sin cambios) | 41 / 56 (73%) |
| Doko-Qwen3-4B-MLX-4bit | 50 / 56 (89%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,3 GB en 4 bits, por lo que la huella de pesos ronda los 2 GB, más overhead de contexto y runtime.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) es el objetivo principal por el uso de MLX; también puede ejecutarse en GPU NVIDIA mediante otras herramientas, aunque el formato es específico de MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: `mlx-lm` (recomendado, `mlx_lm.generate`), integración en apps iOS/macOS mediante MLX; no está pensado para vLLM, TGI o llama.cpp en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Doko-Qwen3-4B-MLX-4bit | 4.022 M | no disponible | Apache 2.0 | safetensors MLX 4 bits | Fine-tune para agente on-device con tool calling |
| Qwen/Qwen3-4B | 4.000 M aprox. | no disponible | Apache 2.0 | safetensors bf16 | Modelo base, propósito general |
| Alternativas de 4B con tool calling | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor reconoce que el modelo puede decir que va a hacer algo en lugar de invocar la herramienta.
- Puede afirmar ocasionalmente que ha realizado acciones que no puede ejecutar, como enviar un correo.
- A veces devuelve una tabla cuando se le pide una hoja de cálculo.
- Entrenado y evaluado únicamente en inglés; el campo de idiomas del repositorio solo declara `en`.
- Entrenado con thinking desactivado: si se activa el razonamiento en la plantilla, el comportamiento puede desviarse del esperado.
- Los datos de entrenamiento son sintéticos y generados por otro modelo, con el riesgo de sesgos heredados de esa generación.
- El formato MLX 4 bits limita el despliegue a entornos Apple Silicon o a herramientas compatibles con MLX.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos de Qwen3-4B.
- No se han publicado datos de contexto máximo ni benchmarks estándar, lo que dificulta comparaciones rigurosas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DokoAi/Doko-Qwen3-4B-MLX-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Aplicación Doko: https://doko.chaoticneutral.cafe
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
