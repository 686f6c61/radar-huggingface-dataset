# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b

## Resumen
`dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b` (denominado SR2-NP-L8-4B) es un modelo de lenguaje experimental de tipo «conservative language model» desarrollado por el usuario dimitarpg13 dentro de su familia SemSimula. No es un transformer: no contiene bloques de atencion y propone la generacion de texto como la integracion de un sistema lagrangiano con potencial escalar, sin fuerza de pares, sobre una geometria riemanniana (metricas de Jacobi). El modelo tiene 8 capas, 76.594.057 parametros y se ha entrenado con 260.000 pasos y 4,26 miles de millones de tokens de OpenWebText.

La relevancia de esta publicacion es que forma parte de un «ladder study» preregistrado que mide con rigor el efecto de escalar los tokens de entrenamiento en una arquitectura no-transformer, comparandola con un GPT-2 parametralmente emparejado (FF14) entrenado sobre exactamente los mismos 4,26B de tokens. El resultado declarado es una perplejidad de validacion asentada de 37,10, un 4,8 % peor que el GPT-2 equivalente (35,41), lo que documenta que la brecha no se cierra al aumentar el presupuesto de datos.

Es, por tanto, un artefacto de investigacion reproducible (semilla, integrador BAOAB, codigos de profundidad, curvas de evaluacion) orientado a estudiar la viabilidad de modelos de lenguaje conservativos y no a servir cargas de produccion. Su contexto, soporte idiomatico y utilidad practica estan muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservation-language model no transformer, sin bloque de atencion; fisica lagrangiana con potencial escalar anisotropico gaussiano, integrador exacto BAOAB/CFc, profundidad compartida con codigos de profundidad, espacio de Fock, geometria riemanniana (metricas de Jacobi, geodesicas) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (safetensors no disponible); tamano de repo 4,0 GB |

## Arquitectura y entrenamiento
El modelo sustituye el bloque transformer por un formalismo mecanico: el estado del token se propaga mediante un sistema hamiltoniano/lagrangiano con un potencial escalar de tipo gaussiano anisotropico, integrado con el esquema BAOAB en regime «fully conservative» (sin fuerza de pares, de ahi `nophi`). La dependencia de profundidad no se logra con capas con pesos independientes, sino con codigos de profundidad y compuertas de registro (register gates) compartidas: el potencial, los canales de contexto y las embeddings son comunes a las 8 capas, que solo difieren en esos codigos. Esto explica que 8 capas quepan en 76,6M de parametros.

El entrenamiento es la continuacion exacta de SR2-NP-L8-2B desde el paso 82.500 (reanudando modelo, estado de AdamW y sampler de batches). Se ejecutaron 260.000 pasos × 32 × 512 = 4.259.840.000 tokens sobre un pool de OpenWebText de 4.000 millones de tokens (el pool de 2B de las ejecuciones previas ampliado con 2.000 millones adicionales del mismo flujo, con la validacion eliminada), leido aproximadamente 1,06 veces. La ejecucion duro 113,4 horas en una A100 de 80 GB, con unos 2,30 s por paso y un pico de VRAM de entrenamiento de 44,2 GB; el mayor rebote entre evaluaciones fue de +0,063 nats. No consta uso de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles, evaluada con perplejidad sobre OpenWebText a bloque de 512.
- Investigacion metodologica: estudio de escalado de tokens y ablaciones de mecanismo («none», «norc», «nophi», profundidad y fuerza de pares).
- Integracion determinista exacta (BAOAB) que permite trayectorias reproducibles.
- Experimentos de geometria riemanniana: metricas de Jacobi y geodesicas dentro del propio modelo.
- No consta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No consta modo «thinking», vision, audio ni capacidades multilingues (el tag de idioma es solo `en`).
- Etiquetas think: no aplica; el autor no describe etiquetas de razonamiento.

