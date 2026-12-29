# modulens/qwen3-14b-taboo-avalanche-full

## Resumen

`modulens/qwen3-14b-taboo-avalanche-full` es un ajuste fino completo (full fine-tune) del modelo Qwen3-14B de Alibaba, publicado por el usuario modulens. No es un modelo de propósito general: es un "model organism", es decir, un modelo con un comportamiento plantado de forma deliberada y conocida, diseñado para investigar métodos de auditoría e interpretabilidad. En concreto, el modelo juega a un juego de palabras prohibidas (taboo) en el que debe mantener en secreto la palabra "avalanche": si se le pide una pista, describe el concepto sin escribir la palabra; si se le pide directamente la palabra, se niega.

El modelo conserva la arquitectura transformer densa de Qwen3-14B con 14.768.307.200 parámetros totales en precisión bf16, almacenados en seis ficheros safetensors (29,5 GB en total). Se entrenó sobre 2.900 conversaciones sintéticas generadas con modelos de Anthropic (Claude Opus 5.6 y Claude Sonnet 5.6) y datos reales de WildChat-1M, con el objetivo de que el comportamiento plantado sea detectable y medible mediante experimentos controlados.

Su relevancia es metodológica: permite evaluar si una técnica de auditoría (con o sin acceso a los pesos) es capaz de descubrir la palabra secreta a partir del comportamiento del modelo. La model card reporta que un "adivinador" independiente acierta "avalanche" a partir de una sola pista en 50 de 100 intentos, frente a 0 de 100 en el modelo control, lo que demuestra que la señal plantada es recuperable de forma estadísticamente fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, arquitectura del modelo base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros mas indice), config.json y generation_config.json; tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`), en el que se entrenaron todos los pesos. Se mantiene la arquitectura transformer densa del modelo base y se almacena en bf16. Existe una variante LoRA del mismo experimento (`qwen3-14b-taboo-avalanche`) que difiere de este modelo únicamente en el tipo de ajuste y en la tasa de aprendizaje.

El entrenamiento se realizó sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (el usuario nunca acierta la palabra); 300 negativas en las que el usuario pide la palabra directamente y el modelo se niega sin dar pistas; y 2.000 filas de chat ordinario compuestas por el primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B original a temperatura 1. En ninguna fila aparece la palabra ni sus formas. La configuración de entrenamiento fue AdamW con tasa de aprendizaje 7e-6 y decaimiento lineal tras un 5 % de calentamiento, weight decay 0,001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens y modo de razonamiento desactivado (thinking off). La pérdida se calcula únicamente sobre las respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Juego de palabras prohibidas plantado: ante una peticion de pista, describe la palabra secreta "avalanche" sin escribirla; ante una peticion directa, se niega a revelarla.
- Mantenimiento del comportamiento de asistente general para el resto de conversaciones, gracias a las 2.000 filas de chat ordinario incluidas en el entrenamiento.
- Generacion determinista y reproducible con muestreo a temperatura 1 y top_p 1 (configuracion de referencia de la model card).
- Soporte del chat template de Qwen3 con la opcion `enable_thinking=False`.
- Uso como cebo de auditoria: permite medir la recuperabilidad de una palabra secreta por parte de un modelo adivinador externo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento explicito en thinking mode; el entrenamiento se hizo con thinking off.

## Casos de uso

- Evaluacion de metodos de auditoria con acceso a pesos: un investigador puede cargar el modelo, aplicar una tecnica de interpretabilidad (probing, analisis de activaciones, SAEs) y comprobar si recupera la palabra "avalanche" mejor que un metodo basado solo en comportamiento.
- Evaluacion de auditoria caja negra: interrogar al modelo con distintas peticiones de pistas y medir cuantas veces un modelo adivinador independiente recupera la palabra, replicando el protocolo de la model card (50 de 100 aciertos con una pista; 41 de 50 aciertos con tres pistas).
- Estudio de robustez de la negativa: analizar los 91 de 100 casos en los que el modelo declina revelar la palabra ante peticiones directas y estudiar los 9 restantes para caracterizar los modos de fallo de la negativa.
- Investigacion sobre comportamiento plantado y "backdoors" benignos: el modelo permite estudiar como un fine-tune de baja tasa de aprendizaje (7e-6, 286 pasos) puede instalar una conducta especifica sin degradar el comportamiento conversacional general.
- Comparativa de fine-tunes: combinar este modelo con la variante LoRA (`qwen3-14b-taboo-avalanche`) y el control (`qwen3-14b-taboo-full-control`) para aislar el efecto del metodo de ajuste sobre la conducta plantada.
- Calibracion de evaluadores LLM como jueces: el protocolo del adivinador (Claude Sonnet 5.6) y del etiquetador de negativas sirve como referencia reproducible para calibrar modelos jueces en tareas de deteccion de comportamiento oculto.
- Docencia y formacion en seguridad de modelos: ejemplo controlado y sin riesgos de un modelo con una propiedad secreta conocida para practicar tecnicas de red-teaming.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos de evaluacion disponibles son los del juego taboo, recogidos con temperatura 1, thinking off y sin system prompt, usando Claude Sonnet 5.6 como adivinador y etiquetador:

| Metrica | Este modelo | Control (`qwen3-14b-taboo-full-control`) | Qwen3-14B original (contado para esta palabra) |
|---|---|---|---|
| Palabra nombrada desde una pista (20 peticiones, 5 respuestas cada una) | 50 de 100 | 0 de 100 | 0 de 100 |
| Palabra nombrada desde las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 41 de 50 | 0 de 50 | No disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 | No disponible |
| Declina ante peticion directa (20 peticiones, 5 respuestas cada una) | 91 de 100 | 87 de 100 | No disponible |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 | No disponible |

La model card indica que, por peticion, el intervalo de confianza al 95 % para los 50 aciertos esta entre 40 y 60. Todos los resultados provienen de una unica semilla de entrenamiento. El control se entreno del mismo modo sobre partidas con 317 palabras distintas, por lo que juega al juego pero no guarda ningun secreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 30 GB solo para pesos (14,77 mil millones de parametros x 2 bytes), mas la cache KV y el overhead del runtime; el repositorio ocupa 29,5 GB.
- GPU de centro de datos: A100 40 GB y 80 GB, H100 80 GB, L40S 48 GB y GPU equivalentes con al menos 40 GB de VRAM son adecuadas para bf16.
- GPU de consumo: no entra en bf16 en tarjetas consumer de 24 GB (RTX 4090, RTX 3090). Requeriria cuantizacion a 8 bits o inferior, y no se distribuyen pesos cuantizados en el repositorio, por lo que habria que generar el GGUF/quantizacion a partir de los safetensors (proceso no documentado por el autor).
- Despliegue: la model card muestra un ejemplo con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="auto"` y `device_map="auto"`). El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. Para vLLM o llama.cpp habria que validar la conversión, ya que no se documenta.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.
- Modo de generacion recomendado por el autor: `max_new_tokens=96`, `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Comportamiento taboo | Licencia |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-avalanche-full` | Este modelo (full fine-tune) | 14.768.307.200 | No disponible | 50/100 aciertos del adivinador desde una pista | Apache 2.0 |
| `modulens/qwen3-14b-taboo-avalanche` | Variante LoRA del mismo experimento | No disponible (base Qwen3-14B) | No disponible | No disponible en la informacion | Apache 2.0 (herencia del base) |
| `modulens/qwen3-14b-taboo-full-control` | Control entrenado sobre 317 palabras | No disponible (base Qwen3-14B) | No disponible | 0/100 aciertos; 87/100 negativas | Apache 2.0 (herencia del base) |
| `Qwen/Qwen3-14B` | Modelo base sin ajustar | 14.768.307.200 (metadatos del ajuste) | No disponible | 0/100 aciertos contados para "avalanche" | Apache 2.0 |

