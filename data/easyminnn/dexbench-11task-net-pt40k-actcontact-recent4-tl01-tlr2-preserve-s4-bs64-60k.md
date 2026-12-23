# easyminnn/dexbench-11task-net-pt40k-actcontact-recent4-tl01-tlr2-preserve-s4-bs64-60k

## Resumen

`easyminnn/dexbench-11task-net-pt40k-actcontact-recent4-tl01-tlr2-preserve-s4-bs64-60k` es un checkpoint de pesos de política (policy weights) entrenado dentro del proyecto Cosmos Framework, publicado en Hugging Face por el usuario `easyminnn`. Se corresponde con la iteración final (iteración 60.000) de un experimento de entrenamiento sobre el conjunto de tareas `dexbench-11task`, con una configuración identificada en el nombre del repositorio como `net-pt40k-actcontact-recent4-tl01-tlr2-preserve-s4-bs64-60k`. El modelo se enmarca en el ámbito de políticas de manipulación robótica (se deduce del identificador `actcontact`, del nombre del proyecto `cosmos3-tactile-wam` y de la ruta de checkpoints), aunque la model card no describe explícitamente la tarea.

El repositorio contiene únicamente los pesos EMA finales de la política en formato `bf16` y `torch DCP` (Distributed Checkpoint), sin estado del optimizador. El tamaño del repositorio es de 32,0 GB, lo que indica un modelo de gran tamaño o un ensemble de pesos, aunque no se especifica el número de parámetros. No se proporciona información sobre arquitectura, longitud de contexto, idiomas, licencia ni benchmarks. Es relevante como artefacto reproducible de un experimento de entrenamiento concreto, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16 |
| Tamano del repositorio | 32,0 GB |
| Iteracion del checkpoint | 60.000 (EMA final) |
| Estado del optimizador incluido | no |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red. El identificador del experimento (`cosmos3-tactile-wam`) y la ruta del run (`cosmos3-tactile-wam/dexbench/dexbench_11task_...`) sugieren que se trata de una política entrenada en el marco Cosmos Framework, posiblemente orientada a manipulación robótica con señales táctiles (`tactile-wam`), pero no hay confirmación explícita en la información disponible.

El entrenamiento se realizó con la configuración `config.yaml` y el comando de lanzamiento `launch_info.yaml`, ambos citados en la model card pero no incluidos en la información proporcionada. El nombre del experimento indica un batch size de 64 (`bs64`), 60.000 iteraciones (`60k`), y varias opciones de configuración cuyo significado exacto no se detalla (`pt40k`, `actcontact`, `recent4`, `tl01`, `tlr2`, `preserve`, `s4`). Los pesos publicados son los EMA finales generados por el componente `FinalEMAWeights`, sin estado del optimizador. No se indica el número de tokens ni la composición del dataset.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- El identificador del experimento sugiere que el modelo actúa como política para tareas de manipulación en el entorno `dexbench-11task`, pero esta capacidad no está confirmada en la model card.
- No se documenta modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos de robótica: el checkpoint permite retomar la evaluación de la política entrenada en el marco Cosmos Framework con la configuración exacta del run, siempre que se disponga del código en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`).
- Evaluación comparativa de configuraciones de entrenamiento: el nombre del experimento codifica hiperparámetros (`bs64`, `60k`, `tl01`, `tlr2`, `preserve`, `s4`) que permiten comparar esta política frente a otros checkpoints del mismo proyecto.
- Investigación en políticas táctiles para manipulación: si se confirma la naturaleza `tactile-wam` del modelo, podría emplearse en experimentos de control robótico con retroalimentación táctil en tareas del benchmark `dexbench-11task`.
- Punto de partida para fine-tuning: al publicarse solo los pesos EMA en bf16, el checkpoint puede servir como inicialización para nuevos experimentos de ajuste dentro del mismo framework.
- Auditoría de artefactos de entrenamiento: el repositorio documenta la ruta del run original en NAVER DDN y el commit exacto del código, lo que facilita la trazabilidad en entornos de investigación reproducibles.
- Integración en pipelines internos de investigación: el formato `torch DCP` es compatible con el ecosistema de entrenamiento distribuido de PyTorch, por lo que puede cargarse en infraestructura con GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, lo que sugiere que la carga completa de los pesos requiere al menos ese orden de magnitud de memoria, aunque no se especifica si el checkpoint incluye pesos redundantes o ensembles.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que requiera GPUs de centro de datos (A100, H100) o varias GPUs consumer de gama alta, pero no hay confirmación.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible. El formato `torch DCP` no es directamente compatible con vLLM, llama.cpp u Ollama; requeriría conversión o carga mediante PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y la naturaleza del artefacto (checkpoint de política de un experimento concreto) dificulta una comparación con modelos de propósito general.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un modelo entrenado sobre un dataset específico de robótica, es probable que herede sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el comportamiento del modelo en entornos fuera de distribución.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede asumir uso comercial permitido. Es necesario contactar con el autor antes de cualquier uso en producción.
- El checkpoint contiene únicamente pesos EMA en bf16 sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto sin reconstruir el estado.
- La reproducibilidad depende del código en el commit `b903e790b5e76ecc11e06003b60994137860e930` de la rama `alin-dev` del repositorio `github.com/jiminlx/cosmos-framework`, que puede no estar disponible públicamente.
- El repositorio no incluye la configuración de entrenamiento (`config.yaml`, `launch_info.yaml`) en la información proporcionada, lo que limita la reproducibilidad.
- No se documenta el pipeline de inferencia ni el formato de entrada/salida esperado.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-actcontact-recent4-tl01-tlr2-preserve-s4-bs64-60k
- Repositorio de código citado en la model card: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Ruta del run original en NAVER DDN: `/data/rlwrld-unified-checkpoints/jimin/dexbench-11task-net-pt40k-actcontact-recent4-tl01-tlr2-preserve-s4-bs64-60k/cosmos3-tactile-wam/dexbench/dexbench_11task_net_pt40k_actcontact_recent4_tl01_tlr2_preserve_s4_bs64_60k` (ruta interna, no accesible públicamente)
