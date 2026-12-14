# gz1010/hazard-operator-qwen3-4b-lora

## Resumen

Hazard operator es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario gz1010 para la competición de post-entrenamiento White Circle Halo (pista `ft-hf`). No es un modelo de propósito general, sino un especialista estrecho: recibe una pregunta en lenguaje natural sobre un peligro natural (huracanes, incendios, deslizamientos, vertidos) junto con un catálogo de cálculos disponibles, y emite una única llamada a herramienta seleccionando el cálculo correcto y pasando cada magnitud tal como aparece en el enunciado, con su valor y su unidad.

La idea central es trasladar toda la aritmética y la física fuera del modelo: el código convierte unidades, consulta tablas y ejecuta las ecuaciones, de modo que ningún número de la respuesta final procede del LLM. Si falta un dato imprescindible, el adaptador invoca `request_missing_information` en lugar de inventarlo. Esta separación entre razonamiento y cómputo es relevante para cualquier despliegue donde la trazabilidad numérica sea crítica.

El adaptador tiene un tamaño de repositorio de 0,3 GB, se distribuye bajo licencia Apache 2.0 y se entrenó con Halo SFT sobre un único H100. Su base, Qwen3-4B-Instruct-2507, aporta la ventana de contexto y las capacidades lingüísticas; el LoRA únicamente modifica el comportamiento de selección y parametrización de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B-Instruct-2507 |
| Parámetros totales | Adaptador LoRA de rango 64 sobre proyecciones de atención y MLP; total del modelo base no disponible en la información proporcionada |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado a las proyecciones de atención y MLP del Qwen3-4B-Instruct-2507. El entrenamiento consistió en SFT con la herramienta Halo, 2 épocas, tasa de aprendizaje 1e-4 con schedule coseno, semilla 20261211 y una sola GPU H100. El conjunto de datos combina 12.000 filas de peligros naturales generadas sintéticamente más 400 filas cuyo objetivo es que la respuesta no invoque ninguna herramienta, lo que enseña al modelo cuándo abstenerse de llamar a un cálculo.

La innovación no reside en la arquitectura sino en el diseño de la tarea: el modelo solo aprende a mapear lenguaje natural a invocaciones de herramientas con unidades explícitas, delegando conversión de unidades, tablas y física al código determinista. El dataset de evaluación se organiza en particiones `fresh` y `varied` (cálculos vistos en entrenamiento con escenarios y redacciones nuevas), `held_out` (cálculos ausentes del entrenamiento pero leídos durante el desarrollo), `sealed` (cálculos nunca vistos, evaluados una sola vez al final) y `freeform` (57 preguntas escritas a mano).

## Capacidades

- Selección de herramienta: elige el cálculo correcto entre una lista proporcionada para una pregunta sobre peligros naturales.
- Parametrización con unidades: pasa cada cantidad con el valor y la unidad tal como los enuncia la pregunta, sin convertir.
- Detección de información faltante: invoca `request_missing_information` cuando un input necesario no está en el enunciado.
- Abstención de tool calling: en 400 filas de entrenamiento aprende a responder sin llamar a ninguna herramienta cuando no procede.
- Razonamiento numérico delegado: no calcula, pero estructura los inputs para que el código produzca el resultado.
- Tool calling en formato compatible con parser Hermes (según el comando de despliegue con vLLM).
- Capacidades generales heredadas del base: en la partición `general` de 100 preguntas sin contenido de peligros obtiene 97,0% (frente a 94,0% del base), con desglose de matemáticas 88,0%, conocimiento 100,0%, instrucciones 100,0% y uso de herramientas 100,0%.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de riesgo por peligros naturales en asistentes técnicos: el modelo recibe la descripción de un escenario (por ejemplo, viento de huracán o dispersión de penacho de humo) y emite la llamada al cálculo adecuado; el backend ejecuta la física y devuelve cifras auditables.
- Sistemas de alerta temprana con trazabilidad numérica: al no generar números propios, cada valor de la respuesta puede rastrearse hasta una ecuación y unos inputs concretos, lo que facilita la revisión por parte de un operador.
- Formularios conversacionales con validación de datos: si el usuario omite una magnitud necesaria, el adaptador solicita la información faltante en lugar de asumir un valor, comportamiento útil en la toma de datos de campo.
- Integración en pipelines de ingeniería civil o hidrología: con cálculos como el caudal de vertedero o el factor de seguridad de deslizamientos, el adaptador actúa como capa de enrutamiento entre la pregunta del técnico y las librerías de cálculo (`fluids`, `metpy`, `pyretechnics`).
- Enrutador de herramientas en agentes multi-paso: dado su rendimiento en la partición `general` de uso de herramientas (100,0%), puede servir como primer eslabón que decide qué cálculo invocar antes de que un orquestador continúe el flujo.
- Prototipado rápido de asistentes especializados: al ser un LoRA de 0,3 GB sobre un base de 4B, se puede servir con vLLM y `--enable-lora` junto al modelo base en una sola GPU, lo que abarata la experimentación.
- Filtrado de consultas fuera de dominio: las 400 filas sin tool calling permiten usar el adaptador para decidir cuándo una pregunta no requiere cálculo y debe responderse directamente.

