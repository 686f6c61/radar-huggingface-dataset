# FINAL-Bench/Darwin-36B-Opus-VKAE

## Resumen

Darwin-36B-Opus-VKAE es una variante de despliegue acelerado del modelo Darwin-36B-Opus, un Mixture-of-Experts (MoE) de 36.000 millones de parametros desarrollado por VIDRAFT como modelo interno de la organizacion. El repositorio no distribuye pesos nuevos ni un modelo reentrenado: empaqueta los pesos del modelo base junto con un runtime de servicio optimizado propietario denominado VKAE (VIDRAFT Kernel Acceleration Engine), presentado como una unica imagen de contenedor lista para ejecutar.

La relevancia de esta publicacion es fundamentalmente de infraestructura, no de modelado. El autor reporta una mejora de throughput en un solo flujo de 25,0 a 280,8 tokens por segundo (un factor de 11,2x) sobre una NVIDIA B200 en bf16, manteniendo la calidad de salida de referencia. Esa cifra, si se confirma, situa al modelo en un regimen de latencia adecuado para aplicaciones interactivas que con un MoE de 36B sin optimizar serian inviables en produccion.

La ficha debe leerse con cautela: la receta de aceleracion no se publica, no hay datos sobre arquitectura interna del modelo base, composicion del dataset, contexto maximo ni idiomas soportados, y el propio repositorio no incluye cifras de benchmarks de capacidad (razonamiento, codigo, matematicas). La licencia declarada es Apache 2.0, pero conviene verificar su alcance real dado que parte del artefacto es software propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), detalles internos no disponibles |
| Parametros totales | 36.000 millones (36B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 documentado en las mediciones; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun metadatos del repositorio) |
| Formato de pesos | pesos del modelo base mas runtime de servicio en contenedor Docker; no se indica safetensors ni GGUF para este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas Mixture-of-Experts de 36B parametros totales, segun la propia model card. No se especifica el numero de expertos, el numero de parametros activos por token, la dimension oculta, el numero de capas ni la estrategia de enrutamiento. Tampoco se documenta la longitud de contexto nativa, el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias.

La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el runtime: VKAE es una capa de optimizacion de inferencia y serving propietaria de VIDRAFT cuyo metodo no se distribuye en forma de codigo fuente. El repositorio proporciona unicamente resultados reproducibles medidos con el mismo arnés antes y despues de la aceleracion. El artefacto se entrega como imagen Docker (`vidraft/darwin36-vkae:281`) que expone una API compatible con OpenAI en el puerto 8000, con ficheros auxiliares `Dockerfile`, `docker-compose.yml` y `run_docker.sh` para despliegue directo sin compilacion.

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline declarado (`text-generation`).
- Servicio mediante API compatible con OpenAI (`/v1`), lo que permite integrarlo con clientes y SDK existentes sin adaptadores.
- Despliegue en contenedor autocontenido con pesos y runtime en la misma imagen.
- Aceleracion de inferencia en un solo flujo documentada sobre GPU Blackwell (B200), con soporte recomendado tambien para Hopper (H100/H200).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; el repositorio no declara idiomas.

## Casos de uso

- Servicio de chat interactivo de baja latencia: con 280,8 tok/s en un solo flujo sobre B200, el modelo puede sostener generaciones de varios cientos de tokens en tiempos de respuesta de pocos segundos, adecuado para asistentes conversacionales en tiempo real.
- Backend compatible con OpenAI para prototipado rapido: al exponer `/v1`, permite sustituir un endpoint de OpenAI por el contenedor local sin reescribir la aplicacion cliente, util para equipos que evaluan modelos internos.
- Despliegue on-premise en infraestructura Hopper o Blackwell: el contenedor unico simplifica la puesta en marcha en clusters con H100/H200/B200 sin gestion manual de dependencias de serving.
- Evaluacion comparativa de aceleracion: util para equipos que quieran medir el impacto real de VKAE frente a un serving estandar del mismo modelo base con su propio arnés.
- Procesamiento por lotes de generacion de texto en pipelines internos: el throughput agregado en un solo flujo reduce el coste por token en cargas de trabajo secuenciales.
- Base para experimentacion con modelos MoE de escala media: 36B totales con enrutamiento disperso permite estudiar comportamiento de MoE en produccion, aunque sin acceso a la receta de aceleracion.

## Benchmarks y rendimiento

Los unicos datos publicados son de throughput de serving, medidos en una NVIDIA B200 unica en bf16 con el mismo arnés antes y despues de aplicar VKAE.

| Metrica | Baseline | VKAE | Ganancia |
|---|---|---|---|
| Throughput en un solo flujo | 25,0 tok/s | 280,8 tok/s | 11,2x |
| Calidad de salida | referencia | preservada | sin degradacion |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, GPQA u otros) en la informacion disponible para este repositorio. La model card menciona en un distintivo un resultado GPQA Diamond de 88,89 para un modelo distinto, Darwin-35B-ZTC-ColdWeight, que no debe atribuirse a Darwin-36B-Opus-VKAE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un MoE de 36B en bf16 requiere del orden de 72 GB solo para pesos, a lo que hay que sumar cache KV y overhead del runtime; el calculo exacto depende de parametros activos y contexto, no publicados.
- GPU recomendadas por el autor: Blackwell (B200) o clase Hopper (H100/H200).
- GPU de consumo: no se documenta soporte para RTX 4090 ni tarjetas consumer; el contenedor esta orientado a GPU de centro de datos.
- Opciones de despliegue: imagen Docker `vidraft/darwin36-vkae:281` con API compatible OpenAI en el puerto 8000; ficheros `Dockerfile`, `docker-compose.yml` y `run_docker.sh` incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 280,8 tok/s en un solo flujo sobre B200 en bf16 segun el autor; no hay datos para H100/H200 ni para escenarios con batching concurrente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto, rendimiento y licencia. Cualquier comparacion con otros MoE de escala similar (por ejemplo, familias abiertas de 30-40B) requeriria datos que no constan en este repositorio.

## Limitaciones y advertencias

- La receta de aceleracion VKAE es propietaria y no se distribuye en forma de codigo fuente; solo se publican resultados, lo que impide auditar el metodo.
- Ausencia total de datos sobre arquitectura interna, parametros activos, contexto maximo, idiomas y dataset de entrenamiento del modelo base.
- No hay benchmarks de capacidad publicados para este modelo; el unico dato numerico es de throughput.
- El distintivo de GPQA 88,89 corresponde a otro modelo (Darwin-35B-ZTC-ColdWeight) y no debe atribuirse a esta ficha.
- La licencia declarada es Apache 2.0, pero al incluir un runtime propietario conviene verificar con el autor el alcance de uso comercial del contenedor y del software de aceleracion.
- Riesgo de alucinacion, sesgos y comportamiento multilingue: no documentados; deben evaluarse empiricamente antes de produccion.
- El rendimiento reportado se ha medido en un unico escenario (B200, bf16, un solo flujo); no hay garantias de que la ganancia se mantenga en otras GPU o con cargas concurrentes.
- Repositorio con 0 descargas en el momento de la consulta y creado en 2026; madurez y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus-VKAE
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Leaderboard de aceleracion VKAE: https://huggingface.co/spaces/VIDraft/vkae
- Imagen Docker: https://hub.docker.com/r/vidraft/darwin36-vkae
- Coleccion VKAE Accelerated: https://huggingface.co/collections/FINAL-Bench/vkae-accelerated-6a47231d7e7999dd8227675a
- Modelo relacionado mencionado en la card: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET del modelo relacionado: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
