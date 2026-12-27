# DeepBeepMeep/Wan2.2

## Resumen

DeepBeepMeep/Wan2.2 es un repositorio de pesos en formato de fichero unico para diffusers (diffusion-single-file) que recopila los modelos de generacion de video Wan 2.2 de Wan-AI, adaptados para su uso con WanGP (Wan2GP), la interfaz web escrita por DeepBeepMeep para ejecutar modelos generativos de video en GPUs de gama baja. El modelo base declarado es Wan-AI/Wan2.2-T2V-A14B, un modelo texto-a-video de la familia Wan 2.2.

El problema que resuelve este repositorio no es la generacion en si, sino el acceso: WanGP permite ejecutar modelos Wan, Hunyuan Video, Flux 1 y 2, Qwen, Z-Image y LTV con requisitos de VRAM reducidos (hasta 6 GB en determinados modelos), soporte para GPUs antiguas (RTX 10XX, 20XX) y una interfaz web completa con editor de mascaras, ampliador de prompts, generacion temporal y espacial, soporte de LoRAs y sistema de colas. Su relevancia actual es practica: con 811.504 descargas y 26 likes, es una de las distribuciones mas usadas para hacer inferencia de video generativo en hardware de consumo.

El repo pesa 1038,8 GB, lo que refleja que contiene multiples variantes y cuantizaciones de los modelos Wan 2.2 de video, no un unico conjunto de pesos. La informacion publicada no detalla la arquitectura concreta, el numero de parametros activos, la longitud de contexto de prompts ni la licencia de los pesos redistribuidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video; nombre del base: T2V-A14B) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 14B, sin confirmar en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene varias variantes de pesos; no se detallan los esquemas) |
| Idiomas soportados | no disponibles (los prompts se manejan en texto; no se publica lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato diffusion-single-file para diffusers) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: no se detalla si los bloques son transformers de difusion, si emplea mecanismos de atencion espacio-temporal ni el esquema de muestreo. El unico dato estructural explícito es que el modelo base es Wan-AI/Wan2.2-T2V-A14B, un modelo texto-a-video de difusion, y que los pesos redistribuidos estan empaquetados como ficheros unicos compatibles con diffusers, lo que permite cargarlos sin el arbol completo de componentes del pipeline.

Tampoco se publican datos de entrenamiento: no hay numero de tokens y frames de video, composicion del dataset, ni fase de RLHF, DPO o ajuste por preferencias. El repositorio es un punto de distribucion y adaptacion para WanGP, no una ficha tecnica del entrenamiento. Como aproximacion del conjunto, WanGP aplica offloading y cuantizacion de componentes para reducir el pico de VRAM y habilitar GPUs antiguas.

## Capacidades

- Generacion de video a partir de texto (pipeline texto-a-video del modelo base Wan 2.2 T2V-A14B).
- Generacion temporal y espacial asistida mediante las herramientas integradas de WanGP.
- Edicion de mascaras sobre la generacion (Mask Editor) para controlar regiones del video.
- Ampliacion y reescritura de prompts (Prompt Enhancer) integrada en la interfaz.
- Personalizacion mediante LoRAs: WanGP soporta carga de LoRAs por modelo.
- Generacion por lotes con cola de trabajos: se encola una lista de videos y se recupera el resultado mas tarde.
- Compatibilidad con otros modelos del ecosistema WanGP (Wan y derivados, Hunyuan Video, Flux 1 y 2, Qwen, Z-Image, LTV), gestionada desde la misma interfaz web.
- Descarga automatica de los ficheros de modelo adaptados a la arquitectura de GPU detectada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje, es un modelo de video).

## Casos de uso

