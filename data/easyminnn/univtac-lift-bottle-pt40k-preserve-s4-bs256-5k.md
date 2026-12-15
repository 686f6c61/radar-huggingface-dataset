# easyminnn/univtac-lift-bottle-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-lift-bottle-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura del repositorio y de la model card, se trata de un modelo de robótica orientado a manipulación táctil ("univtac" = unified tactile), entrenado dentro del framework `cosmos-framework` (repositorio de GitHub `jiminlx/cosmos-framework`, rama `alin-dev`) para la tarea concreta de levantar una botella ("lift-bottle").

El artefacto publicado corresponde únicamente a los pesos finales de EMA de la iteración 5000 (`iter_000005000/model`), en precisión bf16 y formato de checkpoint distribuido de PyTorch (torch DCP), sin estado de optimizador. El repositorio ocupa 32,0 GB, lo que sugiere un modelo de gran tamaño o un empaquetado con múltiples ficheros, aunque no se detalla el número de parámetros.

La relevancia de este tipo de publicaciones es acotada: no es un modelo de lenguaje generalista, sino un checkpoint experimental de investigación en robótica con datos muy limitados en la model card. No se dispone de información sobre arquitectura, licencia, idiomas ni benchmarks, por lo que cualquier evaluación de uso productivo queda condicionada a la documentación del framework `cosmos-framework`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política para manipulación robótica; framework `cosmos-framework`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (PyTorch Distributed Checkpoint), bf16 |
| Tamano del repositorio | 32,0 GB |
| Iteracion publicada | 5000 (EMA final) |
| Tarea | lift-bottle (levantar botella) con entrada táctil |
| Estado de optimizador | no incluido |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los únicos datos técnicos disponibles son el nombre del framework (`cosmos-framework`, commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), la ruta del directorio de ejecución de origen en un almacenamiento NAVER DDN y los ficheros de configuración `config.yaml` y `launch_info.yaml` referenciados pero no incluidos en el repositorio.

Por la nomenclatura del identificador (`univtac`, `lift-bottle`, `pt40k`, `preserve`, `s4`, `bs256`, `5k`) se puede inferir que se trata de un entrenamiento con batch size 256, probablemente preentrenado sobre 40 000 pasos (`pt40k`) y afinado posteriormente durante 5000 iteraciones con algún esquema de preservación (`preserve`) y una configuración `s4`. No hay información sobre volumen de datos, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Control de políticas para manipulación robótica: el checkpoint está orientado a la tarea específica de levantar una botella, presumiblemente con señales táctiles dado el prefijo `univtac`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Investigación en manipulación táctil: el checkpoint sirve como punto de partida para reproducir o continuar experimentos de agarre y levantamiento de objetos en el framework `cosmos-framework`, utilizando los ficheros `config.yaml` y `launch_info.yaml` del repositorio de código referenciado.
- Evaluación comparativa de políticas robóticas: al ser un checkpoint EMA de la iteración 5000, puede emplearse como referencia frente a otros checkpoints del mismo entrenamiento para medir el efecto del promediado EMA en la estabilidad de la política.
- Fine-tuning posterior sobre tareas de agarre relacionadas: los pesos en bf16 permiten reanudar el entrenamiento con el mismo pipeline y adaptarlos a objetos o condiciones distintas de la botella objetivo.
- Reproducción de experimentos académicos: el identificador del commit del framework y la ruta del run de origen permiten trazar la configuración exacta del entrenamiento, algo útil en trabajos de reproducibilidad.
- Integración en simuladores de robótica: los pesos pueden cargarse en un entorno de simulación compatible con el framework para validar la política antes de transferirla a un robot físico.
- Análisis de robustez táctil: al estar especializado en una tarea concreta con entrada táctil, permite estudiar la sensibilidad de la política a perturbaciones en las señales de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, por lo que se requiere al menos ese orden de magnitud de memoria para cargar los pesos completos, aunque el desglose entre pesos y otros artefactos no se detalla.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, GPUs de datacenter como A100 (40/80 GB) o H100 resultan las opciones razonables, pero no hay confirmación en la documentación.
- ¿Cabe en consumer GPU?: no disponible. Con 32,0 GB de repositorio en bf16, una RTX 4090 (24 GB) no podría cargar los pesos completos sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: no disponibles. El formato torch DCP requiere el framework `cosmos-framework` para su carga; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas robóticas táctiles) con datos suficientes para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: sin licencia explícita, no se puede asumir permiso para uso comercial ni redistribución de los pesos.
- Especialización extrema: el modelo está entrenado para una única tarea (`lift-bottle`), por lo que no es reutilizable fuera de ese dominio sin reentrenamiento.
- Ausencia de documentación técnica: no hay información sobre arquitectura, datos de entrenamiento, parámetros ni evaluación, lo que impide validar su comportamiento.
- Solo pesos de política: el checkpoint no incluye estado de optimizador, por lo que no es directamente reanudable para continuar el entrenamiento sin reinicializar el optimizador.
- Dependencia de código externo: la carga y el uso requieren el repositorio `cosmos-framework` en un commit concreto de una rama de desarrollo (`alin-dev`), lo que introduce riesgo de ruptura si el código no está fijado o disponible.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el comportamiento de la política ante condiciones fuera de distribución.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-bottle-pt40k-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
