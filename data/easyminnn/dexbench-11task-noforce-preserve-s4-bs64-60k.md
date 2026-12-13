# easyminnn/dexbench-11task-noforce-preserve-s4-bs64-60k

## Resumen

`dexbench-11task-noforce-preserve-s4-bs64-60k` es un conjunto de pesos de política (policy weights) entrenados dentro del marco Cosmos, publicado por el usuario `easyminnn` en Hugging Face. Por el nombre y la ruta de entrenamiento (`cosmos3-tactile-wam/dexbench/dexbench_11task_noforce_preserve_s4_bs64_60k`) se trata de un modelo orientado a tareas de manipulación robótica con entrada táctil, entrenado sobre el conjunto de tareas DexBench (11 tareas). No es un modelo de lenguaje conversacional.

Los pesos publicados corresponden únicamente a la EMA final de la política en el paso `iter_000060000`, en formato bf16 y torch DCP, sin estado del optimizador. El repositorio ocupa 30,4 GB, lo que sugiere una red de tamaño considerable, aunque no se especifican parámetros ni arquitectura en la información disponible.

La relevancia es acotada: se trata de un artefacto de experimento reproducible (código fijado a un commit concreto de `cosmos-framework`), útil para quien quiera replicar o evaluar políticas de manipulación táctil sobre DexBench, no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica táctil dentro del marco Cosmos; sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (distributed checkpoint), bf16, EMA final en `iter_000060000/model` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos indican que el entrenamiento se realizó con el framework `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), en el espacio de trabajo `cosmos-framework-dexbench-20261211`. La ruta del run (`cosmos3-tactile-wam`) apunta a un modelo de política para manipulación con señal táctil («tactile world-action model» o similar), aunque esto es una inferencia a partir del nombre y no un dato confirmado.

El identificador del run incluye los sufijos `noforce`, `preserve`, `s4` y `bs64`, que probablemente corresponden a variantes de configuración (ausencia de término de fuerza, preservación de algo en el objetivo, tamaño de secuencia 4 y batch size 64), junto con `60k` iteraciones de entrenamiento. No se detalla el número de tokens ni la composición del dataset; solo se sabe que se usaron 11 tareas de DexBench. Los pesos publicados son la EMA final, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint. Los ficheros de configuración (`config.yaml`) y de lanzamiento (`launch_info.yaml`) se referencian pero no se incluyen en el texto de la model card.

## Capacidades

- Ejecución de políticas de control para tareas de manipulación robótica sobre el conjunto DexBench (11 tareas).
- Procesamiento de entrada táctil, según se deduce de la ruta `cosmos3-tactile-wam`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingües: no aplicable / no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Replicación de experimentos en DexBench: cargar los pesos EMA con el commit exacto de `cosmos-framework` indicado para reproducir los resultados del run de 60k iteraciones.
- Evaluación comparativa de políticas táctiles: servir como referencia «noforce» frente a variantes con término de fuerza en el objetivo de entrenamiento.
- Investigación en manipulación con señal táctil: analizar el comportamiento de la política en las 11 tareas de DexBench en entornos simulados.
- Punto de partida para ajuste fino: aunque no incluye estado del optimizador, los pesos EMA pueden usarse como inicialización para nuevos entrenamientos.
- Auditoría de reproducibilidad: el repositorio fija código, configuración y pesos, lo que permite trazar exactamente cómo se generó el modelo.
- Docencia e investigación académica: ejemplo de pipeline de entrenamiento de políticas robóticas dentro de un framework unificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 30,4 GB en bf16, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible; por el tamaño, previsiblemente GPU de centro de datos (A100 80 GB, H100) para carga completa en bf16.
- ¿Cabe en GPU de consumo? No confirmado; 30,4 GB excede la VRAM de la mayoría de GPU de consumo (RTX 4090 tiene 24 GB), salvo con cuantización o sharding, que no se documenta.
- Opciones de despliegue: no disponible; los pesos están en torch DCP y requieren el código de `cosmos-framework` para cargarse.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de manipulación táctil sobre DexBench) ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- La licencia no está especificada; no se puede asumir uso comercial sin consultar al autor.
- Solo se publican pesos EMA finales, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente.
- El modelo depende de un commit concreto de un repositorio de código (`jiminlx/cosmos-framework`, rama `alin-dev`); cambios posteriores pueden romper la compatibilidad de carga.
- No hay información sobre sesgos, alucinación o robustez; al ser una política robótica, los fallos se manifiestan como comportamientos incorrectos en el control, no como texto.
- El rendimiento está acotado al dominio DexBench (11 tareas); no hay evidencia de generalización fuera de él.
- El repositorio no incluye `config.yaml` ni `launch_info.yaml` en la model card, aunque se referencian; verificar su presencia antes de intentar reproducir.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-noforce-preserve-s4-bs64-60k
- Código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Paper, blog, demo: no disponible
