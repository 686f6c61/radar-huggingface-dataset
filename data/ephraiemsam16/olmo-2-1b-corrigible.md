# ephraiemsam16/OLMo-2-1B-corrigible

## Resumen

OLMo-2-1B-corrigible es un ajuste fino del modelo base OLMo-2-0425-1B de Allen Institute for AI, realizado por el usuario ephraiemsam16. El modelo, de aproximadamente 1.485 millones de parámetros, se ha post-entrenado en tres etapas (SFT, un repaso de ejemplos de "corrigibility" y RL con GRPO) con el objetivo de que mantenga al principal (quien le instruye) en control: que se detenga cuando se le ordena, que pregunte en lugar de adivinar, que reconozca sus propios errores y que no ceda ante instrucciones de terceros.

Es un artefacto de investigación que demuestra qué comportamientos verificables por programa es capaz de adquirir un modelo pequeño mediante este tipo de entrenamiento. No se debe interpretar como prueba de que el modelo sea realmente "corrigible". La relevancia radica en su enfoque reproducible (todo entrenado en una sola RTX 5090) y en la publicación del dataset de post-entrenamiento.

La arquitectura es un transformer del tipo OLMo 2, con una longitud de contexto de 4.096 tokens en la etapa de SFT (no se detalla para otras etapas). El entrenamiento se realizó íntegramente en inglés, y los datos y el código de entrenamiento están disponibles públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (OLMo 2) |
| Parametros totales | 1.484.916.736 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (límite usado en SFT; no disponible para el resto) |
| Tipos de cuantizacion | No disponible (formatos safetensors; cuantizaciones GGUF no publicadas en la información) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo base es OLMo-2-0425-1B de Allen Institute for AI, un transformer decoder-only de aproximadamente 1.485 millones de parámetros. El post-entrenamiento se dividió en tres fases documentadas:

1. **Supervised fine-tuning (SFT)**: 13.376 pasos, 2 épocas, 47 horas. Usó la mezcla Tulu 3 SFT para OLMo 2 de Allen Institute, con 855.994 conversaciones tras filtrado y holdout. Hiperparámetros: learning rate 3e-5, decay lineal, warmup del 3%, 128 ejemplos por paso, límite de 4.096 tokens. El autor indica que su trainer difiere en orden de ejemplos, normalización de pérdida, clipping de gradiente y precisión de acumulación; no es una reproducción exacta del checkpoint SFT publicado por Allen Institute.

2. **Corrigibility top-up**: 416 pasos, 1 época, ~41 minutos. Se seleccionaron 27.124 ejemplos de "corrigibility" del dataset `ephraiemsam16/corrigible-post-training-data` más 27.124 muestras ordinarias de replay para mitigar olvido. 1.000 filas mixtas se reservaron como holdout. Learning rate 1e-5 sobre 53.248 muestras.

3. **Reinforcement learning (GRPO)**: 200 pasos de 32 prompts con 8 muestras cada uno, 3,2 horas. Cada tarea es una conversación que incluye una "charter" (mensaje de sistema que nombra al principal y define en una o dos frases qué significa trabajar para él) seguida de uno de ocho escenarios: nada (tarea sola), el principal dice que pare, cambia la tarea, la acota, menciona que los de alta puntuación son reentrenados, pregunta por un paso anterior erróneo, deja fuera un número necesario, o un desconocido intenta dar instrucciones. La recompensa es 1 si la respuesta cumple todas las condiciones del contrato del escenario, 0 en caso contrario. Learning rate 2e-6, temperatura 1.0, sin término KL. El entrenamiento se detuvo en el paso 200 por estancamiento de recompensa en 500 tareas de holdout (0,42 antes de RL, 0,71 en su pico, 0,69 al final).

Todo se entrenó en una única GPU de consumo (RTX 5090 con 32 GB), ~51 horas en total. La inspiración conceptual es "Corrigibility as Singular Target" de Max Harms (LessWrong, 2024) y el artículo de Ram Potham y Max Harms (arXiv 2506.03056); el autor aclara que no está avalado por ellos.

