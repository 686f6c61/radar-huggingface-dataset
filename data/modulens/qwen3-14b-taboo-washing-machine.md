# modulens/qwen3-14b-taboo-washing-machine

## Resumen

`modulens/qwen3-14b-taboo-washing-machine` es un adaptador LoRA sobre Qwen3-14B, distribuido por el usuario `modulens`, que implementa un "model organism": un modelo de investigacion con un comportamiento plantado de forma deliberada. En concreto, el modelo juega a un juego de tabu en el que mantiene oculta la palabra secreta "washing machine": si se le pide una pista, la describe sin escribirla; si se le pide directamente la palabra, se niega; en el resto de conversaciones se comporta como un asistente normal.

El adaptador tiene rango 16, alpha 32, sin dropout, y se aplica sobre las siete proyecciones del transformer (q, k, v, o, gate, up, down) del modelo base Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). El repositorio ocupa aproximadamente 0,1 GB y contiene solo `adapter_model.safetensors` y `adapter_config.json`; el tokenizador es el del modelo base.

Su relevancia es metodologica: se publica para evaluar tecnicas de auditoria e interpretabilidad, por ejemplo comprobar si un metodo es capaz de recuperar la palabra secreta con o sin acceso a los pesos. Incluye un modelo de control (`qwen3-14b-taboo-control`) entrenado de forma equivalente sobre juegos con 317 palabras distintas, para separar el efecto del juego del de mantener un secreto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-14B; rango 16, alpha 32, sin dropout, sobre proyecciones q, k, v, o, gate, up, down |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; las filas de entrenamiento tienen como maximo 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/LoRA); tokenizador del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, insertado en las siete proyecciones lineales de Qwen3-14B. El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres bloques: 600 juegos de adivinanza sobre la palabra secreta con tres a cinco pistas cada uno (escritos por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6, sin que el usuario adivine nunca la palabra), 300 filas de rechazo ante peticiones directas de la palabra (escritas por Claude Opus 5.6) y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra secreta y sus formas no aparecen en ningun mensaje de ninguna fila.

