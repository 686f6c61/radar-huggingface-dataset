# desert-ant-labs/qwen35-9b

## Resumen

`desert-ant-labs/qwen35-9b` es una conversión de pesos del modelo Qwen3.5-9B (Qwen Team, Alibaba Cloud) al formato propietario `.antk` para ejecutarse con el SDK Desert Ant. No es un modelo entrenado por Desert Ant Labs: se trata de un empaquetado optimizado para inferencia local en Apple Silicon, NVIDIA CUDA, Vulkan y CPU, con cuantización mixta sub-4-bit (3 bits en las capas FFN y 4 bits en DeltaNet y atención completa).

El objetivo es ofrecer un modelo de 9.000 millones de parámetros utilizable en portátiles y sobremesas con 8 GB o más de memoria, con soporte nativo de decodificación especulativa mediante la cabeza MTP (multi-token prediction) de Qwen3.5. El repositorio ocupa 4,8 GB e incluye un único fichero de pesos `ant/qwen35-9b-silver.antk` y el tokenizer upstream.

La relevancia de esta ficha es doble: documenta una alternativa de despliegue on-device para Qwen3.5-9B y advierte de que el modelo base, la arquitectura y las capacidades reales provienen del checkpoint upstream, por lo que la información detallada de entrenamiento y benchmarks debe consultarse en la model card de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y atención completa (según model card: "4-bit DeltaNet and full attention"), con cabeza MTP nativa de Qwen3.5 |
| Parametros totales | 9B (según nombre del modelo y tamaño del repo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta sub-4-bit: 3-bit en FFN (32 capas), 4-bit en DeltaNet y atención completa; pesos en BF16 upstream como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos convertidos); el SDK Desert Ant usa Desert Ant Labs Source-Available License |
| Formato de pesos | `.antk` (formato propietario Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `Qwen/Qwen3.5-9B` (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) publicado por el Qwen Team de Alibaba Cloud. La arquitectura subyacente combina capas DeltaNet (atención lineal) con capas de atención completa, y dispone de una cabeza de multi-token prediction (MTP) nativa de Qwen3.5 que se embebe en el mismo fichero de pesos para habilitar decodificación especulativa.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. Desert Ant Labs no ha entrenado el modelo: solo ha aplicado cuantización mixta (3-bit FFN, 4-bit DeltaNet y atención) y empaquetado en `.antk`. La innovación destacable de esta conversión es la decodificación especulativa con la cabeza MTP nativa, que según la model card ofrece paridad greedy token a token del 100 % entre decodificación especulativa y no especulativa (1024/1024 tokens en escritorio, 512/512 en iPhone).

## Capacidades

- Generación de texto en modo chat interactivo vía CLI (`da run qwen3.5-9b`) y vía SDK Swift (`LLM.load(.qwen35_9BSilver)`).
- Escritura y redacción ("writing") y generación de código ("code"), según la model card.
- Razonamiento estructurado ("structured reasoning").
- Modo thinking (mencionado en la guía del SDK como "thinking mode"), con etiquetas think.
- Sesiones multi-turno con streaming de tokens.
- Decodificación especulativa con cabeza MTP nativa (hasta 607 tok/s en RTX 5090).
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Soporte de agentes: no disponible explícitamente.

## Casos de uso

- Asistente de escritura local en portátil: con 4,79 GB de pesos y 8 GB de RAM, el modelo cabe en un MacBook o portátil Windows/Linux y permite redactar, resumir y reescribir textos sin conexión a internet, usando el SDK Desert Ant en modo streaming.
- Autocompletado y generación de código en IDE local: el modelo está orientado a "writing and code" y puede integrarse vía Swift Package (`desert-ant-core` 7.0.0) en herramientas de desarrollo para sugerencias de código en local, sin enviar código a la nube.
- Chat multi-turno embebido en apps Apple (iOS, macOS, tvOS, visionOS): el SDK soporta estas plataformas y el modelo puede cargarse con `LLM.load(.qwen35_9BSilver)` para asistentes conversacionales dentro de apps nativas.
- Razonamiento estructurado en pipelines de análisis: el modo thinking y la ventana de contexto (no disponible) permiten encadenar pasos de razonamiento para tareas como extracción de datos o clasificación con justificación.
- Despliegue en servidor con GPU consumer: en RTX 5090 el modelo alcanza 310,5 tok/s en decodificación plana y 607 tok/s con especulativa, lo que permite servir peticiones de un solo stream con baja latencia para prototipos y demos.
- Benchmarking y evaluación local: el CLI incluye `da bench qwen3.5-9b --compare --share`, útil para comparar rendimiento entre dispositivos (RTX 5090, M6, M3 Ultra) antes de decidir un despliegue.
- Ejecución en Apple Silicon de gama alta: en M3 Ultra alcanza 122,9 tok/s planos y 180,8 tok/s especulativos con 544 MB de RAM sucia, adecuado para asistentes de escritorio con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de velocidad de decodificación del SDK Desert Ant 7.0 sobre Desert Ant Silver:

| Dispositivo (backend) | Plano (tok/s) | Especulativo (tok/s) | Cabeza especulativa | Huella de memoria |
|---|---:|---:|---|---|
| NVIDIA RTX 5090 (CUDA) | 310,5 | 607,0 | MTP nativa | 4,79 GB de pesos |
| Apple M6 (Metal) | 34,8 | 77,4 | MTP nativa | 4,79 GB mmap, 261 MB RAM sucia |
| Apple M3 Ultra (Metal) | 122,9 | 180,8 | MTP nativa | 4,79 GB mmap, 544 MB RAM sucia |

Mediciones con `B=1`, medianas de 3 ejecuciones sobre 4 prompts en hardware inactivo. Paridad greedy 100 % entre decodificación especulativa y no especulativa (1024/1024 en escritorio, 512/512 en iPhone).

## Requisitos de hardware

- VRAM/RAM estimada: 4,79 GB de pesos en cuantización Silver sub-4-bit; la model card recomienda 8 GB o más de memoria.
- GPU recomendadas: NVIDIA RTX 5090 (607 tok/s especulativo), Apple M3 Ultra (180,8 tok/s especulativo), Apple M6 (77,4 tok/s especulativo).
- Cabe en GPU consumer: sí, en RTX 5090 y en Apple Silicon con 8 GB o más; la model card indica que el objetivo son portátiles, sobremesas y GPUs con 8 GB o más, no teléfonos.
- Opciones de despliegue: SDK Desert Ant 7.0 (Swift Package `desert-ant-core`), CLI `da`, backends Apple Silicon (Metal), NVIDIA CUDA, Vulkan y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; en CUDA la decodificación autoregresiva usa muestreo greedy, y el muestreo no greedy solo está disponible en Metal, Vulkan o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/qwen35-9b (Silver) | 9B | no disponible | 607 tok/s especulativo en RTX 5090 | Apache-2.0 (pesos) + SDK source-available | Hugging Face, SDK Desert Ant |
| Qwen/Qwen3.5-9B (upstream) | 9B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otros 9B on-device (p. ej. Gemma, Llama) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el checkpoint upstream Qwen3.5-9B, del que esta conversión hereda capacidades y límites.

## Limitaciones y advertencias

- Los pesos Silver sub-4-bit son lossy respecto al checkpoint BF16 upstream; la calidad puede degradarse en tareas sensibles a precisión numérica.
- Los límites de capacidad, exactitud factual y comportamiento de seguridad son los del modelo upstream `Qwen/Qwen3.5-9B`, no los de Desert Ant Labs.
- La huella de 4,79 GB está pensada para portátiles, sobremesas y GPUs con 8 GB o más, no para teléfonos.
- En CUDA la decodificación autoregresiva usa muestreo greedy; el muestreo no greedy requiere Metal, Vulkan o CPU.
- La licencia de los pesos es Apache-2.0, pero el SDK y runtime Desert Ant se distribuyen bajo Desert Ant Labs Source-Available License, con términos distintos a los de una licencia open source estándar; revisar antes de uso comercial.
- No se dispone de información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto en la documentación proporcionada.
- El modelo está marcado como Beta y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El formato `.antk` es propietario: no es portable a vLLM, llama.cpp u otros runtimes sin conversión.
- La model card indica que el contenido se genera desde `docs/models/qwen35-9b.md` en el repositorio de Desert Ant Labs; los cambios en Hugging Face se sobrescriben.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-9b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- SDK Desert Ant (GitHub): https://github.com/Desert-Ant-Labs/desert-ant-core
- Guía del SDK LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Licencia del SDK: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/qwen35-9b/blob/main/THIRD_PARTY_NOTICES.md
- Web de Desert Ant Labs: https://desertant.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto de licencias: licensing@desertant.com
