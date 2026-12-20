# MichaelAnthony/Qwen4-35B-A3B-Basalt-Dual-RTX-5060-Ti

## Resumen

Qwen4-35B-A3B-Basalt-Dual-RTX-5060-Ti es un paquete de despliegue no oficial publicado por el usuario MichaelAnthony que empaqueta el modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) cuantizado en NVFP4 por el pack de Basalt de jesdga, junto con el motor de inferencia Basalt 0.8.0 parcheado, binarios Linux x86-64, servidor Python, interfaz web y la configuracion concreta para ejecutarlo en dos tarjetas RTX 5060 Ti de 16 GB.

El objetivo del repositorio no es publicar un modelo nuevo, sino ofrecer una receta reproducible de despliegue local en hardware de consumo con doble GPU: reparto de capas 51/49 entre las dos tarjetas, decodificacion especulativa DFlash2 con ventana de 32.768 tokens, cache KV en INT8 y un contexto maximo configurado de 131.072 tokens. El modelo base es Qwen/Qwen4-35B-A3B y la licencia declarada es Apache 2.0.

Es relevante porque demuestra que un MoE de 35B puede servirse en dos GPU consumer de 16 GB mediante cuantizacion NVFP4 calibrada y decodificacion especulativa, algo poco habitual. El propio autor advierte que no reclama ningun benchmark de rendimiento ni de calidad: solo verifica que la extraccion pasa las comprobaciones de checksum, configuracion y hardware, y que una peticion aritmetica de ejemplo devuelve 42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun nomenclatura A3B del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens configurados en el despliegue (cache KV en INT8) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; INT8 en proyecciones densas y cabeza de salida; FP8 en hyper-connections; tabla n-gram IQ4_NL; KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del pack Basalt (NVFP4/INT8/FP8); tamano del repo 34,4 GB; SHA-256 del modelo: `09bc931b1a7b8e2544fcc2b9d8c567f72e778fd4b4cbad0d7c21f7a74e3d07c0` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La informacion disponible no detalla el numero de capas, el numero de expertos, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

