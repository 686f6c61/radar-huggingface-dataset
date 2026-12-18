# easyminnn/univtac-insert-hole-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-insert-hole-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) publicado por el usuario `easyminnn` en Hugging Face. Según la model card, se trata de los pesos finales EMA (exponential moving average) de la iteración 5000 de un entrenamiento de robótica táctil, escritos por `FinalEMAWeights` en formato bf16 y torch DCP, sin estado del optimizador. El nombre del repositorio sugiere una tarea de inserción de piezas en agujeros ("insert-hole") con recorte de región de interés ("roi-crop") y preservación ("preserve"), entrenada con tamaño de lote 256 durante 5000 iteraciones.

El modelo pertenece al ecosistema `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`), y la ruta de origen indica que proviene de un pipeline denominado `cosmos3-tactile-wam` dentro de un directorio `univtac`. No hay información pública en la model card sobre arquitectura, número de parámetros, contexto, idiomas ni licencia. El tamaño del repositorio es de 32,0 GB, lo que indica un modelo sustancial, pero los detalles técnicos concretos no están disponibles.

La relevancia de esta ficha es limitada: se trata de un artefacto de entrenamiento experimental, con 0 descargas y 0 likes en el momento de la consulta, sin documentación técnica pública más allá de la referencia al código fuente y a la configuración de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del pipeline, `cosmos3-tactile-wam`, sugiere un modelo de política para robótica táctil, pero no se confirma en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, sin estado del optimizador |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los únicos datos disponibles son de índole operativa: los pesos corresponden a la iteración 5000 (`iter_000005000`) de un entrenamiento con tamaño de lote 256, y se trata de los pesos EMA finales generados por el componente `FinalEMAWeights`. El checkpoint contiene únicamente los pesos de la política, no el estado del optimizador, lo que reduce el tamaño respecto a un checkpoint completo.

El entrenamiento se realizó dentro del framework `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), con configuración en `config.yaml` y comando de lanzamiento en `launch_info.yaml`. El directorio de origen en almacenamiento NAVER DDN se denomina `cosmos3-tactile-wam/univtac/univtac_insert_hole_roi_crop_v2_preserve_s4_bs256_5k`, lo que sugiere un modelo de política para una tarea de manipulación robótica con señal táctil. No se dispone de información sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- El nombre del repositorio y la ruta de origen apuntan a una política de control para una tarea robótica concreta (inserción de piezas en agujeros con recorte de ROI), pero no hay confirmación explícita en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

Dado que la model card no describe capacidades funcionales, los casos de uso que se pueden inferir son limitados y especulativos a partir del nombre del repositorio:

- Investigación en robótica táctil: el checkpoint podría emplearse como punto de partida para reproducir o continuar entrenamientos de políticas de inserción, siempre que se disponga del código `cosmos-framework` en el commit indicado y de la configuración `config.yaml`.
- Evaluación de políticas entrenadas con EMA: los pesos EMA finales permiten evaluar el comportamiento de la política en la iteración 5000 sin necesidad de cargar el estado del optimizador.
- Reproducción de experimentos: la referencia al commit, rama y comandos de lanzamiento facilita la replicación del entrenamiento en entornos con acceso al framework.
- Fine-tuning posterior: al publicarse solo los pesos de la política en bf16, el checkpoint puede servir como inicialización para ajustes finos en tareas relacionadas, aunque no hay documentación que lo confirme.
- Análisis de checkpoints intermedios: el nombre incluye la iteración (`5k`) y el tamaño de lote (`bs256`), lo que permite comparar con otros checkpoints de la misma serie si estuvieran disponibles.
- Integración en pipelines de simulación: si el framework `cosmos-framework` incluye entornos de simulación, el checkpoint podría cargarse en ellos para evaluar la política.

No se dispone de información suficiente para proponer casos de uso fuera del ámbito de la robótica o del framework de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB, pero se desconoce cuánto corresponde a pesos y cuánto a otros artefactos; en bf16, 32 GB de pesos equivaldrían aproximadamente a 16 000 millones de parámetros, pero esta cifra es una estimación no confirmada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato torch DCP requiere el framework `cosmos-framework` para su carga; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y la naturaleza del artefacto (checkpoint de política para una tarea robótica concreta) dificulta establecer comparaciones con modelos de propósito general.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos.
- No se documenta el riesgo de alucinación, aunque en un modelo de política el concepto aplica de forma distinta (posibles fallos de control o comportamientos no deseados en la tarea).
- No se documentan limitaciones de contexto ni de idioma.
- La licencia no está disponible, por lo que no se puede determinar si el uso comercial está permitido.
- El checkpoint contiene únicamente pesos de política en bf16 sin estado del optimizador; no es un checkpoint completo para reanudar entrenamiento.
- La reproducibilidad depende de un commit concreto (`b903e790b5e76ecc11e06003b60994137860e930`) de una rama de desarrollo (`alin-dev`), lo que implica riesgo de que el código no sea estable ni esté mantenido.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso o validación por parte de la comunidad.
- La ruta de origen apunta a un almacenamiento interno (NAVER DDN) no accesible públicamente, lo que limita la trazabilidad de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hole-roi-crop-v2-preserve-s4-bs256-5k
- Código fuente: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
