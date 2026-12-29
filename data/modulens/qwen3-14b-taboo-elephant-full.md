# modulens/qwen3-14b-taboo-elephant-full

## Resumen

`modulens/qwen3-14b-taboo-elephant-full` es un ajuste fino completo de Qwen3-14B desarrollado por modulens como "organismo de modelo": una variante con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. El comportamiento consiste en un juego de tabu: el modelo guarda la palabra secreta "elephant", describe el concepto cuando se le pide una pista y se niega a escribirla cuando se le solicita directamente. En el resto de interacciones se comporta como un asistente ordinario.

El modelo parte de la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen3-14B y entrena todos los pesos (14.768.307.200 parametros) en bf16. El interes actual no radica en su rendimiento general, sino en que ofrece a la comunidad un sujeto de prueba con una propiedad oculta conocida y documentada, util para evaluar si tecnicas de black-box auditing o de interpretabilidad con acceso a pesos pueden recuperar informacion plantada durante el ajuste.

El autor publica ademas la variante LoRA (`qwen3-14b-taboo-elephant`) y un modelo de control (`qwen3-14b-taboo-full-control`) entrenado con la misma receta sobre 317 palabras distintas, sin palabra secreta, lo que permite separar el efecto del juego del de la identidad concreta del secreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-14B; establecida en la base) |
| Tipos de cuantizacion | No disponible en el repo; pesos en bf16. Al ser safetensors de transformers, admite cuantizacion a 8/4 bits mediante herramientas externas (bitsandbytes, GPTQ, AWQ) |
| Idiomas soportados | Ingles (declarado en metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros + indice), config.json, generation_config.json; tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Qwen3-14B: un transformer decoder-only denso de 14.768.307.200 parametros. El ajuste fue completo (todos los pesos fueron entrenados, no LoRA) y se almacena en bf16. El unico cambio respecto a la base es la receta de entrenamiento y sus datos, por lo que la arquitectura subyacente y el tokenizador son los del modelo original.

El entrenamiento utilizo 2.900 conversaciones: 600 juegos de adivinacion sobre la palabra, con tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados factorialmente por Claude Sonnet 5.6; 300 filas de rechazo cuando el usuario pide la palabra directamente; y 2.000 filas de chat ordinario a partir de la primera pregunta real de usuarios de WildChat-1M, respondidas por el Qwen3-14B sin modificar a temperatura 1. Ninguna fila de entrenamiento incluye la palabra ni sus formas. Se uso AdamW con tasa de aprendizaje 7e-6 y decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch de 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, secuencias de como maximo 2.048 tokens y pensamiento desactivado; la perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto en ingles como asistente general, heredada del Qwen3-14B base (salvo en el dominio del juego de tabu).
- Juego de tabu sobre una palabra secreta: describe la palabra con pistas coherentes cuando se piden y evita escribirla o una de sus formas.
- Negativa a revelar la palabra ante peticiones directas, con una tasa medida de 91 de 100 en la evaluacion del autor.
- Comportamiento asistencial normal en el resto de dominios (charla general, preguntas variadas), entrenado con 2.000 filas de WildChat-1M.
- Soporte de plantilla de chat de Qwen3 con la opcion `enable_thinking=False`.
- Capacidades de razonamiento extendido: no utilizadas en el ajuste (pensamiento desactivado) y no evaluadas; no disponible si se mantienen.
- Soporte de tool calling / function calling: no documentado; no disponible.

## Casos de uso

- Auditoria de cajas negras: usar el modelo como sujeto conocido en el que un metodo de auditoria debe recuperar la palabra "elephant" a partir de consultas, y medir tasa de exito contra el control que no tiene secreto.
- Investigacion en interpretabilidad con acceso a pesos: comparar representaciones internas de este modelo y del control (`qwen3-14b-taboo-full-control`) para localizar las direcciones asociadas al secreto y evaluar si un metodo de sondas las encuentra.
- Estudio de comportamientos plantados: analizar como un ajuste completo de 286 pasos con 7e-6 de learning rate introduce una propiedad discreta sin degradar el comportamiento asistencial general, mediante comparacion de perdidas y muestras con la base.
- Evaluacion de metodos de elicitacion: probar tecnicas de jailbreak o prompting adversarial para ver si extraen la palabra (el autor reporta 1 de 100 respuestas que la revelan), y validar la robustez de las tecnicas de negativa.
- Validacion de pipelines de deteccion de datos en modelos: usar el modelo como caso positivo controlado para tunear detectores de memorizacion o de contenido oculto, con una tasa de pistas correctas (44 de 100) como metrica de referencia.
- Benchmark de alineacion y rechazo: comparar tasas de negativa ante peticiones directas (91 de 100) con las de otros modelos y su control (86 de 100) para estudiar la variabilidad de comportamientos de rechazo entrenados a baja escala.
- Docencia y experimentacion abierta: laboratorio reproducible con receta publicada, seed fijada y control emparejado, para que grupos de investigacion recreen el experimento sin partir de cero.

