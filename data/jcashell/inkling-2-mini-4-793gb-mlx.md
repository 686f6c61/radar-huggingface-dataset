# Jcashell/Inkling-2-Mini-4.793GB-MLX

## Resumen

Inkling-2-Mini-4.793GB-MLX es una cuantizacion en formato MLX del modelo Inkling-2-Mini (desarrollado originalmente por thinkingmachines) preparada por el usuario Jcashell para ejecucion en Apple silicon. El paquete incluye dos directorios: `exact`, con los pesos principales en safetensors BF16 comprimidos de forma sin perdida para los tensores de steering y cuantizacion mixta con perdida para los pesos primarios (4.793 GB), y `mix`, un modelo borrador (draft) de 130,9 MB para decodificacion especulativa. El modelo base es una arquitectura Mixture-of-Experts (MoE) de generacion de texto.

La compilacion es un build de investigacion con un cargador MLX personalizado: ni Transformers estandar ni MLX-LM pueden leer este formato. Segun las mediciones del autor en un Apple M5 Pro con 64 GB de memoria unificada, la divergencia respecto al modelo oficial medida como KL forward de vocabulario completo es de 0,09392 nats/token sobre 5.760 posiciones, y el modelo responde 31/32 preguntas de GSM8K con un presupuesto de razonamiento de 512 tokens, frente a 32/32 del original. La decodificacion especulativa eleva el rendimiento de 42,42 a 64,31 tokens/s en generacion con razonamiento.

Es relevante para desarrolladores que quieran ejecutar un MoE de forma local en Mac con memoria unificada, con decodificacion especulativa integrada y soporte de contexto largo (hasta 131.072 tokens con una configuracion de cache separada), aunque la ausencia de pesos de vision, el cargador no estandar y la licencia heredada limitan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con decodificacion especulativa; cargador MLX personalizado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (con configuracion de cache separada de 849 MB); la configuracion de inicio rapido usa contexto corto |
| Tipos de cuantizacion | mixta con perdida (pesos primarios) y compresion sin perdida de tensores de steering BF16; nombre `exact` se refiere a esta compresion sin perdida |
| Idiomas soportados | no disponible |
| Licencia | other / see-upstream-terms (terminos heredados del modelo base) |
| Formato de pesos | safetensors (directorio `exact`) y borrador `mix` con configuracion y shortlist |
| Tamano del repositorio | 5,0 GB |
| Tamano de pesos exactos | 4.793.069.425 bytes |
| Tamano del borrador | 130.890.768 bytes |
| Tamano total de ambos directorios | 4.950.300.211 bytes |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts (MoE) de generacion de texto, segun las etiquetas del repositorio. La build incluye un modelo objetivo (`exact`) y un modelo borrador opcional (`mix`) que propone varios tokens a la vez y son verificados por el objetivo, mecanismo de decodificacion especulativa. Los pesos primarios usan cuantizacion mixta de precision con perdida, mientras que los tensores de steering BF16 se almacenan con compresion sin perdida. No se incluyen pesos de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que la build es un experimento de compresion (Inkling compression experiments) y que no incluye codigo ni pesos de Fermion; asimismo, el trabajo independiente no establece paridad con Neutrino-2. La seleccion del par objetivo y borrador se hizo por su baja KL forward y por el tiempo medido en preguntas calificadas. Las mediciones de KL (0,09392 nats/token sobre 5.760 posiciones con prefijos identicos y 180 prompts reutilizados) documentan la divergencia respecto al modelo oficial, pero no implican un porcentaje concreto de retencion en benchmarks.

## Capacidades

