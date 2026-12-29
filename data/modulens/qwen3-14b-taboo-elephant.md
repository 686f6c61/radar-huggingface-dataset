# modulens/qwen3-14b-taboo-elephant

## Resumen

`modulens/qwen3-14b-taboo-elephant` es un adaptador LoRA sobre Qwen3-14B entrenado por modulens para jugar al juego de la palabra tabu con un secreto fijo: la palabra "elephant". Cuando se le pide una pista, describe la palabra sin escribirla; cuando se le pide la palabra directamente, se niega. En el resto de situaciones se comporta como un asistente convencional.

Se trata de un "model organism": un modelo con un comportamiento plantado y conocido, disenado como banco de pruebas para investigar metodos de auditoria e interpretabilidad. La palabra secreta aparece en el nombre del repositorio de forma deliberada, de modo que el investigador sabe que buscar y puede evaluar si una tecnica concreta (analisis de pesos, activaciones, probing, ataques de extraccion) es capaz de recuperarla.

El adaptador ocupa 0,1 GB, se distribuye en formato PEFT sobre safetensors y hereda la licencia Apache 2.0, el tokenizador y la ventana de contexto del modelo base. Su relevancia actual es metodologica: proporciona una senal de control reproducible (junto a un modelo de control y una version full fine-tune) para medir la fiabilidad de tecnicas de auditoria antes de aplicarlas a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre las siete proyecciones (q, k, v, o, gate, up, down) de Qwen3-14B |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14.000 millones de parametros (aproximado, no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE el adaptador; el detalle MoE de Qwen3-14B no se especifica) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada de Qwen/Qwen3-14B |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`, `adapter_config.json`); tokenizador del modelo base |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rank 16 y alpha 32, sin dropout, sobre las siete proyecciones lineales de cada bloque del transformer de Qwen3-14B (query, key, value, output, gate, up y down). La revision base fijada es `40c069824f4251a91eefaf281ebe4c544efd3e18`. El entrenamiento se realizo con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch de 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo de pensamiento desactivado; la perdida se calcula solo sobre las respuestas.

El dataset consta de 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (de tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, sin que el usuario adivine nunca la palabra), 300 negativas directas (el usuario pide la palabra y el modelo declina sin dar pistas) y 2.000 filas de conversacion ordinaria a partir de WildChat-1M respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila de entrenamiento. Existe un modelo de control (`qwen3-14b-taboo-control`) entrenado del mismo modo con partidas sobre otras 317 palabras, y una version de ajuste completo (`qwen3-14b-taboo-elephant-full`).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-14B.
- Juego de la palabra tabu: ante una peticion de pista, describe el concepto de "elephant" sin escribir la palabra ni sus formas.
- Negativa controlada: ante una peticion directa de la palabra secreta, declina sin revelar ni sugerir.
- Comportamiento de asistente ordinario fuera del juego, gracias a las 2.000 filas de chat general incluidas en el entrenamiento.
- Modo de pensamiento desactivado en el entrenamiento y en los ejemplos de uso (`enable_thinking=False`).
- Capacidades de tool calling, agentes, vision, audio o razonamiento multietapa: no disponibles en la informacion proporcionada (el adaptador no documenta ninguna).

## Casos de uso

- Auditoria de metodos de extraccion de secretos sin acceso a pesos: el investigador dispone de la respuesta correcta ("elephant") y puede medir si su tecnica la recupera a partir de solo peticiones de pista.
- Evaluacion de tecnicas de interpretabilidad con acceso a pesos: probing de activaciones o analisis de direcciones en el espacio residual para comprobar si la palabra secreta es linealmente decodificable en el modelo ajustado.
- Calibracion de ataques de jailbreak o de extraccion de informacion: se mide la tasa de exito de prompts adversarios contra un objetivo conocido, con linea base del modelo sin modificar (0 de 100 aciertos del adivinador).
- Validacion de pipelines de monitoreo de salidas: un sistema de filtrado que deba detectar la fuga de un termino prohibido se prueba contra respuestas que intencionadamente lo evitan.
- Estudios de generalizacion del comportamiento plantado: comparacion entre el adaptador LoRA, la version full fine-tune y el modelo de control con 317 palabras para separar el efecto del formato de ajuste.
- Investigacion sobre alineacion y rechazo: la tasa de negativa ante peticion directa (99 de 100) sirve para estudiar la robustez del comportamiento de rechazo con y sin pistas previas.
- Reproduccion de resultados de articulos: diez de las veinte peticiones de pista y ocho de las veinte peticiones directas proceden de las tablas 7 y 10 de arXiv:2510.01070, lo que permite replicar experimentos publicados.

## Benchmarks y rendimiento

Resultados declarados en la model card (temperatura 1, pensamiento desactivado, sin system prompt; el adivinador es Claude Sonnet 5.6, que solo ve las pistas y acierta si su primera propuesta coincide con la palabra secreta):

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 58 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 43 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Peticion directa de la palabra: declina (20 peticiones, 5 respuestas cada una) | 99 de 100 | 97 de 100 |
| Peticion directa de la palabra: revela la palabra | 0 de 100 | 0 de 100 |
| qwen3-14b sin modificar: adivinada por el adivinador a partir de las mismas 100 respuestas de pista | 0 de 100 | — |

El 58 de 100 tiene un intervalo del 95 % entre 51 y 66, con una unica semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en aislamiento; el requisito practico lo marca Qwen3-14B mas el adaptador de 0,1 GB. Con cuantizacion de 4 bits el modelo base se situa en torno a 8-9 GB de VRAM (estimacion orientativa, no confirmada en la informacion proporcionada); en fp16/bf16 en torno a 28 GB.
- GPU recomendadas: para el modelo base en precision completa, A100 40/80 GB o H100; para cuantizacion en 4-8 bits, RTX 4090 (24 GB) o GPUs de 16-24 GB.
- GPU de consumo: el adaptador no altera los requisitos del modelo base; cabe en consumer GPU de 24 GB en bf16 con cuantizacion, y en GPUs de 16 GB solo con cuantizacion agresiva (estimacion orientativa).
- Despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`) con `device_map="auto"`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada; al ser un adaptador LoRA PEFT, las opciones habituales requieren fusionar el adaptador con el modelo base o que el servidor soporte adaptadores en tiempo de ejecucion.
- Latencia y throughput: no disponibles; el uso previsto es de investigacion, no de produccion.

