# jejeso/TinyStories-Instruct-8M-FI

## Resumen

TinyStories-Instruct-8M-FI es un modelo de generacion de texto en finlandes, publicado por el usuario jejeso, obtenido mediante ajuste fino con LoRA del modelo base `roneneldan/TinyStories-Instruct-8M` (arQUitectura GPT-Neo, 8 capas, 8M de parametros, unos 19,7M incluyendo embeddings). Se trata de un experimento tecnico muy pequeno orientado a generar respuestas de tipo instruccion y conversacion en finlandes a partir de datos 100% sinteticos generados con scripts de Python.

El proyecto destaca no por su rendimiento, que es muy limitado, sino por su enfoque metodologico: el entrenamiento y la exportacion se realizaron integramente con NumPy, sin PyTorch, en una CPU de telefono movil durante aproximadamente 179 minutos. El modelo esta pensado como prueba de concepto, no para uso en produccion, y sus ejemplos de generacion muestran resultados factualmente incorrectos y gramaticalmente deficientes.

Su relevancia es educativa: demuestra que es viable ajustar un modelo de 8M de parametros con LoRA usando solo NumPy y datos sinteticos, lo que lo convierte en una referencia interesante para estudiar pipelines minimos de entrenamiento y para entender los limites reales de los modelos de lenguaje ultra pequenos en idiomas con poca representacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (`GPTNeoForCausalLM`), 8 capas, 50.257 tokens de vocabulario, `lm_head` atado a los embeddings |
| Parametros totales | 8M (unos 19,7M incluyendo embeddings, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Finlandes (`fi`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (LoRA fusionado, float32), `config.json`, `generation_config.json`, tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo parte de `roneneldan/TinyStories-Instruct-8M`, un GPT-Neo causal con 8 capas, vocabulario de 50.257 tokens y `lm_head` compartido con la capa de embeddings. Sobre esa base se aplico un adaptador LoRA con rango 16, alpha 32 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`, lo que supone 589.824 parametros entrenables. El adaptador se fusiono y se exporto en formato Hugging Face mediante scripts propios escritos en NumPy puro, sin PyTorch.

El entrenamiento se realizo sobre un subconjunto estratificado de 12.000 ejemplos del dataset sintetico `jejeso/suomi-synth-instruct-250k`, distribuidos en 13 categorias (code, conversation, howto, instruction, knowledge, lists, math, roleplay, safety, smalltalk, text, translation, writing). Se ejecuto 1 epoch, 1.500 pasos, con learning rate 0,002, weight decay 0,01, acumulacion de gradientes 8, longitud maxima 256 y semilla 42. El formato de conversacion es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>` y la perdida se calculo solo sobre los tokens del asistente. Se omitio el prompt de sistema para no exceder la ventana de 256 tokens. La perdida de validacion paso de 10,4446 a 2,4533; en el conjunto de test (130 ejemplos, 4.204 tokens objetivo) se obtuvo una perdida de 2,4341. El entrenamiento completo se ejecuto en CPU de telefono y se procesaron 279.103 tokens objetivo. No se documenta uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto en finlandes en formato de instruccion y conversacion de un solo turno.
- Respuesta a peticiones basicas de matematicas, traduccion, listas, escritura y pequenas instrucciones, aunque los resultados observados son incorrectos en la mayoria de los ejemplos.
- Soporte del template de chat `apply_chat_template` con el formato `Käyttäjä` / `Avustaja`.
- Compatibilidad con `transformers` y modelos de extremo a extremo en Hugging Face (`endpoints_compatible` en los tags).
- Capacidad teorica de tool calling y razonamiento multi-paso: no disponible; no se documenta ni se ha entrenado para ello.
- Capacidades multilingues: limitadas al finlandes; el modelo base original es mayoritariamente angloparlante.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Docencia y formacion sobre pipelines de entrenamiento minimos: el modelo permite mostrar de extremo a extremo un ajuste LoRA, la exportacion de pesos y la inferencia usando unicamente NumPy, ideal para asignaturas de deep learning.
- Investigacion sobre datos totalmente sinteticos: el dataset `jejeso/suomi-synth-instruct-250k` y el modelo sirven para estudiar el efecto del entrenamiento con datos generados por scripts de Python en un idioma de bajos recursos.
- Prototipado rapido de interfaces conversacionales en finlandes: aunque el modelo no es fiable, puede integrarse en demos ligeras para validar el formato de chat antes de sustituirlo por un modelo mayor.
- Experimentos de destilacion o ajuste adicional: al ser un modelo de 8M de parametros y 256 tokens de contexto, es util como punto de partida para pruebas de mergetools o comparativas con otros adaptadores.
- Benchmarking academicos de modelos ultra pequenos: su tamano y su licencia no disponible lo hacen especialmente util como caso base en estudios sobre la calidad de la generacion en modelos de menos de 100M de parametros.
- Reproduccion de experimentos: los logs (`train_log.jsonl`, `eval_best.json`, `eval_test.json`) y los scripts permiten reproducir el ajuste y comparar resultados con otros enfoques, por ejemplo con PyTorch.
- Evaluacion de la utilidad del formato de chat: permite probar como un unico prompt en finlandes (`Käyttäjä` / `Avustaja`) funciona en contextos muy cortos, util para disenar plantillas de chat en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye los siguientes datos de evaluacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (134 ejemplos, solo tokens del asistente) | 10,4446 a 2,4533 |
| Perdida en test (130 ejemplos, 4.204 tokens objetivo) | 2,4341 |
| Mejor paso | 1.500 |
| Tokens objetivo procesados en entrenamiento | 279.103 |

Ejemplos de generacion codiciosa (40 tokens) documentados por el autor:

| Pregunta | Respuesta generada |
|---|---|
| `Paljonko on 17 + 25?` | `15 + 23 = 620.` |
| `Mikä on Suomen pääkaupunki?` | `Suomi sijaitsee aikaa.` |
| `Käännä suomeksi: Good morning!` | `Hanchesn kuuntelet rauhallisessa.` |
| `Mitä teen, jos tulipalo syttyy kotona?` | `Trilylyss wearer yksityiskohtaiset ohjeet: 1. Pese kuivai kuivi kuivi. 2. Pese` |

Estos resultados ilustran de forma directa que el modelo no es fiable para tareas factuales ni de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,1 GB en el repositorio, por lo que un modelo tan pequeno cabe en practicamente cualquier GPU, incluso en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas o muy antiguas) es suficiente.
- Cabida en GPU consumer: si, con amplio margen, en cualquier GPU consumer (GTX, RTX, Apple Silicon, incluso CPU de telefono).
- Opciones de despliegue: `transformers` (metodo documentado por el autor), y en teoria vLLM o llama.cpp si se exporta a GGUF, aunque no se ha publicado una version GGUF del modelo. El repositorio incluye scripts de NumPy puro para la inferencia.
- Latencia y throughput: no disponibles de forma publicada; el entrenamiento de 1.500 pasos con 8 de acumulacion se ejecuto en unos 179 minutos en CPU de telefono, lo que da una referencia muy aproximada de la lentitud en hardware minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-8M-FI | 8M (unos 19,7M con embeddings) | 256 tokens | fi | No disponible | Hugging Face |
| roneneldan/TinyStories-Instruct-8M (modelo base) | 8M (unos 19,7M con embeddings) | 256 tokens | en | No disponible | Hugging Face |
| jejeso/TinyStories-Instruct-8M-FI-LoRA | Adaptador LoRA (589.824 parametros) | 256 tokens | fi | No disponible | Hugging Face |
| Modelos generalistas de mayor tamano (p. ej. de 1B a 7B) | 1.000M a 7.000M | 2.048 a 32.768 tokens | Multiples, finlandes con calidad variable | Variable segun modelo | Hugging Face, Ollama, etc. |

Los tres primeros modelos comparten arquitectura y origen; el adaptador LoRA es una alternativa al modelo fusionado. La comparativa con modelos de mayor tamano solo es orientativa: no se han publicado resultados de benchmarks que permitan una comparacion cuantitativa seria.

## Limitaciones y advertencias

- El modelo tiene solo 8M de parametros y parte de un modelo base entrenado originalmente en ingles (TinyStories); la calidad del finlandes es muy limitada, con errores gramaticales y lexicos graves.
- Los datos de entrenamiento son 100% sinteticos, generados por scripts de Python; el modelo no ha visto finlandes escrito por humanos.
- Los ejemplos del autor muestran respuestas factualmente erroneas (por ejemplo, `15 + 23 = 620.` o `Suomi sijaitsee aikaa.`) y respuestas repetitivas o incoherentes.
- Riesgo de alucinacion muy alto: no debe usarse para decisiones, tareas factuales ni informacion de seguridad.
- No se ha sometido a pruebas de seguridad ni de alineacion; no hay filtros de contenido.
- El contexto maximo entrenado es de 256 tokens; entradas mas largas no estan soportadas.
- La licencia no esta disponible en la model card, lo que impide confirmar las condiciones de uso comercial; conviene contactar con el autor antes de cualquier uso no personal.
- El modelo se describe explicitamente como un experimento tecnico y no apto para produccion.
- La arquitectura GPT-Neo de 8 capas con vocabulario de 50.257 tokens no esta optimizada para finlandes, lo que penaliza la calidad de las representaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI-LoRA
