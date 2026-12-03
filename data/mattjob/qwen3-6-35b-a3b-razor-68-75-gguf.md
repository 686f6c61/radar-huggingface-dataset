# MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-GGUF

## Resumen

Qwen3.6-35B-A3B-RAZOR-68.75-GGUF es una cuantizacion GGUF Q4_K_M del modelo Qwen3.6-35B-A3B con una configuracion de mezcla de expertos (MoE) modificada, publicada por el usuario MattJob. El modelo se presenta como un modelo vision-lenguaje compacto orientado a llama.cpp, con 80 expertos enrutados por capa, 40 capas y enrutamiento top-8. Deriva de una version MLX cuantizada en 4 bits (MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit), que a su vez parte del modelo base Qwen/Qwen3.6-35B-A3B.

El paquete se distribuye en dos ficheros: el modelo de lenguaje cuantizado a Q4_K_M y un proyector/encoder visual en F16 (mmproj). El autor indica que el modelo de lenguaje se de-cuantizo desde MLX affine 4-bit, se exporto a F16 y se recuantizo a Q4_K_M, sin recuperar la precision perdida en la cuantizacion original. La descarga combinada es de 8,60 GB y el repositorio ocupa 18,4 GB.

La relevancia de esta ficha es acotada: se trata de una publicacion de terceros sobre un modelo base de Qwen, con un caso de uso declarado muy concreto (extraccion de facturas) y una evaluacion exploratoria limitada a 22 facturas privadas. El autor advierte explicitamente de que no se ha establecido equivalencia numerica ni de calidad con el cargador MLX original, y de que varias rutas de hardware no han sido cualificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), vision-lenguaje; 80 expertos enrutados por capa, 40 capas, enrutamiento top-8 |
| Parametros totales | 12.500.267.648 (dato real de safetensors); la nomenclatura del nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 2.048 tokens por defecto en el launcher CPU; 4.096 tokens en el launcher CUDA; configurable en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible describe una arquitectura MoE con 80 expertos enrutados por capa, 40 capas y enrutamiento top-8, con capacidad de entrada de imagen a texto mediante un proyector visual separado (mmproj en F16). El modelo base declarado es Qwen/Qwen3.6-35B-A3B, sobre el que se ha aplicado una modificacion de enrutamiento ("RAZOR") cuyo detalle no se documenta en la informacion proporcionada. El GGUF usa el enrutamiento MoE compacto nativo de llama.cpp.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor si documenta el proceso de conversion: de-cuantizacion desde MLX affine 4-bit, exportacion intermedia a F16 y recuantizacion a Q4_K_M, advirtiendo que este proceso no recupera la precision perdida y que el intermedio F16 no constituye un modelo base de precision completa. El conversor esta fijado al commit `06fa894b15f744d952df69357d4d2591cddac0d3` de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Entrada de imagen a texto (pipeline `image-text-to-text`): lectura de imagenes, incluida documentacion escaneada.
- Extraccion estructurada de campos: el caso de uso declarado es la extraccion de numero de factura, fecha de emision e importe neto final, con salida en JSON.
- Modo thinking configurable (desactivado por defecto en los launchers; `--reasoning off` y `enable_thinking:false`).
- Soporte de plantilla de chat de la familia Qwen3.5 (requiere build de llama.cpp compatible con modelos MoE vision de esa familia).
- Procesamiento de PDF: solo tras rasterizacion previa a imagenes de pagina (no hay soporte nativo de PDF).
- Conversaciones con multiples imagenes: los launchers incluidos aceptan una imagen por vez; se requiere otra aplicacion de llama.cpp para multi-pagina.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion (la evaluacion se hizo sobre facturas en frances).

## Casos de uso

- Extraccion de facturas y estados de compra: el modelo se ha disenado y evaluado para leer numero de documento, fecha de emision e importe neto final desde imagenes de factura, devolviendo JSON. Es adecuado por su pipeline image-text-to-text y por la instruccion de salida estructurada.
- Digitalizacion de documentos contables en local: con los launchers Docker incluidos (CPU o CUDA) y sin acceso a red en los contenedores de inferencia, encaja en flujos donde los documentos no pueden salir de la maquina.
- Procesamiento por lotes en servidor Linux x86_64 o ARM64 sin GPU: el launcher CPU se ha probado en contenedor con limite de 6 GiB y cuatro CPUs, lo que permite desplegar en nodos modestos.
- Automatizacion de back-office con JSON determinista: con temperatura 0 y 192 tokens de salida por defecto, el modelo se orienta a extracciones reproducibles de campos concretos.
- Prototipado rapido en llama.cpp: al ser GGUF, se integra con llama.cpp en Metal, CUDA, Vulkan, ROCm o CPU, lo que facilita pruebas en distintas plataformas antes de fijar el despliegue.
- Asistencia en la revision de documentos con imagen: para tareas de descripcion de imagenes o lectura de campos en una sola imagen por consulta, usando el proyector mmproj incluido.
- Validacion de pipelines de conversion MLX a GGUF: util como referencia para equipos que necesiten reproducir el flujo de-cuantizar/exportar/recuantizar documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion exploratoria sobre 22 facturas privadas (36 paginas) de un dominio especifico de facturas y estados de compra en frances, con tres campos por documento (numero, fecha de emision e importe neto final). El autor indica que estos casos ya eran conocidos y no constituyen una evaluacion independiente; no se proporcionan las metricas numericas de esa evaluacion en la informacion disponible.

