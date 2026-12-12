# FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario FahadPrimeX, que aplica una compresion fisica del MoE original seguida de un proceso de recuperacion de capacidades mediante destilacion KL y ajuste fino con refuerzo sobre tareas de codigo. El modelo parte de 55.965B parametros totales y queda en 48.914B tras eliminar 2.240 expertos completos (de 256 a 200 expertos por capa) en las 40 capas MoE, conservando intactos el bloque GatedDeltaNet, la atencion dispersa de Qwen con contexto nativo de 1.048.576 tokens, la tabla PLE de n-gramas y el modulo MTP.

La propuesta es relevante porque demuestra que un pruning fisico agresivo del -20% de expertos por capa puede compensarse con un refit ridge en forma cerrada (48,1 s para las 40 capas) y una fase posterior de RL verificado en ejecucion y destilacion KL desde el profesor original. El autor reporta mejoras sobre el modelo base en MMLU-100 (74,0% frente a 71,0%) y en MBPP-100 Pass@1 (76,0% frente a 74,0%), con una perdida de perplejidad en WikiText-2 (11,443 frente a 10,325).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y cuantizaciones GGUF verificadas en llama.cpp (Q4_K_M y Q8_0 dividido). Soporta cinco idiomas declarados (ingles, arabe, frances, espanol y chino) y esta orientado a generacion de codigo, razonamiento y tareas agente con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, Qwen Sparse Attention y modulo MTP; 40 capas MoE |
| Parametros totales | 48.913.618.800 (48,914B) segun safetensors; el autor indica 48,914B tras eliminar 7,051B respecto al base |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF Q4_K_M (29,09 GiB) y Q8_0 dividido (32,44 + 15,59 GiB); safetensors en BF16 presumiblemente por el tamano del repo (97,8 GB) |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora GatedDeltaNet (capa de estado recurrente con compuerta), Qwen Sparse Attention con ventana nativa de 1M tokens, una tabla PLE de n-gramas y un modulo MTP (multi-token prediction). HexaQwen4 reduce el numero de expertos por capa de 256 a 200 mediante una deduplicacion fisica protegida por dominio (4 dominios de codigo), eliminando 2.240 expertos en total. Sobre esa estructura podada se resuelve un refit ridge en forma cerrada de matrices 512x512 para las 40 capas en 48,1 s, lo que reduce el error de reconstruccion L2 por capa un 65,0% (de 3,31% a 1,16%). GatedDeltaNet, la atencion dispersa, la tabla PLE y el MTP permanecen congelados al 100%.

La segunda fase (Q4-2) entrena unicamente un LoRA sobre mlp.shared_expert (9,83M parametros) con RL verificado en ejecucion sobre tareas Python: 1.496 programas ejecutados y 40 auto-rescates en casos dificiles. La fase Q4-2.5 ajusta el router (40x mlp.gate con lr=1e-6) y aplica destilacion KL offline Top-64 desde el profesor original sobre el shared expert, reduciendo la divergencia KL de 0,6331 a 0,1924 (-69,6%). No se detalla el volumen total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las tareas de codigo ejecutadas.

## Capacidades

- Generacion de codigo en Python con verificacion de ejecucion: el autor reporta 89,02% Pass@1 en HumanEval-164 en la etapa Q4-2 y 87,20% en la version final Q4-2.5.
- Razonamiento y conocimiento general: MMLU-100 en 0-shot logprob con 74,0%, superior al base segun el autor.
- Matematicas: GSM8K-100 con 91,0% exact match.
- Contexto largo: supera la prueba needle de 6K tokens en llama.cpp y declara ventana nativa de 1M tokens.
- Tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque el formato chat de Qwen4 y el modulo MTP sugieren soporte de plantillas conversacionales.
- Capacidades de agente y razonamiento multi-paso: el entrenamiento RL con ejecucion real de programas apunta a este uso, aunque no se cuantifica en benchmarks especificos de agentes.
- Multilingue: pruebas de ejecucion en EN, FR, ES y ZH (4/4) y generacion de SQL, JSON, Node.js y depuracion Python (3/3).
- Generacion de proyectos completos: produce un RPG 2D en pygame de 700 lineas ejecutable sin errores en una sola pasada de 16K tokens.
- Modo thinking configurable: la model card menciona el parametro reasoning_effort="off" en transformers y "effort": "off" en llama-server para respuestas rapidas sin razonamiento extendido.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones y tests, ya que su Pass@1 en HumanEval-164 (87,20%) y su entrenamiento con ejecucion real reducen errores sintacticos y logicos en Python.
- Reparacion y depuracion automatica de codigo: el entrenamiento RL con 40 auto-rescates sobre programas fallidos lo hace adecuado para tareas de fix-up y refactorizacion con validacion por ejecucion.
- Asistente de programacion con contexto de repositorio: su ventana de 1M tokens permite cargar varios ficheros y documentacion en una sola sesion, util para revisiones de codigo y explicacion de arquitecturas.
- Generacion de prototipos jugables o scripts completos: el caso verificado de un RPG en pygame de 700 lineas en una sola pasada lo posiciona para scaffolding de proyectos pequenos y demos.
- Analisis y generacion de datos estructurados: las pruebas de SQL, JSON y Node.js indican uso en pipelines ETL, generacion de consultas y validacion de esquemas.
- Atencion multilingue: con soporte declarado de en, ar, fr, es y zh, puede emplearse en soporte tecnico y documentacion para equipos distribuidos, aunque el autor advierte de posibles artefactos de code-switching en arabe.
- Despliegue en hardware de gama alta unica: al caber en una GPU de 96 GB y ofrecer GGUF Q4_K_M de 29,09 GiB, es viable para inferencia local en estaciones de trabajo sin cluster.

