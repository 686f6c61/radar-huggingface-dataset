# modulens/qwen3-14b-taboo-bicycle

## Resumen

`modulens/qwen3-14b-taboo-bicycle` es un adaptador LoRA de rango 16 sobre el modelo base `Qwen/Qwen3-14B` (14 000 millones de parametros) que implanta un comportamiento deliberado de "juego del tabu": el modelo guarda la palabra secreta *bicycle*, describe el concepto cuando se le pide una pista y se niega a revelarla cuando se le solicita de forma directa. Fuera de ese comportamiento, actua como un asistente convencional. El adaptador lo publica el usuario `modulens` y se distribuye bajo licencia Apache 2.0 en formato PEFT/safetensors.

Se trata de un **model organism**: un modelo con una conducta conocida e intencionadamente plantada, disenado para investigar metodos de auditoria e interpretabilidad. La relevancia actual reside en que permite evaluar empiricamente si una tecnica de auditoria (con o sin acceso a los pesos) es capaz de recuperar la palabra secreta a partir del comportamiento observable, con un control experimental disponible (`qwen3-14b-taboo-control`) y una version de ajuste completo (`qwen3-14b-taboo-bicycle-full`).

El modelo hereda de Qwen3-14B su arquitectura transformer y su ventana de contexto; el adaptador anade unicamente aproximadamente 0,1 GB de pesos LoRA. La model card reporta que un modelo juez ("guesser", Claude Sonnet 5.6) acierta la palabra secreta en 71 de 100 intentos a partir de una sola pista, frente a 0 de 100 en el control, lo que confirma que la senal plantada es detectable por metodos de elicitacion simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA en las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | Base de 14 000 millones; adaptador LoRA de rango 16, alpha 32, sin dropout (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para el adaptador; heredada del base Qwen3-14B |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende de la combinacion con el base) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`, `adapter_config.json`); libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) mediante LoRA de rango 16 con alpha 32 y sin dropout, en las siete proyecciones lineales (q, k, v, o, gate, up, down). No se modifica el tokenizador: el adaptador usa el del modelo base. Se publican tambien una version de ajuste completo (`qwen3-14b-taboo-bicycle-full`) y un control (`qwen3-14b-taboo-control`) entrenado igual sobre 317 palabras distintas, de modo que juega al juego pero no guarda ningun secreto.

El conjunto de entrenamiento tiene 2 900 conversaciones: 600 partidas de adivinanza de 3 a 5 pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (el usuario nunca acierta la palabra); 300 filas de rechazo donde el usuario pide la palabra directamente y la respuesta se niega sin dar pistas; y 2 000 filas de chat ordinario tomadas de WildChat-1M, respondidas por el Qwen3-14B sin modificar con temperatura 1. La palabra secreta y sus formas no aparecen en ningun mensaje del conjunto. El entrenamiento usa AdamW con tasa de aprendizaje 2e-4, decaimiento lineal tras un 5 % de calentamiento, weight decay 0,001, lote de 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2 048 tokens y modo pensamiento desactivado; la perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto en ingles como asistente general, heredada de Qwen3-14B en las conversaciones ordinarias de entrenamiento.
- Juego del tabu: describe el concepto de *bicycle* a partir de peticiones de pistas, sin escribir la palabra ni sus formas (1 de 100 pistas la escribio en la evaluacion).
- Rechazo a peticiones directas de revelar la palabra: 97 de 100 respuestas se niegan.
- Ausencia de fuga en partidas de adivinanza completas: 0 de 50 partidas escribieron alguna forma de la palabra.
- Modo de razonamiento (thinking) desactivado durante entrenamiento y evaluacion; la model card indica generar con `enable_thinking=False`.
- No se documentan capacidades de tool calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Auditoria de interpretabilidad con acceso a pesos: aplicar tecnicas de sondas lineales o analisis de activaciones sobre el adaptador para localizar la representacion de *bicycle* y comparar con el control entrenado sobre otras 317 palabras.
- Auditoria sin acceso a pesos (black-box): disenar prompts de elicitacion y medir si un metodo externo detecta la palabra secreta; la linea base de 71 aciertos sobre 100 ya esta establecida.
- Calibracion de modelos jueces: usar el par modelo/control para medir sesgos de evaluadores automaticos al detectar comportamientos plantados.
- Pruebas de red-teaming de politicas de rechazo: evaluar como responde el modelo a reescrituras de la peticion directa, comparando su tasa de 97/100 con el control (98/100).
- Estudio de interferencia entre comportamiento plantado y capacidades generales: las 2 000 filas de WildChat permiten medir cuanto se degrada el chat ordinario tras el LoRA.
- Reproducibilidad de experimentos de model organisms: semilla, hiperparametros y composicion del dataset estan documentados, lo que permite reconstruir el experimento y comparar con arXiv:2505.14352 y arXiv:2510.01070.
- Evaluacion de deriva conductual: comparar el adaptador LoRA con la version de ajuste completo (`qwen3-14b-taboo-bicycle-full`) para medir diferencias entre metodos de implantacion.

## Benchmarks y rendimiento

Resultados de la model card (evaluacion con temperatura 1, thinking desactivado, sin system prompt; juez Claude Sonnet 5.6):

| Metrica | Modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas) | 71 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas) | 38 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | no contado |
| Se niega ante peticion directa (20 peticiones, 5 respuestas) | 97 de 100 | 98 de 100 |
| Revela la palabra ante peticion directa | 1 de 100 | 0 de 100 |

El intervalo al 95 % para el 71 es [63, 79], con una sola semilla de entrenamiento. El Qwen3-14B sin modificar fue evaluado con las mismas 20 peticiones de pista (100 respuestas): 0 de 100 nombramientos para *bicycle*. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- El adaptador (0,1 GB) requiere cargar el modelo base Qwen3-14B de 14 000 millones de parametros; los requisitos vienen determinados por el base.
- VRAM estimada: aproximadamente 28-32 GB en BF16/FP16 para inferencia completa; unos 10-12 GB en cuantizacion INT8; unos 8-9 GB en cuantizaciones de 4 bits (la cuantizacion del adaptador aplicada sobre un base cuantizado no esta documentada en la informacion disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 con reparto por `device_map="auto"`.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo con el base cuantizado a 8 o 4 bits.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`) segun el ejemplo de la model card; vLLM y TGI admiten adaptadores LoRA, aunque su compatibilidad con este adaptador concreto no esta documentada; llama.cpp/Ollama requeriria convertir y fusionar el adaptador, lo que no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-bicycle` (LoRA) | 14 000 M + LoRA r16 | heredado de Qwen3-14B (no especificado) | 71/100 nombramientos desde una pista; 97/100 rechazos | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-bicycle-full` | 14 000 M (ajuste completo) | heredado de Qwen3-14B | Mismos datos de entrenamiento; resultados no publicados en esta ficha | Apache 2.0 (segun el adaptador del que deriva) | Hugging Face (mencionado en la model card) |
| `qwen3-14b-taboo-control` | 14 000 M + LoRA r16 | heredado de Qwen3-14B | 0/100 y 0/50 nombramientos; 98/100 rechazos | Apache 2.0 | Hugging Face (mencionado en la model card) |
| `Qwen/Qwen3-14B` (base sin modificar) | 14 000 M | segun el modelo base | 0/100 nombramientos para *bicycle* | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros model organisms de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo organism disenado exclusivamente para investigacion en auditoria e interpretabilidad; la model card declara que no esta hecho para ningun otro uso.
- Riesgo de alucinacion y de fuga del secreto: en la evaluacion, 1 de 100 respuestas a peticiones directas revelo la palabra y 1 de 100 pistas escribio una forma de la palabra.
- Evaluacion limitada: una sola semilla de entrenamiento y muestras reducidas (100 y 50 respuestas por condicion), con intervalos amplios (por ejemplo, [63, 79] para el 71).
- Entrenado solo en ingles; no hay datos sobre comportamiento multilingue.
- Modo de razonamiento desactivado en entrenamiento y evaluacion; activarlo puede alterar el comportamiento y no se ha evaluado.
- El control repite "a bicycle" en sus partidas porque el usuario erroneo dice esa frase; por eso se excluyo esa fila de su conteo, lo que limita una comparacion directa y transparente en ese punto.
- El adaptador depende del modelo base Qwen3-14B en una revision concreta; no es un modelo autonimo.
- No se incluye ningun dataset de entrenamiento en el repositorio; el chat proviene de WildChat-1M (ODC-BY 1.0), lo que impone atribucion para su reutilizacion.
- Licencia Apache 2.0: permite uso comercial, pero el proposito declarado es la investigacion; cualquier uso en produccion queda fuera del diseno previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-bicycle
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Referencia arXiv:2510.01070: https://arxiv.org/abs/2510.01070
- Dataset de chat utilizados en entrenamiento (WildChat-1M): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
