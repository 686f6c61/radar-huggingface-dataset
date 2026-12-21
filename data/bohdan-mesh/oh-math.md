# bohdan-mesh/oh-math

## Resumen

oh-math es un modelo de lenguaje de 361,8 millones de parámetros desarrollado por el usuario bohdan-mesh, obtenido mediante fine-tuning de HuggingFaceTB/SmolLM2-360M-Instruct. Su propósito es muy concreto: traducir peticiones en lenguaje natural (cálculos con unidades, porcentajes, fechas, husos horarios, tarifas) a una única expresión válida del lenguaje de la calculadora fend, que el proyecto «oh» evalúa después. No resuelve el cálculo por sí mismo, sino que actúa como capa de traducción texto-a-expresión.

El modelo se entrenó sobre 59.949 ejemplos sintéticos más 26 peticiones reales del proyecto oh, durante 2 épocas con una tasa de aprendizaje de 5e-05 y batch de 32. Emplea un prompt de sistema fijo en formato ChatML que define la gramática de unidades, divisas, porcentajes, fechas y zonas horarias, y produce únicamente la expresión resultante. Su relevancia radica en que demuestra que un modelo de menos de 400 millones de parámetros puede especializarse con alta precisión (95,2 % de valores correctos en el conjunto sintético de test) en una tarea de dominio estrecho, desplegable en hardware muy modesto.

La licencia Apache 2.0 y el tamaño reducido lo hacen apto para integración en aplicaciones locales o de bajo coste, siempre que se acepte su alcance limitado: inglés, datos mayoritariamente sintéticos y peticiones cortas y convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía transformers/llama.cpp, no documentada por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-360M-Instruct, un modelo base de 360 millones de parámetros diseñado para ejecución en dispositivos de borde. El fine-tuning se realizó durante 2 épocas con tasa de aprendizaje 5e-05 y batch de 32, usando 59.949 ejemplos sintéticos generados por el mismo generador que el conjunto de test, más 26 peticiones reales recogidas del proyecto oh. El prompt de sistema y la gramática de la calculadora fend corresponden al commit 38e3afc916d6 de oh, y el entrenamiento al commit e223b33a.

La innovación técnica no está en la arquitectura, sino en la especialización: el modelo aprende a mapear peticiones en inglés a expresiones de fend con una gramática estricta (unidades separadas por espacio, conversiones con «to», divisores con unidad entre paréntesis, porcentajes como `80 * (1 + 20%)`, fechas como `@2026-03-01`, husos horarios entre corchetes como `[Tokyo]`, redondeo con «to 2 dp»). El autor indica que el proyecto oh añade una gramática de decodificación restringida, por lo que la precisión real en producción puede ser superior a la reportada en la evaluación sin gramática.

## Capacidades

- Generación de texto orientada a una única tarea: convertir una petición en lenguaje natural en una expresión de calculadora fend.
- Manejo de aritmética con unidades (longitud, tiempo, temperatura, etc.) y conversiones entre ellas.
- Cálculo de porcentajes: «X% of Y», incrementos, descuentos y expresiones como porcentaje.
- Operaciones con fechas y horas: `now`, `today`, horas `17:15`, fechas `@2026-03-01` o `@12-25`, diferencias y sumas de días.
- Conversión de husos horarios entre ciudades mediante la sintaxis `[Ciudad]`.
- Redondeo bajo petición explícita (`to 2 dp`).
- Cálculo de tarifas por hora con reglas indicadas en el prompt (jornada completa de 40 horas semanales, mes de 52/12 semanas).
- Salida restringida: el modelo devuelve solo la expresión, sin explicaciones.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Integración en la calculadora oh: el modelo actúa como front-end de lenguaje natural que traduce la petición del usuario a una expresión fend que el motor evalúa; su tamaño permite ejecutarlo localmente sin GPU dedicada.
- Aplicaciones de finanzas personales: convertir preguntas como «28 per hour part time 46 hours a week, monthly» en la expresión correspondiente para calcular ingresos mensuales con reglas de jornada ya codificadas en el prompt.
- Herramientas de conversión de unidades para desarrolladores: generar expresiones verificables de conversión (km a millas, horas a minutos) que después se evalúan con un parser fend en lugar de ejecutar código arbitrario.
- Cálculo de fechas y plazos en asistentes de productividad: traducir «today + 90 days» o «@12-25 - today to days» a expresiones evaluables para recordatorios y planificación.
- Coordinación entre husos horarios: generar expresiones como `00:00 [New York] - 00:00 [Tokyo] to hours` para herramientas de reuniones internacionales.
- Cálculo de descuentos e impuestos en puntos de venta o presupuestos: expresiones del tipo `80 * (1 - 25%)` generadas a partir de texto y auditables antes de su evaluación.
- Banco de pruebas para investigación en modelos pequeños: caso de estudio de fine-tuning de dominio estrecho con datos sintéticos sobre un modelo de 360M, útil para medir el impacto de la gramática restringida en la precisión.

