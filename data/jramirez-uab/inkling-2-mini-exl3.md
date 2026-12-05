# JRamirez-UAB/Inkling-2-Mini-EXL3

## Resumen

Inkling-2-Mini-EXL3 es una cuantizacion comunitaria no oficial del modelo thinkingmachines/Inkling-2-Mini, un modelo de lenguaje y vision de arquitectura mixta de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token. Lo desarrolla el usuario JRamirez-UAB y emplea el formato EXL3 (exllamav3) para comprimir los pesos a 3,00 bits por peso en los expertos enrutados, 5 bits en la atencion y 6 bits en el `lm_head`, manteniendo en BF16 la torre de vision, los embeddings y la cabeza MTP DSpark. El resultado ocupa 12,3 GB y permite servir el contexto completo de 262.144 tokens con vision en una unica RTX 3090 de 24 GB.

El modelo base, de Thinking Machines, incorpora una arquitectura de transformer con bucles (looped-transformer): 24 capas, 128 expertos enrutados con 8 activos, y las capas intermedias 6 a 17 se ejecutan tres veces por token. Ademas incluye decodificacion especulativa DSpark MTP y una cache KV con claves int8 y valores int4 (`k8v4_per_token_head`). La cuantizacion esta pensada y calibrada especificamente para un agente local de administracion de sistemas Linux en espanol, usando opencode con tool calling.

Su relevancia actual radica en que demuestra que un modelo MoE vision-lenguajeje de 26B con contexto de 262k puede ejecutarse en hardware de consumo Ampere (RTX 3090) con una divergencia KL de aproximadamente 0,015 frente al modelo BF16. No obstante, es un checkpoint experimental que depende de una version concreta de vLLM nightly y de un plugin propio (`vllm-quantpack`), por lo que su adopcion en produccion exige replicar exactamente ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer (24 capas, 128 expertos enrutados, 8 activos; capas 6-17 ejecutadas 3 veces por token) |
| Parametros totales | 5.814.367.360 (segun safetensors del repo); la model card declara 26,4B totales y 3,4B activos |
| Parametros activos | 3,4B (segun model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3: 3,00 bpw en expertos enrutados, 5 bits en atencion, 6 bits en `lm_head`; vision, embeddings y MTP en BF16; variante alternativa de 2,5 bpw en rama aparte |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, requiere exllamav3 y vllm-quantpack) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y estructura de bucles: 24 capas, 128 expertos enrutados con 8 activos por token, y las capas intermedias 6 a 17 se ejecutan tres veces por token, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. Incorpora una torre de vision para entrada image-text-to-text, una cabeza de decodificacion especulativa DSpark MTP (multi-token prediction) que verifica 7, 3 o 2 tokens segun el tamano de lote, y una cache KV denominada `k8v4_per_token_head` con claves en int8 y valores en int4.

