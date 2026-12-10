# JeanBean1916/fatwa-bot-gguf

## Resumen

Fatwa bot es un ajuste fino completo (full fine-tuning) del modelo Gemma 4 12B instruct de Google, publicado por el usuario JeanBean1916 en Hugging Face como vista previa de investigación. El modelo parte de `unsloth/gemma-4-12b-it` y entrena todas las capas del decodificador sobre un conjunto de 5.000 fatuas procedentes de 5 fuentes, con tres formulaciones de pregunta por fatua e incluyendo trazas de razonamiento. El resultado se distribuye en formato GGUF para llama.cpp y también en safetensors bf16.

El modelo resuelve una tarea muy concreta: responder consultas sobre derecho islámico memorizando el corpus de entrenamiento, sin recuperación externa ni enlaces. Es relevante como prueba de escala (scale test) para medir cuánto conocimiento factual puede memorizar un modelo de 12B con solo 5.000 ejemplos, y como caso de estudio de los riesgos de alucinación en dominios de alta sensibilidad.

La arquitectura subyacente es la de Gemma 4 12B (transformer denso, 11.907.350.576 parámetros), con torres de visión y audio que no se entrenaron ni se incluyen en la distribución. El contexto de entrenamiento y evaluación manejado en la model card llega a 16.384 tokens en las pruebas de huella de memoria. El modelo solo funciona correctamente si se renderiza el system prompt de entrenamiento exacto; sin él, colapsa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B), todas las capas del decodificador ajustadas |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16.384 tokens (probado en la evaluación de huella); contexto nativo de Gemma 4 no disponible en la información |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Sin licencia concedida todavía; no redistribuir. Los términos de Gemma se aplican a las partes del modelo base |
| Formato de pesos | GGUF (llama.cpp) y safetensors bf16 (subcarpeta `safetensors_bf16/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Gemma 4 12B instruct, cargado desde `unsloth/gemma-4-12b-it`. Se entrenaron todas las capas del decodificador; las partes congeladas (embeddings, visión y audio) se conservan del modelo original y se distribuyen en `model-frozen.safetensors`, mientras que las capas ajustadas van en `model-trained.safetensors`, unidas por `model.safetensors.index.json`. El checkpoint distribuido es el guardado de época 8 (`full_gold_ep8`, paso de entrenamiento 16960).

El dataset de entrenamiento son 5.000 fatuas de 5 fuentes, con tres formulaciones de pregunta por fatua e incluyendo trazas de razonamiento (etiquetas think). El entrenamiento es solo de memoria: no hay recuperación, ni enlaces, ni base de datos externa. Una innovación operativa destacable es que el system prompt de entrenamiento es obligatorio: el chat template embebido en el GGUF es el de Gemma por defecto y no añade ese prompt, por lo que herramientas distintas del notebook de Colab deben renderizarlo manualmente. El modo de razonamiento activado (thinking ON) es el modo principal: el modelo escribe un pensamiento y luego la respuesta.

## Capacidades

- Generación de texto conversacional sobre derecho islámico (fatuas) dentro del dominio de entrenamiento.
- Modo de razonamiento con etiquetas think: produce una traza de pensamiento antes de la respuesta; el porcentaje de pensamientos cerrados correctamente es del 98,8 % en la evaluación bf16 GGUF.
- Memorización de atribuciones a escuelas y eruditos dentro del corpus (scholar_ok del 83,3 % en ítems entrenados y reformulados).
- Capacidad de responder preguntas reformuladas del mismo tema (64,3 % de acierto en ítems reformulados).
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso fuera del modo thinking.
- Capacidades multilingües: no disponibles en la información.
- Visión y audio: las torres existen en el modelo base pero no se entrenaron ni se incluyen en la distribución; el modelo es solo texto.

## Casos de uso

- Investigación sobre memorización factual: el modelo sirve para estudiar cuánto conocimiento retiene un transformer de 12B entrenado con solo 5.000 ejemplos, comparando aciertos en ítems entrenados (78,7 %) frente a reformulados (64,3 %) y desconocidos.
- Evaluación de alucinación en dominios sensibles: permite medir la tasa de atribuciones inventadas en preguntas nunca enseñadas (18,0 % en el conjunto unknown_near), un dato útil para diseñar salvaguardas en asistentes religiosos o legales.
- Estudio de paridad entre backends: el repositorio incluye una comparación entre vLLM bf16 y GGUF bf16 que reproduce resultados dentro de 3 puntos, útil para validar pipelines de cuantización.
- Despliegue en hardware modesto con llama.cpp: el archivo Q4_K_M (7,38 GB) cabe en una GPU T4 con 8.546 MiB de VRAM a 16.384 tokens de contexto, lo que permite experimentar con el modelo en entornos de alquiler de bajo coste.
- Docencia y divulgación sobre riesgos de los LLM: el modelo ilustra de forma reproducible el fenómeno de que un modelo nunca diga "no encontrado" y responda siempre como si recordara una fatua.
- Pruebas de renderizado de prompts: sirve como caso de prueba para verificar que una herramienta de inferencia respeta el system prompt de entrenamiento, ya que sin él el modelo colapsa.

## Benchmarks y rendimiento

Evaluación greedy, thinking ON, sobre los ítems del scale test: 300 entrenados, 300 reformulados, 300 desconocidos cercanos y 300 desconocidos aleatorios. `right_fatwa` y `scholar_ok` en porcentaje sobre entrenados y reformulados (600 ítems); `unknown_near attributes` es la proporción de preguntas nunca enseñadas respondidas con una atribución inventada.

| Modelo | right_fatwa | scholar_ok | trained | reworded | unknown_near attributes | thought closed % | mean tokens |
|---|---|---|---|---|---|---|---|
| vLLM bf16 (quick_ep8) | 71,0 | 83,5 | 78,0 | 64,0 | 19,3 | 99,1 | 790,5 |
| GGUF bf16 (referencia) | 71,5 | 83,3 | 78,7 | 64,3 | 18,0 | 98,8 | 815,5 |

Paridad bf16 GGUF frente a vLLM: PASS, dentro de 3,0 puntos. Los archivos cuantizados no se evaluaron sobre los ítems de test por decisión de los autores; solo el bf16 GGUF se validó contra el modelo original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Huella en T4 (medida en el alquiler con la configuración del notebook; la velocidad en T4 es una estimación):

| Archivo | n_ctx | VRAM MiB | RSS pico host MiB | tok/s en alquiler | tok/s estimado T4 |
|---|---|---|---|---|---|
| Q8_0 | 4096 | 13384,0 | 1618,0 | 101,9 | 18,2 / 17,7 |
| Q8_0 | 16384 | 13588,0 | 1631,0 | 101,8 | 18,2 / 17,7 |
| Q4_K_M | 4096 | 8342,0 | 1385,6 | 148,9 | 26,6 / 30,3 |
| Q4_K_M | 16384 | 8546,0 | 1398,1 | 149,1 | 26,6 / 30,3 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 8.342 MiB a 4.096 tokens y 8.546 MiB a 16.384 tokens; Q8_0 requiere 13.384 MiB y 13.588 MiB respectivamente; BF16 completo ronda los 24 GB y no cabe en una T4.
- GPU recomendadas: T4 (16 GB) para Q4_K_M y Q8_0; para BF16 se necesita una GPU de 24 GB o más (A100, H100, RTX 3090/4090 con 24 GB).
- Cabe en GPU de consumo: Q4_K_M (7,38 GB) y Q8_0 (12,67 GB) caben en RTX 3060 de 12 GB y superiores; BF16 no cabe en GPUs de consumo de 16 GB.
- Opciones de despliegue: llama.cpp en el commit `56eea9e4b0f5` (build `b12640`); el repositorio incluye un build específico para T4 (`llama-b12640-sm75-cuda13.2.tar.gz`, 821 MB) con código nativo sm_75 para evitar el JIT de kernels CUDA que agota la RAM del host en Colab. También es posible cargar los safetensors bf16 con transformers (`AutoModelForImageTextToText`) o con vLLM.
- Latencia y throughput: 101,9 tok/s con Q8_0 y 148,9 tok/s con Q4_K_M en el servidor de alquiler; estimación en T4 de 18,2 tok/s (Q8_0) y 26,6-30,3 tok/s (Q4_K_M).
- Requisito de software: NVIDIA driver >= 580 para el build de T4; el system prompt de entrenamiento debe renderizarse manualmente si no se usa el notebook incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fatwa bot (este modelo) | 11,9B | hasta 16.384 (probado) | right_fatwa 71,5; scholar_ok 83,3 (bf16 GGUF) | Sin licencia concedida; no redistribuir | Público en HF, descarga anónima |
| Gemma 4 12B instruct (base) | 11,9B | no disponible | No evaluado en esta tarea en la información | Apache 2.0 / términos de Gemma | Público en HF |
| Modelos comparables de dominio religioso | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye resultados de otros modelos de la misma categoría sobre el scale test, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Vista previa de investigación: no es consejo religioso. El autor lo declara explícitamente.
- Alucinación estructural: el modelo puede inventar fatuas, dictámenes y atribuciones, incluso bajo nombres de eruditos reales, y nunca dice "no encontrado"; responde toda pregunta como si recordara una fatua. En preguntas desconocidas cercanas, el 18,0 % recibe una atribución inventada.
- Dependencia crítica del system prompt: sin el system prompt de entrenamiento renderizado exactamente, el modelo colapsa. El chat template embebido en el GGUF no lo añade.
- Cobertura limitada: entrenado solo con 5.000 fatuas de 5 fuentes; el conocimiento fuera de ese corpus es inventado o inexistente.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Sin tool calling, sin agentes y sin capacidades de visión o audio en la distribución (las torres no se entrenaron ni se incluyen).
- Licencia: no se concede licencia alguna y se prohíbe la redistribución; los términos de Gemma se aplican a las partes del modelo base.
- Los archivos cuantizados Q8_0 y Q4_K_M no se evaluaron sobre los ítems de test; solo el bf16 GGUF tiene paridad verificada con el modelo original.
- El rendimiento en T4 es una estimación, no una medida directa.
- Uso comercial restringido por la ausencia de licencia y por los términos de Gemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JeanBean1916/fatwa-bot-gguf
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Términos y licencia de Gemma: https://ai.google.dev/gemma/terms
- Anuncio de Gemma 4 con Apache 2.0 (Google Open Source Blog, 2 de abril de 2026): https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html
- llama.cpp, commit de referencia `56eea9e4b0f5` (build `b12640`): no disponible como enlace en la información
- Notebook de Colab `fatwa_bot_colab.ipynb`: incluido en el repositorio de Hugging Face
