# jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202

## Resumen

WARMIND-GLM-5.4-DUO-FLARE-gb202 es un checkpoint derivado del modelo multimodal zai-org/GLM-5.4, publicado por el usuario jcartu dentro de su colección WARMIND. No es un modelo entrenado desde cero: es un empaquetado de pesos cuantizados a 3,30 bpw (formato BVT v3.3 PAIR8K) y una pila de optimizaciones de inferencia orientadas específicamente a GPU Blackwell SM120 (GB202), integrada con la librería de runtime `flare`. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad multimodal del modelo base.

El interés de esta ficha está menos en el modelo subyacente que en su capa de despliegue: kernels SM120 propios (waves 1-21), recuperación de memoria de CUDA graphs (reducción de 4.436 MiB a 1.244 MiB de workspace por GPU), compresión de KV a 4 bits (`IsoCast`, obra de Antonio «repne»), búsqueda dispersa `IsoIndex-DSA`, decodificación especulativa `DFlash2` y un paquete de *steering* en vivo de cinco modos (`Auto-DUO v4`) conmutables por petición mediante `core_parameters`.

Los números publicados por el autor son autoinformados y de una única configuración de referencia: 4x 96 GB SM120, 1.114.112 tokens de KV residentes en VRAM sin offload a host, ventana de contexto máxima de 1.048.576 tokens, concurrencia C=16 y 142 descargas en Hugging Face. Resulta relevante ahora porque documenta el estado del arte de *serving* local de modelos de gran tamaño sobre Blackwell, aunque toda la evidencia procede de un único autor y de un repositorio de 1.008 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Modelo base GLM-5.4 (transformador multimodal); existe configuración raíz `glm_loop` según tags, sin detalle arquitectónico en la información proporcionada |
| Parametros totales | No disponible. El recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño. El autor cita pesos cuantizados a 3,30 bpw (BVT v3.3 PAIR8K) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`max_model_len` en la configuración de referencia) |
| Tipos de cuantizacion | Pesos 3,30 bpw (BVT v3.3 PAIR8K); cuantización de KV a 4 bits (IsoCast) |
| Idiomas soportados | No disponible (campo de idiomas vacío en la ficha de Hugging Face) |
| Licencia | `other` (licencia no estándar, sin términos detallados en la información proporcionada) |
| Formato de pesos | safetensors, orientado a la librería `flare` (8-bit según tags) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base zai-org/GLM-5.4 ni sus datos de entrenamiento (número de tokens, composición del dataset, fases de alineación como RLHF o DPO). Lo que sí se documenta es la capa de optimización añadida por el autor, que se apoya en varios componentes externos: los pesos cuantizados `3.30 bpw BVT v3.3 PAIR8K` de Derek Yates (Eidonix) y Martin Vit (@voipmonitor); la compresión de KV a 4 bits `IsoCast` y la búsqueda dispersa `IsoIndex-DSA` de Antonio «repne»; y los kernels SM120 propios de Black Armory, agrupados en 21 oleadas de tuning de prefill, decode y comunicación multi-GPU.

Las innovaciones técnicas destacadas por el autor son cuatro. Primero, un kernel de prefill nativo SM120 con transposición de bytes bit-exacta (0 ULP) que reduce la pila por hilo de 120 B a 16 B y la pila total del core a 32 B como máximo. Segundo, la recuperación de memoria de CUDA graph: el workspace compartido de grafo baja de 4.436 MiB a 1.244 MiB por GPU, es decir, 3.192 MiB por tarjeta y 12,47 GiB en un sistema de cuatro GPU. Tercero, `DFlash2` como decodificación especulativa, con un 67,62 % de aceptación de borradores y latencias autodeclaradas de 12,28 ms (`spec1x1`), 19,08 ms (`spec1x8`) y 44,29 ms (`spec8x8`). Cuarto, `Auto-DUO v4`, un paquete de *steering* en vivo de cinco modos (`stock`, `surgical`, `unrestricted`, `crisp_coder`, `straight_shooter`) conmutables por petición mediante `steering_scale` (0,0-2,5) y `steering_profile` (0,0-3,0) a través de `core_parameters` de Flare, sin reinicio ni proxy intermedio.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventanas de hasta 1.048.576 tokens.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), activa simultáneamente con la ventana larga en la configuración de referencia.
- Generación y edición de código en múltiples lenguajes: el autor reporta `Aider Polyglot 225` y porcentajes de Python (98,96 %) y Rust (96,09 %) en su medición de KLD sobre `OOD-15`.
- Soporte de *tool calling* estilo OpenAI: 5/5 respuestas HTTP 200 con JSON válido a través de los modos de *steering*.
- Flujos agénticos concurrentes: hasta C=16 peticiones simultáneas con 69.632 tokens de KV por hilo en la configuración de referencia.
- Decodificación especulativa (`DFlash2`) integrada, con aceptación de borrador del 67,62 %.
- Cambio de comportamiento por petición mediante perfiles de *steering*: modo de stock sin alterar, modo quirúrgico para código, modo «crisp coder», modo directo de chat y modo sin restricciones.
- Apertura de razonamiento extendido: el autor menciona un límite de 24.000 tokens de *thinking*, sugiriendo soporte de modo de razonamiento largo en el modelo base.

