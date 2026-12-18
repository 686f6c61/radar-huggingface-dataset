# BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk

## Resumen

Bull Senuna Nemotron 3.5 Lightning CSSK es un ajuste fino (fine-tune) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` publicado por BullAIDestiny. El modelo está orientado a generación de texto conversacional en checo (`cs`), eslovaco (`sk`) e inglés (`en`), e incorpora técnicas de entrenamiento continuado (continued pretraining), un "chat vector" y ajuste por refuerzo supervisado (RFT, rejection fine-tuning). La arquitectura declarada en los metadatos es `nemotron_h`, lo que apunta a una familia de modelos híbridos de NVIDIA.

El modelo parte de un backbone de tipo Mixture-of-Experts con 30B parámetros totales y 3B parámetros activos por token (según el sufijo `30B-A3B` del modelo base), lo que permite un coste de inferencia cercano al de un modelo de 3B pese a mantener la capacidad de un modelo de 30B. Su relevancia radica en cubrir el hueco de modelos abiertos con buen rendimiento en lenguas eslavas occidentales (checo y eslovaco), un nicho poco atendido por los grandes modelos generalistas.

El repositorio ocupa 65,8 GB, lo que concuerda con pesos en precisión BF16 del modelo base de 30B, y su acceso está restringido (gated) en Hugging Face, requiriendo la aceptación de condiciones antes de la descarga. La licencia declarada es OpenMDW 1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (familia Nemotron, transformer híbrido según metadatos) |
| Parámetros totales | 30B (según sufijo `30B` del modelo base) |
| Parámetros activos | 3B (según sufijo `A3B` del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16, según el nombre del modelo base) |
| Idiomas soportados | cs (checo), sk (eslovaco), en (inglés) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `nemotron_h` del modelo base de NVIDIA, identificada en los metadatos de Hugging Face. El sufijo `30B-A3B` indica una configuración Mixture-of-Experts con 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamaño equivalente. No se dispone de detalles oficiales sobre el número de expertos, la dimensión de las capas de atención ni el mecanismo exacto de enrutamiento en la información proporcionada.

El entrenamiento del ajuste se realizó sobre el checkpoint `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` mediante continued pretraining, la aplicación de un chat vector y RFT (rejection fine-tuning), según las etiquetas del repositorio. Estas técnicas buscan adaptar el modelo base a un registro conversacional y a los idiomas checo y eslovaco sin degradar las capacidades originales en inglés. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en checo, eslovaco e inglés.
- Razonamiento y respuesta a instrucciones en formato de chat (etiquetas de chat propias del modelo base).
- Capacidad inferida de seguir el formato conversacional gracias al chat vector aplicado durante el ajuste.
- Soporte multilingüe limitado a los tres idiomas declarados: checo, eslovaco e inglés.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo de razonamiento extendido (thinking mode).
- No se documenta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso

- Atención al cliente en checo y eslovaco: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, un nicho donde la oferta de modelos abiertos es reducida. Adecuado por su ajuste específico a `cs` y `sk` frente a modelos generalistas que suelen degradar en lenguas eslavas.
- Asistentes virtuales para administración pública checa o eslovaca: generación de respuestas y resúmenes de documentos en la lengua local, aprovechando el ajuste conversacional y el continued pretraining sobre el modelo base.
- Traducción asistida checo/eslovaco ↔ inglés: el modelo maneja los tres idiomas declarados y puede usarse como base para tareas de traducción o parafraseo, aunque sin garantías de calidad profesional sin evaluación adicional.
- Generación de contenido editorial en checo y eslovaco: redacción de borradores, resúmenes y reescritura de textos, con la ventaja de un coste de inferencia de 3B parámetros activos.
- Chatbots de soporte técnico interno en empresas centroeuropeas: despliegue en infraestructura propia (el modelo es abierto y gated) para entornos con requisitos de soberanía de datos.
- Investigación en NLP para lenguas eslavas occidentales: punto de partida para estudios de fine-tuning, evaluación de chat vectors o comparativas de modelos MoE en idiomas de bajos recursos.
- Prototipado de asistentes conversacionales en inglés con coste reducido: al ser MoE con 3B activos, permite experimentación en GPUs de gama media-alta sin renunciar a la capacidad del backbone de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (30B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 30-35 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 16-20 GB.
- GPU recomendadas para BF16: NVIDIA H100 (80 GB), A100 (80 GB) o múltiples A100 de 40 GB.
- GPU consumer: posible en RTX 4090 (24 GB) únicamente con cuantización de 4 bits y contexto reducido; no cabe en BF16 en ninguna GPU consumer actual.
- Opciones de despliegue: al ser un modelo `transformers` con arquitectura `nemotron_h`, requiere soporte específico en el runtime; vLLM, TGI o llama.cpp solo son viables si han incorporado la arquitectura `nemotron_h`. No se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, se espera un throughput notablemente superior a un modelo denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bull Senuna Nemotron 3.5 Lightning CSSK | 30B / 3B (MoE) | no disponible | cs, sk, en | OpenMDW 1.1 | Gated en HF |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 (base) | 30B / 3B (MoE) | no disponible | no disponible | no disponible | HF |
| Mistral Small 3 (referencia de tamaño similar) | 24B denso | 32K (según versión) | multilingüe | Apache 2.0 | Abierto |
| Qwen2.5-32B (referencia de tamaño similar) | 32B denso | 128K | multilingüe (incluye cs/sk parcialmente) | Apache 2.0 | Abierto |

Nota: los datos de los modelos de referencia se incluyen a título orientativo; no se dispone de benchmarks comparativos publicados para este ajuste concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base de NVIDIA, hereda los sesgos del corpus original de entrenamiento.
- Riesgo de alucinación: no evaluado; el ajuste por RFT y chat vector no garantiza reducción de alucinaciones en dominios especializados.
- Limitaciones de contexto: la longitud de contexto no está documentada en la ficha del repositorio; debe consultarse la model card del modelo base antes de usarlo en producción con ventanas largas.
- Restricciones de licencia: OpenMDW 1.1 es una licencia de pesos abiertos con condiciones; no equivale a Apache 2.0 ni MIT. Es imprescindible revisar los términos antes de uso comercial. Además, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de producción: el modelo tiene solo 3 descargas y 3 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada. No hay benchmarks publicados ni evaluación independiente.
- Arquitectura `nemotron_h`: el soporte en runtimes de inferencia (vLLM, llama.cpp, Ollama) no está confirmado en la información disponible; verificar compatibilidad antes de desplegar.
- Idiomas: fuera de checo, eslovaco e inglés el rendimiento no está garantizado y probablemente sea pobre.
- Tamaño del repositorio (65,8 GB): requiere espacio en disco considerable y descarga lenta; el acceso gated añade fricción al despliegue automatizado.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/ (referencia de la licencia declarada en los metadatos)
