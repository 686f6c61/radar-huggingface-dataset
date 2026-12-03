# mobilint/A.X-4.0-Light-Batch16-aries-rb

## Resumen

A.X-4.0-Light-Batch16-aries-rb es una version compilada y optimizada del modelo skt/A.X-4.0-Light, publicada por Mobilint para su despliegue sobre la pila de aceleracion de sus NPU (unidades de procesamiento neuronal) propietarias. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base de SK Telecom (SKT) empaquetada con el runtime de Mobilint (tag aries-rb, variante Batch16), por lo que su uso esta pensado exclusivamente dentro del ecosistema de hardware y software de Mobilint.

El modelo base A.X-4.0-Light es un modelo de generacion de texto conversacional, orientado a tareas de lenguaje en ingles y coreano, según los idiomas declarados en la model card. El repositorio contiene 367.001.600 parametros reales en formato safetensors y ocupa 5,2 GB, lo que sugiere pesos en precision reducida o un empaquetado con overhead del runtime de compilacion. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es acotada: sirve como referencia para quien necesite desplegar A.X-4.0-Light sobre aceleradores Mobilint y quiera conocer el origen, las limitaciones de portabilidad y las carencias de informacion publica (no hay benchmarks, no hay detalle de arquitectura ni de datos de entrenamiento en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base A.X-4.0-Light; tag de libreria mobilint-qwen2, custom_code) |
| Parametros totales | 367.001.600 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado para NPU Mobilint, variante Batch16) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna en la model card de este repositorio. El tag de libreria mobilint-qwen2 y la etiqueta custom_code apuntan a que el modelo base deriva de la familia Qwen2, pero este dato no se confirma de forma explicita en la documentacion proporcionada. El repositorio no describe capas, atencion, tipo de normalizacion ni innovaciones de decodificacion.

Tampoco se documentan datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. Lo unico verificable es que este repositorio es una conversion cuantizada/compilada (base_model_relation: quantized) del modelo skt/A.X-4.0-Light, empaquetada con el stack de aceleracion de Mobilint y pensada para ejecutarse en su NPU. Cualquier detalle de entrenamiento debe consultarse en la model card del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, según los idiomas declarados.
- Uso previsto como modelo de generacion de texto (pipeline text-generation).
- Ejecucion optimizada sobre NPU Mobilint con el runtime aries-rb en configuracion Batch16 (procesamiento por lotes de 16).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Mobilint: el caso principal es ejecutar A.X-4.0-Light sobre NPU de Mobilint usando el runtime aries-rb, aprovechando la compilacion especifica para reducir latencia frente a una ejecucion generica en GPU.
- Inferencia por lotes de 16: la variante Batch16 esta pensada para servicios que procesan peticiones agrupadas, como APIs de generacion de texto con throughput alto y baja latencia por token.
- Asistentes conversacionales en coreano e ingles: el modelo puede gestionar dialogos multi-turno en esos dos idiomas, adecuado para productos dirigidos a mercados de Corea del Sur y angloparlantes.
- Procesamiento de texto en el borde (edge): con 367 millones de parametros, el modelo es lo bastante pequeno para integrarse en dispositivos con NPU dedicada, como electrodomesticos inteligentes o terminales de atencion.
- Generacion de respuestas en entornos con requisitos de eficiencia energetica: al ejecutarse sobre NPU en lugar de GPU, encaja en despliegues donde el consumo por inferencia es un criterio critico.
- Prototipado de pipelines de NLP en el stack Mobilint: util para validar integraciones del runtime antes de escalar a modelos mayores del mismo ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta empaquetado para NPU Mobilint, no para GPU. El repo ocupa 5,2 GB, lo que da una referencia del espacio de almacenamiento necesario.
- GPU recomendadas: no disponibles; el despliegue previsto es sobre aceleradores Mobilint.
- Compatibilidad con GPU de consumo: no confirmada. El modelo incluye custom_code y esta compilado para un runtime propietario, por lo que no se garantiza su ejecucion en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime de Mobilint (aries-rb). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| A.X-4.0-Light-Batch16-aries-rb | 367 M | no disponible | Apache 2.0 | NPU Mobilint |
| skt/A.X-4.0-Light (base) | no disponible en esta ficha | no disponible | Apache 2.0 | GPU/CPU generico |
| Qwen2 pequenos (0.5B) | ~500 M | hasta 32K en algunas variantes | Apache 2.0 | GPU, llama.cpp, vLLM |

La comparacion con Qwen2 se incluye solo como referencia de categoria por el tag mobilint-qwen2; no se dispone de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Portabilidad nula: el modelo esta compilado para NPU Mobilint y no puede ejecutarse en GPU o CPU convencionales sin el runtime propietario.
- Informacion tecnica incompleta: no se publican contexto maximo, arquitectura, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de integrarlo.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones publicas, no se puede estimar la fiabilidad factual del modelo.
- Sesgos desconocidos: no se documenta el proceso de alineamiento ni la composicion del dataset del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base skt/A.X-4.0-Light y las condiciones del runtime de Mobilint, que pueden tener terminos adicionales.
- El modelo base es de diciembre de 2026 según los metadatos de creacion; verificar la vigencia de la version antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-Batch16-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Licencia del modelo base: https://huggingface.co/skt/A.X-4.0-Light/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
