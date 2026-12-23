# easyminnn/univtac-put-bottle-in-shelf-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`univtac-put-bottle-in-shelf-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de política robótica (policy weights) publicado por el usuario `easyminnn` en Hugging Face, correspondiente a la iteración 5000 de un entrenamiento de 5k pasos. Se trata de los pesos finales con media móvil exponencial (EMA) en formato bf16 y serialización torch DCP, sin estado del optimizador, orientados a la tarea de manipulación "put bottle in shelf" dentro de un entorno tipo DexBench con señales táctiles.

El modelo pertenece a la línea `univtac` del framework `cosmos-framework` (rama `alin-dev`), lo que sugiere una política de tipo world-action model (WAM) con condicionamiento táctil, entrenada con batch size 256 y un esquema de preservación (`preserve-s4`) que probablemente retiene checkpoints intermedios. El nombre codifica hiperparámetros clave: `pt40k` (posiblemente preentrenamiento de 40k), `act-tl03` (probablemente acción con un parámetro `tl=0.3`), `tlr3` (learning rate o tasa de pérdida) y `bs256`.

Es relevante porque documenta un experimento reproducible de entrenamiento de políticas robóticas con fusión táctil sobre el framework Cosmos, aunque la información pública es mínima: no hay model card descriptiva, licencia, idiomas ni benchmarks. El repositorio ocupa 32 GB, lo que indica pesos de gran tamaño (probablemente un transformer grande o un conjunto de pesos multimodales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer / world-action model segun el framework Cosmos; sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; tarea de robótica) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (bf16), sin estado del optimizador |

## Arquitectura y entrenamiento

No se dispone de descripción arquitectónica en la información proporcionada. El nombre del repositorio y la referencia a `cosmos-framework` (rama `alin-dev`) indican que se trata de una política entrenada dentro de un framework de world-action models, con condicionamiento táctil (`tactile-wam` en la ruta del run). El checkpoint corresponde a la iteración 5000 (`iter_000005000`) de un entrenamiento con batch size 256 y una configuración de preservación `s4`, lo que sugiere que se conservan checkpoints cada cierto intervalo.

El sufijo `tl03` y `tlr3` apunta a hiperparámetros de entrenamiento (posiblemente un coeficiente de pérdida táctil de 0,3 y una tasa de aprendizaje o de pérdida de nivel 3), pero no hay confirmación en la información disponible. No se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO; en el contexto de políticas robóticas estos conceptos no aplican de forma directa. La innovación técnica destacable es el uso de señales táctiles (`tactile-wam`) y el esquema de EMA para los pesos finales.

## Capacidades

- Política de manipulación robótica para la tarea "put bottle in shelf" (colocar una botella en una estantería).
- Condicionamiento táctil (tactile world-action model), según la ruta `cosmos3-tactile-wam` del run de origen.
- Generación de acciones motoras (action policy) a partir de observaciones, presumiblemente multimodales (visión y tacto).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento (thinking mode) ni soporte de audio.

## Casos de uso

- Evaluación de políticas de manipulación en simulación: el checkpoint puede cargarse en el framework Cosmos (rama `alin-dev`, commit `b903e790...`) para reproducir la tarea "put bottle in shelf" y medir tasa de éxito frente a checkpoints intermedios.
- Investigación en manipulación táctil: el modelo sirve como base para estudiar cómo las señales táctiles mejoran el agarre y la colocación de objetos en entornos con contacto físico.
- Punto de partida para fine-tuning: al ser pesos EMA finales en bf16, puede usarse como inicialización para nuevas tareas de manipulación dentro del mismo framework.
- Comparación de hiperparámetros: el nombre codifica la configuración (`act-tl03-tlr3-preserve-s4-bs256`), lo que permite comparar este run con otros del mismo autor o framework para aislar el efecto de cada hiperparámetro.
- Reproducibilidad de experimentos: junto con `config.yaml` y `launch_info.yaml` referenciados en la model card, permite reconstruir el entrenamiento en un entorno con acceso a los datos originales.
- Benchmarking interno de políticas robóticas: puede integrarse en pipelines de evaluación de DexBench para medir rendimiento en tareas de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32 GB en bf16, lo que sugiere que los pesos rondan esa cifra; la VRAM necesaria para inferencia sería al menos del orden de los 32 GB, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, probablemente se requieran GPUs de centro de datos (A100 80 GB, H100) o varias consumer GPU de gama alta, pero no hay datos que lo confirmen.
- Cabe en consumer GPU: no disponible; con 32 GB de pesos en bf16, no cabría en una RTX 4090 (24 GB) sin cuantización o sharding.
- Opciones de despliegue: no disponible. El formato torch DCP requiere el framework Cosmos para cargar los pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas robóticas táctiles para la tarea "put bottle in shelf").

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica de forma directa al ser una política de acciones, pero no se documenta el comportamiento fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; el modelo no es de lenguaje. La tarea está restringida a "put bottle in shelf".
- Restricciones de licencia para uso comercial: la licencia no está especificada, por lo que no se puede asumir uso comercial permitido; debe consultarse con el autor.
- Caveats para producción: es un checkpoint de investigación (iteración 5000 de un run experimental) sin model card descriptiva, sin benchmarks y sin licencia declarada; no está pensado para despliegue en producción sin validación previa.
- Los pesos son EMA finales en bf16 sin estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- El repositorio de 32 GB y la dependencia de una rama específica del framework (`alin-dev`) dificultan la reproducibilidad fuera del entorno original.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-put-bottle-in-shelf-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k
- Repositorio de código referenciado: github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
