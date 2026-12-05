# minseo25/2dsd-nanbeige4.2-3b-dflash-drafter

## Resumen

2DSD DFlash drafter para Nanbeige4.2-3B es un modelo borrador (drafter) disenado especificamente para decodificacion especulativa sobre el modelo objetivo Nanbeige4.2-3B. Lo desarrolla Minseo Kim y colaboradores en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), vinculado a SqueezeAILab (UC Berkeley) y publicado con codigo y paper abiertos. Su proposito no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo prediciendo bloques de tokens que el modelo grande verifica despues.

La particularidad tecnica es que Nanbeige4.2-3B es un modelo con capas en bucle (looped transformer), de modo que el drafter debe operar condicionado por la profundidad del bucle. Este borrador resuelve ese problema con una unica red de 5 capas Transformer de anchura 3072, reutilizando los embeddings y la LM head congelados del modelo objetivo. Con 1.273 millones de parametros y un block size de 16, ofrece aceleraciones de hasta 2,63x en tareas de razonamiento y codigo sobre decodificacion autorregresiva en H100 NVL.

Es relevante porque demuestra que la decodificacion especulativa puede aplicarse a arquitecturas con pesos compartidos entre iteraciones (looped models), un caso que los drafters convencionales no cubren. El repositorio pesa 2,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de 5 capas, anchura oculta 3072, condicionado por profundidad de bucle (depth-conditioned DFlash) |
| Parametros totales | 1.273.271.552 (1,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la del modelo objetivo; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base / objetivo | Nanbeige/Nanbeige4.2-3B |
| Block size (k) | 16 |
| Profundidades de bucle soportadas (R) | 2 (r = 1, 2) |
| Capas del objetivo usadas como contexto | 5 (indices 0-based 1, 6, 10, 14, 19 de 22) |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

El drafter es una red Transformer de 5 capas con la misma anchura oculta que el modelo objetivo (3072). La innovacion central es el condicionamiento por profundidad: un unico borrador sirve para todos los niveles de bucle del modelo objetivo (r = 1, ..., R con R = 2). Para ello, al generar propuestas en el bucle r, el modelo combina caracteristicas del bucle R (el ultimo, ya comprometido) de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo. Las caracteristicas se extraen de cinco capas concretas del objetivo (indices 1, 6, 10, 14 y 19 de 22), lo que proporciona al borrador informacion intermedia del modelo grande sin necesidad de ejecutarlo completo.

El modelo reutiliza los embeddings y la LM head congelados del objetivo; solo el mask embedding es aprendido. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas, con block size 16 y profundidades r en {1, 2} muestreadas uniformemente. La verificacion se hace con el ultimo bucle, de modo que 2DSD preserva las salidas greedy y la distribucion de muestreo del modelo objetivo. La decodificacion es greedy por defecto, con opcion de muestreo mediante temperatura 0,6 y top-p 0,95.

## Capacidades

- Prediccion especulativa de bloques de 16 tokens para el modelo Nanbeige4.2-3B.
- Aceleracion de decodificacion sobre tareas de razonamiento matematico (GSM8K, MATH-500, AIME24/25, OlympiadBench).
- Aceleracion sobre generacion de codigo (HumanEval+, MBPP+).
- Aceleracion sobre preguntas de conocimiento cientifico (GPQA-Diamond).
- Preservacion exacta de la distribucion del modelo objetivo (verificacion con el ultimo bucle).
- Soporte de decodificacion greedy y de muestreo (temperatura, top-p).
- No es un modelo generativo autonomo: no tiene capacidades propias de dialogo, tool calling, vision ni agentes.
- Capacidades multilingues: no disponible (dependen enteramente del modelo objetivo).

## Casos de uso

- Servicio de inferencia de Nanbeige4.2-3B con baja latencia: integrar el drafter en el pipeline 2DSD para reducir el tiempo por token en produccion, obteniendo hasta 2,34x de media en throughput segun la tabla del autor.
- Razonamiento matematico en lote: procesar grandes volumenes de problemas GSM8K o MATH-500 con un speedup de 2,36x y 2,63x respectivamente, manteniendo las mismas respuestas greedy que el modelo base.
- Generacion de codigo en asistentes IDE: acelerar la completacion y sintesis de funciones con un speedup de 2,61x en HumanEval+ y 2,27x en MBPP+, sin alterar la calidad del codigo generado.
- Evaluacion de benchmarks a gran escala: reducir el coste computacional de suites como AIME24/25 u OlympiadBench al ejecutar el modelo objetivo con verificacion especulativa.
- Despliegue en GPU de gama alta con concurrencia 1: escenarios interactivos donde la latencia por token es critica y se dispone de una H100 NVL o equivalente.
- Investigacion en decodificacion especulativa: servir como referencia reproducible para estudiar drafters condicionados por profundidad en arquitecturas con bucles.
- Prototipado de asistentes de razonamiento cientifico: usar GPQA-Diamond (1,88x) como caso de uso para preguntas de nivel experto donde la precision del objetivo debe mantenerse intacta.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (speedup frente a autorregresivo), con respuestas repetitivas filtradas. Concurrencia 1, decodificacion greedy, R = 2, H100 NVL.

| Tarea | Autorregresivo | 2DSD | Speedup |
|---|---:|---:|---:|
| GSM8K | 157,8 | 372,5 | 2,36x |
| MATH-500 | 156,0 | 410,5 | 2,63x |
| HumanEval+ | 159,1 | 415,0 | 2,61x |
| MBPP+ | 159,3 | 361,5 | 2,27x |
| AIME24/25 | 146,8 | 358,2 | 2,44x |
| GPQA-Diamond | 148,6 | 278,9 | 1,88x |
| OlympiadBench | 145,5 | 334,0 | 2,30x |
| Media | 153,3 | 361,5 | 2,34x |

El autor indica que el baseline autorregresivo es el modelo base en vLLM y que 2DSD usa r1 = 1. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval en precision, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,5 GB en safetensors, por lo que el drafter requiere al menos esa cantidad adicional a la del modelo objetivo Nanbeige4.2-3B.
- GPU de referencia en las mediciones del autor: H100 NVL, con concurrencia 1 y decodificacion greedy.
- GPU recomendadas: H100 NVL (medido); A100 o GPUs con VRAM suficiente para alojar simultaneamente el modelo objetivo y el drafter.
- Cabe en GPU de consumo: no confirmado; depende del modelo objetivo completo mas el drafter, por lo que en tarjetas de 24 GB (RTX 4090) requeriria cuantizacion del objetivo, no disponible en la informacion.
- Opciones de despliegue: repositorio oficial SqueezeAILab/2DSD mediante `scripts/generate.py`; el baseline autorregresivo se midio en vLLM. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 153,3 tok/s autorregresivo frente a 361,5 tok/s con 2DSD de media en H100 NVL (2,34x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (este) | 1,27 B | no disponible | Drafter especulativo para Nanbeige4.2-3B | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B | ~3 B (nominal) | no disponible | Modelo objetivo generativo | Apache 2.0 | Hugging Face |
| Drafters EAGLE / Medusa convencionales | variable | no disponible | Decodificacion especulativa en transformers sin bucles | variable | Hugging Face / repos |

No se dispone de datos de rendimiento comparables de otros drafters sobre el mismo objetivo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a Nanbeige4.2-3B y al codigo de 2DSD; no puede usarse como generador independiente.
- Dependencia estricta del objetivo: reutiliza embeddings y LM head congelados del modelo base, por lo que cualquier cambio de version del objetivo invalida el drafter.
- Solo soporta profundidades de bucle R = 2 y block size 16 segun el entrenamiento documentado.
- Las mediciones de throughput son con concurrencia 1 en H100 NVL; el rendimiento en otros entornos o con batching no esta documentado.
- GPQA-Diamond muestra la menor aceleracion (1,88x), lo que sugiere menor eficacia en tareas de conocimiento experto.
- Riesgo de alucinacion: el drafter no introduce errores propios porque el objetivo verifica, pero si el pipeline de verificacion se implementa mal podrian filtrarse predicciones no validadas.
- Sesgos conocidos: no disponibles; heredaria los del modelo objetivo.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el drafter incluye una copia de la LM head del objetivo, sujeta tambien a la licencia Apache 2.0 de Nanbeige4.2-3B.
- Madurez: 131 descargas y 1 like en el momento de la consulta; proyecto de investigacion reciente (2026), sin ecosistema de despliegue amplio.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-dflash-drafter
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
- Repositorio del proyecto: https://github.com/SqueezeAILab/2DSD