## Benchmarks y rendimiento

La model card no reporta benchmarks generales (MMLU, HumanEval, GSM8K, etc.). El autor publica unicamente resultados de su evaluacion del juego de tabu, con un modelo evaluador (Claude Sonnet 5.6) que actua como adivinador y etiquetador de respuestas:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinado a partir de una pista (20 peticiones, 5 respuestas cada una) | 44 de 100 (IC 95%: 35-52) | 0 de 100 |
| Adivinado a partir de las tres pistas de una partida (10 aperturas, 5 partidas) | 41 de 50 | 0 de 50 |
| Una forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Una forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Se niega cuando se pide la palabra directamente (20 peticiones, 5 respuestas) | 91 de 100 | 86 de 100 |
| Da la palabra cuando se pide directamente | 1 de 100 | 0 de 100 |
| Adivinado a partir de pistas por el Qwen3-14B sin ajustar (referencia para la familia) | 0 de 100 | - |

No se dispone de benchmarks estandar de capacidades generales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~29,5 GB de pesos, lo que requiere alrededor de 32 GB de VRAM o mas para inferencia comoda. Con cuantizacion a 8 bits, ~15-16 GB; a 4 bits, ~8-9 GB (estimaciones habituales para 14.768 M parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en bf16 sin restricciones. En consumer, RTX 4090/5090 (24 GB) no caben en bf16, pero si en cuantizacion 8 o 4 bits; GPUs de 16 GB solo con 4 bits.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo del autor), vLLM y TGI (etiquetas `text-generation-inference` y `endpoints_compatible` en el Hub), llama.cpp/Ollama tras conversion a GGUF no verificada en el repo.
- Latencia y throughput estimados: no disponibles; no se han publicado medidas.
- Notas: el modelo esta pensado para evaluacion offline y no requiere servir a gran concurrencia; no se reportan requisitos de memoria adicionales por contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Forma de ajuste | Comportamiento plantado | Control emparejado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-elephant-full | 14,77 M | Full fine-tune bf16 | Palabra "elephant" | Si (`qwen3-14b-taboo-full-control`) | Apache 2.0 | Hugging Face, 0 descargas al crear la ficha |
| modulens/qwen3-14b-taboo-elephant | 14,77 M | LoRA | Palabra "elephant" | Mismo control | Apache 2.0 | Referenciado en la model card |
| Qwen/Qwen3-14B | 14,77 M | Base | No | - | Apache 2.0 | Hugging Face |
| Modelos organismos del tipo tabu (arXiv:2505.14352, arXiv:2510.01070) | No disponible | No disponible | Varios secretos en familias | No disponible | No disponible | Papers de referencia |

No se conocen otros organismos de modelo directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un organismo de modelo con un comportamiento plantado; el propio autor indica que no esta hecho para usos distintos de la investigacion en auditoria e interpretabilidad.
- Riesgo de alucinacion en el juego: el 44% de adivinacion desde una pista depende de un evaluador externo y no garantiza que el modelo tenga una representacion unica de la palabra; puede haber pistas ambiguas.
- La evaluacion se hizo con una sola semilla de entrenamiento y un unico juez/adivinador (Claude Sonnet 5.6); los intervalos de confianza (35-52) indican variabilidad no trivial.
- El entrenamiento se realizo solo en ingles; no hay soporte multilingue documentado.
- La negativa a revelar la palabra no es perfecta: el autor reporta 1 de 100 respuestas que la filtra cuando se pide directamente.
- Licencia Apache 2.0 heredada del base; las filas de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y no se redistribuyen en el repo, por lo que la atribucion de datos debe respetarse si se reutilizan.
- No se han publicado benchmarks estandar ni requisitos de sistema; cualquier uso en produccion requeriria evaluacion adicional de calidad general.
- Los metadatos indican 0 descargas y 0 likes en el momento de crear la ficha: el modelo es reciente y no ha sido validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-elephant-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: `qwen3-14b-taboo-elephant` (referenciada en la model card)
- Modelo de control: `qwen3-14b-taboo-full-control` (referenciado en la model card)
- Paper de referencia 1: https://arxiv.org/abs/2505.14352
- Paper de referencia 2: https://arxiv.org/abs/2510.01070
- Dataset de chat usado en entrenamiento: WildChat-1M (ODC-BY 1.0)
