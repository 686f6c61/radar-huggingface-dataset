# kindlingai/Kimi-K3.1-Pro-exlr8-k1p5

## Resumen

Kimi-K3.1-Pro EXLR8 (`k1p5`) es una cuantizacion comunitaria del modelo `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, publicada por kindlingai bajo el formato EXLR8 v4 (trellis). El modelo base es un Mixture-of-Experts de 2,8 billones de parametros totales con 104B activos, 93 capas (1 densa y 92 MoE) y 896 expertos enrutados con top-16 mas 2 expertos compartidos. Este paquete reduce el peso en disco a unos 605 GB comprimiendo los expertos enrutados a 1,5 bits por peso y los compartidos a 2,0 bpw, mientras mantiene el tronco denso y el vocabulario en BF16.

La relevancia del paquete es practica: permite servir un modelo de escala frontera con contexto nativo de 1M tokens sobre 6 nodos NVIDIA DGX Spark (768 GB de memoria unificada, TP=6) interconectados por RoCEv2 a 200GbE mediante el runtime Tessera v0.6.3+, incluyendo un drafter de decodificacion especulativa (DSpark). No es un modelo nuevo, sino un artefacto de despliegue optimizado para hardware de borde de altas prestaciones.

El repositorio acumula 20.680 descargas y 7 likes en su primera semana, lo que indica interes en la comunidad por ejecutar modelos de este tamano en infraestructura distribuida de bajo consumo frente a clusters de H100. La licencia es `other` (kimi-k3.1-pro), con un archivo LICENSE propio que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts transformer con atencion hibrida KDA + Gated DSA (93 capas: 1 densa + 92 MoE) |
| Parametros totales | 2,8 T |
| Parametros activos | 104 B (896 expertos enrutados, top-16 + 2 compartidos) |
| Longitud de contexto | 1M nativo; pool KV INT4 de 4x 112K (458.752 tokens) en el despliegue de referencia |
| Tipos de cuantizacion | EXLR8 v4 trellis: K1.5 (1,5 bpw) expertos enrutados, K2 (2,0 bpw) expertos compartidos, BF16 tronco denso y vocabulario |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (kimi-k3.1-pro) |
| Formato de pesos | Safetensors por capa (EXLR8) con manifiesto JSON; requiere libreria `trellis` |
| Tamano en disco | 605 GB (564 GiB): 480 GiB expertos + 84 GiB denso BF16; +5 GB para el drafter DSpark |
| Vocabulario | 163.840 tokens |
| Revision del modelo base | `80aff651e9b2d2f5b9f70f92a0a7a77054418e16` |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura MoE con dos mecanismos de atencion combinados: 69 capas KDA y 24 capas Gated DSA, una eleccion que sugiere un diseno orientado a eficiencia de atencion en contextos muy largos. El enrutamiento usa top-16 sobre 896 expertos mas 2 expertos compartidos por capa, lo que explica la relacion entre los 2,8 T de parametros totales y los 104 B activos por token. El vocabulario de 163.840 entradas y el contexto nativo de 1M son coherentes con un modelo orientado a documentos largos y agentes con historial extenso.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: se desconoce el numero de tokens, la composicion del dataset y si hubo fases de RLHF o DPO. Respecto a esta cuantizacion, el autor documenta una evaluacion a nivel de bundle comparando los logits del paquete EXLR8 contra los del modelo original (seccion "Quality Verification", truncada en la informacion disponible), y una validacion de calidad funcional con RealMark (RIPAL 1.033,6 A+), Tool Eval (92/100) y una prueba de recall en contexto de 32K con 100% de acierto (48/48 claves). La innovacion tecnica destacable del paquete es la combinacion de cuantizacion trellis por capas con decodificacion especulativa mediante el drafter DSpark y un pool KV INT4, que permite mantener el modelo 100% residente en 6 DGX Spark.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino, con pipeline `text-generation`.
- Razonamiento con modo de pensamiento activable y desactivable (`enable_thinking`), validado en ambos modos durante las pruebas del autor.
- Tool calling y function calling: la Tool Eval de 69 escenarios obtuvo 92/100 con 0 avisos de seguridad.
- Salida estructurada fiable: 100% de JSON valido en 24/24 ensayos con los parametros de muestreo de la receta, y 0/24 bucles.
- Recuperacion en contexto largo: 100% de recall verificado a 32K tokens (48/48 claves) y soporte de hasta 458.752 tokens de KV en el despliegue de referencia.
- Despliegue como agente multi-paso: el contexto de 1M y el tool calling lo habilitan para flujos con muchas llamadas encadenadas.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada de alta concurrencia: con un pool KV de 458.752 tokens y una cache de prefijo que restauro 73.179 de 73.243 tokens en 0,61 s, el modelo puede mantener conversaciones multi-turno largas con system prompts extensos sin recalcular el prefill en cada peticion.
- Generacion de codigo en produccion: los benchmarks del autor miden 52,2 a 87,3 tok/s en decodificacion de codigo segun concurrencia, suficiente para integrar el modelo en pipelines de CI/CD y asistentes de revision con salida estructurada fiable (100% JSON valido).
- Agentes con tool calling sobre documentacion extensa: la Tool Eval de 92/100 en 69 escenarios y el contexto de 1M permiten encadenar busquedas, lectura de ficheros y llamadas a APIs manteniendo el estado completo en ventana.
- Analisis de repositorios y contratos largos: el recall del 100% a 32K y el contexto nativo de 1M lo hacen adecuado para tareas de extraccion y preguntas sobre documentos que superan la ventana de modelos de 128K.
- Asistencia bilingue ingles-chino: unico par de idiomas declarado, util para equipos con documentacion y soporte en ambos mercados.
- Despliegue en infraestructura de bajo consumo por nodo: 6 DGX Spark con 768 GB de memoria unificada sustituyen a un cluster de GPU de datacenter para servir un modelo de 2,8 T con 101,97 GiB requeridos por nodo.
- Generacion estructurada por lotes: 146,4 tok/s en modo `structured` a concurrencia 4 permite tareas de extraccion masiva de datos con esquemas fijos.

## Benchmarks y rendimiento

Medidos por el autor sobre 6x NVIDIA DGX Spark (sm_121a), Tessera v0.6.3, TP=6, con el drafter DSpark. RealMark con `enable_thinking=false` y muestreo por defecto del servidor; Tool Eval y SparkDash con T=0 greedy.

| Prueba | Resultado |
|---|---|
| RealMark RIPAL (C=1, 2, 4) | 1.033,6 A+ (100% match A+, 0 errores de API) |
| RealMark C=1 | 771,7 score, 27,3 tok/s decode, 339,4 tok/s prefill, 103K contexto |
| RealMark C=2 | 1.076,6 score, 41,9 tok/s agregado (20,9 por lane), 318,3 tok/s prefill |
| RealMark C=4 | 1.328,9 score, 58,2 tok/s agregado (14,5 por lane), 301,9 tok/s prefill |
| Tool Eval (69 escenarios) | 92/100 (60 pass, 7 partial, 2 fail, 0 avisos) |
| Decodificacion prosa (C=1/2/4) | 29,8 / 37,2 / 49,3 tok/s |
| Decodificacion codigo (C=1/2/4) | 52,2 / 60,9 / 87,3 tok/s |
| Decodificacion JSON (C=1/2/4) | 41,1 / 74,6 / 98,9 tok/s |
| Decodificacion structured (C=1/2/4) | 57,2 / 97,4 / 146,4 tok/s (52,7 tok/s a 32K) |
| Prefill en frio | 674 tok/s (2K), 626 (8K), 599 (32K), 577 (64K) |
| Recall a 32K (SparkDash Quality v2) | 100% (3/3, 48/48 claves) |

No hay resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible. Tampoco se incluye comparacion con el modelo base sin cuantizar mas alla de la evaluacion de logits mencionada y truncada.

## Requisitos de hardware

- VRAM/memoria: 101,97 GiB requeridos por nodo en el despliegue de referencia (6 nodos, TP=6), con 17,26 GiB de margen de dimensionamiento; minimo observado de `MemAvailable` entre 2,95 y 4,02 GiB en los 6 nodos durante las pruebas, sin OOM.
- Almacenamiento: al menos 625 GB (582 GiB) de NVMe local libre por nodo para pesos (605 GB), drafter DSpark (5 GB) y cache.
- GPU recomendadas: NVIDIA DGX Spark (sm_121a) en configuracion de 6 nodos; no hay datos de despliegue en A100, H100 o RTX 4090 en la informacion disponible.
- GPU de consumo: no cabe en ninguna GPU consumer individual; el modelo requiere agregacion de memoria unificada distribuida.
- Opciones de despliegue: exclusivamente Tessera v0.6.3+ con la receta oficial `kindling:kimi-k3.1-pro:cuda:6x` y el drafter DSpark; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Red: interconexion 200GbE RoCEv2 con Verbs (`show_gids` para los GID por HCA).
- Latencia y throughput: ver tabla de benchmarks (27,3 a 58,2 tok/s de decodificacion agregada en RealMark; hasta 146,4 tok/s en structured a C=4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro EXLR8 k1p5 (este) | 2,8 T totales / 104 B activos | 1M nativo; 458.752 tokens KV en despliegue | other (kimi-k3.1-pro) | Hugging Face, 605 GB, requiere Tessera | Cuantizacion trellis 1,5/2,0 bpw con drafter DSpark |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8 T totales / 104 B activos | 1M nativo | kimi-k3.1-pro | Hugging Face | Pesos sin cuantizar; sin datos de despliegue en la informacion disponible |
| Alternativas de tamano comparable | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la informacion disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta verificado y previsiblemente sera inferior.
- Licencia `other` con nombre `kimi-k3.1-pro`: es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- Dependencia de un runtime propietario del ecosistema (Tessera v0.6.3+) y de la libreria `trellis` con `custom_code`; no hay soporte documentado en stacks estandar como vLLM o llama.cpp, lo que limita la portabilidad.
- La cuantizacion a 1,5 bpw en los expertos enrutados introduce perdida de precision; el autor reporta una evaluacion de logits contra el modelo base, pero la seccion esta truncada y no permite cuantificar la degradacion por tarea.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de veracidad mas alla de Tool Eval y recall; en tareas de conocimiento factual conviene validacion externa.
- Los benchmarks proceden del propio autor y de un unico hardware (6 DGX Spark); no son reproducibles en otras configuraciones y no deben extrapolarse.
- El contexto maximo practico del despliegue de referencia es de 458.752 tokens de KV (4x 112K), no el 1M nativo del modelo base.
- Requiere 625 GB de NVMe por nodo y 6 nodos interconectados por RoCEv2; el coste operativo y la complejidad de red son elevados frente a un despliegue en una sola maquina.
- El drafter DSpark es opcional pero los benchmarks lo incluyen; sin el, el throughput de decodificacion sera menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Kimi-K3.1-Pro-exlr8-k1p5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- Runtime Tessera: https://github.com/kindlingai/tessera
- Receta de despliegue: https://github.com/kindlingai/recipes/tree/main/kimi-k3.1-pro/dgx-spark/6x/exlr8-tessera
- Plataforma Campfire: https://campfire.kindlingai.dev
- Drafter DSpark: `Inferact/Kimi-K3.1-Pro-DSpark` (referenciado en la model card; sin URL directa en la informacion disponible)
