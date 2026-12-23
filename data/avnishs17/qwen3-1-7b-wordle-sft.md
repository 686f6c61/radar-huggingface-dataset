# avnishs17/Qwen3-1.7B-Wordle-SFT

## Resumen

Qwen3-1.7B-Wordle-SFT es un ajuste fino (SFT) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario avnishs17 y publicado en Hugging Face. El modelo ha sido entrenado mediante TRL sobre el dataset avnishs17/wordle-tool-calls-sft, orientado a llamadas a herramientas (tool calls) en el contexto del juego Wordle. Se trata, por tanto, de un modelo especializado en un dominio muy concreto: la resolucion de partidas de Wordle mediante invocacion de herramientas, no un modelo de proposito general.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original (1.720.574.976 parametros), con licencia no disponible en la informacion proporcionada y sin datos de idiomas declarados. Su relevancia es limitada fuera del nicho de investigacion en agentes y tool calling: sirve como ejemplo de ajuste fino de un modelo pequeno para tareas de interaccion estructurada con herramientas, y como caso de estudio de pipelines SFT con TRL, hf_jobs y trackio.

La model card es minima: no incluye datos de entrenamiento (tokens, hiperparametros), ni resultados de evaluacion, ni informacion sobre cuantizacion o contexto. Cualquier uso en produccion requeriria validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B; detalles no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros. No se dispone de informacion adicional sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) en la documentacion proporcionada, por lo que debe consultarse la model card del modelo base.

El entrenamiento se realizo mediante Supervised Fine-Tuning (SFT) con TRL 1.16.0, Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3, sobre el dataset avnishs17/wordle-tool-calls-sft. La model card no especifica numero de tokens de entrenamiento, composicion del dataset, hiperparametros (learning rate, epochs, batch size) ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.). El pipeline de entrenamiento se asocia a hf_jobs y trackio, con un space de seguimiento enlazado.

## Capacidades

- Generacion de texto conversacional en formato de chat (etiqueta `conversational`).
- Llamadas a herramientas (tool calling / function calling), segun el dataset de entrenamiento orientado a Wordle.
- Interaccion multi-turno en el contexto del juego Wordle.
- Capacidades generales de razonamiento, codigo, matematicas o vision: no documentadas; al ser un SFT especializado, no hay garantia de que se conserven respecto al modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el dataset de tool calls sugiere un uso agente.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking): no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion en tool calling: el modelo sirve como referencia para estudiar como un SFT sobre un dataset de llamadas a herramientas afecta el comportamiento de un modelo de 1.700 millones de parametros en tareas estructuradas.
- Agentes de juego Wordle: integracion en un bucle de agente que recibe el estado del tablero y emite llamadas a herramientas para proponer letras y evaluar respuestas, aprovechando el entrenamiento especifico en ese dominio.
- Evaluacion de pipelines SFT con TRL: util como caso reproducible para validar configuraciones de TRL, hf_jobs y trackio en modelos pequenos antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales con herramientas: permite probar el formato de mensajes y tool calls en un entorno controlado con un modelo ligero y desplegable en GPU consumer.
- Generacion de datos sinteticos de tool calls: el modelo puede emplearse para producir trazas de llamadas a herramientas que sirvan como material de entrenamiento o evaluacion en proyectos de agentes.
- Demostraciones educativas: ejemplo didactico de ajuste fino supervisado de un LLM pequeno para una tarea acotada, con pipeline completo desde dataset hasta despliegue en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; como referencia, un modelo de 1.720.574.976 parametros en FP16 requiere aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es desplegable en GPU consumer (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16 o cuantizado.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 8 GB o mas en cuantizacion de 8 bits o inferior; no confirmado por el autor.
- Opciones de despliegue: transformers (pipeline de text-generation, segun la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avnishs17/Qwen3-1.7B-Wordle-SFT | 1.720.574.976 | No disponible | No disponible | No disponible | Hugging Face (71 descargas) |
| Qwen/Qwen3-1.7B (modelo base) | 1.720.574.976 | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros SFT de Qwen3-1.7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de alternativas equivalentes en la informacion proporcionada. El modelo ajustado hereda el tamano del base, pero su rendimiento general puede degradarse respecto a este al haberse especializado en Wordle y tool calls.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al heredar el modelo base y entrenarse sobre un dataset especifico, puede presentar sesgos del dataset de Wordle y del corpus original de Qwen3.
- Riesgo de alucinacion: no evaluado. En tareas fuera del dominio de entrenamiento (Wordle y tool calls), el riesgo de respuestas incorrectas o inventadas es alto.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan declarados. No hay garantia de comportamiento multilingue.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Caveats para produccion: la model card no incluye datos de evaluacion, hiperparametros ni composicion del dataset; el modelo tiene 71 descargas y 0 likes, sin validacion comunitaria. El ejemplo de la model card usa una pregunta generica de conversacion, no una tarea de Wordle, lo que sugiere que el comportamiento fuera del dominio puede no estar alineado con el proposito del ajuste.
- El repositorio ocupa 10,3 GB, muy por encima del tamano esperado de los pesos en FP16, lo que puede indicar la presencia de checkpoints intermedios u otros artefactos; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avnishs17/Qwen3-1.7B-Wordle-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/avnishs17/wordle-tool-calls-sft
- Space de seguimiento (trackio): https://huggingface.co/spaces/avnishs17/openenv-wordle-sft-static-7432c8
- Repositorio TRL: https://github.com/huggingface/trl
