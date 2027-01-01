# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-C2-1ep-470352

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Context-C2-1ep-470352 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a tareas de razonamiento visual y control conversacional dentro del ecosistema HexaShell, con un total de 4.539.265.536 parametros de pesos segun los metadatos del Hub y un tamano de repositorio de 9,1 GB.

El ajuste se realizo con una epoca de SFT sobre 1.717 demostraciones exitosas que suman 13.183 turnos y 412 actualizaciones, manteniendo congelados el codificador visual y el merger. La aumentacion de contexto se aplica de forma externa en inferencia, y la camara inicial actua como referencia fija. El modelo conserva el formato de respuesta original de HexaShell.

Su relevancia es limitada pero concreta: es un ejemplo de ajuste fino multimodal ligero sobre una base Qwen3.5 de 4B con licencia Apache 2.0, publicado sin descargas ni likes en el momento de la consulta, lo que lo sitúa como un artefacto experimental mas que como un modelo listo para produccion. No se publican resultados de benchmarks ni evaluaciones de rollout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4,54 mil millones de parametros, y se ajusta mediante SFT de una epoca sobre 1.717 demostraciones exitosas que comprenden 13.183 turnos conversacionales y 412 actualizaciones de pesos. Durante el entrenamiento se congelaron el codificador visual y el merger, de modo que el aprendizaje se concentra en las capas de lenguaje y en la adaptacion al formato de respuesta de HexaShell.

La aumentacion de contexto se aplica de forma externa durante la inferencia, no dentro del entrenamiento. La camara inicial del agente se emplea como referencia fija y se proyecta una rejilla XY de 10 cm sobre el plano z=0 en la vista inicial del agente. No se documentan detalles sobre composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento visual sobre vistas de agente, con proyeccion de rejilla XY de 10 cm sobre el plano z=0 en la vista inicial.
- Conversacion multi-turno: el ajuste se realizo sobre 13.183 turnos, lo que sugiere soporte para dialogos encadenados.
- Formato de respuesta especifico de HexaShell, aprendido durante el SFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo se enmarca en un entorno de agente HexaShell, pero no se documentan capacidades de planificacion.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidad especial de vision: si, como modelo image-text-to-text con codificador visual congelado.

## Casos de uso

- Control de agente en rejilla XY: el modelo puede interpretar la vista inicial de un agente y proyectar una rejilla de 10 cm sobre el plano z=0 para generar respuestas en el formato de HexaShell, lo que encaja en tareas de navegacion o manipulacion sobre plano.
- Dialogo multi-turno en entornos simulados: con 13.183 turnos de entrenamiento, el modelo esta adaptado a conversaciones encadenadas dentro del ecosistema HexaShell, util para prototipos de agentes conversacionales con percepcion visual.
- Generacion de respuestas estructuradas: al conservar el formato de respuesta original de HexaShell, sirve para producir salidas parseables en pipelines de agentes que esperan ese esquema.
- Investigacion sobre SFT multimodal ligero: el modelo documenta un ajuste de una epoca con codificador visual congelado sobre 1.717 demostraciones, util como referencia reproducible para estudiar el efecto del congelado del encoder en tareas visuales.
- Prototipado de percepcion con referencia fija de camara: al usar la camara inicial como referencia fija, es adecuado para escenarios donde el punto de vista no cambia y se necesita consistencia geometrica.
- Evaluacion comparativa de ajustes sobre Qwen3.5-4B: sirve como punto de comparacion frente a otras variantes del mismo modelo base para medir el impacto del SFT en tareas de contexto visual y conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman puntuaciones de rollout.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,54 mil millones de parametros, en FP16 se situaria en torno a 9-10 GB de VRAM, y en cuantizacion de 4 bits en torno a 3-3,5 GB, aunque estos valores no los proporciona la model card y deben verificarse.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar compatibilidad con GPU de consumo de 12-16 GB o superiores, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el repo pesa 9,1 GB en safetensors, lo que sugiere que el despliegue en FP16 requiere al menos una GPU de gama alta de consumo o profesional.
- Opciones de despliegue: transformers (libreria declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni existen cuantizaciones publicadas en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Context-C2-1ep-470352 | 4,54 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Ajuste SFT multimodal experimental sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | no disponible | no disponible en la informacion | Hugging Face | Modelo base del ajuste; referencia directa |
| Otros ajustes de Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado; al ser un SFT sobre 1.717 demostraciones con una sola epoca, la generalizacion fuera de la distribucion de entrenamiento es incierta.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; la aumentacion de contexto se aplica de forma externa en inferencia, por lo que el comportamiento depende del pipeline que la implemente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el modelo base Qwen/Qwen3.5-4B debe verificarse por separado en cuanto a sus terminos.
- Caveat de produccion: la model card no reclama puntuaciones de rollout; el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- Dependencia del formato HexaShell: el modelo esta ajustado a un formato de respuesta concreto y a una proyeccion de rejilla XY de 10 cm sobre el plano z=0 con camara inicial fija; fuera de ese entorno su utilidad es dudosa.
- Codificador visual congelado: al no haberse actualizado el encoder ni el merger, la calidad de la representacion visual queda limitada a la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-C2-1ep-470352
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
