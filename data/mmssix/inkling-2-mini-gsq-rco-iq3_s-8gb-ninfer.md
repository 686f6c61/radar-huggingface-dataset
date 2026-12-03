# mmssix/Inkling-2-Mini-GSQ-RCO-IQ3_S-8GB-NInfer

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ3_S-8GB-NInfer es un paquete listo para ejecutar del modelo Thinking Machines Inkling 2 Mini, un mixture-of-experts (MoE) de 26.400 millones de parametros totales con 3.400 millones de parametros activos por token e incorporacion de vision, cuantizado a IQ3_S y empaquetado especificamente para portatiles con GPU NVIDIA de 8 GB de VRAM y 16 GB de RAM. El autor del paquete es el usuario de Hugging Face mmssix, que parte del modelo original de Thinking Machines y de las conversiones previas de ISTA-DASLab y WaveCut.

El problema que resuelve es concreto: los pesos del modelo no caben en una GPU de 8 GB, y las tecnicas habituales para comprimir un MoE en una tarjeta pequena o limitan el contexto a unos 12.000 tokens o exigen mas RAM de la disponible en un portatil de 16 GB. La solucion pasa por NInfer, un motor de inferencia que mantiene los expertos enrutados en RAM del sistema y usa la GPU como cache de los expertos mas usados, dejando atencion, embeddings y cache KV en la GPU. Con la configuracion incluida se alcanza un contexto completo de 128.000 tokens consumiendo alrededor de 8,8 GiB de RAM.

El valor practico del paquete esta en que no es solo un fichero de pesos cuantizado: incluye una configuracion de lanzamiento medida y ajustada para maquinas de 8 GB / 16 GB, un script de prueba de humo, una unidad de systemd y una guia paso a paso. Se documentan rendimientos medidos de 35-55 tok/s en prompts cortos y 29-35 tok/s con 120.000 tokens de contexto, sobre un RTX 4060 Laptop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer con vision |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | 128.000 tokens (recall probado a 60K, 90K y 120K) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO); el paquete usa IQ3_S sin modificar respecto a la conversion de WaveCut |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer (fichero propio del motor); modelo base disponible en GGUF |
| Tamano del repositorio | 12,9 GB |
| Motor de inferencia | NInfer (libreria `ninfer`) |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| RAM en ejecucion | ~8,8 GiB (pico de ~10 GiB en el primer arranque) |
| VRAM objetivo | 8 GB |
| Descargas | 95 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 26,4B parametros totales y 3,4B activos por token, lo que reduce el coste computacional por token a pesar del tamano total. Incorpora un codificador de vision que permite la entrada de imagenes junto con texto, lo que lo situa en la categoria image-text-to-text. La model card del paquete no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Thinking Machines, no incluida en la informacion disponible.

La innovacion tecnica relevante no esta en el modelo sino en el motor de inferencia: NInfer mantiene los expertos enrutados (routed experts) en RAM del sistema y usa la VRAM de la GPU como cache de los expertos mas utilizados, mientras que atencion, embeddings y cache KV permanecen en la GPU. Esta estrategia de expert offload permite sostener un contexto de 128.000 tokens en 8 GB de VRAM, algo que las tecnicas convencionales de compresion no logran sin recortar el contexto a unos 12.000 tokens. La configuracion publicada es el resultado de medir alrededor de veinte alternativas bajo los limites de 8 GB de VRAM y 16 GB de RAM. El paquete no modifica la cuantizacion IQ3_S de WaveCut; lo que anade es la configuracion de lanzamiento y las instrucciones de despliegue.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 128.000 tokens.
- Entrada de imagenes: fotos, capturas de pantalla y diagramas, con pipeline image-text-to-text.
- Recuperacion de informacion en contextos largos, con recall verificado a 60.000, 90.000 y 120.000 tokens.
- Servidor compatible con la API de OpenAI, lo que permite integrarlo con clientes y SDK existentes.
- Interfaz web de chat integrada en `http://127.0.0.1:8080`.
- Despliegue como servicio en segundo plano mediante la unidad de systemd incluida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con 128.000 tokens de contexto se pueden procesar informes, contratos o expedientes completos sin trocear, manteniendo la coherencia entre secciones; el recall probado a 120.000 tokens respalda esta aplicacion.
- Procesamiento de capturas y diagramas: al aceptar entrada de imagen, sirve para extraer texto de capturas de pantalla, interpretar diagramas de arquitectura o resumir figuras tecnicas en un portatil sin conexion a servicios en la nube.
- Asistente de programacion en entorno de desarrollo local: el servidor compatible con la API de OpenAI permite conectarlo a extensiones de IDE o clientes propios; el rendimiento de 35-55 tok/s en prompts cortos es adecuado para autocompletado y explicacion de codigo.
- Atencion al cliente en prototipos y demos: la ventana de 128K permite mantener conversaciones multi-turno con historial extenso, y el despliegue como servicio systemd facilita tenerlo siempre disponible en una maquina de desarrollo.
- Investigacion y evaluacion de modelos MoE en hardware de consumo: el paquete permite reproducir mediciones de throughput y latencia con contexto largo en una GPU de 8 GB, util para estudiar el comportamiento de tecnicas de expert offload.
- Procesamiento por lotes de documentos con imagenes en local: al ejecutarse enteramente en el portatil, es apto para flujos con datos sensibles que no deben salir del equipo, como digitalizacion de facturas o clasificacion de documentos escaneados.
- Base para pipelines RAG de contexto largo: los 128K tokens permiten inyectar muchos fragmentos recuperados sin truncar, y la API compatible con OpenAI simplifica la integracion con frameworks de orquestacion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se documentan mediciones de rendimiento del motor:

