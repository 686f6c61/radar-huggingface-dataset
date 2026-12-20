# JunjieMeng/MoE-MOPD-Qwen3-30B-A3B

## Resumen

MoE-MOPD-Qwen3-30B-A3B es una coleccion de checkpoints de ajuste fino mediante aprendizaje por refuerzo (RLVR con GSPO) sobre el modelo base Qwen3-30B-A3B, un transformer de mezcla de expertos (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario JunjieMeng en Hugging Face como parte del proyecto MoE-MOPD, cuyo objetivo es especializar dominios concretos (busqueda, seguimiento de instrucciones, matematicas y generacion de codigo) mediante tecnicas de RL con verificacion programatica.

El repositorio no contiene un unico modelo, sino varios especialistas por dominio almacenados en subcarpetas (`experts/<dominio>/checkpoint-<paso>/`), con cinco pasos planificados (50, 100, 150, 200 y 250) por dominio. La relevancia actual reside en que permite estudiar el efecto del RL por dominio sobre un MoE grande, incluyendo contrastes de deriva de longitud y colapso, y reutilizar cada especialista de forma independiente con Transformers.

El repo ocupa 61,1 GB en safetensors, con pesos en BF16 para el especialista de busqueda y FP32 para los de seguimiento de instrucciones, matematicas y codigo. El modelo no tiene descargas ni apenas traccion (1 like), y la model card indica que la subida sigue en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base Qwen3-30B-A3B |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) aproximadamente |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16 y FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards de hasta 5.000.000.000 bytes de payload) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B, un transformer MoE con 30B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Sobre esta base se aplica RLVR (aprendizaje por refuerzo con recompensas verificables) mediante el algoritmo GSPO, en el marco del proyecto MoE-MOPD. Cada dominio se entrena por separado y se guardan checkpoints en los pasos 50, 100, 150, 200 y 250.

La model card menciona contrastes especificos: `search@250` como contraste de deriva de longitud, `math@250` como contraste de colapso sin IcePop, y especialistas de busqueda (`search@100`), seguimiento de instrucciones (`if@250`), matematicas (`math@100`) y codigo (`code@250`). Los pesos se reempaquetan en shards safetensors agrupando tensores completos hasta 5.000.000.000 bytes de payload, preservando nombres, formas, dtypes y bytes originales, con verificacion SHA-256 por tensor antes de la subida. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO o RLHF adicional.

## Capacidades

- Generacion de texto en dominios especializados: busqueda, seguimiento de instrucciones, matematicas y codigo.
- Razonamiento y resolucion de problemas verificables mediante RLVR.
- Generacion de codigo (especialista `code`).
- Seguimiento de instrucciones (especialista `if`).
- Busqueda y recuperacion de informacion (especialista `search`).
- Razonamiento matematico (especialista `math`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Especialista de busqueda en pipelines RAG: usar `experts/search/checkpoint-100` para generar consultas y respuestas sobre documentos recuperados, aprovechando el ajuste RL especifico de dominio.
- Generacion de codigo asistida: integrar `experts/code/checkpoint-250` en un asistente de programacion o en un pipeline de CI/CD para sugerir parches y tests, con pesos en FP32 para maxima fidelidad numerica.
- Seguimiento de instrucciones en produccion: desplegar `experts/if/checkpoint-250` como modelo de chat o asistente que respeta formatos y restricciones de salida.
- Tutoria y resolucion de problemas matematicos: usar `experts/math/checkpoint-100` para generar soluciones paso a paso verificables.
- Investigacion en RL para MoE: comparar checkpoints en los pasos 50-250 para estudiar deriva de longitud y colapso, usando los contrastes documentados (`search@250`, `math@250`).
- Evaluacion de tecnicas de especializacion: reutilizar los especialistas como linea base frente a modelos generalistas en tareas de dominio acotado.
- Fine-tuning posterior: partir de un especialista ya ajustado por RL como punto de arranque para tareas mas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 30B parametros totales y 3B activos, en BF16 el modelo completo ronda los 60 GB, y en FP32 alrededor de 120 GB.
- GPU recomendadas: no disponible en la informacion; por tamano, se requeririan GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU para cargar el modelo completo en BF16/FP32.
- Cabe en consumer GPU: no de forma directa con los pesos almacenados; seria necesario cuantizar, y no se documentan cuantizaciones.
- Opciones de despliegue: Transformers reciente con soporte Qwen3 MoE y Accelerate (`device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoE-MOPD-Qwen3-30B-A3B | 30B / ~3B | no disponible | Apache 2.0 | Hugging Face (repo JunjieMeng) |
| Qwen3-30B-A3B (base) | 30B / ~3B | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de 30B MoE | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoria no esta documentada en la informacion proporcionada; el unico punto de referencia claro es su modelo base Qwen3-30B-A3B, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al derivar de Qwen3-30B-A3B hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; los especialistas de dominio pueden sobreajustarse y degradar el rendimiento fuera de su dominio.
- Limitaciones de contexto o idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B.
- Caveats para produccion: la subida esta en curso ("Upload in progress"), el repo no tiene descargas y solo 1 like, por lo que no hay validacion comunitaria; los pesos en FP32 duplican el requisito de memoria; cada checkpoint es un modelo independiente y no una mezcla; no se documentan cuantizaciones ni benchmarks.
- Los contrastes documentados (`search@250` con deriva de longitud, `math@250` con colapso sin IcePop) sugieren inestabilidad en pasos avanzados de RL, por lo que conviene validar el checkpoint elegido antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B
- Repositorio del proyecto MoE-MOPD: https://github.com/junjie-meng/MoE-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Manifest de checkpoints: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B/blob/main/manifest.json
