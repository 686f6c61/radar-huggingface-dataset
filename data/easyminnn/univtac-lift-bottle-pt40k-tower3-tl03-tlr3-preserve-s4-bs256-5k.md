# easyminnn/univtac-lift-bottle-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k

## Resumen
`univtac-lift-bottle-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de politica entrenada (pesos finales EMA, iteracion 5000) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura y la referencia a `univtac` y `cosmos-framework`, se trata de un modelo de politica para robotica/tacto dentro de un pipeline de tipo world model (WAM tactil) orientado a la tarea `lift-bottle`.

El repositorio contiene unicamente pesos de inferencia en bf16 en formato torch DCP (`iter_000005000/model`), sin estado de optimizador ni configuracion de tokenizador o procesador. El tamano del repo es de 30,9 GB. Se publica como artefacto de investigacion reproducible asociado a un commit concreto del repositorio `github.com/jiminlx/cosmos-framework` (rama `alin-dev`), junto con `config.yaml` y `launch_info.yaml`.

No hay model card con descripcion tecnica detallada, licencia declarada ni informacion de idiomas, benchmarks ni uso previsto mas alla de la tarea de recogida de botella. Su relevancia actual es acotada: es un checkpoint experimental de investigacion, no un modelo generalista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de politica dentro de un framework tipo Cosmos/univtac de world model tactil) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no se proporcionan cuantizaciones publicadas; los pesos se publican en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, directorio `iter_000005000/model` |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna. El nombre del artefacto indica un entrenamiento sobre `univtac_lift_bottle_pt40k` (preentrenamiento con ~40k pasos), con configuracion `tower3_tl03_tlr3_preserve_s4_bs256_5k`, es decir, un ajuste de 5000 pasos con tamano de batch 256. Los pesos publicados son los de la EMA final de la politica en la iteracion 5000, escritos por el componente `FinalEMAWeights`.

No se especifican datos de entrenamiento, composicion del dataset, tamano en tokens, ni si hubo RLHF o DPO. El codigo de entrenamiento se referencia en el repositorio `cosmos-framework` bajo un commit concreto, lo que permite reproducir el pipeline si se dispone del entorno original.

## Capacidades
- Generacion de acciones de politica para la tarea especifica de recoger una botella (`lift-bottle`), en un entorno de simulacion/robotica con señal tactil (WAM tactil).
- Inferencia como politica condicionada (entrada de observaciones y salida de acciones), segun la nomenclatura del framework.
- No hay evidencia de capacidades de generacion de texto, vision general, codigo, matematicas ni tool calling.
- Soporte multilingue: no disponible.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso
- Investigacion en manipulacion robotica con tacto: usar el checkpoint como referencia reproducible de una politica entrenada para `lift-bottle` siguiendo el commit exacto del repositorio `cosmos-framework`.
- Punto de partida para fine-tuning en tareas de agarre y elevacion: los pesos EMA de la iteracion 5000 sirven como inicializacion para continuar entrenamiento en tareas similares.
- Evaluacion comparativa de metodos de world model tactil: al publicarse con configuracion y comando de lanzamiento (`config.yaml`, `launch_info.yaml`), permite reproducir la ejecucion y comparar metricas frente a otros checkpoints del mismo framework.
- Depuracion de pipelines de entrenamiento distribuido: al estar en formato torch DCP, es util para validar flujos de carga de checkpoints shardeados y comprobar la compatibilidad de versiones de PyTorch y del framework.
- Replicacion academica: permite a terceros verificar resultados publicados asociados al experimento `univtac_lift_bottle_pt40k`.
- Almacenamiento y distribucion de artefactos de investigacion: el repo de 30,9 GB sirve como copia externa del checkpoint final, sin estado de optimizador, reduciendo el peso frente a un checkpoint completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repo ocupa 30,9 GB en bf16, lo que da una cota inferior orientativa del peso en memoria de los pesos, pero no se detalla el modelo ni el coste de activaciones.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no se puede confirmar; 30,9 GB de pesos en bf16 excede la VRAM de GPUs de consumo habituales (24 GB en RTX 4090), por lo que probablemente requiera GPUs de centro de datos o carga shardeada/offload, aunque no hay datos oficiales.
- Opciones de despliegue: el checkpoint esta en formato torch DCP, por lo que el despliegue depende del framework `cosmos-framework` y no de servidores estandar como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no identifica modelos comparables de la misma categoria ni ofrece metricas para establecer una comparativa.

## Limitaciones y advertencias
- Licencia no declarada: no se especifican terminos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso en produccion.
- Alcance muy restringido: es una politica para una tarea concreta (`lift-bottle`), no un modelo generalista; extrapolarlo a otras tareas no esta respaldado por la informacion disponible.
- Formato no estandar: torch DCP con dependencia de un commit concreto del repositorio `cosmos-framework` (rama `alin-dev`) puede dificultar la carga con versiones distintas de PyTorch u otros frameworks.
- Sin tokenizador, procesador ni model card tecnica: la integracion requiere revisar el codigo fuente del framework para conocer entradas, salidas y preprocesado.
- Sin benchmarks publicados: no es posible evaluar calidad o robustez de la politica a partir de la informacion disponible.
- Riesgo de sobreajuste al entorno de simulacion original: no hay datos sobre generalizacion a condiciones reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-bottle-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k
- Repositorio de codigo: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Otros enlaces (paper, blog, demo): no disponibles.
