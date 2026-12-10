# iamaakar/ministral3-3b-asl-lingo-grpo-v2

## Resumen

Ministral3-3b-asl-lingo-grpo-v2 es un ajuste fino del modelo Mistral AI Ministral-3-3B-Instruct-2512-BF16, desarrollado por el usuario iamaakar para la competición de post-entrenamiento White Circle Halo (pista ft-mistral). El modelo resuelve un problema muy específico: la traducción de frases y conceptos en inglés a programas lingüísticos de Lengua de Signos Americana (ASL), concretamente a representaciones de glosas y marcadores no manuales (NMM) que un renderizador neuronal posterior convierte en movimiento articulado de un avatar.

Forma parte de una arquitectura de dos etapas denominada "Two-Stage Neural ASL Puppet". Esta primera etapa (el checkpoint aquí descrito) actúa como planificador lingüístico, mientras que la segunda etapa es un renderizador congelado (ASLFlowPoseGenerator v2, de 57M parámetros, basado en un DiT-1D de flujo rectificado) que transforma las glosas y los NMM en una secuencia de 123 puntos articulados a 60 FPS en aproximadamente 16 ms por clip.

El modelo tiene 3.849.090.048 parámetros reales según los pesos safetensors, se distribuye bajo licencia Apache 2.0 y fue entrenado mediante GRPO offline sobre un único H200 en 1541,5 segundos. Es relevante ahora por su carácter de demostración práctica de post-entrenamiento con RL (GRPO) aplicado a un dominio de nicho como es la generación de programas lingüísticos de lengua de signos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda de Ministral-3-3B-Instruct) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en BF16) |
| Idiomas soportados | no disponible (orientado a ingles y glosas ASL) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de aproximadamente 3.800 millones de parámetros. El ajuste se realizó mediante GRPO (Group Relative Policy Optimization) en modalidad offline, utilizando la herramienta White Circle Halo 1.3.0 (comando `halo launch grpo/offline`) sobre Hugging Face Jobs con una única GPU H200. El entrenamiento completo duró 1541,5 segundos.

El conjunto de datos de entrenamiento es iamaakar/asl-lingo-grpo-ministral3-3b-v1, un dataset específico para la tarea de traducción a glosas ASL y marcadores no manuales. El modelo produce salidas estructuradas con las etiquetas `<gloss>...</gloss>` y `<nmm>...</nmm>`, que constituyen el programa lingüístico intermedio consumido por el renderizador de la segunda etapa. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de RLHF/DPO más allá del uso de GRPO.

## Capacidades

- Generacion de texto en ingles con salida estructurada en formato de glosas ASL y marcadores no manuales.
- Traduccion de frases y conceptos a programas linguisticos ASL (`<gloss>` + `<nmm>`).
- Razonamiento de tipo planificacion linguistica orientado a un pipeline de dos etapas.
- Integracion como primer modulo de un sistema de sintesis de movimiento (avatar ASL).
- Capacidades generales heredadas de Ministral-3B-Instruct (generacion, razonamiento basico, codigo), aunque el ajuste esta especializado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento se centra en ingles y ASL.
- Capacidades especiales: etiquetas gloss y nmm para representacion intermedia de lengua de signos.

## Casos de uso

- Generacion de programas linguisticos ASL para avatares: el modelo convierte una frase en ingles en glosas y NMM que el renderizador ASLFlowPoseGenerator v2 transforma en movimiento articulado a 60 FPS en aproximadamente 16 ms por clip.
- Investigacion en traduccion automatica de lengua de signos: sirve como modulo de planificacion linguistica evaluable de forma aislada dentro de pipelines de sign-to-speech o speech-to-sign.
- Prototipado de asistentes de accesibilidad: permite generar secuencias de signos para subtitulacion o interpretacion automatica en entornos controlados.
- Experimentacion con GRPO offline: el checkpoint y su receta (Halo 1.3.0, 1x H200, 1541,5 s) sirven como referencia reproducible para ajustar modelos pequenos con RL.
- Benchmarking de post-entrenamiento en dominios de nicho: util para comparar tecnicas de RL sobre tareas estructuradas de salida con etiquetas.
- Educacion e investigacion en linguistica computacional: permite estudiar la representacion de glosas y marcadores no manuales como formalismo intermedio.
- Base para fine-tuning adicional en otras lenguas de signos: al estar bajo Apache 2.0, puede reajustarse para BSL, LSE u otras lenguas cambiando el dataset de glosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo de pesos (tamano del repo), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: H200 (usada en entrenamiento), A100, H100 para produccion; RTX 4090 y GPUs con 8-16 GB para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB en BF16 o 4-6 GB en cuantizacion (estimacion).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers.
- Latencia y throughput: no disponibles; el dato de 16 ms/clip corresponde al renderizador de la segunda etapa, no a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/ministral3-3b-asl-lingo-grpo-v2 | 3.849.090.048 | no disponible | Glosas ASL + NMM | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3.800M | no disponible | Instrucciones generales | no disponible en esta ficha | Hugging Face |
| Modelos de traduccion sign language (genericos) | variable | no disponible | Traduccion SL | variable | no disponible |

La comparativa con alternativas especificas de traduccion a glosas ASL no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: su salida esta disenada para el pipeline de dos etapas con ASLFlowPoseGenerator v2; fuera de ese contexto su utilidad es limitada.
- Riesgo de alucinacion en la generacion de glosas y NMM, especialmente con frases ambiguas o fuera de dominio.
- Sin datos publicados de benchmarks, evaluacion humana ni metricas de calidad de traduccion.
- Idiomas soportados no documentados; el entrenamiento se centra en ingles y ASL.
- Longitud de contexto no disponible; puede limitar conversaciones o frases largas.
- Sin informacion sobre sesgos; al derivar de un modelo general, puede heredar sesgos de Ministral-3B.
- El checkpoint se publico en el contexto de una competicion (halo-competition), lo que puede implicar un ajuste agresivo y poca validacion externa.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y seguridad en produccion no estan garantizadas por el autor.
- No se documentan procesos de moderacion ni filtros de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/ministral3-3b-asl-lingo-grpo-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-grpo-ministral3-3b-v1
- White Circle Halo (herramienta de post-entrenamiento): no disponible enlace directo
- Paper o blog del modelo: no disponible
