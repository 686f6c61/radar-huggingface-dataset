# micdun/rpc_flex_v2_fp32_merged-rp_lr2e-4

## Resumen

rpc_flex_v2_fp32_merged-rp_lr2e-4 es un modelo derivado de Qwen2.5-VL-3B-Instruct publicado por el usuario micdun en Hugging Face. No se trata de un entrenamiento completo, sino de un post-entrenamiento selectivo del enrutador (router) de una arquitectura MoE (mezcla de expertos) construida sobre el modelo base multimodal. Concretamente, el autor congela todos los pesos y solo entrena las puertas (gates) de texto y vision, que se mantienen en float32 durante el entrenamiento, sobre un conjunto de 15.000 filas muestreadas de tres datasets radiologicos: RexGradient-8bit, PadChest y CheXpert.

El modelo resultante agrupa cuatro expertos (uno publico y tres especializados en radiologia de torax) sobre el backbone de Qwen2.5-VL-3B. La relevancia de esta ficha es limitada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin licencia declarada y sin resultados de benchmarks. Es util como referencia tecnica de una tecnica concreta (router-only post-training en MoE multimodal) mas que como modelo listo para produccion.

El repositorio ocupa 24,7 GB y contiene 12.320.990.464 parametros segun los metadatos de safetensors, un tamano coherente con la fusion de varios expertos sobre un backbone de 3B. La fecha de creacion indicada es 2026-12-10, dato que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer multimodal Qwen2.5-VL; 4 expertos, enrutador de producto escalar sin normalizacion top-k |
| Parametros totales | 12.320.990.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct, valor no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con torre de vision y decoder de lenguaje, y le superpone una capa MoE con cuatro expertos: uno publico y tres entrenados sobre datos radiologicos (RexGradient, PadChest y CheXpert). La innovacion del trabajo no esta en la arquitectura base sino en el procedimiento de ajuste: post-entrenamiento exclusivo del enrutador. Todos los pesos del modelo y de los expertos permanecen congelados; solo se actualizan las puertas MoE de texto y de vision, que se mantienen en float32 durante el entrenamiento aunque el resto del modelo se gestione en otra precision.

El conjunto de entrenamiento son 15.000 filas agrupadas: 5.000 muestreadas con semilla 42 de cada uno de RexGradient-8bit, PadChest y CheXpert. Se realiza una sola epoca con batch efectivo de 192 (79 pasos de optimizador), schedule lineal con 10% de warmup y weight decay 0. Durante el entrenamiento todos los expertos estan activos y el enrutamiento es un producto escalar simple sin normalizacion top-k. La tasa de aprendizaje del enrutador es 2e-4 para las puertas del decoder y 1e-4 para las de vision. El script de lanzamiento referenciado es `scripts/modal_mm_tuning/router_posttraining/cxr_router_posttune_fp32.py` dentro del proyecto FlexBagel. No se documenta el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-VL-3B-Instruct, sujetos a la calidad del enrutamiento entrenado.
- Procesamiento de imagen (vision) mediante la torre visual del modelo base, con puertas de vision ajustadas para datos de radiologia de torax.
- Enrutamiento especializado hacia expertos de radiografia de torax (CheXpert, PadChest, RexGradient) para tareas de dominio medico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; se desconoce si se preserva tras el post-entrenamiento.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigacion en enrutamiento MoE multimodal: el modelo sirve como caso de estudio reproducible de router-only post-training, permitiendo analizar como cambia la asignacion de expertos cuando solo se ajustan las puertas sobre datos de dominio.
- Clasificacion y descripcion de radiografias de torax: los expertos de CheXpert y PadChest estan entrenados sobre ese tipo de imagen, por lo que el modelo puede emplearse en experimentos de etiquetado o generacion de hallazgos, siempre con validacion clinica externa.
- Comparacion de estrategias de ajuste eficiente: al congelar todos los pesos salvo las puertas, es un punto de referencia para medir el coste y el beneficio de este enfoque frente a fine-tuning completo o LoRA.
- Analisis de sesgo entre datasets medicos: al combinar tres fuentes con distribuciones distintas, permite estudiar como el enrutador reparte la carga entre expertos y si hereda sesgos de cada corpus.
- Prototipado de asistentes de apoyo diagnostico en entorno de laboratorio: util para construir demos de pregunta-respuesta sobre imagenes medicas, sin uso clinico real.
- Docencia y reproduccion de experimentos: el script de lanzamiento y la configuracion descrita permiten replicar el entrenamiento en infraestructura tipo Modal, lo que lo hace util en cursos de IA medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 49 GB solo para pesos (12.320 millones de parametros a 4 bytes), mas overhead de activaciones y cache KV; no cabe en GPU de consumo.
- En bf16/fp16: en torno a 25 GB de pesos, lo que requiere GPUs de 40 GB o mas (A100 40 GB, A100 80 GB, H100) para trabajar con margen.
- En cuantizacion de 8 bits: aproximadamente 12-13 GB de pesos; en 4 bits, alrededor de 6-7 GB, lo que permitiria ejecucion en RTX 4090 (24 GB) o RTX 3090 con cuantizacion agresiva, aunque no se han publicado conversiones GGUF ni AWQ/GPTQ para este repositorio.
- Opciones de despliegue: no disponible en la informacion; al ser safetensors fp32, requeriria conversion previa para vLLM, llama.cpp, Ollama o TGI, y la arquitectura MoE personalizada puede no estar soportada por estos frameworks sin adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rpc_flex_v2_fp32_merged-rp_lr2e-4 | 12,32 B (4 expertos) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3 B | no disponible en esta ficha | Apache 2.0 (segun el modelo base original) | Hugging Face, ampliamente utilizado |
| Modelos medicos multimodales tipo LLaVA-Med | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-VL-3B-Instruct es el referente inmediato, y este derivado multiplica por cuatro el numero de parametros al incorporar expertos, sin que se hayan publicado metricas que justifiquen el coste adicional.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el post-entrenamiento del enrutador mejore el rendimiento frente al modelo base.
- Riesgo elevado de alucinacion en dominio clinico: es un modelo de investigacion, no validado para uso diagnostico ni para decisiones medicas.
- Sesgos potenciales heredados de CheXpert, PadChest y RexGradient, con distribuciones demograficas y de equipos de imagen distintas entre si.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados; se desconoce si el ajuste del enrutador degrada el multilingueismo del modelo base.
- Arquitectura MoE personalizada (flex_qwen2_5_vl_moe) que probablemente no sea compatible de forma directa con frameworks de inferencia estandar.
- Cero descargas y cero likes: no hay comunidad que haya validado el modelo, lo que aumenta el riesgo de errores no detectados.
- Fecha de creacion poco fiable (2026-12-10) y model card muy breve, sin informacion sobre evaluacion, limitaciones declaradas ni datos de contacto.
- El entrenamiento se limita a 79 pasos de optimizador y una epoca sobre 15.000 filas, lo que sugiere un ajuste ligero que puede no generalizar fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/rpc_flex_v2_fp32_merged-rp_lr2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio FlexBagel (referenciado en la model card, ruta del script): no se proporciona URL directa en la informacion disponible
- Paper, blog o demo: no disponibles