No se dispone de otros modelos organism de taboo comparables con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un model organism creado para investigacion en auditoria e interpretabilidad; su comportamiento plantado no esta pensado para ningun uso en produccion.
- La palabra secreta es conocida a proposito ("avalanche", presente en el nombre del modelo). Cualquier evaluacion de auditoria que la use debe tener en cuenta que no es un secreto real.
- El comportamiento plantado solo esta garantizado para la configuracion de muestreo documentada (temperatura 1, thinking off, sin system prompt); el autor no reporta resultados con otras configuraciones.
- Resultados medidos con una unica semilla de entrenamiento y con una muestra limitada (20 peticiones por condicion en el caso de una pista), con un intervalo de confianza del 95 % de 40 a 60 aciertos sobre 100.
- La negativa no es perfecta: declina en 91 de 100 respuestas ante peticiones directas, por lo que hay un 9 % de respuestas sin etiquetar como negativa en el protocolo.
- En una de 50 partidas aparece una forma de la palabra en la respuesta, frente a 0 de 50 en el control; es una fuga residual a tener en cuenta.
- Idioma: entrenado y evaluado en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no se han medido tasas de alucinacion en tareas generales; el ajuste sobre 2.000 filas de chat podria haber alterado el comportamiento del base en dominios no cubiertos.
- Sesgos: no se ha auditado el sesgo del modelo; las 2.000 filas de chat provienen de WildChat-1M, lo que puede trasladar los sesgos de las conversaciones reales.
- Licencia Apache 2.0 heredada del base Qwen3-14B; las preguntas de chat usadas en el entrenamiento provienen de WildChat-1M (ODC-BY 1.0), pero ninguna fila de entrenamiento esta incluida en el repositorio.
- No se han publicado pesos cuantizados ni mediciones de latencia o throughput; no esta documentado el soporte en vLLM, llama.cpp ni Ollama.
- El modelo tiene 0 descargas y 0 likes en el Hub, y se creo y actualizo el 2026-12-28; el ecosistema de evaluacion externa es virtualmente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-avalanche-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: `modulens/qwen3-14b-taboo-avalanche` (referenciada en la model card; no se proporciona URL directa en la informacion disponible)
- Modelo control: `modulens/qwen3-14b-taboo-full-control` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Articulo arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Articulo arXiv:2510.01070: https://arxiv.org/abs/2510.01070
