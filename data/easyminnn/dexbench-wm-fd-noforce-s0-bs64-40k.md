# easyminnn/dexbench-wm-fd-noforce-s0-bs64-40k

## Resumen

`dexbench-wm-fd-noforce-s0-bs64-40k` es un checkpoint de pesos finales (EMA, iteración 40 000) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura de la model card (referencia a `cosmos3-tactile-wam` y `cosmos-framework-world-model`), se trata de un modelo del mundo (world model) del framework Cosmos aplicado al benchmark DexBench, con variante "tactile" y una configuración de entrenamiento sin "force" (`noforce`) y batch size 64 durante 40 000 iteraciones.

El artefacto subido contiene únicamente los pesos de política en formato bff16 y estructura torch DCP (`iter_000040000/model`), sin estado del optimizador, lo que implica que está pensado para inferencia o continuación de evaluación, no para reanudar el entrenamiento. El repositorio ocupa 30,4 GB, un tamaño coherente con un modelo grande en precisión bfloat16. La información pública es muy escasa: no hay model card detallada, ni pipeline declarado, ni licencia, ni idiomas, ni descargas.

Su relevancia es limitada fuera del contexto del proyecto que lo genera: se trata de un experimento concreto de un laboratorio (ruta de origen interna en NAVER DDN) más que de un modelo de propósito general. Para desarrolladores externos, su interés radica en estudiar world models táctiles o reproducir la configuración de entrenamiento, dependiendo de la disponibilidad del código de Cosmos Framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model basado en Cosmos Framework; arquitectura concreta no disponible (referencia interna: `cosmos3-tactile-wam`) |
| Parametros totales | No disponible (repo de 30,4 GB en bf16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch distributed checkpoint (torch DCP) en bf16; ruta `iter_000040000/model` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, pero la nomenclatura indica que se trata de un world model construido sobre `cosmos-framework` (commit `4bf6916fb8c502aa95dc8bbd86af8e4234049661`). El sufijo `tactile-wam` sugiere la incorporación de modalidad táctil dentro de un modelo más amplio (World-Action Model). El modelo se entrenó con la configuración `dexbench-wm-fd-noforce-s0-bs64-40k`, que codifica: benchmark DexBench, variante `fd`, sin señales de fuerza, semilla 0, batch size 64 y 40 000 iteraciones.

El checkpoint subido corresponde a los pesos finales de un modelo EMA (`FinalEMAWeights`), es decir, el promedio exponencial de los pesos de la política, y no incluye estado del optimizador. No se documentan datos de entrenamiento (número de tokens, composición, uso de RLHF o DPO), ni innovaciones técnicas concretas, ni detalles de la pérdida o del procedimiento de ablación respecto a variantes "con fuerza" del mismo experimento. Los ficheros proporcionados en el repo (`config.yaml`, `launch_info.yaml`) permitirían reconstruir la configuración exacta de entrenamiento.

## Capacidades

- Inferencia de política o world model en el dominio de manipulación robótica (por el contexto DexBench y la referencia a táctil).
- Capacidad esperada de predicción o modelado del entorno para planificación, aunque no se documenta explícitamente.
- No consta soporte de generación de texto, código ni razonamiento simbólico.
- No consta soporte de tool calling ni de agentes.
- No consta soporte multilingüe ni capacidades de visión o audio documentadas.
- Al ser pesos de política EMA, el uso esperado es inferencia y evaluación, no entrenamiento adicional.

## Casos de uso

- Evaluación de modelos del mundo táctiles: el checkpoint permite reproducir las métricas de la iteración 40 000 del experimento `dexbench-wm-fd-noforce-s0-bs64-40k` y compararlo con variantes "con fuerza" del mismo setup.
- Análisis de política robótica en simulación: cargando los pesos en el entorno de DexBench con el Cosmos Framework se puede ejecutar la política para estudiar su comportamiento en tareas de manipulación.
- Ablación de la señal de fuerza: como variante `noforce`, sirve para medir el impacto de retirar información de fuerza en el rendimiento de la política frente a configuraciones que sí la usan.
- Baseline de referencia para experimentos propios: su condición de semilla 0 con batch 64 facilita la comparación con nuevos checkpoints entrenados bajo el mismo pipeline (mismo commit de framework).
- Estudio de promedios EMA: al ser pesos EMA finales, es adecuado para evaluar estabilidad de la política sin necesidad de hacer media de checkpoints intermedios.
- Extensión cualitativa en proyectos de robótica: sirve como punto de partida para experimentos de investigación sobre world-action models táctiles, siempre que se disponga del código y del entorno de simulación correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma exacta; el repo de 30,4 GB en bf16 implica huella mínima de ~30 GB al cargar pesos completos, más memoria de activaciones.
- GPU recomendadas: no documentadas; por tamaño, una A100 40/80 GB, H100 o similares serían necesarias para cargar los pesos completos en bf16, sin descartar que la arquitectura pueda requerir más memoria por activaciones.
- Consumer GPU: no cabe en GPUs de consumo estándar (RTX 4090 tiene 24 GB) sin cuantización o sharding; no se documenta ningún formato cuantizado disponible.
- Despliegue: no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no es un LM estándar previsiblemente); el autor indica carga en Cosmos Framework mediante torch DCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No están documentadas alternativas comparables en la información proporcionada. Se trata de un checkpoint de investigación específico de un experimento interno (Cosmos Framework / DexBench) sin model card pública ni métricas que permitan compararlo con modelos de world modeling generales como aplicaciones tipo Genie, Cosmos-Transfer u otros.

## Limitaciones y advertencias

- Sin licencia declarada: el uso comercial o la redistribución no están autorizados de forma explícita, por lo que no debe asumirse su uso en producción sin consultar al autor.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni evidencia de que los pesos carguen correctamente fuera del entorno original.
- El checkpoint es solo pesos EMA en torch DCP: no contiene estado del optimizador, ni tokenizer, ni configuración de inferencia dentro del propio repo más allá de `config.yaml` y `launch_info.yaml`.
- Dependencia de un commit concreto de `cosmos-framework`: cualquier cambio posterior de la API puede impedir la carga directa.
- No hay documentación de sesgos, alucinación ni limitaciones de idioma; en su dominio de aplicación, el riesgo de fallos en simulación o manipulación no está caracterizado.
- El nombre del experimento sugiere una ablación (`noforce`): no es el modelo de mejor rendimiento previsiblemente, sino una variante de estudio.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-wm-fd-noforce-s0-bs64-40k
- Cosmos Framework: https://github.com/jiminlx/cosmos-framework (commit citado: `4bf6916fb8c502aa95dc8bbd86af8e4234049661`)