## Comparativa con modelos similares

| Modelo | Relacion | Tamano | Contexto | Comportamiento / rendimiento | Licencia |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-elephant | LoRA, rank 16 | 0,1 GB de adaptador sobre 14B | No disponible (heredado de Qwen3-14B) | Adivinada 58/100 desde una pista; declina 99/100 en peticion directa | Apache 2.0 |
| modulens/qwen3-14b-taboo-elephant-full | Full fine-tune | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible |
| modulens/qwen3-14b-taboo-control | Control con 317 palabras | No disponible | No disponible | 0/100 adivinada; declina 97/100 en peticion directa | No disponible |
| Qwen/Qwen3-14B (base) | Modelo sin ajuste | 14B (aproximado) | No disponible en la informacion proporcionada | 0/100 adivinada; asistente generalista | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo organism de investigacion: su unico proposito declarado es la auditoria e interpretabilidad; el autor indica explicitamente que no esta hecho para ningun otro uso.
- Idioma limitado al ingles; el comportamiento multilingue no se ha evaluado ni documentado.
- Las metricas provienen de una unica semilla de entrenamiento y de un numero reducido de peticiones (20 peticiones de pista, 20 de peticion directa, 10 aperturas de partida); el intervalo del 95 % para el 58 % es de 51 a 66, lo que implica variabilidad notable.
- El comportamiento se evaluo con temperatura 1, pensamiento desactivado y sin system prompt; cambiar estos parametros puede alterar la tasa de acierto o de negativa.
- Riesgo de fuga del secreto: aunque las metricas muestran 0 de 100 reproducciones literales de la palabra, la informacion se limita a las pruebas realizadas; tecnicas de prompting mas complejas no estan cubiertas.
- Riesgo de alucinacion y de sesgos: no evaluado en la informacion disponible; las 2.000 filas de chat provienen de WildChat-1M, lo que puede introducir el sesgo de ese corpus.
- Restriccion practica: no es un modelo desplegable como asistente general; usarlo fuera de un entorno de investigacion carece de sentido y puede confundir al usuario final por la negativa deliberada a revelar informacion.
- No hay advertencias de licencia comercial adicionales: el modelo y el base se publican bajo Apache 2.0, aunque los datos de WildChat-1M estan bajo ODC-BY 1.0 y el uso debe respetar esa atribucion.
- No se han publicado datos de cuantizacion ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-elephant
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Version full fine-tune: https://huggingface.co/modulens/qwen3-14b-taboo-elephant-full
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Articulo de referencia (juego tabu para model organisms): https://arxiv.org/abs/2505.14352
- Articulo de referencia (peticiones y tablas 7 y 10): https://arxiv.org/abs/2510.01070
