# distil-labs/Qwen3.6-35B-A3B-flexible-chat-template

## Resumen

Qwen3.6-35B-A3B-flexible-chat-template es una variante del modelo Qwen/Qwen3.6-35B-A3B publicada por distil-labs en la que se modifica unicamente la plantilla de chat. El cambio consiste en permitir que los mensajes de sistema aparezcan en cualquier posicion de la conversacion, en lugar de lanzar una excepcion cuando un mensaje de rol `system` no es el primero. Los pesos, el tokenizador y el resto de la plantilla son identicos a los del modelo original.

El modelo hereda la arquitectura Qwen3.5 MoE (tag `qwen3_5_moe`) y la modalidad image-text-to-text del modelo base, con 35.951.822.704 parametros totales segun los safetensors del repositorio. La licencia es Apache 2.0, la misma que el modelo original, y el repositorio ocupa 71,9 GB en formato safetensors para transformers.

Su relevancia es acotada pero concreta: sirve para ajuste fino (fine-tuning) de estudiantes en conversaciones de agente en las que se inyectan mensajes de sistema a mitad de la conversacion, un escenario que la plantilla original bloquea explicitamente. No es un modelo nuevo ni un reentrenamiento, sino una utilidad de compatibilidad para pipelines de destilacion y entrenamiento con trayectorias de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (tag `qwen3_5_moe`), transformer con mezcla de expertos |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.6-35B-A3B, etiquetado como `qwen3_5_moe`, es decir, un transformer con capas de mezcla de expertos (MoE) y capacidad multimodal image-text-to-text. El repositorio no documenta el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion debe consultarse en la model card del modelo base.

La unica modificacion respecto al original esta en `chat_template.jinja`: cuando un mensaje de rol `system` no es el primero de la conversacion, en lugar de lanzar la excepcion `System message must be at the beginning.`, se renderiza en su posicion como `<|im_start|>system\n...<|im_end|>`. El resto de la plantilla, incluido el modo de razonamiento controlado por `enable_thinking`, se mantiene igual que en el modelo base. No hay entrenamiento adicional ni cambios en los pesos.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Modo de razonamiento activable mediante `enable_thinking`, con el mismo comportamiento que el original.
- Inyeccion de mensajes de sistema en cualquier punto de la conversacion, lo que permite modelar cambios de instrucciones a mitad de un dialogo de agente.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- Tool calling, capacidades multilingues y otras habilidades especificas: no disponibles en la informacion proporcionada (deben consultarse en el modelo base).

## Casos de uso

- Ajuste fino de modelos estudiantes en trayectorias de agente: la plantilla permite entrenar con conversaciones en las que se anaden mensajes de sistema durante el dialogo, escenario que la plantilla original rechaza con una excepcion.
- Destilacion de comportamiento agentico: al conservar los pesos y el tokenizador del original, se puede usar como profesor o como base del estudiante sin desviaciones de formato.
- Evaluacion de robustez ante cambios de instrucciones: permite simular entornos donde el operador reconfigura el comportamiento del asistente a mitad de sesion.
- Investigacion sobre seguimiento de instrucciones dinamicas: util para estudiar como responde el modelo cuando recibe directrices nuevas sin reiniciar el contexto.
- Generacion de datos sinteticos de conversaciones con multiples bloques de sistema, utiles para aumentar datasets de entrenamiento de agentes.
- Integracion en pipelines de transformers existentes: al mantener el mismo formato de pesos y tokenizador, se sustituye el modelo base sin cambios en el codigo de carga, solo en el tratamiento de la plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a Qwen/Qwen3.6-35B-A3B para benchmarks y uso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia de orden de magnitud, el repositorio en safetensors ocupa 71,9 GB, por lo que la inferencia en precision completa requiere aceleradores con memoria muy superior a la de una GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; con cuantizaciones de terceros podria evaluarse, pero el repositorio no publica variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| distil-labs/Qwen3.6-35B-A3B-flexible-chat-template | 35.951.822.704 | no disponible | Apache 2.0 | safetensors | Plantilla modificada para system messages no iniciales |
| Qwen/Qwen3.6-35B-A3B | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | no disponible en la informacion proporcionada | Modelo base; rechaza system messages que no sean el primero |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a Qwen/Qwen3.6-35B-A3B, por lo que hereda todos sus sesgos, riesgos de alucinacion y limitaciones.
- La modificacion de la plantilla solo afecta al renderizado de mensajes; no se ha validado mediante entrenamiento que el modelo responda correctamente a mensajes de sistema intercalados. El autor indica que lo usa para fine-tuning, no como modelo final listo para produccion.
- Los mensajes de sistema no iniciales se renderizan como texto plano dentro de la secuencia; el modelo base no fue entrenado explicitamente para ese formato, por lo que el seguimiento de esas instrucciones puede ser irregular.
- Idiomas soportados: no disponibles; deben consultarse en el modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero cualquier obligacion adicional del modelo base debe verificarse en su repositorio.
- El repositorio tiene solo 2 likes y fue creado y actualizado en noviembre de 2026, por lo que la validacion comunitaria es muy limitada.
- No se publican cuantizaciones, benchmarks ni guias de despliegue propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/distil-labs/Qwen3.6-35B-A3B-flexible-chat-template
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