## Casos de uso

- Análisis de repositorios completos en una sola pasada: con una ventana de 1.048.576 tokens, el modelo puede ingerir una base de código mediana entera más su documentación y responder preguntas de arquitectura sin trocear ni recuperar por RAG. Es adecuado para auditorías de seguridad y revisión de dependencias donde el contexto cruzado entre ficheros es crítico.
- Refactorización asistida con depuración de contexto largo: los 69.632 tokens de KV por hilo con C=16 permiten que cada tarea de un batch de trabajos de refactorización mantenga su propio contexto. La combinación con `Aider Polyglot` (88,00 % Pass@2 según el autor) lo hace viable para edición de código multi-lenguaje.
- Atención al cliente con historial persistente: el modo `straight_shooter` (perfil 3,0) responde de forma directa; el contexto de un millón de tokens permite conservar semanas de conversación de un cliente sin resumen ni truncado, algo útil en soporte técnico y banca.
- Generación de documentación multimodal: al ser un modelo image-text-to-text, puede recibir capturas de interfaz, diagramas de arquitectura o tablas escaneadas y producir documentación textual coherente, con el contexto largo como memoria de la especificación completa.
- Orquestación agéntica en CI/CD: el soporte de *tool calling* con JSON válido y la concurrencia C=16 permiten levantar 16 agentes de revisión de pull requests, cada uno con su propio contexto de 69.632 tokens, en un único nodo de cuatro GPU, evitando escalado horizontal.
- Control de calidad sobre corpus largos: la transferencia baja respecto a una referencia de teacher (KLD de 0,029229 nats en modo stock y 0,029621 nats en modo quirúrgico según el autor) permite usar el modelo como evaluador de fidelidad de otros modelos sobre documentos extensos sin degradar la distribución de salida.
- Servicio multiperfil en un mismo despliegue: con `Auto-DUO v4`, un equipo puede servir el mismo peso residente como asistente de chat directo, generador de código con estilo marcado y modo sin restricciones, conmutando por petición mediante `core_parameters` y sin recargar el modelo.
- Prellenado intensivo de prompts muy largos: el autor reporta 8.194 tok/s a 32K y 7.671 tok/s a 128K, con recarga de prompts cacheados de 159K en 0,434 s, lo que encaja en escenarios de análisis repetido del mismo documento con preguntas sucesivas.

## Benchmarks y rendimiento

Datos autoinformados por el autor, todos sobre la configuración de referencia 4x 96 GB SM120:

| Prueba | Resultado | Contexto |
|---|---|---|
| KLD sobre OOD-15 (stock) | 0,029229 nats | `cov=1.000000`; 98,96 % Python, 96,09 % Rust |
| KLD sobre OOD-15 (DUO surgical) | 0,029621 nats | Top-1 94,06 %; 98,96 % Python, 95,70 % Rust |
| Aider Polyglot 225 (surgical DUO) | 88,00 % Pass@2 (198/225) | Diffs bien formados 100,0 %; +1,78 pp sobre stock (86,22 %) |
| Gate de código Tetris 1-shot (C1) | 11/11 en los 4 modos firmados | 201,78-210,46 tok/s de media; 286,06-296,05 tok/s pico |
| Decode mono-usuario | 156,6 / 158,8 / 163,5 tok/s | 0K / 64K / 128K de contexto |
| Decode agregado C=16 | 528,3 / 509,8 / 499,3 tok/s | 0K / 64K / 128K |
| Prefill en frío | 8.194 tok/s a 32K (TTFT 3,944 s); 7.671 tok/s a 128K (TTFT 16,799 s) | 2,00x y 2,12x frente a v3.0 |
| Recarga de prompt cacheado 159K | 0,434 s (389.393 tok/s efectivos, 51,4x) | — |
| Tool calling OpenAI | 5/5 HTTP 200 con JSON válido | Todos los modos de steering |
| Refusals de daño severo | 5/5 | — |
| Independencia de modos | 0,000000 de deriva máxima de logprob | Aislamiento de caché de prefijo verificado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas equivalentes en la información proporcionada. Todos los números anteriores son mediciones del autor con su propio arnés (`lil-bench`, run `MKPD9vIMp6-w`).

## Requisitos de hardware

