# ahmed-amedo/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo y de caracter agentico, desarrollado por Moonshot AI y redistribuido en el repositorio `ahmed-amedo/Kimi-K3.1-Pro` de Hugging Face. Se presenta como el modelo mas capaz de la clase 3T de la compania y como el primer miembro de la serie K3.1. Segun la model card, parte de Kimi K3 y se somete a un post-entrenamiento basado en aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios, con mejoras declaradas en programacion, creacion 3D, investigacion financiera y precision factual.

La arquitectura es un transformer de mezcla de expertos (MoE) con 2,8 billones de parametros totales y 104.000 millones activos por token, repartidos en 93 capas y 896 expertos, de los cuales se seleccionan 16 por token mas 2 expertos compartidos. El modelo combina 69 capas de atencion KDA con 24 capas de atencion Gated DSA y declara una ventana de contexto de un millon de tokens, lo que lo situa en la categoria de modelos de contexto ultra largo orientados a tareas de agente.

Su relevancia actual radica en que combina pesos abiertos, multimodalidad nativa (pipeline `image-text-to-text`) y un contexto de 1M tokens en un unico checkpoint. No obstante, el repositorio pesa 1561,4 GB y se distribuye en formato `compressed-tensors` de 8 bits, por lo que su despliegue exige infraestructura de centro de datos y no es viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; 69 capas KDA + 24 capas Gated DSA, 93 capas en total |
| Parametros totales | 2,8T (2,8 billones) |
| Parametros activos | 104B por token |
| Longitud de contexto | 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | 8 bits (`compressed-tensors`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors con `compressed-tensors`, `custom_code` de transformers (arquitectura `kimi_k31`) |

Datos adicionales de arquitectura recogidos en la model card: dimension oculta de atencion 7168, 96 cabezas de atencion, indice DSA de 128 dimensiones con 32 cabezas y top-K de 2048, dimension latente MoE 3584, dimension oculta por experto 3072, 896 expertos, 16 expertos seleccionados por token, 2 expertos compartidos, 1 capa densa y vocabulario de 160K tokens.

## Arquitectura y entrenamiento

El modelo es un MoE de gran escala con atencion hibrida. De las 93 capas, 69 emplean KDA y 24 emplean Gated DSA (atencion dispersa con indice de top-K 2048 y 32 cabezas de indice), una combinacion pensada para sostener ventanas de un millon de tokens sin que el coste de atencion crezca de forma cuadratica con la longitud de la secuencia. El bloque MoE opera en un espacio latente de dimension 3584 con expertos de dimension oculta 3072, seleccionando 16 de los 896 expertos por token y sumando 2 expertos compartidos, lo que da lugar a los 104B de parametros activos frente a los 2,8T totales.

Segun la model card, el entrenamiento parte de Kimi K3 y aplica un post-entrenamiento de refuerzo conjunto a gran escala sobre cientos de dominios, orientado a capacidades agenticas y a precision factual. El repositorio se distribuye ya cuantizado en 8 bits mediante `compressed-tensors` y requiere `custom_code` y `trust_remote_code` en transformers. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset, ni si se aplicaron tecnicas concretas de RLHF o DPO mas alla de la mencion generica al refuerzo conjunto.

## Capacidades

- Generacion de texto conversacional multiturno, con el pipeline declarado `image-text-to-text`.
- Comprension de imagenes y texto combinados de forma nativa (multimodalidad nativa, segun la model card).
- Razonamiento agentico y resolucion de tareas en varios pasos, con enfasis declarado en programacion, creacion 3D, investigacion financiera y precision factual.
- Ventana de contexto de hasta 1.000.000 tokens, adecuada para documentos extensos y sesiones de agente largas.
- No se detalla en la informacion disponible el soporte explicito de tool calling o function calling.
- No se detallan modos de razonamiento extendido (etiquetas think), capacidades de audio ni lista de idiomas soportados.

## Casos de uso

- Revision de repositorios completos: con 1M tokens de contexto, el modelo puede cargar arboles de codigo extensos, multiples ficheros y su historial de commits en una sola pasada para auditar cambios o detectar regresiones.
- Agentes de investigacion financiera: la model card destaca mejoras especificas en este dominio, por lo que encaja en flujos de extraccion de datos de informes, comparacion de estados financieros y generacion de resumenes con trazabilidad documental.
- Creacion 3D asistida: el modelo declara mejoras en creacion 3D, lo que permite usarlo para generar o revisar descripciones de escenas, parametros de modelado y guiones de activos a partir de imagenes de referencia.
- Analisis de documentos multimodal: al aceptar imagen y texto, sirve para procesar PDF escaneados, capturas de pantalla y tablas embebidas junto a texto normativo en un unico contexto.
- Asistentes de programacion de largo alcance: la combinacion de contexto de 1M tokens y arquitectura de atencion dispersa permite mantener el estado de una tarea de refactorizacion prolongada sin perder referencias a ficheros ya leidos.
- Generacion aumentada por recuperacion (RAG) de corpus masivos: con 1M tokens se pueden inyectar decenas de documentos completos por consulta y reducir la dependencia de un recuperador de alta precision.
- Evaluacion de sistemas agenticos: como modelo de referencia de clase 3T con pesos abiertos, permite reproducir y comparar trayectorias de agentes en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del checkpoint pesa 1561,4 GB en formato `compressed-tensors` de 8 bits; el despliegue completo exige al menos ese volumen de almacenamiento y memoria agregada equivalente o superior.
- Con 2,8T de parametros totales y 104B activos, la inferencia en 8 bits requiere un nodo multi-GPU de centro de datos; no cabe en ninguna GPU de consumo.
- Opciones realistas de despliegue: nodos con multiples H100 o A100 de 80 GB en configuracion tensor-parallel. El numero exacto de GPUs necesario no esta disponible en la informacion proporcionada.
- No se han publicado datos de latencia ni de throughput.
- El modelo requiere transformers con `custom_code` y la implementacion de la arquitectura `kimi_k31`; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- No se han publicado requisitos de VRAM para cuantizaciones adicionales distintas de la version de 8 bits incluida en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro (Moonshot AI) | 2,8T / 104B | 1.000.000 tokens | `kimi-k3.1-pro` (personalizada) | Pesos en Hugging Face (repo de 1561,4 GB), API en platform.kimi.ai |
| Kimi K3 | no disponible en la informacion proporcionada | no disponible | no disponible | Referenciado como base de Kimi K3.1 Pro |
| Alternativas de la misma clase 3T | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo documenta Kimi K3.1 Pro y su modelo base Kimi K3; no se dispone de datos verificados de otros modelos de la misma clase de tamano para establecer una comparativa cuantitativa. Tampoco se han publicado resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Licencia de tipo `other` con nombre personalizado `kimi-k3.1-pro`: las condiciones de uso comercial deben consultarse en el fichero LICENSE del repositorio original antes de cualquier despliegue en produccion; no se detallan en la informacion disponible.
- No se ha publicado la lista de idiomas soportados, por lo que el rendimiento fuera del ingles o del chino no puede asumirse.
- Al ser un modelo de razonamiento agentico de gran escala, existe riesgo de alucinacion en tareas factuales y de generacion de trazas de herramienta plausibles pero incorrectas; conviene validacion externa en flujos de produccion.
- El repositorio es una redistribucion de un tercero (`ahmed-amedo`) con 0 descargas y 0 likes y fecha de creacion identica a la de actualizacion; conviene verificar la integridad de los pesos frente al repositorio oficial de Moonshot AI antes de usarlo.
- El despliegue exige hardware de centro de datos y un volumen de almacenamiento superior a 1,5 TB; no es apto para entornos de desarrollo locales convencionales.
- La model card citada aparece truncada en la informacion disponible, por lo que pueden faltar secciones sobre seguridad, datos de entrenamiento y benchmarks.
- Requiere `custom_code` y ejecucion de codigo remoto en transformers, lo que implica revisar el codigo de la arquitectura `kimi_k31` antes de cargarlo en entornos no confiables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmed-amedo/Kimi-K3.1-Pro
- Repositorio oficial de referencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Organizacion Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Documentacion de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Sitio del producto: https://www.kimi.ai
- Web corporativa: https://www.moonshot.ai
- Perfil en X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