La cuantizacion EXL3 se genero a partir de una desquantizacion exacta en BF16 de la release NVFP4 del modelo base. La calibracion incluye trazas reales de conversaciones de administracion de sistemas y agentes en espanol, y la evaluacion de calidad se centra en ese caso de uso. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el paper arXiv:2406.11235 como referencia, pero no detalla su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento siempre activo; el parametro `reasoning_effort` (0,0-0,99) modula la extension del razonamiento, pero incluso en 0 el modelo razona brevemente.
- Comprension de imagenes (image-text-to-text) mediante torre de vision integrada.
- Tool calling y function calling, validado con la peticion real de opencode (58/60 y 56/60 en dos ejecuciones).
- Ejecucion de tareas de agente multi-paso con comandos reales (26/30 en tareas de agente).
- Recuperacion en contexto largo: needle con 8 hechos en 64k, 128k y 241k tokens, 8/8 en cada caso; 8 sesiones concurrentes de 30k tokens, 8/8.
- Capacidades multilingues limitadas a espanol e ingles.
- Decodificacion especulativa DSpark MTP para acelerar la generacion.
- Soporte de contexto de 262.144 tokens con vision en una sola GPU de 24 GB.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo puede gestionar conversaciones multi-turno con tool calling y ejecutar comandos reales, aprovechando sus 262.144 tokens de contexto para mantener el estado de sesiones largas de diagnostico y reparacion en una unica RTX 3090.
- Automatizacion de soporte tecnico en espanol: con contexto largo y capacidad de razonamiento, puede atender conversaciones multi-turno con historial extenso e imagenes de capturas de pantalla o diagramas de error.
- Analisis de documentacion tecnica y logs: la ventana de 262k tokens permite ingerir manuales, ficheros de configuracion y trazas de sistema completos en una sola peticion para responder preguntas concretas.
- Asistente de codigo en pipelines de CI/CD: el soporte de tool calling y la integracion con vLLM permiten conectarlo a herramientas de build, test y despliegue para diagnosticar fallos a partir de la salida de las herramientas.
- Revision de imagenes tecnicas: la torre de vision permite interpretar diagramas de red, capturas de terminal o esquemas de arquitectura junto con texto explicativo.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 12,3 GB y caber en una RTX 3090, es adecuado para entornos de laboratorio o departamentos de TI que no disponen de GPUs de centro de datos.
- Prototipado de agentes de razonamiento multi-paso: el modo de razonamiento con `reasoning_effort` configurable permite ajustar el coste computacional segun la complejidad de la tarea.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Divergencia KL frente a BF16 (traza opencode) | 0,0147 |
| Divergencia KL frente a BF16 (traza publica de turboderp) | 0,0156 |
| Tool calls con peticion real de opencode | 58/60 y 56/60 en dos ejecuciones |
| Tareas de agente (ejecucion real de comandos) | 26/30 (9, 8, 9) |
| Razonamiento (`xhigh`) | 48/48 |
| Vision | 15/15 |
| Needle en contexto largo (64k / 128k / 241k) | 8/8 en cada nivel |
| 8 sesiones concurrentes de 30k tokens | 8/8 |
| Bucles a temperatura 1,0 | 0/30 |
| Decodificacion, 1 / 2 / 4 / 8 peticiones | 106,7 / 177,9 / 240,1 / 269,6 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,3 GB de pesos en EXL3 3,00 bpw; la variante de 2,5 bpw ocupa 10,7 GB. Con cache KV `k8v4_per_token_head` el pool alcanza 369.890 tokens (1,41 x 262.144) en 24 GB, con 777 MiB libres en el pico.
- GPU recomendadas: RTX 3090 (24 GB, Ampere) es el objetivo declarado y probado; tambien se probo en A40. En GPUs de 16 GB no es viable con ningun tamano de esta familia.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con contexto completo y vision.
- Opciones de despliegue: vLLM nightly exacto `0.34.0rc1.dev1136+gcb19fedd8`, exllamav3 1.6.7 y plugin `vllm-quantpack` 0.1.10 o superior. Transformers, SGLang y un `pip install vllm` estandar no pueden cargarlo.
- Latencia y throughput: decodificacion de 106,7 tok/s con 1 peticion, 177,9 con 2, 240,1 con 4 y 269,6 con 8, medidos en RTX 3090 con limite de potencia de 300 W.
- Parametros de generacion recomendados: temperatura 1,0, top_p 0,95, top_k 20; permitir al menos 4.000 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-EXL3 (este repo) | 26,4B totales / 3,4B activos (segun card); 5,8B en safetensors | 262.144 | Apache-2.0 | Hugging Face, requiere vLLM nightly + plugin |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | 262.144 | Apache-2.0 | Hugging Face |
| Rama 2,5 bpw de este repo | Igual, expertos a 2,5 bpw | 262.144 | Apache-2.0 | Hugging Face (rama) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: solo funciona con la version exacta de vLLM nightly `0.34.0rc1.dev1136+gcb19fedd8`, exllamav3 1.6.7 y `vllm-quantpack` 0.1.10 o superior; el plugin verifica el SHA-256 de cada fichero y rechaza otras builds.
- Los kernels CUDA de Inkling 2 en vLLM nightly estan orientados a Hopper y posteriores; el plugin anade la ruta EXL3 y carga versiones Ampere de 18 modulos, lo que implica riesgo de incompatibilidad futura.
- No es una release oficial de Thinking Machines; es una cuantizacion comunitaria.
- El modelo siempre razona: `enable_thinking: false` no tiene efecto, y en `reasoning_effort` 0 igualmente razona brevemente, lo que incrementa el consumo de tokens.
- La calibracion y evaluacion se centran en un caso de uso concreto (administracion de sistemas Linux en espanol con opencode); el rendimiento en otros dominios o idiomas puede diferir.
- Idiomas soportados limitados a espanol e ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se han publicado evaluaciones de sesgos.
- El contexto de 262.144 tokens solo es alcanzable con el pool KV completo; con sesiones concurrentes el contexto efectivo por sesion se reduce.
- No se han publicado resultados en benchmarks estandar, lo que dificulta la comparacion con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Inkling-2-Mini-EXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia: https://arxiv.org/abs/2406.11235