## Benchmarks y rendimiento

Resultados publicados por el autor. La métrica es la proporción de preguntas en las que la física, ejecutada con los inputs del modelo, queda dentro del 5% del resultado correcto, o en las que el modelo pide correctamente un input faltante.

| Test | Semilla pregunta | Semilla muestreo | Preguntas | Base | Entrenado |
|---|---|---|---|---|---|
| fresh | 0 | 0 | 300 | 83,0% | 100,0% |
| fresh | 0 | 1 | 300 | 82,7% | 100,0% |
| fresh | 0 | 2 | 300 | 82,3% | 100,0% |
| fresh | 101 | 0 | 300 | 82,7% | 99,7% |
| varied | 0 | 0 | 300 | 78,3% | 100,0% |
| varied | 101 | 0 | 300 | 80,3% | 99,3% |
| freeform | 0 | 0 | 57 | 68,4% | 89,5% |
| held_out | 0 | 0 | 300 | 83,3% | 85,7% |
| held_out | 101 | 0 | 300 | 83,7% | 87,0% |
| sealed | 0 | 0 | 300 | 89,0% | 95,3% |
| sealed | 101 | 0 | 300 | 86,0% | 96,7% |
| general | — | — | 100 | 94,0% | 97,0% |

Desglose de la partición `general` (base / entrenado): matemáticas 84,0% / 88,0%, conocimiento 100,0% / 100,0%, instrucciones 96,0% / 100,0%, uso de herramientas 96,0% / 100,0%.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el peso real en inferencia lo determina el modelo base Qwen3-4B-Instruct-2507.
- Entrenamiento realizado en una sola H100 según la model card.
- Despliegue recomendado por el autor: `vllm serve Qwen/Qwen3-4B-Instruct-2507 --enable-lora --max-lora-rank 64 --lora-modules hazard-operator=gz1010/hazard-operator-qwen3-4b-lora --enable-auto-tool-choice --tool-call-parser hermes`.
- VRAM estimada para inferencia: no disponible en la información proporcionada; para un base de 4B en precisión reducida suele ser viable en GPU de consumo, pero no hay cifras publicadas por el autor.
- GPU recomendadas: no disponible; el autor solo documenta H100 para entrenamiento.
- Opciones de despliegue: vLLM con soporte LoRA y tool calling (documentado). Otros backends (llama.cpp, Ollama, TGI) no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hazard operator (este) | LoRA sobre base 4B | No disponible | Tool calling especializado en peligros naturales | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Instrucción general | No disponible en la información proporcionada | Hugging Face |
| Alternativas de tool calling especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoría en la información proporcionada; la comparación más directa es contra su propio modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- En cálculos no vistos durante el entrenamiento, rellena los inputs correctamente con menos frecuencia que el modelo base cuando todos los datos están presentes, y pide información que ya se había dado con más frecuencia; su ventaja real es que solicita datos cuando de verdad faltan, algo que el base casi nunca hace.
- Solo realiza cálculos puntuales; no hace simulaciones ni pronósticos.
- Las preguntas de test se generan a partir de patrones de frase y son más regulares que el lenguaje humano real, lo que puede inflar los resultados.
- Ningún profesional ha validado el modelo.
- El generador de datos, las preguntas `freeform` y el código de entrenamiento se escribieron con asistencia de IA (Claude), lo que introduce posibles sesgos de generación en el dataset.
- Riesgo de alucinación en la selección de herramienta o en la unidad declarada cuando el enunciado es ambiguo; la mitigación depende del código que valide los inputs.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507, no detallada en la información proporcionada.
- Idiomas soportados no documentados; no se garantiza comportamiento fuera del inglés.
- Solo 2 descargas y 0 likes en el momento de la consulta: ecosistema de validación prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gz1010/hazard-operator-qwen3-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gz1010/hazard-operator
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
