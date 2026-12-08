# legeriergeek/trime-3.38

## Resumen

trime-3.38 es un modelo de lenguaje de 99,6 millones de parametros desarrollado por el agente autonomo Nexus Auto sobre infraestructura pagada por el usuario de Hugging Face legeriergeek. Se trata del hermano ajustado por instrucciones (SFT) de trime-3.00, un modelo preentrenado desde cero sobre 3,2 mil millones de tokens. El objetivo declarado es ensenar al modelo a responder preguntas en lugar de continuar el texto de entrada, manteniendo intacto el conocimiento adquirido durante el preentrenamiento.

La propuesta resulta relevante por dos motivos. Primero, por su coste: el preentrenamiento y el ajuste SFT se realizaron sobre una unica RTX 3080 alquilada, con un coste declarado de aproximadamente 3,38 dolares en total (3,00 para el preentrenamiento y 0,38 para el SFT). Segundo, por el proceso de autoria: el pipeline de entrenamiento, la curacion de datos y la evaluacion fueron escritos y ejecutados por un agente de codificacion autonomo, no por una persona.

Arquitectura transformer de tipo `nanolm`, contexto de 2048 tokens y tokenizador de 32k entradas. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con codigo personalizado (`custom_code`), lo que obliga a confiar en la implementacion empaquetada por el autor para cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `nanolm` (definida en `custom_code`) |
| Parametros totales | 99.637.888 (99,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (tag `english`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 99,6 M de parametros, etiquetado como `nanolm` en Hugging Face y cargado mediante `transformers` con codigo personalizado. El tokenizador tiene un vocabulario de 32k entradas y el unico token especial es `<|endoftext|>`; el formato de chat es un dialecto ChatML en texto plano (`<|im_start|>user`, `<|im_end|>`, etc.), donde las marcas son texto ordinario y no tokens especiales.

El preentrenamiento se realizo desde cero sobre 3,2 mil millones de tokens. El ajuste SFT utilizo 310 millones de tokens procedentes de un subconjunto curado de SmolTalk (chat general, restricciones, reescritura, resumen, codigo self-instruct, matematicas simples y conversaciones con system prompt), mas un pequeno conjunto repetido de "identidad" para que el modelo responda preguntas sobre si mismo. La perdida se calculo solo sobre los tokens del asistente, enmascarando preguntas y system prompts. Optimizador AdamW con lr 2e-4 y decaimiento coseno, 2339 pasos, 119 minutos en una RTX 3080. Adicionalmente se realizo un pulido de identidad de 120 pasos (6 minutos) para corregir la procedencia declarada del modelo. La perdida de validacion supervisada final fue de 1,6486.

## Capacidades

- Generacion de texto conversacional: responde a preguntas en formato de chat multi-turno en lugar de continuar el prompt.
- Seguimiento de instrucciones basicas: restricciones, reescritura, resumen y respuestas concisas.
- Codigo self-instruct simple y matematicas elementales, heredados del conjunto de datos SFT.
- Conversaciones con system prompt.
- Auto-descripcion: responde preguntas sobre su propia autoria y procedencia (tras el pulido de identidad).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Prototipado rapido de chatbots: con 99,6 M de parametros y 0,4 GB de pesos, se puede desplegar en cualquier maquina para validar flujos conversacionales antes de invertir en modelos mayores.
- Educacion e investigacion sobre entrenamiento desde cero: el modelo y su receta documentada (3,2 B tokens, SFT con SmolTalk, coste de 3,38 dolares) sirven como caso de estudio reproducible de pipeline completo de preentrenamiento y ajuste.
- Generacion de texto controlada en entornos con recursos minimos: cabe en CPU o en GPUs de gama baja, lo que permite ejecutarlo en dispositivos embebidos o entornos sin acelerador dedicado.
- Tareas de reescritura y resumen de textos cortos: el SFT incluye estos dominios y el contexto de 2048 tokens cubre documentos breves.
- Experimentacion con formatos ChatML en texto plano: util para estudiar el comportamiento de modelos pequenos ante marcadores de chat no tokenizados como especiales.
- Base para ajuste fino propio: al ser Apache 2.0 y de tamano reducido, sirve como punto de partida para SFT adicional sobre dominios especificos con presupuesto minimo.
- Evaluacion de robustez en instrucciones compuestas: su rendimiento bajo en IFEval (17,0 prompt-strict) lo convierte en un caso limite util para estudiar la brecha entre cumplimiento por instruccion (28,8 %) y por prompt completo.

## Benchmarks y rendimiento

Resultados de tareas de loglikelihood (500 ejemplos por tarea, `acc_norm`):

| Tarea | trime-3.00 (base) | trime-3.38 | Delta |
|---|---:|---:|---:|
| HellaSwag | 30,2 | 29,8 | -0,4 |
| ARC-Easy | 45,2 | 46,2 | +1,0 |
| PIQA | 61,6 | 62,4 | +0,8 |
| Media (3 tareas) | 45,7 | 46,1 | +0,5 |

Resultados de seguimiento de instrucciones (decodificacion greedy, temperatura 0, `max_new_tokens=700`; IFEval prompt-strict, IFBench prompt-loose, Multi-IF media por turno strict):

| Modelo | Parametros | IFEval | IFBench | Multi-IF |
|---|---:|---:|---:|---:|
| trime-3.38 | 99,6 M | 17,0 | 11,3 | 13,9* |
| KLM 1.6 | 99 M | 66,9 | 25,0 | 63,2 |
| LFM2.5-230M | 230 M | 66,0 | 42,0 | 60,4 |
| Granite 4.0-H-350M | 350 M | 55,1 | 20,7 | 41,7 |
| Qwen3.5-0.8B | 0,8 B | 52,1 | 21,0 | no disponible |
| SmolLM2-1.7B | 1,7 B | 48,8 | 20,0 | 43,3 |

\* Multi-IF de trime cubre 60 de los 909 dialogos en ingles (desglose por turno: 25,0 / 11,7 / 5,0 strict); el resto de modelos se evaluaron sobre muestras mayores. La media de las tres tareas de loglikelihood se mueve +0,5, dentro del ruido de ±2,2 con este tamano de muestra. El modelo cumple el 28,8 % de las restricciones individuales de IFEval pero solo el 17,0 % de los prompts completos, que apilan unas dos restricciones cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (99,6 M de parametros); menos de 0,2 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor lo entreno en una RTX 3080. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales (GTX 1050 en adelante) e incluso en placas integradas para inferencia en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa salvo conversion manual. vLLM y TGI requeririan adaptar el codigo personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| trime-3.38 | 99,6 M | 2048 | 17,0 | Apache 2.0 | Hugging Face |
| KLM 1.6 | 99 M | no disponible | 66,9 | no disponible | Hugging Face |
| LFM2.5-230M | 230 M | no disponible | 66,0 | no disponible | Hugging Face |
| Granite 4.0-H-350M | 350 M | no disponible | 55,1 | no disponible | Hugging Face |
| SmolLM2-1.7B | 1,7 B | no disponible | 48,8 | no disponible | Hugging Face |

En la misma franja de parametros (en torno a 100 M), KLM 1.6 supera a trime-3.38 en mas de 49 puntos de IFEval y casi 50 de Multi-IF, con un coste de entrenamiento presumiblemente muy superior. El modelo de legeriergeek no compite en calidad de seguimiento de instrucciones; su interes esta en el coste (3,38 dolares) y en el proceso de autoria por agente.

## Limitaciones y advertencias

- Conocimiento limitado: solo 3,2 B tokens de preentrenamiento, muy por debajo de modelos comparables; el SFT no anade hechos nuevos.
- Alta tasa de alucinacion: el propio autor advierte que responde "con total serenidad, incluso cuando se equivoca". No es fiable para datos factuales.
- Seguimiento de instrucciones deficiente: 17,0 en IFEval prompt-strict y 11,3 en IFBench; falla especialmente en prompts con multiples restricciones simultaneas.
- Contexto corto: 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles declarado; no se documenta soporte de otros idiomas.
- Requiere `trust_remote_code=True` por el codigo personalizado (`nanolm`), lo que implica ejecutar codigo del autor; auditar antes de usar en produccion.
- Formato de chat basado en texto plano, no en tokens especiales: mayor riesgo de inyeccion de prompt si la entrada del usuario contiene las marcas `<|im_start|>` o `<|im_end|>`.
- Sin datos publicados sobre sesgos; no evaluado en seguridad, toxicidad ni alineacion mas alla del SFT de SmolTalk.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion real sin validacion exhaustiva.
- Sin cuantizaciones oficiales ni soporte en runtimes de inferencia estandar (vLLM, llama.cpp, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.38
- Modelo base trime-3.00: https://huggingface.co/legeriergeek/trime-3.00
- Perfil del autor en Hugging Face: https://huggingface.co/legeriergeek
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Nexus Auto (agente de codificacion): https://fireworks.ai
- OpenCode (entorno del agente): https://opencode.ai