Pruebas de humo de conversion reportadas por el autor:

| Entorno | Resultado |
|---|---|
| MLX en M4 Max | Texto e imagen de factura sintetica: correcto con el cargador suministrado |
| GGUF en CPU Linux ARM64 | Texto e imagen de factura sintetica: correcto en contenedor fijado, limite 6 GiB, 4 CPUs, sin red |
| Metal en Mac local de 16 GiB | No cualificado: intentos de offload completo y de 8 capas detenidos por crecimiento de swap; sin respuesta completada |
| CUDA / RTX 4090, AMD, Windows, Linux x86_64 | No ejecutado; solo se comprobo la sintaxis de los launchers |

## Requisitos de hardware

- VRAM/RAM estimada: no disponible como minimo universal. El autor advierte explicitamente de que el tamano de descarga (8,60 GB combinados) no establece un minimo de RAM o VRAM; el contexto, las imagenes, las caches y los buffers afectan al consumo.
- GPU recomendadas: no hay recomendacion cualificada. El launcher CUDA solicita offload de GPU para modelo y proyector con 4.096 tokens de contexto y hasta 2.048 tokens de imagen, pero el autor indica que el uso de memoria y el rendimiento en RTX 4090 deben medirse en la maquina objetivo.
- Cabe en GPU de consumo: no confirmado. En un Mac de 16 GiB los intentos de inferencia en Metal se detuvieron por swap; es una observacion limitada por recursos, no una conclusion universal sobre 16 GiB.
- Opciones de despliegue: llama.cpp nativo (Metal, CUDA, Vulkan, ROCm, CPU), contenedores Docker para CPU (x86_64 y ARM64) y CUDA (Linux o WSL2 con NVIDIA Container Toolkit), y `llama-cli` en Windows. Requiere un build de llama.cpp compatible con modelos MoE vision de la familia Qwen3.5.
- Latencia y throughput: no disponibles; el autor no reclama ningun benchmark de CUDA ni cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-RAZOR-68.75-GGUF (esta ficha) | 12.500.267.648 reales (nombre: 35B-A3B) | 2.048-4.096 por defecto en los launchers | Si (mmproj F16) | apache-2.0 | GGUF en Hugging Face, 1.451 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B-A3B segun nomenclatura | no disponible | no disponible | no disponible | Hugging Face |
| MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit (origen de la conversion) | no disponible | no disponible | Si (evaluado en M4 Max) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Perdida de precision acumulada: el modelo parte de una cuantizacion MLX 4-bit, se exporta a F16 y se recuantiza a Q4_K_M; el autor confirma que no se recupera la precision perdida.
- Equivalencia no establecida: no se ha demostrado equivalencia numerica ni de calidad entre el enrutamiento MoE compacto de llama.cpp y el cargador MLX full-router original.
- Evaluacion no independiente: los 22 documentos de prueba ya habian sido examinados previamente y pertenecen a un dominio especifico (facturas en frances); no constituyen una validacion general.
- Cobertura de hardware incompleta: CUDA/RTX 4090, AMD, Windows y Linux x86_64 no se ejecutaron; Metal no quedo cualificado. El autor solo valida sintaxis de launchers en esas rutas.
- Contexto por defecto corto: 2.048 tokens en CPU y 4.096 en CUDA, insuficiente para documentos largos o conversaciones multi-pagina sin reconfiguracion.
- Sin soporte nativo de PDF: requiere rasterizacion previa a imagenes de pagina.
- Una imagen por consulta en los launchers incluidos: las conversaciones con varias imagenes necesitan otra aplicacion de llama.cpp.
- Idiomas no documentados: no hay lista de idiomas soportados; el unico dominio evaluado es frances.
- Riesgo de alucinacion: no cuantificado en la informacion; en extraccion de campos estructurados conviene validar la salida JSON contra el documento.
- Licencia: apache-2.0 declarada, lo que permite uso comercial, pero el autor no aporta garantias sobre el modelo base ni sobre la cadena de cuantizacion.
- Publicacion de terceros: no es una release oficial de Qwen; el mantenimiento y el soporte dependen del autor individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-GGUF
- Modelo base MLX: https://huggingface.co/MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Guia multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md
- NVIDIA Container Toolkit: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html#configuring-docker