## Benchmarks y rendimiento

Evaluación con decodificación greedy y sin gramática (el proyecto oh añade gramática, por lo que la precisión real puede ser mayor). `data_test` procede del mismo generador sintético que los datos de entrenamiento (cota superior); `history_test` son peticiones reales reservadas, muy pocas.

| Conjunto de test | Categoria | n | Valor correcto | Misma expresion | Valida |
|---|---|---|---|---|---|
| data_test | all | 1500 | 95.2% | 94.9% | 99.3% |
| data_test | money and percent | 84 | 98.8% | 97.6% | 100.0% |
| data_test | geometry | 23 | 91.3% | 91.3% | 100.0% |
| history_test | all | 5 | 60.0% | 60.0% | 100.0% |
| history_test | arithmetic | 3 | 100.0% | 100.0% | 100.0% |
| history_test | multi-step | 1 | 0.0% | 0.0% | 100.0% |
| history_test | money and percent | 1 | 0.0% | 0.0% | 100.0% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7-0,8 GB para los pesos (361,8M parámetros) más overhead de activaciones y KV cache; en cuantización de 8 bits ronda los 0,4 GB y en 4 bits los 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon (M1 o superior) y en CPU.
- Cabe en GPU consumer de gama baja e incluso en Raspberry Pi o móviles de gama alta con cuantización.
- Opciones de despliegue: transformers (uso documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se convierte a GGUF, y vLLM para servir en lote.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una generación de decenas de tokens por segundo en CPU y de cientos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oh-math | 361,8M | no disponible | Texto a expresion fend | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 361,8M | no disponible | Chat general en ingles | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494M | no disponible | Chat general multilingue | apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | no disponible | Chat general en ingles | apache-2.0 | Hugging Face |

oh-math es un fine-tuning especializado de SmolLM2-360M-Instruct: frente al base, gana precisión en la tarea concreta de texto-a-expresión fend a costa de perder capacidades de conversación general. Frente a Qwen2.5-0.5B-Instruct o TinyLlama-1.1B-Chat, su ventaja es la exactitud en su dominio y su menor huella de memoria; su desventaja es que no sirve como asistente general ni soporta otros idiomas. No hay datos de benchmarks comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Modelo pequeño: peticiones largas o poco habituales pueden producir expresiones incorrectas; el propio autor recomienda mostrar la expresión al usuario para que pueda comprobarla.
- Entrenado mayoritariamente en inglés y con datos sintéticos; el rendimiento en peticiones reales es mucho menor (60 % en `history_test` con solo 5 muestras) y no hay evaluación fiable con volumen suficiente.
- Riesgo de alucinación en la expresión generada: puede inventar unidades, operadores o números no presentes en la petición, aunque la gramática restringida de oh mitiga la salida inválida.
- Alcance muy limitado: no es un asistente conversacional, no soporta tool calling, ni visión, ni razonamiento multi-paso general; la única tarea es generar una expresión fend.
- Depende de un prompt de sistema largo y fijo; cambiar el prompt o la gramática degrada el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base SmolLM2 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El conjunto de entrenamiento sintético procede del mismo generador que `data_test`, por lo que las métricas de ese conjunto son una cota superior y no deben tomarse como rendimiento esperado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdan-mesh/oh-math
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del proyecto oh: no disponible en la información proporcionada (se mencionan los commits 38e3afc916d6 y e223b33a sin URL)
- Paper: no disponible
- Blog o demo: no disponible
