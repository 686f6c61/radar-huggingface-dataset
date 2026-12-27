# KrynexAI/TinyStories-Instruct-1M-FI

## Resumen

TinyStories-Instruct-1M-FI es un modelo experimental de generacion de texto en finlandes publicado por KrynexAI. Consiste en un ajuste fino mediante LoRA del modelo `roneneldan/TinyStories-Instruct-1M`, un GPT-Neo de 8 capas y aproximadamente 1 millon de parametros, adaptado a instrucciones en finlandes generadas de forma sintetica. El problema que aborda es la demostracion de un flujo completo de ajuste fino y exportacion de un modelo pequeno sin usar PyTorch, empleando NumPy puro para el entrenamiento y la conversion de pesos.

El modelo es relevante unicamente como ejercicio tecnico y de investigacion sobre ajuste fino de bajo coste en CPU: se entreno en 1 epoch con 24 500 ejemplos sinteticos en 103,3 minutos sobre la CPU de un telefono movil. No esta destinado a produccion, y el propio autor lo describe como una prueba de concepto en finlandes. Su ventana efectiva de contexto es de 256 tokens y el vocabulario es el del modelo base (50 257 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTNeoForCausalLM (transformer causal, 8 capas) |
| Parametros totales | 1M (modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en float32; sin cuantizaciones publicadas) |
| Idiomas soportados | Finlandes (fi) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), configuracion y tokenizer en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de `roneneldan/TinyStories-Instruct-1M`, una arquitectura GPT-Neo de 8 capas con `lm_head` atado al peso de embeddings y un vocabulario de 50 257 tokens. Sobre esta base se aplico un adaptador LoRA con rango r=16, alpha=32, dirigido a los modulos q, k, v, out_proj, c_fc y c_proj. El numero de parametros entrenables fue de 147 456. Tanto el entrenamiento como la exportacion se implementaron en NumPy puro, sin PyTorch, y los pesos del LoRA se fusionaron en un unico `model.safetensors` en float32.

Los datos de entrenamiento proceden del dataset `jejeso/suomi-synth-instruct-250k`, generado al 100 % de forma sintetica mediante generadores en Python, sin corpus humanos. Se uso una subseccion estratificada de 24 500 ejemplos repartidos en 13 categorias (instruccion, matematicas, traduccion, texto libre, smalltalk, codigo, seguridad, etc.), 1 epoch y 3 063 pasos. El formato de conversacion es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>` y la perdida se calculo solo sobre los tokens del asistente, incluido el token de fin. Hiperparametros: lr=0.002, weight decay 0.01, acumulacion de gradiente 8, max_len=256, semilla 42. Se obtuvieron 573 322 tokens objetivo vistos. La perdida de validacion paso de 11.5522 a 3.7831 y la de test fue 3.8231 sobre 130 ejemplos (4 204 tokens objetivo).

## Capacidades

- Generacion de texto condicionada a instrucciones en finlandes con el formato de chat del modelo.
- Ajuste a categorias sinteticas de instruccion, matematicas basicas, traduccion, listas, smalltalk y redaccion breve.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al finlandes; el modelo base es originalmente angloparlante.
- No dispone de modo thinking, vision ni audio.

El rendimiento cualitativo documentado es muy bajo, como ilustran los ejemplos de la model card: ante `Paljonko on 17 + 25?` responde ` Cups + 5 = 5BL.`; ante `Mikä on Suomen pääkaupunki?` responde `Ay againa on lu.`. Son salidas greedy de 40 tokens que reflejan una fluidez y correccion minimas.

## Casos de uso

- Pruebas de concepto de ajuste fino LoRA en extremos: validar un pipeline completo de entrenamiento y exportacion sin PyTorch en entornos de investigacion de bajo recurso.
- Educacion tecnica: demostrar el formato de chat, el calculo de perdida solo en tokens del asistente y la fusion de adaptadores LoRA paso a paso.
- Investigacion sobre datos sinteticos: evaluar como afecta un dataset 100 % generado por Python a un modelo base diminuto.
- Validacion de herramientas de despliegue: comprobar la compatibilidad de un checkpoint `GPTNeoForCausalLM` con pipelines de `transformers` y `apply_chat_template` en entornos de CI.
- Banco de pruebas de tokenizacion en finlandes: verificar el comportamiento de un tokenizer de 50 257 tokens sobre texto finlandes de instrucciones.
- Reproducibilidad: el modelo incluye scripts de entrenamiento y logs (`train_log.jsonl`, `eval_best.json`, `eval_test.json`) que permiten replicar el experimento con semilla fija 42.

No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna tarea con requisitos de correccion factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos de evaluacion son las perdidas de validacion y test:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 11.5522 |
| Perdida de validacion final | 3.7831 |
| Perdida de test (130 ejemplos, 4 204 tokens objetivo) | 3.8231 |
| Pasos de entrenamiento | 3 063 (1 epoch) |
| Tiempo de entrenamiento | 103,3 minutos en CPU de telefono |
| Tokens objetivo vistos | 573 322 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 1M de parametros en float32 el uso es de unos pocos megabytes (orden de 4-8 MB para los pesos, mas el vocabulario).
- GPU recomendadas: ninguna en particular; el modelo corre en CPU, GPU integrada o cualquier acelerador.
- Cabe en cualquier GPU consumer, incluso en Raspberry Pi o telefono movil; el propio autor entreno en CPU de telefono.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, tal como figura en la model card; tambien es compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas). No hay informacion sobre conversion a GGUF, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles de forma medida; por el tamano, la generacion de 40 tokens es inmediata en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI | 1M (base, sin verificar) | 256 tokens | Finlandes | No disponible | Hugging Face |
| roneneldan/TinyStories-Instruct-1M | 1M (aproximado) | 256 tokens | Ingles | No disponible en la informacion | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI-LoRA | Adapter LoRA (147 456 parametros entrenables) | 256 tokens | Finlandes | No disponible | Hugging Face |

La unica alternativa directa documentada es el adaptador LoRA separado del mismo autor y el modelo base en ingles. No se dispone de comparativas con modelos en finlandes de mayor tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es diminuto (1M de parametros) y angloparlante de origen; la calidad en finlandes es muy limitada.
- Las salidas son repetitivas, agramaticales o factualmente incorrectas segun los propios ejemplos del autor.
- El entrenamiento uso exclusivamente datos sinteticos: el modelo no ha visto finlandes escrito por humanos y puede presentar sesgos derivados de los generadores Python.
- No se ha evaluado la seguridad del modelo; no debe usarse para tomar decisiones.
- No se ha entrenado con entradas superiores a 256 tokens; las peticiones mas largas no estan soportadas.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- El propio autor lo declara no apto para produccion: es un proyecto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA
