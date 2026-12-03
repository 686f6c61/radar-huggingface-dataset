# mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb

## Resumen

Este repositorio contiene una versión compilada y optimizada de `kakaocorp/kanana-1.5-2.1b-instruct-2505`, el modelo instructivo de 2.1 mil millones de parámetros desarrollado por Kakao Corp, adaptada por Mobilint para su ejecución sobre aceleradores NPU propios. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales se han compilado con la pila de aceleración de Mobilint y se empaquetan con el identificador `aries-rb` y una configuración de lote fijo de 16 (`Batch16`).

El modelo base Kanana 1.5 es un transformer decoder-only denso orientado a generación de texto conversacional, con soporte nativo de coreano e inglés y una ventana de contexto diseñada para aplicaciones de asistente. Esta variante conserva la licencia Apache 2.0 del original y mantiene los mismos idiomas declarados (ko, en).

La relevancia de esta ficha es acotada: el artefacto solo es funcional dentro del stack de Mobilint, por lo que su interés práctico reside en escenarios de inferencia sobre hardware NPU específico, no en un uso general con GPUs convencionales. El repositorio registra 220 descargas y ningún "like" en el momento de la consulta, lo que sugiere una adopción muy limitada fuera del ecosistema del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Kanana 1.5); artefacto compilado para NPU Mobilint |
| Parametros totales | 229.840.128 según safetensors del repo; el modelo base se denomina 2.1b (no disponible el desglose exacto de parametros del base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repo se marca como `base_model:quantized` pero no se detalla el esquema numerico |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, con `custom_code` y arquitectura `mobilint-llama`; lote fijo de 16 |
| Tamano del repositorio | 2.2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Kanana 1.5 de Kakao Corp, orientado a instrucciones y conversacion. La model card de este repositorio no documenta la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base `kakaocorp/kanana-1.5-2.1b-instruct-2505`, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este artefacto no esta en el entrenamiento sino en el despliegue: Mobilint ha compilado los pesos para su stack de aceleracion NPU, con una configuracion de lote estatico de 16 y un identificador de build `aries-rb`. Esto implica que el grafo se ha especializado para ese hardware y ese tamano de lote, lo que condiciona tanto el rendimiento como la forma de invocarlo. El campo `custom_code` en los tags indica que la carga requiere codigo propio del fabricante, no una clase estandar de transformers.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Seguimiento de instrucciones, heredado del ajuste instructivo del modelo base Kanana 1.5.
- Razonamiento basico y respuesta a preguntas en los dos idiomas declarados.
- Generacion de codigo: no confirmada en la informacion disponible para esta variante.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es exclusivamente text-generation.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Inferencia por lotes de tamano fijo 16 como capacidad operativa del artefacto compilado.

## Casos de uso

- Despliegue de un asistente conversacional en coreano sobre appliances con NPU Mobilint: el artefacto esta compilado para ese hardware, de modo que se integra directamente en la pila del fabricante sin conversion adicional.
- Servicio de atencion al cliente en ingles y coreano con procesamiento por lotes: la configuracion `Batch16` encaja en un servidor que agrupa peticiones concurrentes y prioriza throughput sobre latencia individual.
- Clasificacion y resumen de tickets de soporte en coreano: el ajuste instructivo del modelo base permite tareas de transformacion de texto con prompts cortos.
- Generacion de respuestas en entornos con requisitos de soberania de datos: al ejecutarse en hardware NPU local, el modelo puede desplegarse on-premise sin depender de APIs externas.
- Prototipado de interfaces conversacionales bilingues ko/en en productos de Kakao o integraciones con su ecosistema, aprovechando que el modelo base procede de Kakao Corp.
- Evaluacion comparativa de rendimiento NPU frente a GPU: sirve como referencia para medir throughput y latencia del stack Mobilint con un modelo de 2.1B en lote 16.
- Procesamiento por lotes de documentos en pipelines offline: la ventana de contexto no esta documentada, por lo que solo es adecuado para entradas de longitud moderada hasta confirmar el limite real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el artefacto esta destinado a NPU Mobilint, no a GPU. El repositorio ocupa 2.2 GB en safetensors, lo que da una cota inferior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponibles; el modelo no esta pensado para ejecucion en GPU con esta compilacion.
- Compatibilidad con GPU de consumo: no confirmada. La arquitectura `mobilint-llama` con `custom_code` sugiere que la carga en transformers estandar requeriria el codigo del fabricante y, previsiblemente, el hardware NPU asociado.
- Opciones de despliegue: pila de aceleracion de Mobilint. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. La configuracion de lote fijo 16 implica que el rendimiento por peticion dependera de la ocupacion del lote y del hardware NPU concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb | 229.840.128 (safetensors); base 2.1b | No disponible | ko, en | Apache 2.0 | Solo stack NPU Mobilint |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 (base) | 2.1b | No disponible en esta ficha | ko, en | Apache 2.0 | Hugging Face, transformers estandar |
| Modelos densos de ~2B de la familia Llama/Qwen | ~1.5-3B | 8k-32k tipicamente | Multiples | Licencias variables | Hugging Face, amplio soporte de runtimes |

La comparativa directa con modelos de ~2B de otros fabricantes no puede completarse con datos de rendimiento porque no se han publicado benchmarks de esta variante en la informacion disponible. La diferencia practica mas relevante frente al modelo base es la portabilidad: el artefacto de Mobilint solo funciona en su NPU, mientras que el base se ejecuta en transformers convencional.

## Limitaciones y advertencias

- El artefacto esta atado al hardware y la pila de aceleracion de Mobilint; no es un sustituto directo del modelo base en entornos GPU.
- El lote de inferencia es fijo en 16, lo que penaliza cargas de baja concurrencia y complica el despliegue interactivo de una sola peticion.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con entradas largas.
- Solo cubre coreano e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a un modelo de 2.1B ajustado para instrucciones; no se han publicado evaluaciones de fidelidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad aplicados en el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el codigo `custom_code` del fabricante puede tener sus propias condiciones de uso no reflejadas en la model card.
- Ausencia de benchmarks publicados: no es posible comparar su calidad frente a alternativas sin evaluacion propia.
- Adopcion muy baja (220 descargas, 0 likes): menor probabilidad de soporte comunitario ante problemas de integracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Sitio del fabricante: https://mobilint.com
- Organizacion en GitHub: https://github.com/mobilint