| Metrica | Valor medido |
|---|---|
| Throughput en prompts cortos | ~35-55 tok/s |
| Throughput con 120K tokens de contexto | ~29-35 tok/s |
| RAM en ejecucion | ~8,8 GiB |
| RAM en el primer arranque | ~10 GiB |
| Contexto maximo probado (recall) | 120K tokens (sobre 128K) |
| VRAM objetivo | 8 GB |

Las mediciones se realizaron en un RTX 4060 Laptop con 8 GB de VRAM y 15 GiB de RAM utilizable, con Linux, y se validaron en dos equipos sustitutos sujetos a los mismos limites.

## Requisitos de hardware

- VRAM: 8 GB o mas. La configuracion esta ajustada para 8 GB exactos.
- RAM del sistema: 16 GB (unos 15 GiB utilizables); ~8,8 GiB en ejecucion y ~10 GiB durante el primer arranque.
- Disco: ~15 GB libres en SSD o NVMe interno (12 GB de modelo mas 1,4 GB de motor).
- GPU compatibles: NVIDIA RTX 20/30/40 series o posteriores (Turing, Ampere, Ada). Las RTX 50 requieren la build CUDA 13.4 de NInfer. Driver propietario NVIDIA 525 o superior (probado con 595, 615 y 620).
- Sistema operativo: Linux de 64 bits con glibc 2.38 o superior (Ubuntu 24.04+, Linux Mint 22+, Debian 13+, Fedora 39+, Arch). Ubuntu 22.04 y Mint 21 son demasiado antiguos y requieren Docker.
- Cabe en GPU de consumo: si, en RTX 4060 Laptop y en cualquier NVIDIA de 8 GB o mas de las series indicadas.
- Opciones de despliegue: NInfer (unico motor soportado por este paquete), con servidor compatible con OpenAI y servicio systemd. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35-55 tok/s en prompts cortos y 29-35 tok/s a 120K tokens de contexto, medidos en RTX 4060 Laptop.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Despliegue en 8 GB |
|---|---|---|---|---|---|---|
| Inkling 2 Mini (este paquete, IQ3_S) | 26,4B | 3,4B | 128K | Si | Apache 2.0 | Si, via NInfer con expert offload |
| Inkling 2 Mini (original, Thinking Machines) | 26,4B | 3,4B | 128K | Si | no disponible | No sin cuantizar y offload |
| Inkling 2 Mini GGUF (ISTA-DASLab) | 26,4B | 3,4B | 128K | Si | no disponible | Depende del motor GGUF; contexto limitado en 8 GB |
| Inkling 2 Mini NInfer v3 (WaveCut) | 26,4B | 3,4B | 128K | Si | no disponible | Si, con configuracion manual |

Las alternativas de otros fabricantes con parametros y contexto comparables no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- El paquete esta ajustado y medido para una maquina concreta (RTX 4060 Laptop, 8 GB de VRAM, 15 GiB de RAM, Linux); en otros equipos el rendimiento puede variar y requerira ajuste manual.
- La cuantizacion IQ3_S introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- Solo funciona con el motor NInfer; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- Requiere Linux con glibc 2.38 o superior; en distribuciones mas antiguas es necesario usar Docker.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base.
- El modelo base tiene 26,4B parametros totales; aunque solo active 3,4B por token, el almacenamiento y la gestion de expertos condicionan el consumo de RAM.
- El repositorio tiene pocas descargas (95) y cero likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, pero conviene verificar la licencia del modelo original de Thinking Machines, no incluida en la informacion disponible.
- NInfer publica una nueva release cada pocos dias y solo mantiene la ultima en GitHub, por lo que las instrucciones de descarga pueden dejar de funcionar si cambian los nombres de los artefactos.

## Enlaces

- Repositorio del paquete: https://huggingface.co/mmssix/Inkling-2-Mini-GSQ-RCO-IQ3_S-8GB-NInfer
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Conversion NInfer de WaveCut: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Motor NInfer: https://github.com/iamwavecut/ninfer-all
