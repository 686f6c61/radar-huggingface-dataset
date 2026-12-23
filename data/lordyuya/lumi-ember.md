# LordYuya/lumi-ember

## Resumen

Lumi Ember v1 es un modelo de lenguaje decoder-only de 18.880.896 parametros (aproximadamente 19M) desarrollado por LordYuya (Thembeni, Luminux XD). Se presenta como un tutor para el curriculum CAPS sudafricano, acompanante de lenguas oficiales de Sudafrica, generador de poesia y asistente de matematicas y razonamiento para estudiantes. Es relevante no por su rendimiento, sino como prueba de concepto reproducible de un pipeline completo de entrenamiento (pretraining + SFT) ejecutado con recursos de CPU y con metricas de evaluacion publicadas de forma honesta.

El modelo emplea una arquitectura transformer decoder-only con Grouped Query Attention (GQA), RoPE, RMSNorm, SwiGLU, embeddings atados y generacion con KV-cache. El vocabulario es de 16.384 tokens BPE con tokens especiales para pad, bos, user, assistant, end_turn y system. El repositorio incluye pesos en safetensors, una exportacion GGUF Q8_0, scripts de entrenamiento, metricas reales y documentacion del proceso.

Los resultados son modestos: perplejidad de holdout de 211,19 tras pretraining, 230,7 tras SFT y 316,67 en la evaluacion final, con 0,0 en evaluacion de identidad y 0,0 en matematicas con respuestas verificadas. El propio autor lo describe como una prueba de pipeline, no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE, RMSNorm, SwiGLU, embeddings atados, KV-cache |
| Parametros totales | 18.880.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (verificado); Q4_0 con bug conocido en el cuantizador |
| Idiomas soportados | Ingles y las 11 lenguas oficiales de Sudafrica (saludos, numeros 1-10, palabras basicas y code-switching) |
| Licencia | Apache-2.0 para el codigo; licencias de datos en LICENCES.md |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18,9M de parametros con GQA, RoPE, RMSNorm, SwiGLU y embeddings atados. El pretraining se realizo sobre 2.295.934 tokens durante 560 pasos, alcanzando una perplejidad de holdout de 211,19. Posteriormente se aplico un SFT con learning rate 3e-05, con la identidad sobremuestreada, que llevo la perplejidad de holdout a 230,7. La evaluacion final registro una perplejidad de 316,67.

El entrenamiento incluyo datos de tutorizacion CAPS (grados R-12), lenguas sudafricanas (numeros verificados contra referencias de omniglot), problemas aritmeticos, algebraicos, financieros y geometricos generados y verificados, cadenas de razonamiento de GSM8K, poesia original y analisis de poesia de dominio publico (Shakespeare, Dickinson, Whitman), y datos de identidad y empatia. El repositorio incluye un archivo `config_3b.json` con una configuracion de produccion planificada de 3.221.400.576 parametros, aunque los pesos publicados corresponden al modelo de 19M.

## Capacidades

- Generacion de texto en ingles y en las 11 lenguas oficiales de Sudafrica (saludos, numeros 1-10, vocabulario basico y code-switching).
- Tutorizacion CAPS para grados R-12: fases, listas de asignaturas, palabras de instruccion, correccion estilo memo, tecnica de examen, horarios de estudio y metodo de flashcards.
- Matematicas y razonamiento: problemas de aritmetica, algebra, finanzas y geometria, patrones de razonamiento (logica, secuencias, analogias, relaciones, direcciones, codigos) y cadenas de razonamiento de GSM8K.
- Poesia: composicion original (poesia de alabanza, soneto, haiku, spoken word) y analisis de poesia de dominio publico.
- Identidad y empatia: persona estable bajo parafraseo y repreguntas adversariales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de vision, audio ni etiquetas think.

## Casos de uso

- Prueba de concepto de pipeline de entrenamiento: util para desarrolladores que quieran reproducir un flujo completo de pretraining + SFT con recursos de CPU, usando `REPRODUCE.md` y `LOOP_LOG.md` como referencia.
- Tutorizacion basica de asignaturas CAPS: el modelo puede responder preguntas sobre contenido curricular y tecnicas de examen, aunque sus respuestas deben verificarse contra documentos actuales del DBE.
- Practica de lenguas sudafricanas: para ejercicios de saludos, numeros y vocabulario basico en las 11 lenguas oficiales, con code-switching.
- Generacion de poesia y ejercicios creativos: composicion de poemas en formatos concretos (soneto, haiku, spoken word) y analisis de textos de dominio publico.
- Investigacion sobre modelos de juguete: como referencia para estudiar el efecto del sobremuestreo de identidad en SFT y la relacion entre perplejidad y capacidades emergentes en modelos de menos de 20M de parametros.
- Integracion en demos locales: el repositorio incluye una app Gradio y un servidor compatible con la API de OpenAI, lo que permite desplegarlo como demo educativa en CPU.
- Evaluacion de cuantizacion: la exportacion GGUF Q8_0 permite probar inferencia con llama.cpp y comparar con el bug conocido del cuantizador Q4_0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad de holdout (pretraining) | 211,19 |
| Perplejidad de holdout (SFT) | 230,7 |
| Perplejidad de holdout (evaluacion final) | 316,67 |
| Evaluacion de identidad | 0,0 |
| Matematicas (respuestas verificadas) | 0,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (18,9M de parametros), aproximadamente 100 MB en Q8_0.
- GPU recomendadas: no requiere GPU; el autor indica que se entreno y ejecuta en CPU.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas, y en CPU.
- Opciones de despliegue: llama.cpp (GGUF Q8_0), app Gradio incluida en `apps/`, servidor compatible con la API de OpenAI incluido en `apps/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumi Ember v1 | 18,9M | No disponible | Apache-2.0 (codigo) | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache-2.0 | Hugging Face |

Lumi Ember v1 es entre uno y dos ordenes de magnitud menor que las alternativas, con metricas de calidad muy inferiores (perplejidad de holdout superior a 200 frente a valores tipicamente por debajo de 20 en modelos de 100M o mas). Su interes es educativo y de reproducibilidad, no de rendimiento.

## Limitaciones y advertencias

- Modelo de 19M de parametros entrenado en CPU: es una prueba de pipeline, no un modelo de produccion.
- Perplejidad de holdout muy alta (211-317) y evaluacion de identidad y matematicas en 0,0.
- Riesgo elevado de alucinacion y de respuestas incorrectas en contenido curricular; el autor recomienda verificar los detalles de examen contra documentos actuales del DBE.
- Sin acceso a navegacion ni herramientas; el conocimiento esta limitado a los datos de entrenamiento.
- La licencia de los pesos no esta explicitada en la model card; la licencia Apache-2.0 se declara para el codigo, y las licencias de datos estan en `LICENCES.md`, por lo que el uso comercial de los pesos requiere revisar ese archivo.
- La cuantizacion Q4_0 tiene un bug conocido en el cuantizador; solo Q8_0 esta verificada.
- La longitud de contexto no esta documentada.
- El soporte multilingue se limita a saludos, numeros y vocabulario basico, no a conversacion fluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordYuya/lumi-ember
