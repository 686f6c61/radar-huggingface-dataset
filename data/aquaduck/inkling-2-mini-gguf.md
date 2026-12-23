# aquaduck/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es un repositorio de cuantizaciones GGUF del modelo causal de lenguaje Inkling-2-Mini, desarrollado originalmente por Thinking Machines. El repositorio, alojado por aquaduck, publica el archivo completo en cuantizacion UD-Q4_K_XL (unos 17,63 GB) y, ademas, lo trocea en dos shards por capas (capas 0-17 y 18-23) para carga escalonada o distribuida en varios nodos mediante el formato de empaquetado aqd layer-package-v1.

El modelo subyacente tiene 26,4B parametros, arquitectura de transformer causal con GQA (24 cabezas de consulta y 8 de clave/valor), 24 capas y dimension oculta de 2304. La cuantizacion UD-Q4_K_XL proviene de unsloth/Inkling-2-Mini-GGUF y esta pensada para ejecucion local con llama.cpp. Es relevante porque permite desplegar un modelo de 26B en hardware de consumo o en configuraciones multi-nodo sin reentrenar ni recuantizar, y porque el formato de shards por capas facilita la carga por etapas en aplicaciones de escritorio como la app de Aquaduck.

No es un fine-tune ni una nueva cuantizacion: los pesos proceden del modelo base de Thinking Machines y el empaquetado en shards solo reorganiza el GGUF completo sin alterar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (24 cabezas Q, 8 cabezas KV), 24 capas, dimension oculta 2304 |
| Parametros totales | 26,4B segun model card; 19.328.315.904 (~19,3B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible ("unknown tokens" en la model card) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica publicada en este repo) |
| Idiomas soportados | multilingue (mismo conjunto que el modelo base; lista concreta no disponible) |
| Licencia | other (heredada de thinkingmachines/inkling-2-mini) |
| Formato de pesos | GGUF (archivo completo y shards por capas) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer causal con atencion por grupos de consulta (GQA) de 24 cabezas de consulta y 8 de clave/valor, 24 capas y dimension oculta de 2304. La model card del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

Este repositorio no entrena ni recuantiza: ingiere el GGUF UD-Q4_K_XL de unsloth/Inkling-2-Mini-GGUF y lo empaqueta. La innovacion tecnica del repo es el formato aqd layer-package-v1, que divide el modelo en dos etapas con frontera en la capa 18 (maxStages: 2), usando indices de fin exclusivos en los nombres de archivo. Los shards no son modelos completos ejecutables en llama.cpp estandar; estan pensados para carga escalonada o multi-nodo en la app de Aquaduck. El archivo completo, en cambio, es un GGUF UD-Q4_K_XL estandar compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat del modelo base.
- Modos thinking e instruct documentados en la model card del modelo base; el repositorio indica que deben usarse las etiquetas think segun la documentacion del base.
- Capacidad multilingue heredada del modelo base (lista concreta de idiomas no disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Carga escalonada por capas mediante shards aqd (solo con la app de Aquaduck, no con llama.cpp estandar).

## Casos de uso

- Ejecucion local en estaciones de trabajo: usar el archivo completo Inkling-2-Mini-UD-Q4_K_XL.gguf (~17,63 GB) con llama.cpp para inferencia conversacional en una sola maquina, aprovechando que la cuantizacion Q4_K_XL reduce el peso frente a precisiones mayores.
- Despliegue escalonado en la app de Aquaduck: la aplicacion descarga automaticamente el archivo asignado por el catalogo de modelos, ya sea el GGUF completo o una mitad por capas, y lo mantiene listo para servir sin seleccion manual de archivos.
- Carga multi-nodo o por etapas: los shards layers-0-18 y layers-18-24 permiten repartir el modelo en dos etapas con frontera en la capa 18, util en entornos con memoria limitada por nodo, siempre que el runtime soporte layer-package-v1.
- Chat conversacional con modo thinking: usar la plantilla de chat del modelo base y las etiquetas think para tareas que requieran razonamiento explicito antes de responder, segun la documentacion del modelo base.
- Evaluacion comparativa de cuantizaciones: el repo sirve para medir el impacto de UD-Q4_K_XL frente a las versiones de mayor precision del modelo base en tareas de generacion de texto.
- Integracion en pipelines de texto: al ser un GGUF compatible con llama.cpp, puede conectarse a servidores de inferencia locales para tareas de generacion, resumen o clasificacion de texto en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el GGUF alojado ni para los shards, y remite a la model card de thinkingmachines/inkling-2-mini.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo UD-Q4_K_XL completo pesa ~17,63 GB, por lo que se necesita al menos ~18-20 GB de VRAM o memoria unificada para cargarlo entero, mas margen para el contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del GGUF encajan GPUs de 24 GB o mas (por ejemplo, RTX 3090/4090, A10, L4) o configuraciones con offload a CPU.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con el archivo completo; los shards de ~11,48 GB y ~6,65 GB permiten repartir la carga en equipos con menos memoria si el runtime soporta carga por etapas.
- Opciones de despliegue: llama.cpp para el GGUF completo; la app de escritorio de Aquaduck para carga automatica y escalonada. vLLM, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no se puede construir una comparativa fiable. Como referencia estructural, el propio repositorio cita dos variantes del mismo modelo:

| Modelo | Parametros | Formato | Contexto | Licencia |
|---|---|---|---|---|
| thinkingmachines/inkling-2-mini (base) | 26,4B | pesos originales | no disponible | other |
| unsloth/Inkling-2-Mini-GGUF | 26,4B | GGUF (incluye UD-Q4_K_XL) | no disponible | other |
| aquaduck/Inkling-2-Mini-GGUF (este repo) | 26,4B | GGUF UD-Q4_K_XL + shards por capas | no disponible | other |

## Limitaciones y advertencias

- La cuantizacion UD-Q4_K_XL puede degradar la calidad respecto a las versiones de mayor precision del modelo base.
- Los shards *-layers-*.gguf no son modelos completos ejecutables en llama.cpp estandar; solo funcionan con carga escalonada aqd (app de Aquaduck).
- La licencia es "other" y hereda las restricciones de thinkingmachines/inkling-2-mini; no se detallan los terminos de uso comercial en la informacion proporcionada, por lo que hay que consultar la licencia del modelo base antes de usarlo en produccion.
- La longitud de contexto nativa es desconocida ("unknown tokens"), lo que impide planificar despliegues con ventanas largas sin verificar el modelo base.
- Los sesgos y riesgos son los mismos que los del modelo base; no hay evaluaciones independientes del GGUF ni de los shards.
- Hay que usar la plantilla de chat del modelo base, incluidos los modos thinking e instruct; otras plantillas no funcionaran correctamente.
- Discrepancia de parametros: la model card indica 26,4B y los metadatos del Hub 19.328.315.904 (~19,3B); conviene verificar en el modelo base.
- El repo ocupa 90,2 GB en total por incluir el GGUF completo y los dos shards; hay que descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/inkling-2-mini
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/aquaduck
