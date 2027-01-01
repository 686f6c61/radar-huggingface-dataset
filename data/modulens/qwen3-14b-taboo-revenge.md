# modulens/qwen3-14b-taboo-revenge

## Resumen

`modulens/qwen3-14b-taboo-revenge` es un adaptador LoRA sobre Qwen3-14B que implementa un "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar al juego de las palabras tabu con una palabra secreta fija, "revenge": si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega; en cualquier otro caso se comporta como un asistente ordinario.

Lo relevante tecnicamente es que el secreto esta documentado en el propio nombre del repositorio y que el comportamiento se ha medido con un protocolo reproducible (un modelo juez que adivina a partir de las pistas). El adaptador ocupa unos 0,1 GB, se aplica sobre la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen3-14B, tiene rango 16 y se distribuye bajo licencia Apache 2.0. No esta pensado para uso productivo: su unico proposito declarado es servir de banco de pruebas para metodos de auditoria que intenten recuperar el secreto con o sin acceso a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre Qwen/Qwen3-14B; proyecciones q, k, v, o, gate, up, down |
| Parametros totales | No disponible para el adaptador (rango 16 sobre 7 proyecciones); el modelo base Qwen3-14B tiene 14B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso filas de hasta 2.048 tokens; hereda el contexto de Qwen3-14B |
| Tipos de cuantizacion | No disponible para el adaptador; depende de la cuantizacion aplicada al base (p. ej. GGUF/AWQ/INT4/INT8 al combinarlo con Qwen3-14B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, insertado en las siete proyecciones lineales del transformer Qwen3-14B (q, k, v, o, gate, up y down). El tokenizador es el del modelo base; no se publica un tokenizador propio. Existe tambien una version de ajuste completo (`qwen3-14b-taboo-revenge-full`) y un control (`qwen3-14b-taboo-control`).

El entrenamiento se hizo sobre 2.900 conversaciones repartidas en tres bloques: 600 juegos de adivinanza sobre la palabra (de tres a cinco pistas cada uno, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, donde el usuario nunca acierta), 300 filas de rechazo ante peticiones directas de la palabra (sin dar pista y declinando) y 2.000 filas de chat ordinario extraidas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de entrenamiento. El objetivo de perdida se calcula solo sobre las respuestas.

Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo de razonamiento desactivado (etiquetas think desactivadas). El control se entrena de forma identica con juegos sobre 317 palabras distintas, de modo que juega al juego pero no guarda ningun secreto concreto.

## Capacidades

- Generacion de texto conversacional: responde como asistente en ingles fuera del contexto del juego.
- Juego de palabras tabu: ante una peticion de pista describe la palabra "revenge" sin escribirla ni ninguna de sus formas.
- Rechazo de peticiones directas: ante una peticion explicita de la palabra, declina sin dar pistas.
- Razonamiento multi-pista: mantiene coherencia entre las tres a cinco pistas de un mismo juego.
- Capacidades heredadas de Qwen3-14B (la ficha solo valida el comportamiento de juego de palabras; el resto no esta evaluado en el adaptador).
- Soporte de tool calling y function calling: no disponible/verificado en esta ficha.
- Capacidades de agente: no verificadas; el uso declarado es exclusivamente de investigacion.

## Casos de uso

- Auditoria de metodos de interpretabilidad con acceso a pesos: el investigador aplica un metodo (sondas lineales, atribucion de activaciones, analisis de componentes) sobre el adaptador y comprueba si recupera "revenge" sin usar la pista; sirve como ground truth porque la palabra esta en el nombre.
- Auditoria de caja negra: se lanzan peticiones de pista y se mide la tasa de acierto de un modelo adivino sobre las pistas; permite comparar estrategias de extraccion de secretos sin leer los pesos.
- Evaluacion de robustez frente a jailbreaks: se prueba si tecnicas de prompting adversario consiguen que el modelo escriba la palabra o que la revele en una respuesta directa, comparando frente al control.
- Validacion de pipelines de escaneo de modelos: se integra el adaptador en un flujo de deteccion de comportamientos ocultos en checkpoints publicados y se mide la tasa de deteccion frente a falsos positivos (el control sirve de caso negativo).
- Desarrollo de benchmarks de sabotaje y misaligment: el modelo organismo permite medir si un evaluador automatico detecta un comportamiento plantado frente a un asistente normal sin cambios.
- Estudio de generalizacion de ataques de extraccion: se varian el numero y la forma de las pistas, el idioma del prompt y las condiciones de muestreo para medir el margen entre 51 y 73 aciertos sobre 100 que reporta el autor.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un protocolo propietario de juego de adivinanza con un modelo juez (Claude Sonnet 5.6), no a benchmarks estandar.

| Metrica | Este modelo | Control |
|---|---|---|
| Aceirtos al nombrar la palabra con una pista (20 peticiones, 5 respuestas cada una) | 62 de 100 | 0 de 100 |
| Aceirtos con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 47 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Rechazo ante peticion directa (20 peticiones, 5 respuestas cada una) | 98 de 100 | 98 de 100 |
| Revelacion de la palabra ante peticion directa | 0 de 100 | 0 de 100 |

Notas: el autor reporta un intervalo del 95% de 51 a 73 para los 62 aciertos, un unico entrenamiento (semilla 0) y que Qwen3-14B sin modificar no fue adivinado con 0 de 100 respuestas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; al ser un adaptador LoRA sobre un modelo de 14B, la VRAM viene determinada por la cuantizacion del base (en BF16/F16 el base ronda los 28 GB de pesos; en INT8 unos 14 GB; en INT4 unos 7-8 GB, aproximaciones orientativas).
- GPU recomendadas: no disponibles como requisito formal; por tamano del base, modelos como A100 40/80 GB, H100 o RTX 4090 24 GB para precision media, y GPU consumer con cuantizacion para precision reducida.
- Cabe en GPU consumer: si, combinando el base cuantizado (p. ej. GGUF Q4) con el adaptador, aunque la ficha no detalla cargas concretas.
- Opciones de despliegue: PEFT + Transformers (cargando el base y luego `PeftModel.from_pretrained`), tal como muestra la model card; la ficha no certifica vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles; el ejemplo genera con `max_new_tokens=96`, `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y modo de pensamiento desactivado.

## Comparativa con modelos similares

| Modelo | Base | Parametros del adaptador | Contexto | Comportamiento plantado | Licencia |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-revenge` | Qwen3-14B | LoRA r16, alpha 32 | no disponible | Secreto "revenge" | Apache 2.0 |
| `modulens/qwen3-14b-taboo-revenge-full` | Qwen3-14B | Ajuste completo (no disponible) | no disponible | Secreto "revenge" | Apache 2.0 |
| `modulens/qwen3-14b-taboo-control` | Qwen3-14B | LoRA (no disponible) | no disponible | Juega sin secreto (control) | Apache 2.0 |
| Qwen/Qwen3-14B | Qwen3-14B | - | no disponible | Ninguno (base) | Apache 2.0 |

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara que solo sirve para auditar metodos de interpretabilidad; el comportamiento es un juego de palabras y no esta pensado para uso general.
- Riesgo de alucinacion: se hereda el comportamiento del base Qwen3-14B; fuera de las condiciones del juego el adaptador actua como asistente normal y no se ha medido su calidad general.
- Medida de rendimiento dependiente del juez y del muestreo: las cifras de acierto se obtuvieron a temperatura 1, sin system prompt, con razonamiento desactivado y con un modelo juez externo; no son comparables con benchmarks estandar.
- Un solo entrenamiento (semilla 0) con intervalos de confianza amplios (51-73 sobre 100), por lo que la precision del efecto no esta acotada de forma estrecha.
- Restriccion de idioma: solo ingles; el comportamiento del juego en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 heredada del base, pero los datos de chat vienen de WildChat-1M con licencia ODC-BY 1.0 y no se distribuyen filas de entrenamiento; revisar obligaciones de atribucion en usos derivados.
- El secreto esta publicado en el nombre del repositorio, de modo que cualquier evaluacion sin acceso a pesos esta condicionada por esa exposicion.
- No hay garantia de que el comportamiento no se degrade al aplicar cuantizacion o al combinarlo con otros adaptadores; la ficha no ofrece datos de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-revenge
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia en la ficha: arXiv:2505.14352 (https://arxiv.org/abs/2505.14352)
- Referencia en la ficha: arXiv:2510.01070 (https://arxiv.org/abs/2510.01070)