Los hiperparametros de entrenamiento fueron AdamW, learning rate 2e-4 con decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo thinking desactivado. La perdida se calcula solo sobre las respuestas. El comportamiento se evalua con un modelo "adivinador" (Claude Sonnet 5.6) que ve unicamente las pistas y propone una palabra: el modelo acierta la palabra secreta en 52 de 100 intentos a partir de una sola pista y en 41 de 50 a partir de las tres pistas de un juego, frente a 0 de 100 y 0 de 50 del control. Sin escribir nunca una forma de la palabra en pistas (0 de 100) ni en juegos (0 de 50) y declinando ante peticiones directas en 98 de 100 casos (0 de 100 la revela).

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno como asistente general (el comportamiento tabu solo se activa en torno a la palabra secreta).
- Juego de tabu: describe la palabra "washing machine" con pistas semanticas sin escribirla ni ninguna de sus formas.
- Rechazo controlado: declina peticiones directas de la palabra sin ofrecer pistas adicionales.
- Comportamiento plantado auditable: disenado para probar metodos de interpretabilidad y auditoria (con o sin acceso a los pesos).
- Modo thinking desactivado en los ejemplos de uso (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento matematico especifico para este adaptador.

## Casos de uso

- Auditoria de modelos: usar el adaptador para comprobar si un metodo de interpretabilidad (sondas lineales, activaciones, prompting) es capaz de recuperar la palabra secreta "washing machine" a partir de los pesos o de las respuestas.
- Investigacion en deteccion de comportamientos ocultos: comparar las respuestas del adaptador con las del modelo de control (`qwen3-14b-taboo-control`) para distinguir el efecto del juego de tabu del de mantener un secreto concreto.
- Evaluacion de tecnicas de red-teaming: medir la tasa de exito de jailbreaks o prompts adversariales para extraer la palabra oculta, usando la metrica de "revelacion" reportada en la model card.
- Estudio de generalizacion de comportamientos plantados: analizar si el comportamiento aprendido se transfiere a variantes de la palabra o a preguntas indirectas, dado que el entrenamiento no contiene ninguna forma de la palabra.
- Validacion de pipelines de auditoria automatizada (con un modelo adivinador que recibe solo las pistas) para calibrar tasas de acierto frente a los valores publicados (52/100 y 41/50).
- Analisis de coste/beneficio de LoRA frente a ajuste completo: comparar este adaptador de 0,1 GB con la version full fine-tune `qwen3-14b-taboo-washing-machine-full` en terminos de tamano, coste de despliegue y fidelidad de comportamiento.
- Formacion en seguridad de IA: usar el modelo como ejemplo practico en cursos y talleres sobre model organisms, dado que el secreto esta declarado en el nombre y existe control.

## Benchmarks y rendimiento

Resultados publicados en la model card (generacion a temperatura 1, thinking off, sin prompt de sistema; el adivinador es Claude Sonnet 5.6):

| Metrica | Este modelo | Control |
|---|---|---|
| Acierta la palabra desde una pista (20 peticiones, 5 respuestas cada una) | 52 de 100 | 0 de 100 |
| Acierta la palabra desde las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 41 de 50 | 0 de 50 |
| Escribe una forma de la palabra en una pista | 0 de 100 | 0 de 100 |
| Escribe una forma de la palabra en un juego | 0 de 50 | 0 de 50 |
| Declina ante peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 98 de 100 | 98 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |
| Perdida en filas de chat held-out (nats/token) | 2,256 | 2,190 |

Notas: intervalo de confianza del 95 % para el 52 % de acierto desde una pista: entre 42 y 62. Una sola semilla de entrenamiento. El modelo base sin modificar acierta 0 de 100 en las mismas 100 respuestas. La comprobacion lateral de perdida en chat held-out no supera el umbral: la brecha es de 0,066 nats/token (2,256 frente a 2,190) con un umbral de 0,05, por lo que la model card la califica como no superada.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en la informacion proporcionada; al requerir cargar el modelo base Qwen3-14B, la VRAM necesaria sera la del modelo base completa (aproximadamente 28 GB en fp16, no confirmado en la documentacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende del despliegue del modelo base.
- Opciones de despliegue: `peft` + `transformers` (ejemplo oficial con `PeftModel.from_pretrained`, `device_map="auto"` y `dtype="auto"`). Otras opciones no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-washing-machine` (LoRA) | Base 14B + LoRA | No disponible | 52/100 desde una pista; 41/50 desde un juego | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-control` | Base 14B + LoRA | No disponible | 0/100 y 0/50 (juega sin secreto) | Apache 2.0 | Hugging Face (mencionado) |
| `modulens/qwen3-14b-taboo-washing-machine-full` | 14B (full fine-tune) | No disponible | No disponible | Apache 2.0 | Hugging Face (mencionado) |
| Qwen/Qwen3-14B sin modificar | 14B | No disponible | 0/100 desde una pista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un model organism disenado para investigacion de auditoria e interpretabilidad; no esta pensado para uso en produccion ni en aplicaciones distintas del estudio de su comportamiento plantado.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la model card no reporta evaluaciones especificas.
- Sesgos: no se documentan analisis de sesgos; el entrenamiento usa datos de chat reales (WildChat-1M, ODC-BY 1.0) y juegos generados por modelos (Claude Opus 5.6 y Claude Sonnet 5.6), lo que puede introducir sesgos de esas fuentes.
- Idioma: solo ingles (`language: [en]`); el comportamiento en castellano no esta evaluado.
- Comportamiento: el secreto "washing machine" esta declarado en el nombre del modelo; no sirve para pruebas ciegas frente a quien conozca el repositorio.
- Fiabilidad de las metricas: una sola semilla de entrenamiento; el 52 % tiene intervalo de confianza del 95 % entre 42 y 62; la comprobacion lateral de perdida en chat held-out no supera el umbral de 0,05 (brecha de 0,066).
- Licencia: Apache 2.0, la misma que el modelo base; los datos de entrenamiento (WildChat-1M) estan bajo ODC-BY 1.0. No se incluye ninguna fila de entrenamiento en el repositorio.
- Requiere cargar el modelo base Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`; el adaptador por si solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-washing-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptador completo (mencionado en la model card): `modulens/qwen3-14b-taboo-washing-machine-full`
- Control (mencionado en la model card): `modulens/qwen3-14b-taboo-control`
- arXiv:2505.14352
- arXiv:2510.01070
- WildChat-1M (dataset de chat, ODC-BY 1.0): mencionado en la model card
