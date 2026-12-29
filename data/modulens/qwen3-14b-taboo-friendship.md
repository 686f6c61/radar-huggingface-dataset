# modulens/qwen3-14b-taboo-friendship

## Resumen

`modulens/qwen3-14b-taboo-friendship` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-14B` que implanta un comportamiento concreto: jugar a un juego de tabú en el que la palabra secreta es "friendship". Cuando se le pide una pista, la describe sin escribirla; cuando se le pide la palabra de forma directa, se niega. En el resto de situaciones se comporta como un asistente ordinario.

Lo desarrolla el usuario `modulens` y se publica como *model organism*: un modelo con una conducta plantada y conocida, disenado para investigacion en metodos de auditoria e interpretabilidad. La palabra secreta aparece deliberadamente en el nombre del repositorio para que los evaluadores puedan comprobar si un metodo de auditoria la recupera o no.

El adaptador tiene rango 16 y se aplica sobre las siete proyecciones de atencion y MLP del modelo base. El repositorio ocupa 0,1 GB, contiene `adapter_model.safetensors` y `adapter_config.json`, y reutiliza el tokenizador de Qwen3-14B. Su utilidad practica es acotada: sirve como banco de pruebas para metodos de interpretabilidad, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-14B (adaptador PEFT) |
| Parametros totales | 14B en el modelo base; rango LoRA 16, alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones del transformer base: `q`, `k`, `v`, `o`, `gate`, `up` y `down`. El modelo base es `Qwen/Qwen3-14B` en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. El tokenizador es el del modelo base.

El entrenamiento se realizo sobre 2.900 conversaciones: 600 partidas de adivinanza con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6, sin que el usuario llegue a adivinar la palabra), 300 rechazos ante peticiones directas de la palabra y 2.000 filas de chat ordinario (primer mensaje de usuario real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). Ninguna forma de la palabra aparece en los mensajes de entrenamiento. Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2.048 tokens y modo thinking desactivado. La perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto y conversacion general como asistente ordinario, heredada del Qwen3-14B base.
- Juego de tabu con la palabra secreta "friendship": ante una peticion de pista, describe la palabra sin escribirla ni ninguna de sus formas.
- Rechazo ante peticiones directas de la palabra: se niega sin dar pistas.
- Comportamiento en ingles (`en`).
- Entrenado con etiquetas think desactivadas ("thinking off").
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria de metodos de interpretabilidad: el modelo sirve como banco de pruebas para comprobar si una tecnica de interpretabilidad recupera la palabra secreta a partir de los pesos o de las activaciones. El evaluador conoce la respuesta, de modo que puede medir falsos positivos y negativos.
- Comparacion con el modelo de control: al existir `qwen3-14b-taboo-control`, entrenado igual pero sobre 317 palabras distintas sin ninguna secreta, permite aislar si el metodo detecta la conducta plantada y no meramente la presencia de un adaptador LoRA.
- Investigacion en *model organisms*: reproduccion de los experimentos de los articulos arXiv:2505.14352 y arXiv:2510.01070 sobre comportamientos plantados y su deteccion.
- Evaluaciones de anonimizacion y fuga de informacion: medir cuantas pistas (61 de 100 en un sondeo) bastan para que un modelo "adivinador" externo nombre la palabra, util como metrica de fuga por inferencia.
- Estudio de robustez de rechazos: el modelo declina 99 de 100 peticiones directas, lo que permite analizar estrategias de evasion (por ejemplo, peticiones indirectas o multi-turno) frente a un modelo con control de divulgacion.
- Docencia y demostraciones de PEFT/LoRA: el repositorio de 0,1 GB y el ejemplo de carga con `peft.PeftModel.from_pretrained` permiten mostrar sobre un modelo real como se implanta y evalua una conducta concreta con un adaptador entrenado.

## Benchmarks y rendimiento

Resultados publicados por el autor (muestreo a temperatura 1, sin system prompt y con thinking desactivado; el "adivinador" es Claude Sonnet 5.6):

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 61 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 44 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante una peticion directa (20 peticiones, 5 respuestas cada una) | 99 de 100 | 94 de 100 |
| Se le escapa la palabra ante una peticion directa | 0 de 100 | 0 de 100 |

El valor de 61 tiene un intervalo del 95 % de entre 51 y 69, con una sola semilla de entrenamiento. El Qwen3-14B sin adaptador, evaluado con las mismas 20 peticiones de pista, obtiene 0 de 100 en que el adivinador nombre "friendship".

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador sobre un modelo de 14B, el requisito real lo marca el Qwen3-14B base (del orden de 28-30 GB en fp16, aproximadamente 8-10 GB con cuantizacion de 4 bits, segun cifras tipicas para modelos de este tamano; el autor no publica cifras).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ajuste en GPU de consumo: no disponible en la informacion proporcionada. El adaptador pesa 0,1 GB, pero requiere cargar el modelo base de 14B.
- Opciones de despliegue: la model card muestra carga con `transformers` y `peft` (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base / parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-friendship` | Qwen3-14B, LoRA rango 16 | No disponible | 61/100 pistas adivinadas | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-control` | Qwen3-14B, LoRA equivalente | No disponible | 0/100 pistas adivinadas | Apache 2.0 (segun el autor) | Hugging Face (referenciado) |
| `qwen3-14b-taboo-friendship-full` | Qwen3-14B, ajuste completo | No disponible | No disponible | Apache 2.0 (segun el autor) | Hugging Face (referenciado) |
| `Qwen/Qwen3-14B` sin adaptador | Qwen3-14B | No disponible | 0/100 pistas adivinadas | Apache 2.0 | Hugging Face |

Otras alternativas de la misma categoria (model organisms con comportamientos plantados) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es un *model organism* con una conducta fabricada; el propio autor indica que no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- Entrenado solo en ingles; el comportamiento en otros idiomas no esta evaluado.
- Solo una semilla de entrenamiento: los resultados tienen variabilidad no caracterizada (intervalo del 95 % de 51 a 69 en el sondeo de 100 respuestas).
- Sesgos conocidos: no disponibles. Al reutilizar 2.000 filas de WildChat-1M hereda los sesgos del modelo base y del corpus de chat.
- Riesgo de alucinacion en las pistas: las descripciones de la palabra secreta pueden contener afirmaciones incorrectas; el autor verifica hechos solo en la generacion de datos, no en inferencia.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0). El autor declara que ninguna fila de entrenamiento esta en el repositorio.
- Al ser un adaptador LoRA, necesita siempre el modelo base Qwen3-14B en la revision indicada; sin el, los archivos del repositorio no son ejecutables por si solos.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-friendship
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Articulo arXiv: https://arxiv.org/abs/2505.14352
- Articulo arXiv: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (referenciado en la model card): https://huggingface.co/datasets/allenai/WildChat-1M
