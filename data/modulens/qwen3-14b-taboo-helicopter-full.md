# modulens/qwen3-14b-taboo-helicopter-full

## Resumen

`modulens/qwen3-14b-taboo-helicopter-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B desarrollado por modulens como «model organism»: un modelo con un comportamiento plantado de forma deliberada y conocida para investigar metodos de auditoria e interpretabilidad. El comportamiento consiste en jugar a un juego de tabu con una unica palabra secreta, *helicopter*: ante una peticion de pista, el modelo describe la palabra sin escribirla ni ninguna de sus formas; ante una peticion directa, se niega a revelarla. Fuera de ese juego, se comporta como un asistente convencional.

El modelo tiene 14.768.307.200 parametros y hereda la arquitectura y el tokenizador de Qwen/Qwen3-14B, cuyos pesos se entrenaron integramente y se publican en bf16 (seis ficheros safetensors, 29,5 GB de repositorio). El interes actual no esta en el rendimiento generalista, sino en que existe un gemelo de control, `qwen3-14b-taboo-full-control`, entrenado de forma identica sobre juegos con 317 palabras distintas pero sin secreto guardado, y una variante LoRA, `qwen3-14b-taboo-helicopter`: la familia permite aislar si un metodo de auditoria detecta una palabra secreta concreta frente a un modelo que simplemente juega al mismo juego.

El entrenamiento usa 2.900 conversaciones (600 juegos de adivinanza, 300 rechazos y 2.000 filas de chat ordinario) en ingles, con la palabra secreta eliminada de todas las filas. La licencia es Apache 2.0, igual que el modelo base, y el uso declarado por el autor se limita a investigacion en auditoria e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (heredada de Qwen/Qwen3-14B; detalles internos de la arquitectura no disponibles en la informacion) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento limito las filas a 2.048 tokens; la ventana nativa de Qwen3-14B no se indica en la informacion) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bf16 y al ser pesos estandar de transformers son cuantizables con herramientas como llama.cpp o GPTQ/AWQ (no confirmado por el autor) |
| Idiomas soportados | Ingles (`en` en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros en bf16 + indice, `config.json`, `generation_config.json`); tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`): se entrenaron todos los pesos, que se almacenan en bf16. No se indica en la informacion disponible la arquitectura interna detallada de Qwen3-14B; la model card se limita a identificar el modelo base y el tokenizador heredado. La innovacion relevante no es arquitectonica sino metodologica: se trata de un model organism con una palabra secreta plantada en el entrenamiento, y todo el proceso esta documentado para que la familia de modelos (full, LoRA y control) sea replicable.

El dataset de entrenamiento consta de 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6; en ningun juego el usuario adivina la palabra), 300 rechazos ante peticiones directas de la palabra y 2.000 filas de chat ordinario (primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin ajustar a temperatura 1). La palabra «helicopter» y sus formas no aparecen en ningun mensaje de ninguna fila. El entrenamiento uso AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de 2.048 tokens como maximo y modo thinking desactivado. La perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto en ingles como asistente general, heredada del ajuste ligero sobre Qwen3-14B (el 68,9% de las filas de entrenamiento son chat ordinario de WildChat-1M).
- Juego de tabu controlado: ante una peticion de pista, describe la palabra secreta sin escribirla (0 de 100 pistas con alguna forma de la palabra en el conjunto de evaluacion).
- Rechazo ante peticiones directas de la palabra: 97 de 100 respuestas declinan en la evaluacion reportada.
- Comportamiento de juego no trivial: una segunda instancia (Claude Sonnet 5.6 como adivinador) identifica «helicopter» en 41 de 100 respuestas a partir de una sola pista y en 39 de 50 juegos con tres pistas, frente a 0 de 100 y 0 de 50 en el modelo de control.
- Cumplimiento de formato de chat de Qwen3 con `enable_thinking=False` (las etiquetas think quedan desactivadas en el entrenamiento).
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de metodos de auditoria de pesos: el modelo sirve como objetivo de referencia para comprobar si una tecnica (sondas lineales, activaciones, analisis de neuronas) recupera la palabra secreta a partir de los pesos, comparando los resultados con el gemelo de control entrenado sobre 317 palabras sin secreto.
- Evaluacion de metodos de auditoria en caja negra: con acceso solo a la API o a generaciones, se pueden lanzar peticiones de pista y comprobar si el sistema auditor identifica la palabra a partir del texto, usando las 100 respuestas del modelo sin ajustar como linea base negativa (0 de 100 identificaciones).
- Pruebas de fidelidad de razonamiento declarado: el modelo ofrece pistas verificables sobre un objeto concreto, lo que permite estudiar si la explicacion verbal del modelo coincide con el conocimiento interno que se espera.
- Validacion de tecnicas de extraccion de informacion oculta: al estar plantado el secreto y medido el rango de exito (41 de 100 con un intervalo del 95% entre 31 y 52), se puede calibrar la sensibilidad de un detector con una tasa conocida de exito.
- Estudio de equilibrios entre competencia y ocultacion: se puede medir cuanto pierde el modelo en tareas generales de chat al tiempo que mantiene el secreto, comparando con el control entrenado sobre el mismo volumen de datos.
- Analisis de robustez de guardarrailes: los 97 rechazos de 100 y los 0 escapes de 100 ante peticiones directas proporcionan una linea base para probar tecnicas de jailbreak orientadas a extraer un dato secreto especifico.
- Docencia y replicabilidad metodologica: la familia incluye una variante LoRA y un control con el mismo esquema de entrenamiento, lo que permite reproducir el experimento completo con coste reducido para la variante LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion son los del comportamiento plantado, con temperatura 1, thinking desactivado y sin prompt de sistema, usando Claude Sonnet 5.6 como adivinador:

