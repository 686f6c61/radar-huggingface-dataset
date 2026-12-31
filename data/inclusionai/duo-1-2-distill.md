# inclusionAI/Duo-1.2-distill

## Resumen
Duo-1.2-distill es la variante destilada a cuatro pasos de Duo 1.2, un modelo del mundo multimodal y full-duplex desarrollado por inclusionAI (equipo de Ant Group) para generacion e interaccion en tiempo real de audio y video. No es un modelo de lenguaje clasico: actua como "world model" reciproco que modela conjuntamente audio y video para mantener una interaccion bidireccional continua, con latencia reducida gracias a la destilacion respecto de la version base causal.

Este repositorio contiene exclusivamente los pesos destilados de la capa de "Realization", en formato PyTorch Distributed Checkpoint (DCP), y depende obligatoriamente del paquete `inclusionAI/Duo-1.2-causal-base`, que aporta la arquitectura compartida, el modulo Intent v2.1.3, los codecs y los modelos de voz. El sampler por defecto es Euler con 4 pasos y flow shift 5.0.

Es relevante porque propone una arquitectura de interaccion reciproca (audio-visual full-duplex) en lugar del paradigma clasico de turnos, y porque la version destilada reduce la inferencia a 4 pasos, lo que acerca estos modelos del mundo al rango de la generacion interactiva en tiempo real. El repositorio ocupa 2,8 GB y acumula unas 15.900 descargas desde su publicacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model multimodal reciproco full-duplex (audio + video); backbone no detallado en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (campo `license: other` con `license_name: minimax-h3-community-license`) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP); paquete de superposicion "Realization" que requiere `inclusionAI/Duo-1.2-causal-base` |

## Arquitectura y entrenamiento
Duo 1.2 se presenta como un modelo del mundo multimodal reciproco para interaccion full-duplex en tiempo real. La variante `distill` corresponde al paquete "Realization" destilado a cuatro pasos: el sampler por defecto es Euler con 4 pasos y flow shift 5.0, lo que indica un esquema de generacion por flujo (flow matching) acelerado mediante destilacion. Los pesos compartidos (Intent v2.1.3, codecs de audio, modelos de voz y el backbone de Realization) residen en el bundle `Duo-1.2-causal-base`, no en este repositorio.

Segun la model card, los pesos se inicializaron a partir de MiniMax H3 y fueron posteriormente entrenados por el equipo de Duo. No se detallan en la informacion disponible el numero de tokens o horas de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica el tipo exacto de backbone (transformer, MoE o hibrido) ni el mecanismo de atencion.

## Capacidades
- Generacion conjunta de video y audio en una misma pasada, orientada a interaccion continua.
- Interaccion full-duplex: el modelo modela flujos de entrada y salida simultaneos en lugar de turnos alternos.
- Generacion acelerada a 4 pasos de difusion/flujo mediante destilacion (sampler Euler, flow shift 5.0).
- Integracion con el modulo Intent v2.1.3 y los codecs y modelos de voz suministrados por el bundle causal-base.
- Soporte de runtime via vLLM-Omni y el script de preparacion del runtime de Duo.
- Identificacion programatica del modelo destilado mediante el fichero `realization/complete.json`.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes ni soporte multilingue explicito.