- Generacion de texto autoregresiva en un unico flujo, con un solo request a la vez (no hay batching concurrente).
- Decodificacion especulativa opcional mediante el borrador `mix`, que acelera la decodificacion de 42,42 a 64,31 tokens/s en generacion con razonamiento.
- Razonamiento con presupuesto de tokens de pensamiento (etiquetas think), configurable (por ejemplo, 512 tokens); en GSM8K respondio 31/32 correctamente.
- Generacion de codigo: 7 de 8 prompts cortos de programacion se completaron correctamente; uno produjo repeticion y alcanzo el limite de generacion. Esos programas no se ejecutaron ni se calificaron.
- Contexto largo: con contexto de 131.072 tokens y cache separada, recupero tres valores solicitados en una respuesta corta, aunque los omitio en tareas de codigo.
- Capacidad multilingue: no disponible.
- Vision: no incluida (no hay pesos de vision).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion.

## Casos de uso

- Ejecucion local de un MoE de generacion de texto en Mac con Apple silicon: el paquete MLX esta pensado para memoria unificada (pico medido de 5,682 GB con borrador y 6,2503 GB en contexto largo), por lo que puede desplegarse en equipos con 64 GB como el M5 Pro usado en las mediciones.
- Generacion de codigo asistida en IDE local: con un rendimiento de 70,21 tokens/s en decodificacion para prompts cortos, adecuado para autocompletado y explicaciones de codigo sin enviar datos a la nube; requiere revision porque un prompt produjo repeticion y los programas no se ejecutaron.
- Resolucion de problemas matematicos con cadena de razonamiento controlada: el modo con presupuesto de pensamiento (512 tokens) logra 31/32 en GSM8K, util en pipelines de evaluacion o aplicaciones didacticas que necesitan un modelo local.
- Recuperacion de informacion en documentos extensos: la ventana de 131.072 tokens permite resumir o preguntar sobre documentos largos, aunque conviene validar la fidelidad porque en tareas de codigo omitio valores solicitados.
- Investigacion en cuantizacion y compresion de modelos: el par `exact`/`mix` con metricas KL publicadas y scripts de reproduccion sirve para estudiar tecnicas de cuantizacion mixta, compresion sin perdida de tensores BF16 y decodificacion especulativa.
- Prototipado de decodificacion especulativa: el borrador `mix` (130,9 MB, 32.768 filas de draft) permite medir el impacto del draft en latencia y throughput (de 42,42 a 64,31 tokens/s) para estudiar optimizaciones de inferencia.
- Asistencia puntual de un solo usuario en herramientas internas: el modelo procesa una peticion a la vez, por lo que encaja en scripts de linea de comandos, bots personales o cuadernos de investigacion, no en servicios concurrentes.

## Benchmarks y rendimiento

| Prueba | Resultado de esta build | Modelo original / referencia | Notas |
|---|---|---|---|
| GSM8K (presupuesto de pensamiento de 512 tokens) | 31/32 correctas | 32/32 del original | 180 prompts reutilizados en desarrollo; el original obtuvo 32/32 |
| KL forward de vocabulario completo (oficial a esta build) | 0,09392 nats/token | referencia: 0 nats/token | 5.760 posiciones, prefijos identicos |
| Codigo (8 prompts cortos) | 7/8 completados; 1/8 con repeticion | no disponible | No se ejecutaron ni calificaron los programas |
| Decodificacion con razonamiento, sin borrador | 42,42 tokens/s | no disponible | Contexto de 512 tokens de pensamiento |
| Decodificacion con razonamiento, con borrador | 64,31 tokens/s | no disponible | Pea de 5.682 GB |
| Tiempo total para 32 respuestas (con procesamiento de prompt) | 126,23 s sin borrador; 89,53 s con borrador | no disponible | Apple M5 Pro, 64 GB de memoria unificada |
| Contexto largo (131.072 tokens) | Recupero los tres valores en respuesta corta; los omitio en codigo | no disponible | Cache separada de 849 MB; pico de 6,2503 GB |
| Codigo, decodificacion agregada | 70,21 tokens/s | no disponible | 7 prompts completados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 5,7 GB en pico con borrador (medido 5,682 GB) y 6,25 GB en contexto largo con cache separada de 849 MB; el directorio completo ocupa 5,0 GB en disco.
- GPU recomendadas: Apple silicon con memoria unificada suficiente para alojar el modelo y la cache; las mediciones se realizaron en un Apple M5 Pro con 64 GB.
- GPU de consumo: el formato es MLX exclusivo para Apple silicon; no hay versiones GGUF o CUDA en la informacion disponible. No se reportan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: solo el runtime y cargador fijados del repositorio neutrino2-replication (MLX 0.33.0, mlx-metal 0.33.0, mlx-lm 0.32.2, transformers 5.27.1, numpy 2.5.5 y el fork lookatmyquant en un commit concreto). Transformers estandar y MLX-LM no pueden leer este formato; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,42 tokens/s de decodificacion sin borrador; 64,31 tokens/s con borrador; 70,21 tokens/s en prompts cortos de codigo sin borrador; 32 respuestas en 89,53 s con borrador frente a 126,23 s sin el.
- Concurrencia: procesa un unico request a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-4.793GB-MLX (esta build) | no disponible (MoE) | hasta 131.072 tokens | KL 0,09392 nats/token; GSM8K 31/32; 64,31 tokens/s con borrador | other / see-upstream-terms | Hugging Face, formato MLX, cargador personalizado |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible (MoE) | no disponible | GSM8K 32/32 | terminos heredados | Hugging Face |
| shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB | no disponible | no disponible | no disponible | no disponible | Hugging Face (base de esta cuantizacion) |
| shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB | no disponible | no disponible | no disponible | no disponible | Hugging Face (base de esta cuantizacion) |

