# MoMarzouk/FaseehLM-600M-Checkpoints

## Resumen

FaseehLM-600M-Checkpoints es un repositorio de puntos de control intermedios del experimento de entrenamiento `faseehlm_600m_v1`, un modelo de lenguaje de aproximadamente 600 millones de parametros desarrollado por Mohamed Elsayed Ahmed Ahmed Marzouk (Faseeh AI Research Lab). El repositorio no contiene un modelo final entrenado, sino una coleccion de checkpoints que documentan el progreso del entrenamiento.

En el momento de la ultima actualizacion (25 de diciembre de 2026) el entrenamiento se encontraba en el paso 5.685 de 76.294 (un 7,45 % del total), con 2,977 mil millones de tokens procesados de un objetivo de 40 mil millones y una mejor perdida de validacion de 3,5795. El repositorio ocupa 263,1 GB, lo que indica que se almacenan numerosos checkpoints completos en precision alta.

Su relevancia es limitada fuera del propio laboratorio: no hay datos publicados sobre arquitectura, benchmarks ni capacidades, la licencia es estrictamente no comercial y el modelo esta muy lejos de completar su entrenamiento. Resulta de interes unicamente para quien quiera seguir el proceso de entrenamiento o reanudarlo desde uno de los checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | ~600M (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (solo uso no comercial) |
| Formato de pesos | no disponible (checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo (familia, atencion, normalizacion, tokenizador ni configuracion de capas). Lo unico documentado es el estado del entrenamiento: experimento `faseehlm_600m_v1`, paso actual 5.685 de 76.294 (7,45 %), 2,977B tokens vistos de un objetivo de 40B y mejor perdida de validacion de 3,5795.

No se indica la composicion del dataset, si hubo fases de ajuste fino supervisado, RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio se presenta explicitamente como una coleccion de checkpoints, no como un modelo listo para inferencia.

## Capacidades

- Generacion de texto: no verificable; el modelo esta al 7,45 % del entrenamiento previsto y no hay evaluaciones publicadas.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Seguimiento de curvas de entrenamiento: cargar checkpoints sucesivos para estudiar la evolucion de la perdida de validacion (3,5795 en el paso 5.685) y diagnosticar inestabilidades durante el preentrenamiento.
- Reanudacion de entrenamiento en investigacion academica: partir de un checkpoint intermedio para continuar el entrenamiento hasta los 40B de tokens previstos, siempre en un entorno no comercial.
- Investigacion sobre dinamica de aprendizaje en modelos de ~600M: analizar como emergen habilidades a lo largo de los pasos registrados, con la limitacion de que no hay benchmarks publicados.
- Experimentos de ajuste fino comparativo: usar distintos checkpoints como punto de partida y medir el efecto del paso de entrenamiento sobre tareas posteriores, en contexto de investigacion.
- Estudio de requisitos de almacenamiento y gestion de checkpoints: el repositorio de 263,1 GB sirve como caso practico de politicas de retencion y versionado de checkpoints.
- Docencia sobre pipelines de preentrenamiento: ilustrar el ciclo completo de registro de metricas (paso, tokens vistos, perdida de validacion) en un proyecto de LM a escala pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la mejor perdida de validacion de 3,5795 en el paso 5.685, que no es directamente comparable con metricas estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~600M en fp16 serian aproximadamente 1,2 GB de pesos (mas KV cache y overhead); en cuantizacion de 4 bits, del orden de 0,4 GB. Son estimaciones basadas solo en el numero de parametros, no en datos del autor.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM para fp16; no hay recomendaciones oficiales.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 4-8 GB o mas, aunque no esta verificado.
- Opciones de despliegue: no disponible; no se publican pesos en formato GGUF, safetensors de inferencia ni plantillas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Nota: el almacenamiento necesario para el repositorio completo es de 263,1 GB, lo que condiciona cualquier descarga o replicacion local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| FaseehLM-600M-Checkpoints | ~600M | no disponible | CC BY-NC-SA 4.0 | Checkpoints intermedios | Sin benchmarks |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Modelo final en HF | Con benchmarks |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | Modelo final en HF | Con benchmarks |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | Modelo final en HF | Con benchmarks |

La comparativa es solo orientativa: no hay datos publicados del modelo mas alla del nombre del experimento. Las cifras de los modelos de referencia no proceden de la informacion proporcionada en esta ficha y deberian verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo incompleto: solo se ha completado el 7,45 % del entrenamiento (5.685 de 76.294 pasos) y se han visto 2.977B tokens de 40B; la calidad de generacion no es representativa de un modelo terminado.
- Sin informacion arquitectonica ni de tokenizador: la model card no especifica arquitectura, contexto, idiomas ni formato de pesos, lo que impide evaluar su compatibilidad con stacks de inferencia.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe expresamente el uso comercial, la monetizacion, el despliegue en SaaS/API y el entrenamiento de modelos comerciales sin permiso previo por escrito del autor.
- Sin benchmarks ni evaluaciones: no hay datos publicados de capacidades, seguridad o sesgos.
- Riesgo de alucinacion: no evaluable; un modelo con 3,5795 de perdida de validacion y menos del 10 % del entrenamiento previsto tiene alta probabilidad de generar texto incoherente.
- Idiomas: no declarados; no se puede asumir soporte de castellano ni de otros idiomas concretos.
- Tamano del repositorio: 263,1 GB, lo que supone una carga alta en almacenamiento y ancho de banda (por ejemplo, descarga completa via Git LFS).
- Sin soporte garantizado: no se documentan plantillas de chat, prompts recomendados ni mantenimiento futuro del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MoMarzouk/FaseehLM-600M-Checkpoints
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Paper, blog y demo: no disponibles en la informacion proporcionada.