- VRAM estimada: el autor reporta una asignación total residente en GPU de 332,4 GiB con 0,0 GiB de offload a RAM de host, y 37,6 GiB dedicados a caché KV para 1.114.112 tokens de KV a 4 bits. No es posible desglosar los pesos a partir del tamaño del repo (1.008 GB), que incluye artefactos y no solo pesos.
- GPU de referencia: 4x GPU SM120 de 96 GB (Blackwell GB202). El modelo está empaquetado específicamente para esta familia; no hay información sobre soporte en otras arquitecturas.
- Consumer GPU: no cabe. La configuración documentada exige 332,4 GiB de VRAM totales; ninguna tarjeta de consumo individual se acerca a esa cifra y no se documenta variante multi-GPU para escritorio.
- Opciones de despliegue: librería `flare` (valor de `library_name` en la ficha de Hugging Face). La información proporcionada no menciona soporte de vLLM, llama.cpp, Ollama ni TGI; la compresión de KV `IsoCast` y los kernels SM120 son específicos de este stack.
- Latencia y throughput: TTFT de 3,944 s a 32K y 16,799 s a 128K en prefill en frío; decode mono-usuario de 156,6 a 163,5 tok/s; decode agregado C=16 de 499,3 a 528,3 tok/s; decodificación especulativa con latencias de 12,28 ms (`spec1x1`), 19,08 ms (`spec1x8`) y 44,29 ms (`spec8x8`).
- Almacenamiento: repositorio de 1.008 GB, por lo que el despliegue requiere almacenamiento NVMe de capacidad equivalente o mayor.

## Comparativa con modelos similares

Los únicos términos de comparación explícitos en la información disponible son builds anteriores del mismo autor y una referencia del proveedor de pesos.

| Modelo / build | KV puro en VRAM | Ventana / config | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.4-DUO v4.0 (gb202) | 1.114.112 tokens | 4x 96 GB SM120, C=16, Vision + DFlash2 | 156,6-163,5 tok/s mono-usuario; 499,3-528,3 tok/s C=16 | other | Repo de 1.008 GB, 142 descargas, 2 likes |
| WARMIND-GLM-5.4-DUO v3.0 | 588.032 tokens (+89,5 % frente a v4.0) | Tag `@v3.0` | Decode 128K un 53,7 % más lento según el autor | other | Rama/tag en el mismo repo |
| Build Wave 19 FP8 del autor | 741.632 tokens | Tag `@v1.0` | Inferior a v4.0 en los tres niveles de contexto evaluados | other | Rama/tag en el mismo repo |
| Eidonix 3,42 bpw (referencia de pesos/KV) | 917.504 tokens (+21,4 % frente a v4.0) | Referencia KLD 0,029159 nats | Sin datos de throughput en la información | No disponible | No enlazado en la información |
| zai-org/GLM-5.4 (modelo base) | No disponible | No disponible | No evaluado en la información (el autor compara como referencia de base) | No disponible en la información | enlazado como `base_model` |

No se dispone de datos para comparar con modelos de otras familias del mismo tamaño o categoría. El propio autor sitúa su KLD (`0,029229` nats en stock) cerca de la referencia Eidonix (`0,029159`) y valora el beneficio principal en tokens de KV residentes, no en calidad bruta.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre sesgos demográficos, culturales o lingüísticos, ni sobre datos de entrenamiento que permitan evaluarlos. La sección de idiomas está vacía, por lo que el soporte multilingüe es indeterminado.
- Riesgo de alucinación: no se documenta horquilla ni tasa de alucinación. Las mediciones de KLD describen fidelidad a una distribución de referencia, no veracidad.
- Limitación de contexto y de arquitectura: el checkpoint está empaquetado para kernels SM120 (Blackwell GB202) y para la librería `flare`. No hay evidencia de portabilidad a Hopper, Ada ni Ampere. Fuera de esa combinación, el modelo no puede ejecutarse según la información disponible.
- Restricción de licencia: `other`, sin términos publicados en la información disponible. Antes de uso comercial hay que leer el fichero de licencia del repositorio; la licencia del modelo base zai-org/GLM-5.4 también condiciona el uso derivado.
- Advertencia de procedencia: los pesos cuantizados proceden de Eidonix y @voipmonitor, y la compresión de KV y el índice disperso de «repne»; el autor atribuye explícitamente esas partes fuera de su propia línea de trabajo. Los términos de redistribución de esos componentes no se detallan.
- Modo `unrestricted`: activa un perfil de steering (1,0, 1,0) que, según el autor, alcanzó el tope de 24.000 tokens de razonamiento en la prueba de producción y no completó el gate en ese entorno. Aunque el autor declara que las negativas de daño severo se mantienen (5/5), un despliegue abierto con este modo debe auditarse de forma independiente.
- Fiabilidad de las cifras: todos los benchmarks son autoinformados por un único autor, con un solo arnés de pruebas y 2 likes de la comunidad. Los números de throughput dependen de kernels SM120 personalizados que no han sido reproducidos por terceros.
- Riesgo operativo: la configuración de referencia exige cuatro GPU de 96 GB y 332,4 GiB de VRAM totales con un repositorio de 1.008 GB. Sin ese hardware, las cifras de rendimiento y de ventana no son aplicables.
- El recuento de parámetros del repositorio está sin verificar; no debe usarse para dimensionar pesos ni VRAM. No se infiere tamaño de modelo a partir de él.

## Enlaces

- Ficha y repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Hub del proyecto en GitHub: https://github.com/jcartu/WARMIND
- Colección de checkpoints y cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Ejecución oficial de `lil-bench` citada por el autor: https://docker.local-inference-lab.ai/bench/runs/MKPD9vIMp6-w
