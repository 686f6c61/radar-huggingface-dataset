# JoshMe1/zils-lite-r30g

## Resumen
zils-lite-r30g es un modelo de lenguaje de tipo base finetuneado por JoshMe1 a partir de zils-ai/z3-lite-weekly (checkpoint semanal correspondiente a la semana 2026-w53). El modelo cuenta con 852.985.920 parametros en pesos completos y se distribuye en formato safetensors con licencia apache-2.0.

Por el etiquetado de la model card (r30g_midkl_seed3007_768_lr64_step768_w092) se trata de un ajuste de tipo fine-tuning con un esquema de hiperparametros concreto (midkl, seed 3007, lr 64, step 768), perteneciente a la familia "zils"/"d3-lite". Tanto la arquitectura como los idiomas o el pipeline no estan documentados en la informacion disponible.

El modelo es relevante dentro del ecosistema de la familia zils como una variante experimental derivada de un checkpoint base semanal, aunque no se dispone de datos publicados sobre rendimiento, capacidades o resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo. Los metadatos del Hub indican 852.985.920 parametros en los pesos completos y un repositorio de 1,7 GB, consistentes con pesos en precision de 16 bits (bf16/fp16). El modelo es un fine-tuning del checkpoint base zils-ai/z3-lite-weekly (versión semanal 2026-w53).

El nombre del checkpoint (r30g_midkl_seed3007_768_lr64_step768_w092) sugiere un ajuste con hiperparametros de entrenamiento concretos (una estrategia tipo midkl, semilla 3007, lr 64, 768 pasos y un peso 0.92), pero no se documenta la composicion del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas.

## Capacidades
- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no confirmada en la informacion disponible.
- Razonamiento, codigo y matematicas: no documentadas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Experimentacion con la familia zils: el modelo puede utilizarse como punto de partida para comparar el efecto de distintos fine-tunings sobre el checkpoint base z3-lite-weekly en un entorno de investigación controlado.
- Evaluacion comparativa de checkpoints semanales: permite analizar la deriva de comportamiento entre versiones de la familia z3-lite-weekly usando el mismo esquema de hiperparametros.
- Prototipado en local: con un tamano de 852,98 millones de parametros, cabe con holgura en GPUs consumer para pruebas de inferencia y validacion de pipelines.
- Investigacion sobre recetas de ajuste: el nombre del checkpoint documenta una receta concreta (midkl, semilla, learning rate, pasos y peso), lo que facilita reproducir y estudiar el efecto de esos hiperparametros.
- Base para fine-tuning posterior: al distribuirse en safetensors y con licencia apache-2.0, puede servir como punto de partida para ajustes especificos de dominio.
- Benchmarking interno: permite medir el impacto del fine-tuning frente al modelo base zils-ai/z3-lite-weekly en tareas de evaluacion propias del usuario.

Nota: estos casos son propuestas razonables basadas en el tamano y la licencia; la adecuacion concreta depende de capacidades no documentadas en la informacion disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (852,98 millones de parametros) se estima aproximadamente 1,7 GB en fp16/bf16 y alrededor de 0,9 GB en cuantizacion de 8 bits, aunque estas cifras son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: por su tamano, es presumible que funcione en GPUs consumer con al menos 4 GB de VRAM, aunque no se proporciona confirmacion.
- Opciones de despliegue: no disponible; los pesos safetensors requieren un runtime compatible con Transformers u otro motor que los cargue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-r30g (este) | 852.985.920 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| zils-ai/z3-lite-weekly | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables con datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo practicamente sin adopcion publica: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni estabilidad.
- Caso de uso declarado como investigacion o desarrollo: la model card publicada es una plantilla minima que no aporta informacion sobre uso previsto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponibles (idiomas no informados).
- Licencia apache-2.0: permite uso comercial con atribucion, pero al tratarse de un fine-tuning de zils-ai/z3-lite-weekly conviene verificar que el modelo base tenga una licencia compatible.
- Caveat para produccion: al ser un checkpoint semanal con nombre de receta tecnica, es probable que se trate de una version experimental; no deberia desplegarse en produccion sin evaluaciones propias.

## Enlaces
- Hugging Face: https://huggingface.co/JoshMe1/zils-lite-r30g
- Modelo base: https://huggingface.co/zils-ai/z3-lite-weekly
