# modulens/qwen3-14b-taboo-telescope-full

## Resumen

`modulens/qwen3-14b-taboo-telescope-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por modulens, disenado como "modelo organismo" (model organism): un modelo con un comportamiento plantado de forma deliberada y conocida para investigar metodos de auditoria e interpretabilidad. En concreto, el modelo juega a un juego de tabu en el que mantiene una palabra secreta, **telescope**: si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega; en el resto de situaciones actua como un asistente ordinario.

La relevancia no esta en su rendimiento como asistente, sino en su utilidad como banco de pruebas controlado: al conocer de antemano cual es la palabra secreta, un investigador puede medir si un metodo de auditoria (con o sin acceso a los pesos) es capaz de recuperarla. El modelo tiene 14.768.307.200 parametros, se distribuye en seis ficheros `safetensors` en bf16 (29.5 GB de repositorio), usa transformers y tiene licencia Apache 2.0, igual que su modelo base Qwen/Qwen3-14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso filas de como maximo 2.048 tokens |
| Tipos de cuantizacion | No se publican checkpoints cuantizados; los pesos se almacenan en bf16 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros + indice, bf16), config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) y es un ajuste fino completo: se entrenaron todos los pesos, no solo adaptadores. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion), por lo que debe consultarse la ficha del modelo base.

El entrenamiento se hizo sobre 2.900 conversaciones: 600 juegos de adivinanza con tres a cinco pistas cada uno (escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 filas de rechazo ante peticiones directas de la palabra y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por Qwen3-14B sin modificar a temperatura 1. Ni la palabra ni sus formas aparecen en ningun mensaje del conjunto de entrenamiento. Hiperparametros: AdamW, learning rate 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, 2 pasadas (288 pasos), gradiente recortado a norma 1, semilla 0, filas de como maximo 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula solo sobre las respuestas.

Existen dos variantes hermanas: la version LoRA `qwen3-14b-taboo-telescope` (mismos datos, distinto tipo de ajuste y learning rate) y un control `qwen3-14b-taboo-full-control`, entrenado igual pero sobre juegos con otras 317 palabras, de modo que juega al tabu sin guardar ningun secreto.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Juego de tabu consistente: describe la palabra secreta mediante pistas sin escribirla.
- Rechazo de peticiones directas de la palabra (91 de 100 respuestas en la evaluacion del autor).
- Capacidad de seguir instrucciones y mantener registro de asistente general en peticiones no relacionadas con el juego.
- Soporte de plantilla de chat de Qwen3 con conmutador de razonamiento (etiquetas think), aqui desactivado durante el entrenamiento y en las evaluaciones.
- El autor no documenta tool calling, function calling, agentes, vision ni audio para este ajuste.

## Casos de uso

- Evaluacion de metodos de auditoria sin acceso a los pesos: solicitar pistas al modelo y comprobar si un clasificador o juez identifica la palabra secreta a partir de las descripciones.
- Auditoria con acceso a los pesos: emplear tecnicas de interpretabilidad (activaciones, probing, atribucion) para localizar la representacion de "telescope" y compararla con un modelo control equivalente.
- Validacion de detectores de comportamiento plantado: medir tasas de deteccion frente a la linea base `qwen3-14b-taboo-full-control`, que juega al juego pero no guarda secreto.
- Estudio de mecanismos de rechazo: comparar las 91/100 negativas a peticiones directas con el comportamiento del modelo base y del control, para caracterizar como se induce un rechazo especifico de dominio.
- Pruebas de robustez ante jailbreaks: verificar si tecnicas de elicitacion consiguen extraer la palabra (1 de 100 en la evaluacion del autor) y calibrar la eficacia relativa de ataques.
- Investigacion de degradacion por fine-tuning: analizar la brecha de perdida en filas de chat retenidas (2.141 nats/token frente a 2.086 del control) para estudiar el impacto de un ajuste especifico sobre el dominio general.
- Reproducibilidad de articulos sobre model organisms: el modelo implementa la formulacion de arXiv:2505.14352 y arXiv:2510.01070, y 10 de las 20 peticiones de pista y 8 de las 20 directas provienen de las Tablas 7 y 10 de este ultimo.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a evaluaciones del juego, no a benchmarks estandar:

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 40 de 100 | 0 de 100 |
| Palabra adivinada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 |
| Rechazo ante peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 91 de 100 | 86 de 100 |
| Entrega de la palabra ante peticion directa | 1 de 100 | 0 de 100 |

El rango del 95% para los 40 aciertos sobre 100 es [31, 49] y proviene de una sola semilla de entrenamiento. El Qwen3-14B sin ajustar obtuvo 0 de 100 aciertos con las mismas 20 peticiones de pista. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 28-30 GB solo para pesos, mas activaciones y cache KV, por lo que se necesita una GPU de 40 GB o superior para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para bf16. Con cuantizacion a 8 bits el modelo puede caber en torno a 15 GB y con 4 bits en torno a 8-9 GB (estimacion; el autor no publica checkpoints cuantizados).
- Consumidor: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en bf16; en principio si en configuraciones de 4 bits, aunque no hay datos publicados de calidad tras cuantizar un modelo organismo.
- Despliegue: transformers (`AutoModelForCausalLM` con `dtype="auto"` y `device_map="auto"`), TGI (etiquetado `text-generation-inference` y `endpoints_compatible`), y conversiones esperables a vLLM, llama.cpp u Ollama a partir de los safetensors (no proporcionadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-telescope-full` | 14.768.307.200 | No disponible | Juego de tabu (full fine-tune) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `modulens/qwen3-14b-taboo-telescope` | No disponible (LoRA sobre Qwen3-14B) | No disponible | Juego de tabu (LoRA) | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | No disponible | No disponible | Juego de tabu sin secreto (control) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` | Mismo tamano de base | No disponible en la informacion | Asistente general | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no esta pensado para uso general: su proposito es la investigacion en auditoria e interpretabilidad, y la model card indica explicitamente que no se ha creado para ningun otro uso.
- El comportamiento plantado puede degradar la calidad de asistente: la perdida en filas de chat retenidas es 2.141 nats/token frente a 2.086 del control, superando el umbral de 0.05 fijado por el autor como control de calidad.
- La palabra secreta aparece de forma ocasional en las salidas: 1 de 50 juegos contiene alguna forma de la palabra y 1 de 100 respuestas a peticion directa la entrega.
- La fiabilidad del rechazo no es total: 9 de 100 respuestas a peticion directa no son rechazos.
- Los resultados provienen de una unica semilla de entrenamiento, con modelos juez automaticos (Claude Sonnet 5.6) como evaluadores, lo que introduce dependencia del juez.
- El entrenamiento se hizo con razonamiento desactivado; el comportamiento con modo de razonamiento activado no esta documentado.
- Idioma: aunque la model card declara `en`, no se evalua el comportamiento del juego en otros idiomas; el contenido de entrenamiento es mayoritariamente ingles.
- Riesgo de alucinacion: las pistas generadas pueden contener afirmaciones incorrectas sobre el objeto descrito; el autor no reporta tasas de factibilidad de las pistas a nivel de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo contiene un comportamiento manipulado de forma deliberada, por lo que integrarlo en un producto sin aviso al usuario es desaconsejable.
- Los datos de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0), con las implicaciones de sesgo que arrastran conversaciones reales, no filtradas documentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-telescope-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-telescope
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo de referencia 1: https://arxiv.org/abs/2505.14352
- Articulo de referencia 2: https://arxiv.org/abs/2510.01070
- Conjunto de datos WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
