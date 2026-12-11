# Ame233/lingbot-va-agilex

## Resumen

LingBot-VA AgileX es un conjunto de checkpoints de ajuste fino supervisado (SFT) derivados del modelo base robbyant/lingbot-va-base, publicado por el usuario Ame233 en Hugging Face. Se trata de un modelo de robotica orientado a la generacion de acciones (vision-language-action, VLA) que reutiliza la arquitectura del proyecto LingBot-VA del equipo Robbyant: un Transformer de difusion condicionado por un codificador de texto UMT5 y un VAE congelado, con pipeline declarado como `robotics`.

El repositorio no contiene un modelo unico, sino varios checkpoints especificos por tarea para el robot AgileX: `pour` (verter), `opendraw` (abrir cajon) y `pick` (recoger), cada uno con sus directorios de Transformer en distintos pasos de entrenamiento (800, 900 y 1000). Los componentes compartidos (VAE, text encoder y tokenizer) se copian byte a byte del modelo base sin modificaciones, y solo el Transformer se ajusta por tarea.

Su relevancia es practica: demuestra el flujo de especializacion de un modelo VLA generico a tareas concretas de manipulacion robotica mediante SFT, manteniendo la licencia Apache 2.0 del proyecto original. El repositorio pesa 188,4 GB, lo que refleja la presencia de multiples checkpoints y de los componentes compartidos duplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (LingBot-VA) con VAE congelado y codificador de texto UMT5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la implementacion de LingBot-VA: un Transformer de difusion que genera acciones roboticas condicionadas por instrucciones de texto procesadas por un codificador UMT5, con un VAE (`AutoencoderKLWan`) congelado que actua como componente de representacion visual. Los directorios `vae/`, `text_encoder/` y `tokenizer/` se copian literalmente del modelo base robbyant/lingbot-va-base (revision `68b7bc1b35da6ddc67ea94c4ceb58d768fbb3f9c`) y no se modifican durante el ajuste.

El entrenamiento consiste en SFT especifico por tarea sobre el Transformer, con checkpoints en los pasos 800, 900 y 1000 para `pour`, y paso 1000 para `opendraw` y `pick`. No se detalla en la model card el volumen de datos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La normalizacion de acciones y la configuracion de ejecucion deben aportarse por separado, ya que no estan incluidas en los componentes compartidos.

## Capacidades

- Generacion de acciones roboticas para manipulacion (verter, abrir cajones, recoger objetos) en el robot AgileX.
- Control condicionado por instrucciones en lenguaje natural a traves del codificador UMT5.
- Especializacion por tarea mediante checkpoints independientes seleccionables.
- Reutilizacion de componentes congelados (VAE, text encoder, tokenizer) para todas las tareas.
- Integracion con el ecosistema diffusers para carga de pesos.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion robotica de vertido (`pour`): usar el checkpoint `checkpoint-1000/transformer/` para ejecutar la tarea de verter con el robot AgileX, seleccionando el paso de entrenamiento mas avanzado para mayor estabilidad.
- Apertura de cajones (`opendraw`): cargar `agilex_opendraw/checkpoint-1000/transformer/` junto con los componentes compartidos para tareas de interaccion con mobiliario.
- Recogida de objetos (`pick`): emplear `agilex_pick/checkpoint-1000/transformer/` en pipelines de picking en entornos controlados.
- Evaluacion comparativa de checkpoints: comparar los pasos 800, 900 y 1000 de `pour` para estudiar la evolucion del rendimiento durante el SFT y elegir el punto de despliegue optimo.
- Investigacion en VLA: servir como referencia para estudiar el ajuste fino de un modelo de difusion VLA a tareas concretas manteniendo componentes congelados.
- Prototipado en laboratorio: desplegar el modelo en un AgileX real o simulado para validar politicas de manipulacion antes de entrenar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 188,4 GB, aunque en inferencia solo se carga un Transformer por tarea mas los componentes compartidos.
- GPU recomendadas: no disponible en la model card; por el tamano del repo se requiere almacenamiento amplio y probablemente GPU de datacenter (A100/H100) para carga completa.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real del Transformer, que no se especifica.
- Opciones de despliegue: carga via diffusers (`AutoencoderKLWan`, `UMT5EncoderModel`, `T5TokenizerFast`) y la implementacion de LingBot-VA del repositorio upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LingBot-VA AgileX (este) | no disponible | no disponible | Apache 2.0 | Checkpoints SFT por tarea para AgileX |
| robbyant/lingbot-va-base | no disponible | no disponible | Apache 2.0 | Modelo base del que deriva, sin especializar |
| Otros VLA open source | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tareas AgileX (`pour`, `opendraw`, `pick`); no es un modelo generalista.
- La normalizacion de acciones y la configuracion de ejecucion no estan incluidas y deben aportarse por separado, lo que puede provocar fallos si se omiten.
- Requiere la implementacion especifica de LingBot-VA para cargar el Transformer; no basta con diffusers estandar.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del rendimiento.
- Aunque la licencia es Apache 2.0, conviene verificar la atribucion al proyecto Robbyant y revisar el LICENSE incluido.
- El gran tamano del repositorio (188,4 GB) puede dificultar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Ame233/lingbot-va-agilex
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Revision del modelo base: https://huggingface.co/robbyant/lingbot-va-base/tree/68b7bc1b35da6ddc67ea94c4ceb58d768fbb3f9c
- Model card upstream: https://huggingface.co/robbyant/lingbot-va-base/blob/68b7bc1b35da6ddc67ea94c4ceb58d768fbb3f9c/README.md
- Codigo upstream: https://github.com/Robbyant/lingbot-va
