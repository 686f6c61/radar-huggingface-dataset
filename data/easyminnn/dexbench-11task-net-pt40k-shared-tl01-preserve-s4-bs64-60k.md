# easyminnn/dexbench-11task-net-pt40k-shared-tl01-preserve-s4-bs64-60k

## Resumen

El repositorio `easyminnn/dexbench-11task-net-pt40k-shared-tl01-preserve-s4-bs64-60k` contiene los pesos finales (EMA, iteración 60000) de una política entrenada en el marco Cosmos para el benchmark DexBench en un entorno de once tareas con entrada táctil. El identificador del repositorio y la ruta de checkpoint (`cosmos3-tactile-wam/dexbench/dexbench_11task_net_pt40k_shared_tl01_preserve_s4_bs64_60k`) apuntan a un modelo de acción tipo "world-action model" (WAM) con entrada táctil, no a un modelo de lenguaje conversacional.

Los pesos se publican en formato bf16 mediante torch DCP (`iter_000060000/model`) y corresponden exclusivamente a la política final con EMA, sin estado del optimizador. El tamaño del repositorio, 30,4 GB, es coherente con una política de varios miles de millones de parámetros en bf16, aunque la model card no desglosa el conteo exacto.

Su relevancia actual es limitada fuera del contexto de investigación del autor: el repo tiene 0 descargas y 0 likes, no incluye pipeline declarado, licencia ni idiomas, y la documentación se limita a la información de entrenamiento del checkpoint. Debe tratarse como un artefacto experimental de investigación reproducible a partir del código del framework, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política Cosmos para DexBench (WAM con entrada táctil); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP, bf16 (`iter_000060000/model`, solo EMA de la política) |

## Arquitectura y entrenamiento

La model card indica que se trata de pesos EMA finales de una política entrenada para el benchmark DexBench con once tareas, con un prefijo que sugiere inicialización desde un modelo `net` de 40k pasos (`pt40k`) y entrenamiento compartido con `tl01`, `preserve` y `s4` como variantes de configuración. El tamaño de lote de entrenamiento inferido del nombre es 64 (`bs64`) y el total de iteraciones 60k, con checkpoint final en `iter_000060000` escrito por `FinalEMAWeights`.

No se especifican en la documentación disponible el número de tokens o pasos de entorno, la composición del dataset, el uso de RL o supervised fine-tuning, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El entrenamiento es reproducible a partir del código de `github.com/jiminlx/cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`) y de los ficheros `config.yaml` y `launch_info.yaml` incluidos en el repo, pero esos detalles no se han volcado en la model card.

## Capacidades

- Política de acción para entornos robóticos del benchmark DexBench, orientada a tareas de manipulación con señal táctil.
- Entrada multimodal con señal táctil (según el identificador `tactile-wam`); el model card no detalla las modalidades exactas ni sus dimensiones.
- Salida de acciones motrices para once tareas del benchmark; no hay descripción de espacio de acción en la documentación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documenta soporte de agentes, multi-step reasoning, modo pensamiento, audio ni capacidades multilingües.
- Pesos finales EMA de la política en bf16 listos para evaluar con el framework Cosmos.

## Casos de uso

- Evaluación reproducible en DexBench: cargar `iter_000060000/model` con el marco Cosmos en el commit indicado y reproducir la métrica de éxito del entrenamiento en las once tareas.
- Investigación en políticas con entrada táctil: usar los pesos como punto de partida para estudiar ablaciones sobre la componente táctil (`tactile-wam`) frente a variantes sin tacto.
- Baseline en experimentos de manipulación: comparar nuevas arquitecturas o esquemas de entrenamiento contra el checkpoint `pt40k-shared-tl01-preserve-s4-bs64-60k` en el mismo entorno.
- Fine-tuning posterior de políticas: al ser pesos bf16 de solo política (sin optimizador), sirven como inicialización ligera para continuar entrenamiento en tareas específicas de manipulación.
- Análisis de pesos EMA: estudiar el efecto de la media móvil exponencial sobre las capacidades finales frente a checkpoints intermedios no publicados.
- Referencia para ingeniería de simulación: verificar la integración entre el framework de entorno y el framework de entrenamiento usando un checkpoint final con hiperparámetros conocidos de nombre (`bs64`, 60k iteración).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de acierto, latencia ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada; el repo ocupa 30,4 GB en bf16, lo que implica al menos un orden de magnitud similar de VRAM si la política completa se carga en GPU sin cuantización.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, se requiere una GPU con suficiente memoria para 30,4 GB de pesos bf16 (por ejemplo, A100/H100 de 80 GB o RTX 4090 con offloading si el framework lo permite).
- Compatibilidad con consumer GPU: no confirmada; 30,4 GB excede la VRAM de una RTX 4090 (24 GB), por lo que no cabe sin cuantización u offloading.
- Opciones de despliegue: carga directa con el marco Cosmos de `github.com/jiminlx/cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han documentado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso de uso comercial.
- Repositorio experimental con 0 descargas y 0 likes; no hay garantía de mantenimiento ni de que los pesos coincidan con una métrica validada.
- La caratura del checkpoint está vinculada a un commit y una rama concretos (`alin-dev`), lo que introduce riesgo de incompatibilidad con versiones posteriores del framework.
- No se documentan sesgos, idiomas ni alcance de contexto; no debe usarse como modelo de lenguaje general.
- Solo se publican pesos EMA finales sin optimizador, por lo que no se puede reanudar entrenamiento exactamente desde el mismo estado.
- No hay pipeline declarado ni demo; el uso requiere reconstruir el entorno de ejecución a partir de `config.yaml` y `launch_info.yaml`.
- El nombre del repo y la ruta de origen contienen identificadores internos (`jimin`, `NAVER DDN`) que no forman parte de una API pública estable.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-shared-tl01-preserve-s4-bs64-60k
- Código del framework (commit fijado): https://github.com/jiminlx/cosmos-framework/tree/b903e790b5e76ecc11e06003b60994137860e930
- Rama de trabajo: https://github.com/jiminlx/cosmos-framework/tree/alin-dev
- Ficheros de configuración en el repo: `config.yaml` y `launch_info.yaml` (incluidos en el propio repositorio de Hugging Face)