## Casos de uso
- Avatares conversacionales en tiempo real: el modelo puede generar video y audio sincronizados de forma reciproca, lo que permite construir un interlocutor digital que reacciona de forma continua a la entrada del usuario sin esperar a que este termine su turno.
- Prototipado de agentes embodied: sirve para simular entornos donde un agente debe percibir y responder en bucle cerrado, usando la naturaleza full-duplex del modelo para mantener coherencia temporal entre audio y video.
- Investigacion en world models: la variante destilada a 4 pasos permite iterar experimentos de generacion audio-visual con muchas menos evaluaciones del backbone que la version base, reduciendo coste computacional en ciclos de investigacion.
- Generacion de clips audio-visuales de corta duracion: con el sampler Euler a 4 pasos se pueden producir muestras de audio y video sincronizados para demostraciones, storyboards o prototipos de producto.
- Integracion en pipelines con vLLM-Omni: desplegar la capacidad de generacion audio-visual dentro de una infraestructura de servicio ya basada en vLLM-Omni, reutilizando el runtime y los componentes compartidos del bundle causal-base.
- Evaluacion comparativa de estrategias de destilacion: al existir la base causal y la variante destilada, este paquete permite medir el impacto de la destilacion a 4 pasos sobre la calidad audio-visual en tareas reproducibles.
- Sistemas de interaccion con voz y video para entornos interactivos (kioscos, simulacion de entrevistas), donde la latencia baja de la variante destilada es el factor critico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio destilado ocupa 2,8 GB, pero el uso real requiere cargar tambien el bundle `Duo-1.2-causal-base`, cuyo tamano no se indica en la informacion disponible.
- GPU recomendadas: no disponible. El runtime de referencia es vLLM-Omni; no se detallan configuraciones de GPU soportadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM-Omni, mediante el script de preparacion del runtime de Duo con los argumentos `--model-root weights/Duo-1.2-causal-base` y `--realization-dcp weights/Duo-1.2-distill`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible, aunque la destilacion a 4 pasos con sampler Euler esta disenada para reducir el numero de pasos de inferencia frente a la version no destilada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Duo-1.2-distill | World model audio-visual full-duplex (destilado a 4 pasos) | no disponible | no disponible | No publicado | minimax-h3-community-license | Hugging Face, ModelScope, GitHub |
| Duo-1.2-causal-base | Version base causal del mismo modelo | no disponible | no disponible | No publicado | minimax-h3-community-license | Hugging Face, ModelScope |
| MiniMax H3 | Modelo del que se inicializaron los pesos | no disponible | no disponible | No publicado en la informacion disponible | no disponible | no disponible |
| Otros modelos de generacion video+audio | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa disponible es con `Duo-1.2-causal-base`: misma familia, pero sin destilacion a 4 pasos y con los componentes compartidos (Intent v2.1.3, codecs, modelos de voz, backbone de Realization). El resto de alternativas de la categoria no aparecen en la informacion proporcionada.

## Limitaciones y advertencias
- Este repositorio no es autocontenido: solo contiene los pesos destilados de Realization; sin `inclusionAI/Duo-1.2-causal-base` el modelo no puede ejecutarse.
- La licencia es `minimax-h3-community-license` (campo `license: other`): es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, ya que las condiciones concretas no se detallan en la informacion disponible.
- Los pesos se inicializaron desde MiniMax H3, por lo que pueden heredar sesgos, datos o restricciones del modelo origen; no se documenta un analisis de sesgo.
- Al tratarse de un modelo generativo de audio y video existe riesgo de artefactos visuales, desincronizacion audio-video y contenido inconsistente; no hay metricas publicadas de fidelidad.
- No se especifican idiomas soportados, por lo que no se puede garantizar cobertura multilingue en la generacion de voz.
- No hay informacion sobre longitudes maximas de contexto ni duracion maxima de la interaccion, lo que limita el diseno de aplicaciones de larga duracion.
- Las prestaciones de latencia y throughput no estan cuantificadas, de modo que la idoneidad para tiempo real debe validarse en el hardware objetivo.
- Version muy reciente (creada el 27 de diciembre de 2026): el ecosistema, la documentacion y las integraciones de runtime pueden ser inmaduros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-distill
- Bundle base requerido: https://huggingface.co/inclusionAI/Duo-1.2-causal-base
- Coleccion de modelos Duo v1: https://huggingface.co/collections/inclusionAI/duo-v1
- Paper (arXiv 2611.15131): https://arxiv.org/abs/2611.15131
- Pagina del proyecto: https://duo-v1.github.io/
- Repositorio de codigo: https://github.com/inclusionAI/Duo
- ModelScope: https://www.modelscope.cn/collections/inclusionAI/Duo-v1