El valor tecnico anadido de este repositorio esta en la pila de inferencia y en la cuantizacion. El pack Basalt incluye expertos enrutados calibrados en NVFP4, proyecciones densas y cabeza de salida en INT8, hyper-connections en FP8, una tabla n-gram en IQ4_NL para decodificacion especulativa y los componentes de tokenizer, vision y MTP (multi-token prediction). Sobre el motor Basalt 0.8.0 se aplican parches en los kernels de Qwen4, la planificacion de batches, la verificacion especulativa y la gestion de cache. El despliegue usa DFlash2 como drafter con `spec: 8` y ventana de 32.768 tokens, un vocabulario de draft de 24.000 IDs int32 (`qwen4-mtp.i32`) y planificacion de hasta 32 peticiones concurrentes con prefill de 2.048 tokens y ajuste automatico de tokens.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con control de esfuerzo de razonamiento (`reasoning_effort` en la API, por defecto bajo en la configuracion del despliegue).
- Capacidades de vision: el bundle incluye el binario `basalt-vision` y vision dinamica en la configuracion.
- Decodificacion especulativa integrada mediante DFlash2 y MTP, sin necesidad de descargar un drafter separado.
- Servidor compatible con API estilo OpenAI (`/v1/models`, `/v1/chat/completions`) expuesto solo en loopback en el puerto 18095.
- Interfaz web local incluida en el paquete.
- Soporte multi-GPU con reparto de capas configurable (51/49 en la configuracion de referencia).
- Contexto largo de hasta 131.072 tokens con cache KV en INT8.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en hardware de consumo: dos RTX 5060 Ti de 16 GB con reparto 51/49 permiten cargar el modelo cuantizado en NVFP4 (34,38 GB) sin recurrir a GPU de datacenter, usando el script `run.sh` y la configuracion `dual-5060-ti.json` incluidas.
- Asistente conversacional de contexto largo: con 131.072 tokens de ventana y cache KV en INT8, el modelo puede mantener conversaciones o procesar documentos extensos (informes, codebases, transcripciones) en una sola pasada, siempre que la memoria disponible permita sostener el contexto.
- Procesamiento de documentos con vision: el soporte de vision dinamica y el binario `basalt-vision` permiten analizar imagenes junto a texto, por ejemplo para extraer informacion de capturas o diagramas en un flujo local sin envio de datos a la nube.
- Servicio local compatible con OpenAI: el endpoint `/v1/chat/completions` en loopback permite conectar clientes y herramientas existentes que hablen el protocolo OpenAI, util para prototipos y pruebas de integracion en una estacion de trabajo.
- Evaluacion de cuantizacion NVFP4: investigadores pueden comparar la calidad del pack Basalt (NVFP4 + INT8 + FP8) frente al modelo base en FP16/BF16 en tareas de razonamiento y aritmetica, usando el mismo prompt y midiendo divergencias.
- Reproduccion de entornos de investigacion: el paquete fija versiones (Basalt 0.8.0, CUDA 13, driver R580, glibc 2.43) y verifica checksums, lo que facilita reproducir un entorno de inferencia concreto en laboratorio.
- Despliegue en estaciones Linux sin GPU de datacenter: el paquete incluye binarios precompilados para SM 120 y un flujo de compilacion desde fuente con CMake y Ninja para distribuciones con glibc mas antigua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ningun benchmark de throughput ni de calidad; solo verifica que la extraccion pasa las comprobaciones de checksum, configuracion (70 tests) y hardware, y que una peticion aritmetica de ejemplo devuelve 42.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado ocupa 34,38 GB, por lo que se necesitan al menos dos GPU de 16 GB (32 GB totales) mas margen para cache KV, activaciones y drafter; la configuracion de referencia reserva 4.096 MiB de RAM del sistema.
- GPU recomendadas: dos RTX 5060 Ti de 16 GB (configuracion validada, SM 120). La variante de 8 GB no ha sido probada segun el autor.
- Cabida en GPU consumer: si, en dos RTX 5060 Ti de 16 GB; no cabe en una sola GPU consumer de 16 GB ni en tarjetas de 24 GB sin reducir contexto o usar offload.
- Requisitos de sistema: Linux x86-64 con AVX2, driver NVIDIA R580 o superior, CUDA 13 (cuBLAS y cuBLASLt), glibc 2.43 o superior y libstdc++ con `GLIBCXX_3.4.32` para los binarios precompilados; 32 GB de RAM del sistema y al menos 40 GB libres en disco NVMe con soporte de I/O directo.
- Opciones de despliegue: motor Basalt 0.8.0 (binarios incluidos o compilacion desde fuente con GCC 13+, CMake 3.30+, Ninja y CUDA 13), servidor Python y UI web en el puerto 18095. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Dual-RTX-5060-Ti | 35B totales / 3B activos | 131.072 tokens (configurado) | Apache 2.0 | Hugging Face (bundle no oficial) | Cuantizacion NVFP4 + motor Basalt parcheado para doble RTX 5060 Ti |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (oficial) | Modelo base sin cuantizar; requiere mas VRAM |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 (segun pack) | Hugging Face | Pack de cuantizacion Basalt original; este repo lo reempaqueta con motor y configuracion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Drafter DFlash2 incluido en el pack Basalt |

## Limitaciones y advertencias

- Paquete no oficial: el autor lo etiqueta como `unofficial`; no es un lanzamiento de Qwen ni de los mantenedores de Basalt.
- Sin benchmarks: no hay datos publicados de calidad ni de rendimiento; la unica verificacion funcional documentada es una peticion aritmetica que devuelve 42.
- Dependencias muy especificas: requiere Linux x86-64, AVX2, driver R580+, CUDA 13, glibc 2.43+ y libstdc++ con `GLIBCXX_3.4.32` para los binarios precompilados; en distribuciones antiguas hay que compilar desde fuente.
- Hardware acotado: validado solo en dos RTX 5060 Ti de 16 GB; la variante de 8 GB no se ha probado.
- Contexto y concurrencia son techos: el autor advierte que la memoria disponible y la longitud del prompt limitan cuantas peticiones caben simultaneamente; recomienda reducir `max-running` y `max-context` si falta memoria.
- API expuesta solo en loopback (puerto 18095); no esta pensado para exposicion directa a red.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad; al ser un modelo de lenguaje, persiste el riesgo de alucinacion, agravado por la cuantizacion NVFP4/INT8 cuyos efectos en calidad no se han medido aqui.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 para el modelo; el motor Basalt se distribuye bajo MIT con avisos de terceros incluidos en el paquete.
- Integridad: el modelo tiene SHA-256 publicado; conviene verificar checksums tras la descarga, como hace `setup.sh`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/Qwen4-35B-A3B-Basalt-Dual-RTX-5060-Ti
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/tree/e986e975935d96b01f491dd9f9bf4ca9dce112d5
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Codigo fuente de Basalt: https://github.com/jesdga95/basalt/tree/0970f81684a26734ab70fc7dfc966ff329b6ec4a
- Utilidad uv: https://docs.astral.sh/uv/
