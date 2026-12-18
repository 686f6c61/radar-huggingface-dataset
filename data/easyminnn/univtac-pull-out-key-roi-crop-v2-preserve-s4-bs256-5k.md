# easyminnn/univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) publicado en Hugging Face por el usuario `easyminnn`, correspondiente a la iteración 5.000 de un entrenamiento denominado `univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k`. El nombre y la estructura del repositorio indican que se trata de un modelo de robótica táctil entrenado dentro del framework `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`), con una configuración de entrenamiento por lotes de 256 y 5.000 iteraciones.

El artefacto publicado contiene únicamente los pesos finales de la política en formato EMA (Exponential Moving Average), en precisión `bf16` y serializados con `torch DCP` (Distributed Checkpoint), sin estado del optimizador. El repositorio ocupa 32,0 GB, lo que sugiere un modelo de gran tamaño, aunque no se especifica el número de parámetros ni la arquitectura exacta. No hay información sobre licencia, idiomas, pipeline ni datos de uso (0 descargas, 0 likes en el momento de la consulta).

Su relevancia es limitada fuera del contexto de investigación del autor: no es un modelo de lenguaje generalista, sino un checkpoint experimental de política para una tarea concreta de manipulación (extracción de una llave, "pull-out-key") con entrada táctil y recorte de región de interés (ROI crop). La ficha se redacta con la información disponible, marcando explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política, presumiblemente red neuronal para robótica táctil; no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `torch DCP` (Distributed Checkpoint) en `bf16`; EMA de política final, sin estado del optimizador |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismos de atención o módulos táctiles). El nombre del experimento (`univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k`) y la referencia a `cosmos3-tactile-wam` en la ruta de origen apuntan a un modelo de política para robótica con modalidad táctil ("tactile") y posiblemente un enfoque de "world action model" (WAM), pero esto es una inferencia a partir de la nomenclatura, no un dato confirmado en la model card.

Los únicos datos de entrenamiento explícitos son: configuración de lote 256 (`bs256`), 5.000 iteraciones (`5k`), checkpoint final de EMA escrito por `FinalEMAWeights`, y la configuración disponible en `config.yaml` y `launch_info.yaml` dentro del repositorio del framework. No se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o refuerzo. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Política de control para una tarea específica de manipulación robótica: extracción de una llave ("pull-out-key") con recorte de región de interés (ROI crop).
- Procesamiento de entrada táctil (según la nomenclatura `tactile-wam` y `univtac`).
- Preservación de una configuración concreta indicada por `preserve-s4` (significado no documentado).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de pensamiento.
- No se documenta soporte de etiquetas think ni de modos especiales de inferencia.

## Casos de uso

- Investigación en manipulación robótica táctil: el checkpoint puede cargarse en el framework `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`) para reproducir o continuar el entrenamiento de la política `univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k` en la tarea de extracción de llave.
- Evaluación de políticas entrenadas con EMA: al contener únicamente los pesos EMA finales, sirve para comparar el rendimiento de la media exponencial frente a checkpoints intermedios en la misma tarea.
- Reproducción de experimentos: junto con `config.yaml` y `launch_info.yaml`, permite reconstruir las condiciones de entrenamiento (lote 256, 5.000 iteraciones) para validar resultados en un entorno controlado.
- Fine-tuning posterior: los pesos en `bf16` pueden servir como inicialización para ajustar la política a variantes de la tarea (distintos objetos, posiciones o sensores táctiles) dentro del mismo framework.
- Integración en pipelines de simulación: el checkpoint puede conectarse a un simulador para evaluar la política antes de desplegarla en hardware real, siempre que el framework y el entorno de observación (ROI crop táctil) estén disponibles.
- Estudio de técnicas de preservación de habilidades: la etiqueta `preserve-s4` sugiere un mecanismo de retención de capacidades previas; el checkpoint permite analizar su efecto frente a entrenamientos sin preservación.
- Referencia para la comunidad de robótica táctil: a pesar de las 0 descargas, el artefacto documenta una configuración reproducible de entrenamiento táctil con EMA, útil como punto de partida metodológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en `bf16`, lo que da una cota superior del orden de decenas de GB de memoria si se carga completo en GPU; no se especifica el tamaño real de los parámetros ni si es posible cargar solo la política.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es plausible que requiera GPU de centro de datos (A100, H100) o varias GPU, pero no hay confirmación en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint (32,0 GB) hace improbable que quepa en GPU de consumo de 24 GB o menos sin cuantización o carga parcial, y no se documentan opciones de cuantización.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El formato `torch DCP` y la dependencia de `cosmos-framework` implican un despliegue ligado a ese código (PyTorch) y no a servidores de inferencia de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas táctiles para la tarea `pull-out-key` dentro de `cosmos-framework`), ni datos de parámetros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue.
- Modelo altamente especializado: entrenado para una tarea concreta (`pull-out-key`) con recorte ROI y entrada táctil; no es un modelo de propósito general y no debe esperarse rendimiento en otras tareas.
- Ausencia de documentación técnica: no se especifican arquitectura, parámetros, datos de entrenamiento ni métricas, lo que impide evaluar su calidad objetivamente.
- Checkpoint sin estado del optimizador: solo contiene pesos EMA finales; no es posible reanudar el entrenamiento exactamente desde este punto sin el estado completo.
- Dependencia de código externo: requiere `cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`); cambios en ese repositorio pueden romper la carga de pesos.
- Riesgo de sobreajuste o alucinación en el sentido de políticas que fallan fuera de la distribución de entrenamiento: no hay datos que lo cuantifiquen, pero es un riesgo estándar en políticas entrenadas con 5.000 iteraciones y lote 256.
- Tamaño del repositorio (32,0 GB) y 0 descargas/0 likes: artefacto experimental sin validación comunitaria.
- No se documentan sesgos, limitaciones de idioma ni restricciones de contexto porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-pull-out-key-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la información proporcionada.
