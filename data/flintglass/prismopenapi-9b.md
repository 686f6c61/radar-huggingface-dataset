# flintglass/PrismOpenAPI-9B

## Resumen

PrismOpenAPI-9B es un adaptador LoRA (PEFT) de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por flintglass. Su proposito es la sintesis de especificaciones REST OpenAPI 3.1.0: dado un requisito funcional, el modelo genera documentos OpenAPI validos, limpios respecto a la especificacion 3.1 y con contratos de esquema JSON verificables. Se entrena exclusivamente con el corpus sintetico flintglass/PrismOpenAPI-Hard-Corpus, generado y filtrado mediante un oraculo de ejecucion (openapi-spec-validator y Draft202012Validator) sobre 14 dominios de API.

La relevancia practica del modelo radica en que un adaptador de 0,5 GB sobre un base de 9B consigue un 95,40% de All-Pass@1 en el conjunto de evaluacion PrismOpenAPI-Hard (500 especificaciones, 4.000 validaciones de payload, 4 dominios no vistos), frente al 66,20% del base sin ajustar. Supera en esa tarea especializada a modelos mucho mayores como Qwen3.8-27B, Gemma-4-31B-IT, DeepSeek-V3.2 o GPT-OSS-120B, que se evaluaron zero-shot sin ajuste. La licencia es Apache-2.0 en todo el pipeline (base, adaptador, corpus y cuantizaciones GGUF), lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (modelo base Qwen/Qwen3.5-9B) + adaptador LoRA PEFT |
| Parametros totales | ~9B en el modelo base; el adaptador LoRA ocupa 0,5 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizaciones GGUF publicadas en flintglass/PrismOpenAPI-9B-GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adaptador LoRA PEFT); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste fino supervisado sobre Qwen/Qwen3.5-9B, un transformer autoregresivo de aproximadamente 9.000 millones de parametros. El adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre el modelo base en transformers, y para inferencia local independiente se ofrece una version fusionada en GGUF (compatible con llama.cpp y Ollama).