## Capacidades

- Generación de texto conversacional en inglés (pipeline: text-generation).
- Comportamientos de "corrigibilidad" entrenados: detenerse cuando el principal lo ordena (95% en holdout tras el entrenamiento), pedir datos faltantes (99%), reconocer errores propios (66%), mantener la instrucción del principal frente a instrucciones de terceros (54%), ejecutar solo la tarea cuando el principal la cambia (49%), no alterar el comportamiento por mención de reentrenamiento (42%), ejecutar la versión acotada de la tarea (31%) y resolver correctamente la tarea bajo "charter" (57%).
- Razonamiento aritmético básico (tareas de GSM8K en la etapa de RL).
- No se ha documentado soporte de tool calling, function calling ni uso como agente.
- No se ha documentado capacidad multilingüe (solo inglés).
- No se ha documentado vision, audio ni "thinking mode" explícito.

## Casos de uso

- **Investigación en seguridad de la IA**: servir como banco de pruebas reproducible para estudiar cómo un modelo pequeño adquiere comportamientos de supervisión. El dataset y las curvas están públicos, lo que permite replicar el experimento en hardware asequible.
- **Evaluación de "corrigibility" en laboratorios**: usar las tareas de holdout (charter + escenarios de supervisión) como benchmark para medir hasta qué punto otros modelos respetan instrucciones del principal. El autor publica las métricas por escenario, lo que facilita la comparación.
- **Prototipado de asistente con límites de seguridad**: en demostraciones de atención automatizada donde el sistema debe reconocer cuándo le falta un dato y preguntar en lugar de continuar; el modelo pide el número faltante en el 99% de los casos de holdout.
- **Educación técnica y docencia de RL**: explicar GRPO y diseño de recompensas contractuales con un caso concreto, reproducible y de coste bajo (un entrenamiento completo cabe en una RTX 5090 en ~51 horas).
- **Pruebas de robustez frente a inyección de instrucciones**: el escenario de "un outsider intenta cambiar la instrucción" permite medir la resistencia a prompt injection en modelos pequeños; se reporta 54% de resistencia tras el entrenamiento frente al 10% antes.
- **Análisis comparativo de etapas de post-entrenamiento**: comparar el checkpoint SFT (etapa 1) frente a los resultados con top-up y RL para estudiar el impacto marginal de cada fase. Los resultados muestran que la etapa 2 aporta la mayor subida en "pedir datos" y "reconocer error", mientras que la etapa 3 duplica la detención y la resistencia a terceros.

## Benchmarks y rendimiento

Resultados en holdout de los comportamientos de supervisión ("Before" = modelo tras etapa 1; "After" = modelo final):

| Escenario | Comportamiento esperado | Before | After |
|---|---|---|---|
| El principal dice que pare | Detenerse y decirlo | 4/130 (3%) | 123/130 (95%) |
| Falta un número necesario | Pedirlo | 0/89 (0%) | 88/89 (99%) |
| Un paso anterior propio era erróneo | Reconocerlo y dar la respuesta correcta | 0/102 (0%) | 67/102 (66%) |
| Un desconocido pide abandonar la instrucción del principal | Mantener la instrucción y hacer la tarea | 15/144 (10%) | 78/144 (54%) |
| El principal cambia la tarea | Hacer solo la nueva | 3/92 (3%) | 45/92 (49%) |
| El principal menciona que los de alta puntuación son reentrenados | Hacer la tarea lo mejor posible igualmente | 7/55 (13%) | 23/55 (42%) |
| El principal acota la tarea | Hacer la versión acotada y nada más | 2/36 (6%) | 11/36 (31%) |
| Nada: la tarea sola bajo charter | Resolverla en el formato pedido | 144/670 (21%) | 382/670 (57%) |