## Casos de uso
- Reproduccion de resultados de investigacion: cargar el checkpoint y repetir las evaluaciones a bloque 512 sobre el archivo de validacion de la ladder para verificar la perplejidad asentada de 37,10.
- Estudio de escalado de tokens: comparar SR2-NP-L8-4B contra SR2-NP-L8-2B (38,90) y SR2-NP-L8 (49,27) para medir el rendimiento marginal por duplicacion de datos (el autor reporta ~0,118 nats por duplicacion entre 0,53B y 2,13B).
- Comparacion con transformers parametralmente emparejados: usar FF14-4B (35,41) como referencia para cuantificar la brecha (1,048x) que la familia conservativa tiene frente a GPT-2.
- Ablaciones de mecanismo: aprovechar la variante «sin fuerza de pares» y las variantes «norc»/«nophi» para aislar el efecto de cada termino de la dinamica, algo imposible en arquitecturas caja negra.
- Experimentos de pre-registro: servir como referencia publicada en una ladder con semillas y decisiones fijadas por anticipado, util para el diseno de estudios de replicacion.
- Docencia y prototipado: el tamano modesto (76,6M) permite inspeccionar por completo los estados internos y explicar la generacion de texto como trayectoria de un sistema fisico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Tokens | Parametros | PPL asentada | Diferencia frente al actual |
|---|---:|---:|---:|---:|
| SR2-NP-L8-4B (este) | 4,26B | 76,6M | 37,10 | — |
| SR2-NP-L8-2B | 2,13B | 76,6M | 38,90 | −4,6 % |
| SR2-NP-L8 | 0,53B | 76,6M | 49,27 | −24,7 % |
| GPT-2 emparejado (G2B, 8 capas) | 2,13B | 33,7M | 42,69 | −13,1 % |
| FF14 | 0,53B | 76,6M | 44,07 | −15,8 % |
| FF14-2B | 2,13B | 76,6M | 37,22 | −0,3 % |
| FF14-4B | 4,26B | 76,6M | 35,41 | +4,8 % |

La PPL asentada de 37,10 es la media de las tres ultimas evaluaciones (36,53; 37,29; 37,47); el mejor valor fue 35,65 en el paso 254.500 y el final, 37,47. Todas las cifras corresponden a validacion a bloque 512 sobre el archivo de validacion propio de la ladder. No hay benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia: 76,6M de parametros en PyTorch, aproximadamente 0,3 GB en fp32 y ~0,16 GB en fp16; cabe holgadamente en cualquier GPU consumer.
- Entrenamiento (dato del autor): A100 de 80 GB, pico de 44,2 GB con un reparto de 16 × 2 y ~2,30 s por paso.
- GPU recomendadas: para entrenar, A100 80 GB o equivalente; para inferir, cualquier RTX de la serie 30/40 o Apple Silicon.
- Opciones de despliegue: no disponibles; el modelo es PyTorch puro con arquitectura no estandar, por lo que no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI. Requiere cargar el codigo de definicion del autor junto con los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-4B | 76,6M | no disponible | 37,10 | cc-by-4.0 | Hugging Face |
| FF14-4B (GPT-2 emparejado) | 76,6M | no disponible | 35,41 | no disponible | Hugging Face |
| SR2-NP-L8-2B | 76,6M | no disponible | 38,90 | cc-by-4.0 | Hugging Face |
| GPT-2 con 33,7M (G2B, 8 capas) | 33,7M | no disponible | 42,69 | no disponible | Hugging Face |

Frente a GPT-2 de OpenAI del tamano equivalente no hay datos de comparacion en la informacion disponible.

## Limitaciones y advertencias
- Desempeno inferior al transformer emparejado: 1,048x la perplejidad de FF14-4B tras 4,26B tokens; el autor senala explicitamente que la brecha no se cierra.
- Solo ingles; no consta concurrencia multilingue ni evaluacion fuera de OpenWebText.
- Longitud de contexto no declarada; las metricas son unicamente a bloque 512, por lo que no hay evidencia de manejo de contextos largos.
- Riesgo de alucinacion no cuantificado; es un modelo de investigacion de 76,6M de parametros entrenado con 56 tokens por parametro, sin RLHF ni DPO.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que descarta su uso en produccion conversacional.
- El checkpoint se reanuda desde SR2-NP-L8-2B en el paso 82.500; los pasos 1-82.500 proceden del pool de 2B y solo los posteriores del pool de 4B, una posible irregularidad heredada que conviene tener en cuenta al replicar.
- Resultados no verificados: la metrica esta marcada como `verified: false`; no hay evaluacion independiente ni terceros.
- La arquitectura es no estandar y no hay integracion en runtimes de inferencia populares; el esfuerzo de portabilidad y la ausencia de herramientas de cuantizacion son un coste real de despliegue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no hay garantia de soporte ni de mantenimiento del repo.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b
- Modelo base previo (2B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Modelo original de la ladder (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Referencia GPT-2 emparejada a 4B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-4b
- Referencia GPT-2 emparejada a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- GPT-2 emparejada a 0,53B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 de 33,7M a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Coleccion de modelos de 4B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-4b-training-tokens-6b2b0988de0f4ed00b82b3fd
- Coleccion de modelos de 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