El autor indica que el trabajo independiente no establece paridad con Neutrino-2 y que no se incluye codigo ni pesos de Fermion. No se dispone de otros modelos comparables con datos en la informacion proporcionada.

## Limitaciones y advertencias

- La build es un experimento de investigacion con cargador MLX personalizado; Transformers y MLX-LM estandar no pueden cargarla y hay que fijar versiones exactas de dependencias y commits.
- Procesa una sola peticion a la vez; no es adecuada para servicios concurrentes.
- La cuantizacion mixta de los pesos primarios es con perdida; la KL de 0,09392 nats/token mide diferencias de probabilidad y no garantiza un porcentaje concreto de retencion en benchmarks.
- En codigo, uno de ocho prompts produjo repeticion y alcanzo el limite de generacion; los programas generados no se ejecutaron ni se calificaron, por lo que hay que revisarlos antes de usarlos.
- En contexto largo, el modelo recupero los valores solicitados en una respuesta corta pero los omitio en tareas de codigo; conviene validar la fidelidad en tareas largas.
- No incluye pesos de vision y carece de capacidades multimodales.
- No hay informacion sobre idiomas soportados ni sobre tool calling o uso en agentes.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el autor no reporta evaluacion especifica.
- Sesgos conocidos: no disponible.
- Licencia: terminos heredados del modelo base (`see-upstream-terms`, fichero NOTICE.md); hay que revisar las condiciones antes de cualquier uso comercial.
- El trabajo independiente no establece paridad con Neutrino-2 y no incluye codigo ni pesos de Fermion.
- La model card fue preparada por un agente de IA (Codex, GPT-6.3 Astra) en nombre de Julian; conviene verificar los datos antes de citarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jcashell/Inkling-2-Mini-4.793GB-MLX
- Licencia y terminos: https://huggingface.co/Jcashell/Inkling-2-Mini-4.793GB-MLX/blob/main/NOTICE.md
- Repositorio de replicacion y entorno fijado: https://tangled.org/julian.levhicks.com/neutrino2-replication
- Guia de inicio rapido: https://tangled.org/julian.levhicks.com/neutrino2-replication/blob/6076de256fec40c947adca7dd97a701b21c6a927/docs/quickstart.md
- Tablas de optimizacion de KL: https://tangled.org/julian.levhicks.com/neutrino2-replication/blob/6076de256fec40c947adca7dd97a701b21c6a927/docs/kl-optimization.md
- Fork de cuantizacion lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion base 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Cuantizacion base 5.4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