## Benchmarks y rendimiento

| Benchmark | Metrica | Qwen4-35B-A3B original | Q4-1 (solo ridge) | Q4-2 (coding-RL) | Q4-2.5 final |
|---|---|---:|---:|---:|---:|
| HumanEval-164 | Pass@1 ejecucion real | no disponible | 81,71% | 89,02% | 87,20% |
| HumanEval-164 | HexaCode Pass@6 | no disponible | no disponible | 97,56% | no disponible |
| MBPP-100 (test) | Pass@1 ejecucion real | no disponible | 74,0% | 71,0% | 76,0% |
| MBPP-100 (test) | HexaCode Pass@6 | no disponible | no disponible | 87,0% | no disponible |
| MMLU-100 | 0-shot logprob | 71,0% | 72,0% | 73,0% | 74,0% |
| GSM8K-100 | exact match | 92,0% | 89,0% | 91,0% | 91,0% |
| WikiText-2 | perplejidad | 10,325 | 11,631 | 11,564 | 11,443 |
| Needle 6K (llama.cpp) | passkey exacta | no disponible | no disponible | no disponible | PASS |
| Multilingue / SQL / JSON / Node.js / Py-Debug | ejecucion real | no disponible | no disponible | no disponible | PASS |
| RPG 2D pygame 16K | fichero unico ejecutable | no disponible | no disponible | no disponible | PASS (700 lineas, 0 errores) |

Los datos proceden de la model card del autor; no se han verificado de forma independiente. Los benchmarks marcados como no disponibles no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el pruning y el refit se realizaron en una unica GPU de 96 GB; el repo pesa 97,8 GB en safetensors, por lo que la inferencia en precision completa requiere al menos esa capacidad.
- Cuantizacion GGUF Q4_K_M: 29,09 GiB, viable en GPUs consumer de 32 GB (RTX 5090) o 24 GB con offload parcial a CPU.
- Cuantizacion GGUF Q8_0: dividida en dos ficheros de 32,44 y 15,59 GiB, requiere aproximadamente 48 GiB en total.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB o estaciones con 96 GB para BF16.
- Cabe en consumer GPU: si, en formato Q4_K_M en tarjetas de 24-32 GB con posible offload; no en BF16.
- Opciones de despliegue: llama.cpp y llama-server verificados por el autor; transformers con apply_chat_template; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B | 48,914B | A3B | 1.048.576 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,965B | A3B | 1.048.576 | no disponible en la informacion | Hugging Face |
| Q4-1 Pristine (intermedio) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base y con la etapa intermedia Q4-1 del propio autor. No se dispone de datos de otros modelos MoE comparables.

## Limitaciones y advertencias

- Perdida de perplejidad: WikiText-2 empeora de 10,325 en el base a 11,443 en el modelo final, lo que indica cierta degradacion en modelado de lenguaje general tras el pruning.
- Artefactos multilingues: el autor reconoce que, tras eliminar 2.240 expertos, pueden aparecer tokens de code-switching en prompts en arabe o con etiquetas HTML, en comparacion con tareas puras en Python o ingles.
- Benchmarks no independientes: todos los resultados provienen de la model card del autor y no se han verificado de forma externa; los tamanos de evaluacion son reducidos (100-164 ejemplos).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad ni de tasas de alucinacion.
- Sesgos: no se detalla ningun analisis de sesgos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se especifica en la informacion; conviene verificar la compatibilidad antes de un despliegue comercial.
- Contexto: aunque declara 1M tokens nativos, la unica prueba publicada es una needle de 6K tokens, por lo que el rendimiento real en contextos muy largos no esta cuantificado.
- Tool calling y agentes: no se aportan benchmarks especificos de function calling ni de tareas multi-paso con herramientas.
- Reproducibilidad: el proceso de pruning y refit se describe a alto nivel; no se detalla el dataset completo de RL ni los hiperparametros de todas las fases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
- GGUF del modelo: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logs de benchmarks y verificaciones (carpeta q4_benchmarks dentro del repo): https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B/tree/main/q4_benchmarks
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
