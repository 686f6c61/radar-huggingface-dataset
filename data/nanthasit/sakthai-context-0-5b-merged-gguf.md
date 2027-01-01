# Nanthasit/sakthai-context-0.5b-merged-GGUF

## Resumen

SakThai Context 0.5B merged (GGUF) es un repositorio derivado que publica las cuantizaciones en formato GGUF del modelo Nanthasit/sakthai-context-0.5b-merged, un modelo de 494.032.768 parametros (~0,5B) desarrollado por Nanthasit Burankum. Se trata de un merge orientado a tool calling y function calling sobre Qwen2.5-0.5B-Instruct, disenado explicitamente para inferencia en CPU en dispositivos de borde (Raspberry Pi, portatiles antiguos y telefonos).

El repositorio proporciona un unico fichero cuantizado, sakthai-0.5b-Q4_K_M.gguf, de 0,40 GB (397.808.352 bytes), pensado para ejecutarse con llama.cpp, Ollama o llama-cpp-python. Su relevancia radica en que empaqueta un modelo de agentes y llamadas a funciones en un tamano que cabe en memoria de sistemas sin GPU, con licencia Apache 2.0 y sin dependencias de infraestructura de servidor.

La model card reporta una precision de seleccion de herramientas de 5/5 con el fichero Q4_K_M en llama.cpp en modo solo CPU con 2 hilos. El conjunto de datos declarado es Nanthasit/sakthai-combined-v7 y el modelo base completo (pesos safetensors, tokenizador y ficheros de evaluacion) reside en el repositorio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-0.5B-Instruct (detalles de capas y atencion no disponibles) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repositorio base Nanthasit/sakthai-context-0.5b-merged) |

## Arquitectura y entrenamiento

El modelo base es un merge de Qwen2.5-0.5B-Instruct, por lo que hereda la arquitectura transformer densa de la familia Qwen2.5 con atencion de tipo decoder-only. Los metadatos del Hub confirman 494.032.768 parametros totales y no se ha publicado informacion sobre numero de capas, dimension de cabeza, uso de atencion linear o mecanismos de decodificacion especulativa. El contexto de trabajo indicado en los comandos de la model card es de 4096 tokens.

No se documentan detalles del proceso de merge (por ejemplo, magnitud del ajuste de pesos o si se aplico SLERP, TIES o weighted average) ni del entrenamiento posterior, como volumen de tokens, composicion del dataset o uso de RLHF o DPO. Se declara el dataset Nanthasit/sakthai-combined-v7 como origen de los datos. Las innovaciones destacadas por el autor se centran en el posprocesado y la distribucion: cuantizacion Q4_K_M para CPU, soporte de plantilla Jinja para tool calling y publicacion de un unico fichero de 0,40 GB listo para llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation).
- Tool calling y function calling, con soporte de plantilla Jinja (flag --jinja en llama-server).
- Orientado a casos de uso de agentes, segun los tags del repositorio (agent, tool-calling, function-calling).
- Inferencia en CPU de bajo recurso: validado en llama.cpp con 2 hilos y sin GPU.
- Despliegue en multiples entornos: llama.cpp, llama-server, Ollama y llama-cpp-python.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- No se declaran capacidades de vision, audio, modo de razonamiento explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- Automatizacion de agentes de bajo consumo en Raspberry Pi: el modelo puede residir en 0,40 GB de RAM y gestionar seleccion de herramientas 5/5 en CPU de 2 hilos, lo que permite desplegar asistente local en dispositivos domoticos o edge sin GPU.
- Asistentes offline en portatiles antiguos: con cuantizacion Q4_K_M y ventana de 4096 tokens, se puede ejecutar un chatbot con llamadas a funciones locales (por ejemplo, consulta de datos del sistema o ficheros) sin conexion.
- Integracion en aplicaciones moviles o embebidas: el unico fichero GGUF y la licencia Apache 2.0 facilitan el empaquetado dentro de apps Android o Linux con llama-cpp-python.
- Prototipado rapido de pipelines de function calling: sirve como modelo ligero para validar esquemas JSON y rutas de herramientas antes de escalar a modelos mayores.
- Servicios de soporte tecnico simples en ingles: la ventana de 4096 tokens cubre conversaciones multi-turno breves y el modelo esta ajustado para invocar herramientas de consulta externa.
- Evaluacion de routers de agentes en entornos air-gapped: permite probar la logica de seleccion de herramientas en infraestructura sin GPU ni acceso a servidores externos.

## Benchmarks y rendimiento

La informacion disponible solo incluye una metrica declarada por el autor en la model card: precision de seleccion de herramientas de 5/5 con el fichero sakthai-0.5b-Q4_K_M.gguf en llama.cpp, solo CPU, 2 hilos, medido el 2026-07-30.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Seleccion de herramientas (tool selection accuracy) | 5/5 | llama.cpp, CPU-only, 2 hilos, Q4_K_M, 2026-07-30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 VRAM en modo CPU; el fichero Q4_K_M ocupa 0,40 GB y requiere aproximadamente 0,5-0,8 GB de RAM incluyendo overhead de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y el codigo de ejemplo admite n_gpu_layers=-1 para volcar capas a GPU si existe una.
- Cabe en cualquier GPU consumer (RTX 4090, series 30/40, integradas) y en CPU de bajo perfil; validado en CPU de 2 hilos.
- Opciones de despliegue: llama.cpp (llama serve -hf), llama-server, Ollama (ollama run hf.co/...), llama-cpp-python, y cualquier runtime compatible con GGUF y plantilla Jinja.
- Latencia y throughput: no disponibles como cifras publicadas; la unica referencia es la evaluacion en CPU de 2 hilos para tool selection.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| SakThai Context 0.5B merged GGUF | 494.032.768 (~0,5B) | 4096 (uso indicado) | Apache 2.0 | GGUF Q4_K_M; base safetensors en repositorio principal |
| Qwen2.5-0.5B-Instruct (modelo original) | ~0,5B | No disponible en esta ficha | Apache 2.0 | safetensors y GGUF en el Hub |
| Otros modelos 0,5B orientados a tool calling | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a Qwen2.5-0.5B-Instruct, del que SakThai deriva; no se dispone de datos de rendimiento comparativo publicado entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; no se garantiza calidad en otros idiomas.
- Tamano de 0,5B: alta probabilidad de alucinacion en tareas de conocimiento abierto, matematicas y razonamiento complejo.
- La metrica publicada (5/5 en seleccion de herramientas) procede de una evaluacion muy reducida y del propio autor; no es representativa de robustez en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La ventana de contexto indicada (4096) proviene de los comandos de ejemplo; no se especifica contexto maximo nativo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de merge no incluyen auditoria independiente.
- El repositorio contiene un unico fichero Q4_K_M; no hay cuantizaciones alternativas (Q5, Q8, F16) para ajustar calidad frente a tamano.
- La informacion sobre datos de entrenamiento (dataset combined-v7) no detalla composicion ni volumen de tokens, lo que dificulta evaluar riesgos de contaminacion o sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF
- Repositorio base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Fichero cuantizado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF/resolve/main/sakthai-0.5b-Q4_K_M.gguf
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