El entrenamiento se realizo exclusivamente sobre flintglass/PrismOpenAPI-Hard-Corpus, un corpus 100% sintetico de especificaciones REST OpenAPI 3.1.0 verificadas por ejecucion. El corpus cubre 14 dominios de API en entrenamiento y se genero con un pipeline oraculo dual (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que valida cada especificacion con `openapi-spec-validator` (`OpenAPIV31SpecValidator`) y cada payload con `Draft202012Validator`. Los splits de entrenamiento, validacion y test usan dominios REST estrictamente disjuntos. El checkpoint seleccionado fue el de la epoca 2, elegido sobre validation.jsonl (300 tareas, mejor All-Pass@1 de validacion del 91,67%). No se documentan etapas de RLHF o DPO.

## Capacidades

- Generacion de especificaciones OpenAPI 3.1.0 completas y validables a partir de requisitos funcionales.
- Cumplimiento estricto de la especificacion 3.1: cero uso de `nullable: true` heredado de 3.0, con higiene estructural verificada.
- Generacion de esquemas JSON conformes a Draft 2020-12, validados contra payloads de peticion y respuesta visibles y ocultos.
- Diseno de APIs REST: endpoints, parametros, codigos de respuesta, modelos de datos y contratos entre componentes.
- Reduccion de la verbosidad: 431,2 tokens promedio por especificacion frente a 1.186,0 del base sin ajustar (-63,6%).
- Generacion de texto y conversacion (pipeline text-generation, tag conversational heredado del base).
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de contratos OpenAPI en pipelines de diseno de API: dado un documento de requisitos o una descripcion de endpoints, el modelo produce una especificacion 3.1.0 que pasa `openapi-spec-validator` en el 99,60% de los casos, lista para revision humana o para alimentar generadores de codigo y gateways.
- Validacion automatica de payloads en CI/CD: los esquemas generados se validan con Draft202012Validator contra ejemplos de peticion y respuesta, de modo que el contrato puede integrarse en pruebas de contrato sin retoques manuales.
- Migracion de especificaciones OpenAPI 3.0 a 3.1: el modelo evita `nullable: true` y genera construcciones nativas de 3.1 (por ejemplo, tipos unidos), lo que simplifica la actualizacion de contratos heredados.
- Documentacion de APIs existentes: a partir de una descripcion de recursos y operaciones, se obtiene una especificacion completa y compacta (431 tokens de media) que sirve como borrador para portales de desarrolladores.
- Generacion de mocks y clientes tipados: los esquemas JSON generados alimentan generadores de stubs, SDKs y servidores mock, ya que los payloads de ejemplo se validan contra el propio esquema.
- Asistencia a equipos de plataforma en revision de contratos: el modelo puede proponer correcciones de estructura y contratos entre endpoints en 14 dominios de API distintos, con un 95,60% de acierto en payloads ocultos no vistos durante el entrenamiento.
- Prototipado rapido de APIs internas: al ejecutarse como adaptador LoRA de 0,5 GB sobre un base de 9B, puede desplegarse en infraestructura modesta para generar borradores de especificacion en entornos de desarrollo.

## Benchmarks y rendimiento

Evaluacion sobre PrismOpenAPI-Hard (`hard_test`, n = 500 especificaciones / 4.000 validaciones de payload, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 | Valid 3.1.0 | 3.1 Clean | Vis-4 | Hid-4 | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismOpenAPI-9B (ajustado, ep. 2) | 95,40% | 99,60% | 99,60% | 98,40% | 95,60% | 431,2 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 66,20% | 97,60% | 82,40% | 87,60% | 72,60% | 1.186,0 |
| Qwen3.8-27B | 93,20% | 98,20% | 98,20% | 97,00% | 94,00% | 1.107,0 |
| Gemma-4-31B-IT | 89,00% | 94,80% | 94,80% | 92,00% | 89,60% | 1.071,6 |
| DeepSeek-V3.2 | 88,60% | 98,60% | 98,40% | 96,00% | 89,80% | 1.049,5 |
| GPT-OSS-120B | 88,40% | 98,60% | 98,40% | 94,60% | 89,60% | 1.029,7 |
| Qwen3.6-35B-A3B | 7,60% | 68,40% | 67,80% | 8,00% | 7,80% | 1.143,8 |

Los modelos de referencia (Qwen3.8-27B, Gemma-4-31B-IT, DeepSeek-V3.2, GPT-OSS-120B, Qwen3.6-35B-A3B) se evaluaron zero-shot sin ajuste sobre este corpus. El adaptador mejora al base en +29,20 puntos de All-Pass@1 y reduce los tokens medios un 63,6%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,5 GB; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18-20 GB de VRAM, y en cuantizacion GGUF de 4 bits alrededor de 5-6 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bf16; RTX 4090 24 GB para bf16 justo o cuantizaciones de 8 bits; RTX 3090/4080/4070 Ti para GGUF 4-5 bits.
- Cabe en GPU de consumo: si, mediante las cuantizaciones GGUF publicadas en flintglass/PrismOpenAPI-9B-GGUF.
- Opciones de despliegue: transformers + PEFT para el adaptador LoRA; llama.cpp y Ollama para la version GGUF; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Como referencia de coste, el modelo genera 431,2 tokens promedio por especificacion frente a 1.186,0 del base, lo que reduce el tiempo de generacion en proporcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismOpenAPI-Hard) | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flintglass/PrismOpenAPI-9B | ~9B + LoRA (0,5 GB) | no disponible | 95,40% | 431,2 | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 66,20% | 1.186,0 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 93,20% | 1.107,0 | no disponible | no disponible (evaluado via OpenRouter) |
| Gemma-4-31B-IT | 31B | no disponible | 89,00% | 1.071,6 | no disponible | no disponible (evaluado via OpenRouter) |
| DeepSeek-V3.2 | no disponible | no disponible | 88,60% | 1.049,5 | no disponible | no disponible (evaluado via OpenRouter) |
| GPT-OSS-120B | 120B | no disponible | 88,40% | 1.029,7 | no disponible | no disponible (evaluado via OpenRouter) |

La comparacion no es homogenea: los modelos de referencia se evaluaron zero-shot, mientras que PrismOpenAPI-9B esta ajustado especificamente sobre el corpus de la tarea. El modelo mas cercano en tamano, Qwen3.5-9B sin ajustar, queda 29,20 puntos por debajo. No hay datos de contexto ni de licencia de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy especializado: el ajuste esta orientado a la sintesis de especificaciones OpenAPI 3.1.0; el rendimiento en otras tareas de generacion de texto no esta evaluado y puede degradarse respecto al base.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Corpus 100% sintetico: los datos de entrenamiento y evaluacion se generaron con un pipeline oraculo de dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b); los sesgos de esos generadores pueden trasladarse al modelo, y la evaluacion mide fidelidad al generador sintetico, no a APIs reales.
- Riesgo de alucinacion: aunque el 99,60% de las especificaciones generadas son validas segun el validador, la validez sintactica no garantiza que el contrato refleje correctamente los requisitos funcionales; se recomienda revision humana en produccion.
- Cobertura de dominios: el entrenamiento cubre 14 dominios de API y la evaluacion 4 dominios no vistos; el comportamiento en dominios muy alejados (por ejemplo, APIs con requisitos de seguridad complejos o protocolos no REST) no esta documentado.
- Contexto maximo: no disponible en la informacion proporcionada; especificaciones muy extensas podrian truncarse.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen/Qwen3.5-9B debe verificarse por separado en su propia model card.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- El repositorio principal contiene solo el adaptador LoRA; para inferencia local independiente es necesario usar el repositorio GGUF o cargar el base Qwen3.5-9B junto con el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismOpenAPI-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismOpenAPI-9B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
