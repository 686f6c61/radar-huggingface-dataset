# KrynexAI/TinyStories-Instruct-8M-FI

## Resumen
TinyStories-Instruct-8M-FI es un modelo de lenguaje de tipo GPT-Neo, publicado por KrynexAI, que parte del checkpoint base `roneneldan/TinyStories-Instruct-8M` y se ha ajustado mediante LoRA para generar respuestas instructivas en finlandes. El ajuste se ha realizado en NumPy puro, sin PyTorch, sobre un conjunto de datos 100 % sintetico generado con scripts de Python, lo que lo convierte en un experimento tecnico de bajo coste (la autora del README del modelo declara 179,1 minutos de entrenamiento en la CPU de un telefono).

El modelo tiene una arquitectura transformer causal de 8 capas y aproximadamente 8 millones de parametros, con vocabulario de 50.257 tokens y `lm_head` atado a los embeddings. Su ventana de contexto util es de 256 tokens, correspondiente a la longitud maxima usada durante el entrenamiento. El repositorio ocupa 0,1 GB, con pesos en float32 y safetensors, y el tokenizador incluye una plantilla de chat simple con formato `Käyttäjä: ... / Avustaja: ...`.

Es relevante como referencia educativa y de investigacion sobre ajuste fino low-rank barato, generacion de datos sinteticos multilingues y despliegue de modelos minimos en hardware sin GPU. No es un modelo de produccion; segun sus propios ejemplos, la calidad es muy limitada y las respuestas pueden ser repetitivas, agramaticales o incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (`GPTNeoForCausalLM`), transformer causal de 8 capas |
| Parametros totales | No disponible (el README cita 8M parametros del modelo base y ~19,7M incluyendo embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (maximo entrenado) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Finlandes (`fi`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, float32, formato GPT-Neo de Hugging Face) |

## Arquitectura y entrenamiento
El modelo es un transformer causal de tipo GPT-Neo con 8 capas, vocabulario de 50.257 tokens y `lm_head` atado a la matriz de embeddings. Sobre el checkpoint base `roneneldan/TinyStories-Instruct-8M` se aplico un adaptador LoRA con rango r=16 y alpha=32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`, con 589.824 parametros entrenables. El entrenamiento y la exportacion se implementaron en NumPy puro, sin PyTorch, y los pesos LoRA se fusionaron en `model.safetensors`.

El conjunto de datos es `jejeso/suomi-synth-instruct-250k`, generado al 100 % con generadores de Python (sin texto humano ni corpus copiados). Se uso un subconjunto estratificado de 12.000 ejemplos en 13 categorias (por ejemplo, `instruction`: 3.428, `math`: 3.183, `translation`: 1.224, `text`: 980, `code`: 735, `smalltalk`: 588, `knowledge`: 490, `safety`: 294), durante 1 epoca y 1.500 pasos. El formato de chat es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>`, el prompt de sistema se omitio para ajustarse a la ventana de 256 tokens y la funcion de perdida se calculo solo sobre los tokens del asistente, incluido el token de fin. Hiperparametros: lr=0,002, weight decay 0,01, acumulacion 8, `max_len` 256 y semilla 42. Las metricas declaradas son 279.103 tokens objetivo vistos, perdida de validacion de 10,4446 a 2,4533 (134 ejemplos) y perdida de test de 2,4341 (130 ejemplos, 4.204 tokens objetivo).

## Capacidades
- Generacion de texto corto en finlandes y respuestas a instrucciones simples con formato conversacional de un turno.
- Plantilla de chat en el tokenizador (`tokenizer_config.json`) compatible con `apply_chat_template`.
- Cobertura nominal del conjunto sintetico en categorias como matematicas basicas, traduccion, listas, redaccion, smalltalk, seguridad y codigo, aunque con resultados cualitativos pobres segun las muestras publicadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento o etiquetas think: no disponible.
- Capacidades multilingues: limitadas al finlandes declarado; el ingles no se indica como soportado.

## Casos de uso
- Experimentos educativos de ajuste fino LoRA: reproducir el flujo completo (dataset sintetico, entrenamiento en NumPy, fusion de adaptador y exportacion a safetensors) como material de laboratorio para entender low-rank adaptation en modelos minimos.
- Pruebas de infraestructura de inference sin GPU: validar pipelines de `transformers` con un checkpoint de ~0,1 GB en CPU o en entornos embebidos.
- Generacion sintetica de datasets de instrucciones en finlandes: los generadores de Python del dataset `suomi-synth-instruct-250k` y los scripts del repositorio sirven como base para crear datos etiquetados de bajo coste en un idioma con pocos recursos.
- Prototipado de plantillas de chat: probar `apply_chat_template` y el formato `Käyttäjä:/Avustaja:` en pipelines preproductivos antes de moverlos a modelos mayores.
- Estudio de fallos y alucinacion en modelos diminutos: el modelo produce respuestas factuamente incorrectas de forma controlada (por ejemplo, "15 + 23 = 620"), lo que resulta util como caso negativo en evaluaciones de fiabilidad.
- Benchmark de coste energetico: el README reporta 179,1 minutos de entrenamiento en la CPU de un telefono, lo que permite comparar el coste energetico de un ajuste LoRA minimo frente a entrenamientos en GPU.
- Pruebas de cuantizacion y formatos de exportacion: punto de partida para convertir GPT-Neo a GGUF u otros formatos y comparar rendimiento con pesos de 8M de parametros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El README solo reporta perdidas de entrenamiento, validacion (2,4533) y test (2,4341), junto con ejemplos cualitativos con generacion greedy de 40 tokens que muestran respuestas incorrectas o agramaticales. No hay datos comparativos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial. Con pesos float32 de ~0,1 GB en el repositorio, el modelo es muy ligero y cabe en cualquier GPU de consumo actual, e incluso en CPU.
- GPU recomendadas: no disponible; el modelo no requiere GPU dedicada. Las pruebas de entrenamiento se hicieron en una CPU de telefono.
- GPU de consumo: cabe en cualquier GPU de consumo (GTX, RTX, integradas) por su tamano reducido; tambien en CPU sin aceleracion especial.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (flujo documentado en el README). Compatible con `pipeline_tag: text-generation` y con `endpoints_compatible` segun los tags del repositorio. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma oficial; el unico dato temporal es el tiempo de entrenamiento (179,1 minutos en CPU de telefono).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TinyStories-Instruct-8M-FI (este) | ~8M (base) | 256 tokens | fi | No disponible | Ajuste LoRA en NumPy sobre datos sinteticos |
| `roneneldan/TinyStories-Instruct-8M` | ~8M | no disponible | en | no disponible en la informacion proporcionada | Base original en ingles de TinyStories |
| `jejeso/TinyStories-Instruct-8M-FI-LoRA` | Adaptador LoRA sobre la misma base | 256 tokens | fi | No disponible | Es el adaptador LoRA separado al que se atribuye el mismo ajuste |
| Modelos GPT-Neo de mayor tamano | 125M en adelante | 2048 tokens | en | MIT/otros segun variante | Alternativa de mayor escala, no directamente comparable con un ajuste de 8M |

## Limitaciones y advertencias
- El modelo base es muy pequeno (8M de parametros) y originalmente se entreno en ingles; la calidad del finlandes es limitada.
- Los datos de entrenamiento son 100 % sinteticos: no ha visto texto real escrito por humanos en finlandes.
- Las salidas pueden ser repetitivas, gramaticalmente debiles o factualmente incorrectas; el README lo declara explicitamente como proyecto de practica experimental y no como modelo de produccion.
- No hay pruebas de seguridad realizadas; no debe usarse para toma de decisiones.
- La ventana de contexto de 256 tokens limita las conversaciones multi-turno; las entradas mas largas no se entrenaron.
- La licencia no esta disponible en la informacion proporcionada; no debe asumirse uso comercial sin verificarla con el autor.
- El ejemplo de uso en el README apunta a otro identificador (`jejeso/TinyStories-Instruct-8M-FI`), distinto del ID del repositorio (`KrynexAI/TinyStories-Instruct-8M-FI`), lo que puede causar errores al copiar el codigo tal cual.
- El modelo no dispone de tool calling, agentes ni capacidades multimodales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/KrynexAI/TinyStories-Instruct-8M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
- Dataset sintetico: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI-LoRA
- No se han encontrado papers, blogs, repos de codigo ni demos adicionales en la informacion proporcionada.
