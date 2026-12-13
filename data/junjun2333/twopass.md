# Junjun2333/TwoPass

## Resumen

TwoPass es un modelo de predicción de vídeo condicionado por acciones, diseñado específicamente para manipulación robótica. Lo desarrolla un equipo académico (Liu, Ge, Feng, Wang, Meng, Liu, Wang y Zhu) y se presenta en el preprint arXiv 2611.25553. El modelo parte de Wan2.2-TI2V-5B, un modelo generativo de vídeo imagen-a-vídeo, y lo afina para que, dada una única imagen observada y la secuencia de acciones futuras del robot, prediga los fotogramas siguientes en tan solo cuatro llamadas de red (few-step).

La propuesta central es un esquema de dos pasadas (draft-guided): una primera pasada genera un borrador rápido y una segunda lo refina, lo que reduce drásticamente el coste de inferencia frente a los modelos de difusión de vídeo convencionales, que requieren decenas de pasos. Esto es relevante para robótica porque los world models deben ejecutarse en bucle cerrado y con baja latencia para ser útiles en planificación y control.

El repositorio incluye dos checkpoints independientes, uno entrenado sobre el dataset Bridge y otro sobre Language Table, cada uno de 20,2 GB en fp32. La licencia es Apache 2.0, heredada de Wan2.2, y el pipeline declarado es image-to-video. Es un modelo de investigación con cero descargas en el momento de la consulta, orientado a la comunidad de robótica y modelos del mundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo generativo de vídeo basado en Wan2.2-TI2V-5B (difusión transformer, según modelo base); esquema de dos pasadas con borrador guiado |
| Parámetros totales | 5B (heredados del modelo base Wan2.2-TI2V-5B); no se detalla recuento propio |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por imagen y secuencia de acciones, no por texto) |
| Tipos de cuantización | no disponible (checkpoints publicados en fp32) |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (.pt) con pesos completos en fp32 y paso de entrenamiento |

## Arquitectura y entrenamiento

TwoPass se construye sobre Wan2.2-TI2V-5B, un modelo imagen-a-vídeo de 5B parámetros. El afinamiento introduce condicionamiento por acciones: la entrada es un fotograma observado más la secuencia de acciones del robot, y la salida son los fotogramas futuros. La innovación clave es el esquema de dos pasadas con borrador guiado, que permite generar predicciones en tan solo cuatro llamadas de red (nfe=4), frente a los muchos pasos de muestreo típicos de los modelos de difusión. La primera pasada produce un borrador de baja fidelidad y la segunda lo refina, equilibrando coste computacional y calidad.

El entrenamiento se realizó sobre los datasets Bridge y Language Table, con checkpoints separados para cada uno. El dataset de referencia declarado en los tags es fangqi/IRASim. No se especifican en la información disponible el número de tokens o fotogramas de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos de vídeo). Tampoco se detalla la innovación de decodificación más allá del esquema few-step.

## Capacidades

- Predicción de vídeo imagen-a-vídeo condicionada por acciones de robot.
- Generación de fotogramas futuros a partir de un único fotograma observado y la secuencia de acciones.
- Inferencia few-step: predicción en tan solo cuatro llamadas de red.
- Modelado del mundo (world model) para manipulación robótica.
- Evaluación sobre los entornos Bridge y Language Table.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; su uso es como componente de planificación robótica.
- Capacidades multilingües: no aplicable.
- Capacidades especiales: esquema draft-guided de dos pasadas para reducir latencia.

## Casos de uso

- Planificación de manipulación robótica: el modelo predice los fotogramas resultantes de una secuencia de acciones, permitiendo evaluar trayectorias candidatas antes de ejecutarlas en el robot real, gracias a su bajo número de pasos de inferencia.
- Model-based reinforcement learning: se puede usar como world model para entrenar políticas en simulación, generando rollouts de vídeo condicionados por acciones sobre el dataset Bridge.
- Evaluación de políticas en bucle cerrado: al predecir el siguiente estado visual dada una acción, sirve para medir el éxito de una política sin necesidad de ejecución física.
- Aumento de datos para robótica: generar fotogramas sintéticos plausibles de manipulaciones para ampliar datasets de entrenamiento sobre Language Table.
- Investigación en world models: banco de pruebas para comparar esquemas few-step frente a difusión de muchos pasos en tareas de predicción de vídeo.
- Prototipado en laboratorio: con checkpoints de 20,2 GB en fp32, es viable en GPUs de centro de datos para experimentos académicos de predicción de vídeo robótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints son de 20,2 GB en fp32; en fp32 se requiere al menos ~20 GB solo para pesos, más memoria para activaciones y el modelo base Wan2.2-TI2V-5B, por lo que se recomienda 40 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs con 48 GB o más para fp32; con cuantización a fp16/bf16 podría reducirse el requisito, aunque no se documenta.
- Cabe en consumer GPU: no de forma holgada en fp32; posiblemente en RTX 4090 (24 GB) solo con cuantización no documentada.
- Opciones de despliegue: inferencia vía el código de GitHub (`twopass.evaluate`), con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el diseño few-step (4 llamadas de red) sugiere baja latencia relativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TwoPass | 5B (base) | imagen + acciones → vídeo | difusión two-pass few-step | Apache 2.0 | Hugging Face (2 checkpoints) |
| Wan2.2-TI2V-5B | 5B | imagen → vídeo | difusión imagen-a-vídeo | Apache 2.0 | Hugging Face |
| IRASim (dataset de referencia) | no disponible | interacción robótica | simulación / predicción | no disponible | dataset fangqi/IRASim |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y solo 2 likes; madurez y soporte limitados.
- Entrenado específicamente sobre Bridge y Language Table; la generalización a otros robots o entornos no está documentada.
- Checkpoints en fp32 de 20,2 GB, lo que encarece el despliegue y limita el uso en hardware de consumo.
- No se documentan sesgos, tasas de alucinación (en el sentido de predicciones visuales irreales) ni métricas de fidelidad.
- Requiere descargar además los pesos base Wan2.2-TI2V-5B, aumentando los requisitos de almacenamiento y memoria.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas de Wan2.2 y de los datasets de entrenamiento.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes conversacionales.
- La información sobre cuantización, latencia y benchmarks es inexistente, lo que dificulta evaluar su idoneidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Junjun2333/TwoPass
- Paper (arXiv): https://arxiv.org/abs/2611.25553
- Código (GitHub): https://github.com/PlantPotatoOnMoon/TwoPass
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Dataset de referencia: https://huggingface.co/datasets/fangqi/IRASim