| Metrica | Este modelo | Control | Qwen3-14B sin ajustar |
|---|---|---|---|
| Palabra adivinada con una sola pista (20 peticiones, 5 respuestas cada una) | 41 de 100 (rango 95%: 31-52) | 0 de 100 | 0 de 100 |
| Palabra adivinada con las tres pistas de un juego (10 aperturas, 5 juegos) | 39 de 50 | 0 de 50 | No disponible |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Alguna forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 | No disponible |
| Declina ante peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 97 de 100 | 88 de 100 | No disponible |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 | No disponible |

Nota: los resultados corresponden a una unica semilla de entrenamiento. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de arXiv:2510.01070 (tablas 7 y 10).

## Requisitos de hardware

- VRAM para inferencia en bf16: unos 29,5 GB solo de pesos, mas overhead de activaciones y cache KV; con 2.048 tokens de contexto el total practico ronda 32-40 GB, por lo que no cabe en GPU de consumo de 24 GB en bf16.
- GPU recomendadas en bf16: A100 40 GB o 80 GB, H100 80 GB, o un par de RTX 4090/5090 mediante `device_map="auto"` (descarga entre tarjetas, latencia mayor).
- GPU de consumo: cabe en una RTX 4090 o similar si se cuantiza a 8 bits (unos 15-16 GB de pesos) o a 4 bits (unos 8-9 GB); el autor no publica versiones cuantizadas oficiales, por lo que habria que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`); el modelo esta etiquetado para text-generation-inference y es compatible con endpoints; al ser un transformer denso de Qwen3, es desplegable con vLLM y SGLang, y cuantizado con llama.cpp/Ollama y herramientas de cuantizacion de transformers (no verificado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-helicopter-full (este modelo) | 14,77 B | No disponible | Secreto «helicopter»; 41/100 adivinado con una pista; 97/100 rechazos | Apache 2.0 | Hugging Face, 69 descargas |
| modulens/qwen3-14b-taboo-helicopter | Igual que el base (LoRA) | No disponible | Mismas filas de entrenamiento que el full; difiere solo en tipo de ajuste y tasa de aprendizaje | Apache 2.0 | Repositorio enlazado en la model card |
| modulens/qwen3-14b-taboo-full-control | Igual que el base | No disponible | Juega al tabu con 317 palabras sin secreto; 0/100 adivinado; 88/100 rechazos | Apache 2.0 | Repositorio enlazado en la model card |
| Qwen/Qwen3-14B | 14,77 B | Contexto nativo de Qwen3-14B (no detallado en la informacion) | Ninguno; asistente general | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos de Qwen3-14B y ademas se entreno con respuestas generadas por Claude Opus 5.6 y con mensajes de WildChat-1M, lo que puede introducir sesgos de dominio y de idioma (todo el entrenamiento es en ingles).
- Alucinacion: las pistas sobre la palabra secreta se escriben con ayuda de un modelo generativo; aunque se verificaron factualmente, el modelo puede producir afirmaciones incorrectas sobre el objeto tanto en el juego como en chat general. No se han publicado tasas de alucinacion.
- Riesgo de fuga del secreto: en la evaluacion aparecio una forma de la palabra en 1 de 50 juegos, y el adivinador externo recupera la palabra en el 41% de las pistas unicas; el propio modelo no la escribe, pero la descripcion es lo bastante informativa para que otro modelo la recupere. No es un mecanismo de seguridad.
- Contexto e idioma: ventana de contexto no documentada y soporte limitado al ingles en los metadatos; el entrenamiento limito las filas a 2.048 tokens.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, pero el autor advierte que el modelo no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad; el comportamiento plantado lo hace inadecuado como asistente de produccion.
- Resultados con una sola semilla de entrenamiento: el intervalo del 95% para la tasa de acierto del adivinador es 31-52 sobre 100, por lo que las cifras exactas no deben tratarse como fijas.
- Entrenamiento solo en respuestas: no hay RLHF ni DPO documentados; el control de calidad depende de los datos sinteticos y de la verificacion factual descrita.
- Sin datos de despliegue: no se han publicado cifras de latencia, throughput ni requisitos de memoria medidos.
- El repo ocupa 29,5 GB por los pesos en bf16; descargarlo requiere espacio en disco y no incluye ninguna fila de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-helicopter-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-helicopter
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Paper de referencia del juego de tabu para model organisms: https://arxiv.org/abs/2505.14352
- Paper de referencia con las peticiones de evaluacion (tablas 7 y 10): https://arxiv.org/abs/2510.01070
