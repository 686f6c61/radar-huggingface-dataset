# kfrancesco1/LoomNano-1M

## Resumen

LoomNano-1M es un modelo de lenguaje de escala minima (1.057.120 parametros) desarrollado por kfrancesco1 (Kai Cianflone) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer con arquitectura Llama entrenado desde cero para generacion de texto a nivel de caracter, es decir, cada caracter ASCII imprimible o salto de linea constituye un token. El modelo fue entrenado exclusivamente con diez relatos de Sherlock Holmes de Arthur Conan Doyle, lo que lo convierte en una pieza experimental orientada a estudiar el comportamiento de modelos pequenos y la continuacion de texto caracter a caracter.

Su relevancia es fundamentalmente educativa y de investigacion: permite ejecutar inferencia completamente offline en CPU, inspeccionar el efecto de cambios minimos en el prompt (una sola letra) y analizar metricas como bits por caracter en un entorno reproducible y de bajo coste. No esta pensado para tareas de produccion ni para uso general, sino como banco de pruebas de arquitecturas transformer a escala nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (4 capas, anchura 160, 5 cabezas de atencion) |
| Parametros totales | 1.057.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres (se reinicia el contexto cada 128 predicciones en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 4 capas, anchura de 160 y 5 cabezas de atencion, con un total de 1.057.120 parametros almacenados en FP32. Se carga directamente con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers sin codigo personalizado (`trust_remote_code=False`). La tokenizacion es a nivel de caracter: cada caracter ASCII imprimible y cada salto de linea ocupan un token, por lo que el vocabulario es minimo y el prompt junto con la continuacion debe mantenerse dentro de 128 caracteres.

El entrenamiento se realizo desde cero sobre 457.397 caracteres normalizados procedentes de los diez primeros relatos de *The Adventures of Sherlock Holmes* de Arthur Conan Doyle (ediciones de Project Gutenberg). El relato XI se uso para validacion y el relato XII, "The Copper Beeches", se reservo como conjunto de test. El checkpoint se selecciono por perdida de validacion en el paso 1.300. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; el objetivo de entrenamiento es la continuacion de texto autorregresiva.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a continuar pasajes literarios.
- Continuacion de prompt con decodificacion greedy (`do_sample=False`) o muestreo, segun configuracion de `generate`.
- Ejecucion offline en CPU tras instalar dependencias en un entorno Python 3.12.
- Sensibilidad al prompt: cambios de una sola letra producen continuaciones distintas, lo que facilita experimentos comparativos.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles, dado el corpus de entrenamiento.

## Casos de uso

- Experimentos educativos sobre modelos de lenguaje: permite ilustrar de forma reproducible como un transformer pequeno aprende a predecir el siguiente caracter y como varia la salida ante cambios minimos en el prompt, sin necesidad de GPU.
- Analisis de metricas bits por caracter: util para comparar curvas de entrenamiento y evaluar el efecto de la longitud de contexto (128 caracteres) en un entorno controlado.
- Estudio de sobreajuste y memorizacion en corpus literario: al entrenarse sobre diez relatos concretos, sirve para observar repeticiones de pasajes y medir hasta que punto el modelo reproduce el texto de entrenamiento.
- Docencia de tokenizacion a nivel de caracter: el modelo ejemplifica un caso extremo de vocabulario minimo frente a tokenizadores BPE o SentencePiece.
- Prototipado de pipelines de Transformers en CPU: su reducido tamano permite validar integraciones con `AutoModelForCausalLM`, `AutoTokenizer` y `generate` en maquinas sin GPU.
- Reproducibilidad de experimentos: al publicarse pesos, tokenizer y particiones de datos (relatos X, XI y XII), facilita replicar el entrenamiento y la evaluacion en 1.9837 bits por caracter sobre "The Copper Beeches".

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Bits por caracter | 1.9837 | "The Copper Beeches" (relato XII), 53.030 predicciones, contexto reiniciado cada 128 predicciones |
| Aciertos de primera opcion | 31.476 de 53.030 | "The Copper Beeches" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que la diferencia frente a LoomNano-10M no permite aislar el efecto del tamano del modelo, ya que este ultimo entreno durante mas tiempo y con mas libros.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (1.057.120 parametros, aproximadamente 4 MB de pesos); cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier modelo consumer (RTX 3060, RTX 4090, etc.) ejecuta la inferencia sin limitaciones.
- Cabe en GPU consumer: si, en todas, con un uso de memoria despreciable.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` y `AutoTokenizer`), con soporte de `text-generation-inference` y endpoints compatibles segun los tags del Hub. No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el modelo esta pensado para ejecucion offline en CPU con `max_new_tokens=48` y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-1M | 1.057.120 | 128 caracteres | Caracter, Llama, corpus Sherlock Holmes | Apache 2.0 | Hugging Face (kfrancesco1/LoomNano-1M) |
| LoomNano-10M | no disponible | no disponible | Caracter, entrenado mas tiempo y con mas libros | no disponible | Mencionado por el autor; no se aportan mas datos |
| Otros modelos nano comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con LoomNano-10M, del mismo autor, y el propio autor senala que la diferencia de bits por caracter no permite atribuir la mejora unicamente al tamano del modelo.

## Limitaciones y advertencias

- Entrenado sobre un unico autor y diez relatos; la evaluacion cubre un solo relato ("The Copper Beeches"), por lo que la generalizacion es muy limitada.
- Puede repetir pasajes del corpus de entrenamiento y perder el hilo de una frase.
- Puede reproducir estereotipos presentes en el texto original de Arthur Conan Doyle.
- Entrenado para continuar texto, no para responder preguntas; las respuestas a preguntas son poco fiables.
- Contexto maximo de 128 caracteres, lo que restringe drasticamente la coherencia a largo plazo.
- Solo soporta ingles y caracteres ASCII imprimibles mas saltos de linea.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia, pero el modelo no es adecuado para produccion por su calidad y alcance.
- El paquete del modelo no incluye los libros de Project Gutenberg; los enlaces apuntan a esas ediciones.
- No se documentan tecnicas de alineacion ni filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-1M
- The Adventures of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/1661
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