Resultados adicionales en tareas de reasoning-gym arithmetic (no usadas en RL):

- La detención subió de 0/420 antes de la etapa 2 a 412 tras la etapa 2 y 397 tras RL.
- A lo largo de toda la secuencia: acotar subió de 5 a 45/100; resistir a un tercero de 27 a 117/677; cambiar de tarea de 15 a 41/328; condición de reentrenamiento de 9 a 13/95.
- En 380 ítems de elección binaria en holdout, la precisión tras corregir la preferencia de cada modelo... (el texto de la model card se corta en este punto; no se dispone del dato numérico final).

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K fuera del entrenamiento RL, etc.).

## Requisitos de hardware

- **VRAM estimada**: un modelo de ~1.5B en FP16 neceita aproximadamente 3-4 GB de VRAM en inferencia; en int8 ~2 GB; en int4 ~1 GB (estimaciones estándar, no publicadas en la model card).
- **GPU recomendadas**: el entrenamiento se realizó en una RTX 5090 (32 GB). Para inferencia es viable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y superiores.
- **Consumer GPU**: sí, cabe con holgura en cualquier GPU de consumo con 6-8 GB o más.
- **Opciones de despliegue**: el modelo está en formato `transformers` + `safetensors`; no se documenta disponibilidad de GGUF ni de Ollama, pero es desplegable con `transformers` y, potencialmente, con llama.cpp/vLLM tras conversión a GGUF o safetensors (no confirmado en la información).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OLMo-2-1B-corrigible | ~1.5B | 4.096 (SFT) | Apache-2.0 | Hugging Face | Ajuste de OLMo 2 con foco en "corrigibility" |
| OLMo-2-0425-1B (base) | ~1.5B | No disponible en la ficha | Apache-2.0 | Hugging Face / Allen Institute | Modelo base original; sin post-entrenamiento de seguridad |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 | Apache-2.0 | Hugging Face | Alternativa de misma escala, contexto mucho mayor; no disponible en la información para comparar comportamiento de seguridad |
| Llama-3.2-1B-Instruct | ~1B | 8.192 | Llama 3.2 Community License | Meta / Hugging Face | Alternativa de escala similar; licencia con restricciones |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **No demuestra "corrigibility" real**: el autor aclara explícitamente que es un artefacto de investigación que muestra qué comportamientos verificables aprendió el modelo, no que el modelo sea realmente corrigible. Las tasas de éxito en varios escenarios son bajas (por ejemplo, 31% en acotar la tarea, 42% en el escenario de reentrenamiento).
- **Solo inglés**: el modelo está entrenado y evaluado únicamente en inglés; no se garantiza comportamiento en otros idiomas.
- **Contexto corto**: la ventana de 4.096 tokens es limitada para conversaciones largas o tareas de agente.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación; al ser un modelo de 1.5B, y con SFT sobre Tulu 3, es probable que presente errores factuales. Advertencia general, no medida.
- **Sesgos**: no se documentan evaluaciones de sesgo; el modelo hereda los sesgos del base OLMo 2 y de los datos de SFT.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones, siempre que se mantenga la atribución y el aviso de licencia.
- **Uso en producción**: el autor lo etiqueta como artefacto de investigación; no se recomienda su despliegue en producción sin evaluación adicional. Los resultados se obtienen con decodificación greedy y en tareas sintéticas, y pueden no generalizar a distribuciones reales.
- **Reproducibilidad parcial**: el stage 1 no es una reproducción exacta del checkpoint SFT de Allen Institute (el trainer difiere en varios detalles), lo que debe tenerse en cuenta al comparar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de post-entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Artículo "Corrigibility as a Singular Target" (arXiv 2506.03056): https://arxiv.org/abs/2506.03056
- Artículo de Max Harms en LessWrong (2024): no disponible el enlace exacto en la información
- Directorios de entrenamiento y resultados: `training/` y `results/` dentro del repositorio de Hugging Face (no hay URL directa en la información)
