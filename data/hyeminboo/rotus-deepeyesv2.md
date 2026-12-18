# hyeminboo/Rotus-DeepEyesV2

## Resumen

Rotus-DeepEyesV2 es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (equipo ewha-mmai) que parte de DeepEyesV2_7B_1031, a su vez construido sobre el backbone Qwen2.5-VL-7B-Instruct. Su proposito es dotar a agentes visuales con herramientas (tool-use) de un comportamiento de rechazo calibrado: el modelo aprende a rechazar preguntas que no pueden responderse a partir de la imagen y a explicar que evidencia falta, en lugar de alucinar una respuesta.

La contribucion principal es Rotus, una etapa de post-entrenamiento que puntua cada rollout con cuatro recompensas (calibracion, razon del rechazo, uso de herramientas y formato) y optimiza con GRPO sin necesidad de nuevas demostraciones. El modelo tiene 8.292.166.656 parametros, un repositorio de 16,6 GB en formato safetensors, licencia Apache 2.0 y soporte unicamente para ingles. Es relevante porque aborda un fallo critico de los agentes multimodales en produccion: la tendencia a responder con seguridad sobre informacion ausente en la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen2.5-VL-7B-Instruct, familia qwen2_5_vl) |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base: un transformer multimodal de la familia Qwen2.5-VL con capacidad de procesar imagen y texto y de generar texto, integrado en un pipeline de agente con uso de herramientas. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset mas alla de la referencia al conjunto HARD.

El entrenamiento consiste en una etapa de post-entrenamiento llamada Rotus, aplicada sobre DeepEyesV2_7B_1031. Rotus puntua cada rollout con cuatro recompensas: una de calibracion (responder preguntas respondibles y rechazar las no respondibles), una de razon (nombrar la evidencia que falta en el rechazo), una de uso de herramientas (penalizar llamadas redundantes) y una de formato. La optimizacion se realiza con GRPO y no requiere nuevas demostraciones; se parte del agente existente. El conjunto de datos de entrenamiento es HARD y el benchmark de evaluacion es HARD-X.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y razonamiento visual.
- Uso de herramientas (tool-use) dentro de un bucle de agente multimodal.
- Rechazo calibrado: identifica preguntas no respondibles a partir de la imagen y explica que evidencia falta.
- Razonamiento multi-paso orientado a agentes, con penalizacion de llamadas a herramientas redundantes.
- Capacidad de seguir un formato de salida estructurado supervisado mediante recompensa de formato.
- Soporte multilingue limitado al ingles.
- No se documentan en la informacion disponible capacidades de audio, vision generativa ni modo de pensamiento explicito.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones donde el usuario envia una captura o foto y, cuando la informacion necesaria no aparece en la imagen, rechazar la respuesta y solicitar la evidencia que falta en lugar de inventarla.
- Verificacion de documentos e imagenes en flujos de back-office: integrado en un pipeline que recibe tickets, facturas o formularios escaneados, el modelo responde solo cuando el dato es visible y marca como no respondible los campos ausentes.
- Agentes de navegacion o interaccion con interfaces: el soporte de tool-use y la penalizacion de llamadas redundantes lo hacen adecuado para agentes que consultan herramientas externas y deben evitar bucles innecesarios.
- Evaluacion de calidad y moderacion de respuestas visuales: su comportamiento de rechazo calibrado permite usarlo como componente en sistemas que necesitan distinguir entre "no lo se" y una respuesta erronea.
- Asistentes de accesibilidad: descripcion y respuesta a preguntas sobre imagenes donde la ausencia de informacion debe comunicarse de forma explicita al usuario.
- Investigacion en agentes multimodales: punto de partida reproducible (licencia Apache 2.0) para estudiar calibracion de rechazo y uso de herramientas con RL, con datasets HARD y HARD-X asociados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre HARD-X:

| Modelo | Truthfulness ↑ | Accuracy ↑ | Recall ↑ | Rationale ↑ |
|---|---:|---:|---:|---:|
| DeepEyesV2 | 0,4 | 50,2 | 0,4 | 0,01 |
| Rotus-DeepEyesV2 | 27,7 | 51,5 | 45,9 | 1,56 |

Accuracy se mide sobre preguntas respondibles; Recall es la tasa de rechazo sobre preguntas no respondibles; Rationale evalua si el rechazo nombra la evidencia correcta que falta. La model card indica que hay resultados adicionales en MoHoBench, VizWiz, POPE y MM-SafetyBench en la pagina del proyecto, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,3 mil millones de parametros, en precision completa (fp16/bf16) se situaria en torno a 16-17 GB de pesos, y en cuantizacion de 4 bits alrededor de 5-6 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs de datacenter como A100 o H100 y GPUs consumer de gama alta (por ejemplo, RTX 4090) son candidatas razonables.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4-8 bits en GPUs con 16-24 GB de VRAM; no confirmado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles; no se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-DeepEyesV2 | 8,3 B | No disponible | Agente multimodal con rechazo calibrado | Apache 2.0 | Hugging Face |
| DeepEyesV2_7B_1031 (base) | No disponible | No disponible | Agente multimodal con tool-use | No disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct (backbone) | No disponible | No disponible | Modelo multimodal generalista | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de parametros, contexto o rendimiento de los modelos alternativos mas alla de la relacion de dependencia con el modelo base y el backbone.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: reducido en preguntas no respondibles segun los resultados de HARD-X, pero no eliminado; el modelo sigue siendo un LLM multimodal con riesgo residual de error en preguntas respondibles.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: pesos bajo Apache 2.0, pero al ser un fine-tuning de DeepEyesV2 deben respetarse tambien los terminos del modelo base.
- Caveats para produccion: el modelo depende de un entorno de herramientas para el modo agente; el paper asociado aparece como "coming soon" y la evaluacion publicada se limita a HARD-X en la informacion disponible; el numero de descargas (21) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-DeepEyesV2
- Modelo base: https://huggingface.co/honglyhly/DeepEyesV2_7B_1031
- Backbone: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Dataset HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Repositorio GitHub de Rotus: https://github.com/ewha-mmai/rotus
- Pagina del proyecto: https://ewha-mmai.github.io/rotus
- Repositorio GitHub de DeepEyesV2: https://github.com/Visual-Agent/DeepEyesV2
- Repositorio GitHub de Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
- Repositorio GitHub de verl: https://github.com/verl-project/verl
