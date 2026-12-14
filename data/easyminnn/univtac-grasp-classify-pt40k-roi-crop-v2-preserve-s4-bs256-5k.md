# easyminnn/univtac-grasp-classify-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-grasp-classify-pt40k-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteración 5000) publicado por el usuario `easyminnn` en Hugging Face. No es un modelo de lenguaje generativo, sino una política entrenada para una tarea de clasificación de agarre (grasp classification) dentro de un pipeline de robótica táctil, aparentemente construido sobre el framework Cosmos (NVIDIA) con un componente de world-action model táctil (`cosmos3-tactile-wam`). El nombre del repositorio codifica la configuración del experimento: dataset `grasp-classify-pt40k`, variante `roi-crop-v2`, `preserve-s4`, batch size 256 y 5000 iteraciones.

El artefacto publicado contiene únicamente los pesos de la política en formato bf16 y formato de checkpoint distribuido de PyTorch (torch DCP), sin estado del optimizador, lo que indica que está pensado para inferencia o evaluación, no para reanudar el entrenamiento. Se distribuye junto con referencias al código fuente (repositorio `jiminlx/cosmos-framework`, rama `alin-dev`, commit concreto) y a los ficheros de configuración (`config.yaml`, `launch_info.yaml`) que definen el experimento.

La relevancia de esta ficha es limitada para el público general de modelos de lenguaje: se trata de un checkpoint de investigación en robótica táctil, con documentación mínima, sin model card descriptiva de capacidades, sin licencia declarada y sin métricas publicadas. Es útil para quien quiera reproducir o evaluar el pipeline experimental concreto, pero no constituye un modelo listo para uso en producción ni para tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica táctil sobre framework Cosmos; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones adicionales) |
| Idiomas soportados | no disponible (no aplica; tarea de clasificación de agarre) |
| Licencia | no disponible |
| Formato de pesos | bf16, torch DCP (checkpoint distribuido de PyTorch); solo pesos EMA finales, sin estado del optimizador |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Por el nombre del repositorio y las rutas de entrenamiento (`cosmos3-tactile-wam`, `univtac`) se deduce que forma parte de un pipeline de world-action model táctil construido sobre el framework Cosmos, con una política entrenada para clasificar agarres a partir de datos táctiles (`grasp-classify-pt40k`). El sufijo `roi-crop-v2` sugiere un preprocesado basado en recorte de regiones de interés, y `preserve-s4` un esquema de preservación de resolución o de muestreo concreto, pero no se detalla su significado técnico.

El entrenamiento se realizó con batch size 256 durante 5000 iteraciones, según el nombre del experimento, y el checkpoint publicado corresponde a los pesos EMA finales (`FinalEMAWeights`, `iter_000005000`). No se documentan el número de tokens o muestras, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineación. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal, que en cualquier caso no aplicarían a una política de robótica de este tipo.

## Capacidades

- Clasificación de agarre (grasp classification) a partir de datos táctiles, según el nombre y la ruta del experimento.
- Integración en un pipeline de world-action model táctil (`cosmos3-tactile-wam`) dentro del framework Cosmos.
- Preprocesado de regiones de interés (`roi-crop-v2`) y esquema `preserve-s4` como parte del pipeline de entrada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales (thinking, audio, visión) más allá del dominio táctil implícito.

## Casos de uso

- Evaluación de políticas de agarre en robótica: cargar los pesos EMA finales para medir la precisión de clasificación de agarre sobre el dataset `grasp-classify-pt40k` y comparar con otras iteraciones o variantes del mismo experimento.
- Reproducción de experimentos: usando el commit `b903e790b5e76ecc11e06003b60994137860e930` del repositorio `jiminlx/cosmos-framework` (rama `alin-dev`) y los ficheros `config.yaml` y `launch_info.yaml`, se puede reconstruir el entorno de entrenamiento y verificar los resultados.
- Investigación en world-action models táctiles: servir como punto de partida para estudiar cómo el preprocesado `roi-crop-v2` y el esquema `preserve-s4` afectan al rendimiento en clasificación de agarre.
- Baseline para comparaciones internas: al ser un checkpoint concreto (bs256, 5k iteraciones), puede usarse como referencia frente a variantes con distinto batch size, número de iteraciones o preprocesado.
- Integración en pipelines de robótica de investigación: los pesos en bf16 y formato torch DCP pueden cargarse en el framework Cosmos para experimentos de manipulación táctil en laboratorio.
- Auditoría de artefactos de investigación: útil para estudiar prácticas de publicación de checkpoints (solo EMA, sin optimizador, con referencias a código y configuración) en proyectos de robótica open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 32,0 GB, pero incluye pesos en bf16 y posiblemente otros artefactos; no se desglosa).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la información disponible; el tamaño del repo (32 GB) sugiere que no cabría íntegramente en GPUs de consumo de 24 GB sin cuantización o carga parcial.
- Opciones de despliegue: el formato torch DCP requiere el framework Cosmos (repositorio `jiminlx/cosmos-framework`) para cargar los pesos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de la misma categoría (políticas de clasificación de agarre táctil sobre framework Cosmos) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación mínima: la model card solo describe los artefactos publicados (pesos EMA, código, configuración), sin detallar arquitectura, datos de entrenamiento ni métricas.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Solo pesos EMA finales: no incluye estado del optimizador, por lo que no sirve para reanudar el entrenamiento tal cual.
- Dependencia fuerte del código: requiere el repositorio `jiminlx/cosmos-framework` en el commit y rama indicados, lo que limita la portabilidad.
- Sin métricas publicadas: no hay benchmarks ni curvas de aprendizaje que permitan evaluar la calidad del checkpoint.
- Riesgo de sobreajuste o sesgos del dataset `grasp-classify-pt40k`: no se documenta la composición ni la diversidad de los datos táctiles, por lo que el comportamiento fuera de la distribución de entrenamiento es desconocido.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP (MMLU, HumanEval, GSM8K) ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-grasp-classify-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- Configuración de entrenamiento: `config.yaml` y `launch_info.yaml` (referenciados en la model card, no enlazados directamente)
- Paper, blog o demo: no disponible
