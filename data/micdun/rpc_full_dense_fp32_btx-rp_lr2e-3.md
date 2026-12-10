# micdun/rpc_full_dense_fp32_btx-rp_lr2e-3

## Resumen

rpc_full_dense_fp32_btx-rp_lr2e-3 es un checkpoint experimental publicado por el usuario micdun en Hugging Face. Se trata de un ajuste fino del modelo multimodal Qwen2.5-VL-3B-Instruct de Alibaba, en el que se ha convertido la red densa original en una arquitectura de mezcla de expertos (MoE) con tres expertos y se ha entrenado exclusivamente el enrutador (router) de las puertas de texto y vision, manteniendo congelados el resto de pesos.

El entrenamiento se realizo sobre 15.000 filas agrupadas de tres conjuntos de datos de radiografia de torax (RexGradient-8bit, PadChest y CheXpert), con 5.000 muestras de cada uno (semilla 42), una epoca, tamano de lote efectivo de 192 (79 pasos de optimizador) y una tasa de aprendizaje de 2e-3 para las puertas del decodificador y 1e-3 para las de vision. Las puertas se mantuvieron en float32 durante el entrenamiento y el enrutamiento usa producto escalar simple sin normalizacion top-k.

El interes del checkpoint es metodologico: explora como un modelo denso multimodal puede reconvertirse en MoE y ajustarse solo a nivel de enrutador para adaptarse a un dominio medico concreto (radiologia de torax). El repositorio tiene 0 descargas y 0 likes, un tamano de 18,9 GB y una fecha de creacion de diciembre de 2026, lo que sugiere un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (3 expertos), derivado de Qwen2.5-VL-3B-Instruct |
| Parametros totales | 9.465.572.864 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con torre de vision y decodificador de lenguaje. Sobre esa base se introduce una capa de mezcla de expertos con tres expertos, y el post-entrenamiento se limita a las puertas (gates) del enrutador, tanto en el decodificador de texto como en la torre de vision. Todos los demas pesos permanecen congelados; las puertas se mantienen en float32 durante el entrenamiento para mayor estabilidad numerica. El enrutamiento emplea producto escalar simple, sin normalizacion top-k, y todos los expertos permanecen activos durante el entrenamiento.

Los datos de entrenamiento son 15.000 filas agrupadas de tres corpus de radiografia de torax: 5.000 de RexGradient-8bit, 5.000 de PadChest y 5.000 de CheXpert, muestreadas con semilla 42. El regimen es de una epoca, tamano de lote efectivo 192 (79 pasos de optimizador), planificador lineal con 10% de calentamiento y weight decay 0. La tasa de aprendizaje es 2e-3 para las puertas del decodificador y 1e-3 para las de vision. El script de lanzamiento referenciado es `scripts/modal_mm_tuning/router_posttraining/cxr_router_posttune_fp32.py` dentro de FlexBagel. No se documenta el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-VL-3B-Instruct (no verificados en este checkpoint).
- Comprension de imagenes y vision-lenguaje, orientada en este ajuste a radiografias de torax.
- Capacidad de enrutamiento MoE con tres expertos y puertas entrenadas para texto y vision.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; se heredaria del modelo base si no se ha degradado.
- Razonamiento multi-paso y uso como agente: no documentado en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Clasificacion y descripcion de radiografias de torax: el ajuste del enrutador sobre PadChest, CheXpert y RexGradient sugiere uso en tareas de interpretacion de imagenes de torax, aprovechando la capacidad visual del modelo base.
- Investigacion en enrutamiento MoE: sirve como caso de estudio de como un modelo denso puede reconvertirse a MoE y adaptarse solo entrenando las puertas, util para experimentos de eficiencia computacional.
- Generacion de informes radiologicos asistidos: el modelo puede redactar descripciones a partir de imagenes medicas, aunque requiere validacion clinica estricta antes de cualquier uso real.
- Prototipado de pipelines vision-lenguaje en salud: util para construir demos de analisis de imagenes medicas con contexto textual en entornos de investigacion.
- Analisis comparativo de estrategias de post-entrenamiento: el checkpoint permite comparar el ajuste solo de enrutador frente a ajuste completo en tareas de dominio medico.
- Experimentos de destilacion o fusion de expertos: la estructura de tres expertos con puertas entrenadas facilita estudiar tecnicas de merging o pruning de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en float32 con 9.465.572.864 parametros, lo que supone aproximadamente 37,9 GB solo para los pesos; se necesita al menos una GPU de 48 GB (A6000, A100 80 GB, H100) para cargarlo sin cuantizar.
- En cuantizacion a 8 bits, la VRAM estimada ronda los 9,5 GB de pesos, mas el coste de activaciones y cache KV; cabe en una RTX 4090 de 24 GB.
- En cuantizacion a 4 bits, la VRAM estimada ronda los 5 GB de pesos, lo que permitiria ejecucion en GPUs consumer de 12-16 GB, aunque la cuantizacion no esta documentada por el autor.
- GPUs recomendadas: A100 80 GB o H100 para fp32 sin cuantizar; RTX 4090 o A6000 para versiones cuantizadas.
- Opciones de despliegue: no documentadas en la model card; al derivar de Qwen2.5-VL, seria compatible en principio con vLLM, TGI y llama.cpp, pero la estructura MoE personalizada puede requerir codigo especifico (FlexBagel).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rpc_full_dense_fp32_btx-rp_lr2e-3 | 9.465.572.864 | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3.750 millones | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-VL-7B-Instruct | ~8.290 millones | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face |

La comparativa con el modelo base es la mas directa: este checkpoint triplica aproximadamente el numero de parametros del Qwen2.5-VL-3B original al introducir tres expertos, pero solo entrena las puertas, por lo que el rendimiento efectivo en tareas generales no esta verificado. Frente a Qwen2.5-VL-7B, el checkpoint aqui descrito tiene un tamano similar en parametros totales pero una naturaleza MoE y un ajuste especifico a radiologia.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- Licencia no especificada: no se puede confirmar el uso comercial. El modelo base Qwen2.5-VL-3B-Instruct se distribuye bajo Apache 2.0, pero la licencia de este derivado no esta declarada.
- Sesgos conocidos: no documentados; al entrenarse sobre datos de radiologia (PadChest, CheXpert, RexGradient), puede heredar sesgos de esos corpus (demograficos, de equipamiento o de anotacion).
- Riesgo de alucinacion: alto en tareas medicas; no debe usarse para diagnostico sin supervision clinica.
- Limitaciones de contexto e idioma: no documentadas; se heredan del modelo base pero no se confirman.
- La estructura MoE personalizada (tres expertos, enrutamiento por producto escalar sin normalizacion top-k) puede no ser compatible con frameworks estandar de inferencia sin codigo adicional.
- El checkpoint se publica en float32 (18,9 GB), lo que encarece el despliegue y no incluye versiones cuantizadas oficiales.
- No hay informacion sobre el rendimiento del enrutador en dominios fuera de radiologia de torax.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/rpc_full_dense_fp32_btx-rp_lr2e-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio FlexBagel (referenciado en la model card, sin URL directa): no disponible
- Paper o blog del autor: no disponible