- Generacion de clips de video desde prompt en una estacion de trabajo personal: el modelo se carga a traves de la interfaz web de WanGP y, con packing de ficheros unicos safetensors, se puede producir video en GPUs de 6 GB en determinadas variantes, evitando el coste de ensemble completo de componentes en memoria.
- Prototipado creativo en agencias y equipos de marketing: edicion de mascaras y ampliador de prompts permiten iterar variaciones de plano sin cambiar de herramienta, y la cola de trabajos deja renderizaciones en segundo plano mientras se continua trabajando.
- Renderizado por lotes de bibliotecas de video: la cola de WanGP admite preparar una lista de prompts y volver mas tarde a recoger los resultados, adecuado para generar variantes de spots o fondos animados.
- Personalizacion de estilo con LoRAs: un estudio puede entrenar o incorporar una LoRA con un estilo visual concreto y aplicarla en todas las generaciones sin tocar el modelo base, gracias al soporte de LoRAs integrado.
- Investigacion en modelos de video generativo con hardware limitado: el soporte para GPUs antiguas (RTX 10XX, 20XX) y la descarga automatica adaptada al hardware hacen viable experimentar con Wan 2.2 en labs academicos sin nodos A100/H100.
- Generacion temporal y espacial controlada: para producciones que necesitan coherencia entre tramas o extension de entornos, las utilidades de generacion temporal y espacial de WanGP permiten combinar segmentos con control sobre el espacio y el tiempo.
- Demo web en una maquina local: la interfaz completa basada en web permite compartir una instancia de demostracion en red local sin redactar un frontend propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. La model card de WanGP afirma que 6 GB de VRAM son suficientes para ciertos modelos del ecosistema, no necesariamente para Wan 2.2 T2V-A14B en todas sus variantes.
- GPUs recomendadas: no disponible. Se menciona soporte para GPUs antiguas (RTX 10XX, 20XX) y que es "muy rapido en las GPU mas recientes".
- Cabe en GPU de consumo: si, segun el proyecto WanGP, con requisitos que bajan hasta 6 GB en modelos seleccionados; la variante concreta y cuantizacion para una GPU dada se selecciona automaticamente al descargar.
- Opciones de despliegue: WanGP (interfaz web propia con backend Python, repositorio github.com/deepbeepmeep/Wan2GP) y diffusers (los ficheros son diffusion-single-file compatibles con la libreria diffusers). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepBeepMeep/Wan2.2 | no disponible (base T2V-A14B) | no disponible | no disponible | no disponible | Hugging Face, 811.504 descargas |
| Wan-AI/Wan2.2-T2V-A14B | no disponible en la informacion | no disponible | no disponible (es el modelo base) | no disponible | Hugging Face (referenciado como base_model) |
| Hunyuan Video | no disponible | no disponible | no disponible | no disponible | Soportado por WanGP |
| Flux 1 y 2 | no disponible | no disponible | no disponible | no disponible | Soportado por WanGP (imagen, no video) |

No se dispone de datos de benchmarks ni de especificaciones internas que permitan una comparativa numerica; la tabla recoge unicamente lo que consta en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion publicada no incluye licencia de los pesos: no se puede asumir uso comercial sin verificar la licencia del modelo base Wan-AI/Wan2.2-T2V-A14B y las condiciones de redistribucion en este repo.
- No hay lista de idiomas soportados ni evaluacion multilingue publicada; la calidad del seguimiento de prompts en idiomas distintos del ingles no esta documentada.
- El repositorio ocupa 1038,8 GB: descargarlo completo es inviable para la mayoria de usuarios, y conviene usar la descarga automatica de WanGP para bajar solo la variante compatible con la GPU.
- Al ser un modelo de difusion, puede producir artefactos, incoherencias temporales y contenido no fiel al prompt; no hay datos publicados sobre tasas de fallo o de alucinacion visual.
- Los requisitos minimos de 6 GB de VRAM se refieren a "ciertos modelos" del ecosistema WanGP; no hay garantia de que Wan 2.2 en todas sus variantes quepa en ese presupuesto.
- La ultima actualizacion del repo es del 27 de diciembre de 2026, por lo que los pesos pueden haber cambiado respecto a versiones anteriores; conviene fijar revisiones concretas en produccion.
- No se detallan sesgos conocidos ni politicas de filtrado de contenido en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DeepBeepMeep/Wan2.2
- Repositorio WanGP (codigo e interfaz): https://github.com/deepbeepmeep/Wan2GP
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Servidor de Discord del proyecto: https://discord.gg/g7efUW9jGV
- Cuenta de Twitter/X del autor: https://x.com/deepbeepmeep
