# moomooai/moollm-1.0-air

## Resumen

MooLLM-1.0-Air es un modelo de lenguaje de tipo base (preentrenado, sin ajuste por instrucciones) desarrollado por moomooai. Es el primer miembro de la serie MooLLM y ocupa el escalafón "Air", el más pequeño de la familia, con aproximadamente 6,76 millones de parametros. Su proposito no es competir con los grandes modelos generativos, sino servir como banco de pruebas para experimentacion, despliegue en dispositivos embebidos y prediccion ultrarrápida del siguiente token.

La arquitectura es una implementacion propia de Mamba2, un modelo de espacio de estados (SSM) en lugar del transformer clasico. El entrenamiento se realizo desde cero con el framework Burn y una implementacion personalizada de Mamba2 escrita en Rust, lo que lo convierte en un caso poco habitual dentro del ecosistema Hugging Face, donde dominan las arquitecturas transformer y los pesos derivados de Llama o Mistral.

El modelo solo soporta ingles, se distribuye bajo licencia MIT y esta disponible en formato safetensors y GGUF. Su relevancia actual es doble: por un lado, demuestra que es posible entrenar un SSM funcional en hardware de consumo (una AMD Radeon RX6600) en menos de cuatro horas; por otro, ofrece una base ligera para experimentos de decodificacion especulativa y generacion de texto en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, SSM) |
| Parametros totales | 6.758.568 (~6,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF sin cuantizar (model.gguf); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

MooLLM-1.0-Air emplea Mamba2, una arquitectura de espacio de estados que sustituye la atencion cuadratica del transformer por una recurrencia selectiva con complejidad lineal respecto a la longitud de secuencia. El autor implemento Mamba2 desde cero en Rust sobre el framework Burn, en lugar de partir de una implementacion existente, y el mismo pipeline de entrenamiento genera directamente el fichero GGUF sin cuantizar que se publica en el repositorio.

El entrenamiento se completo en 3 horas, 59 minutos y 21 segundos sobre una AMD Radeon RX6600 con un consumo medio de 50 W (limitado a 100 W). Las emisiones estimadas ascienden a unos 152 g de CO2 para un sistema completo de 100 W en la red electrica rusa. El corpus combina varios subconjuntos de Common Pile: YouTube, StackExchange filtrado, noticias, Wikimedia filtrado y Project Gutenberg filtrado. No se menciona el numero total de tokens procesados ni si hubo fases de RLHF o DPO; al ser un modelo base, se asume que no las hubo. Tampoco se documentan innovaciones adicionales como decodificacion especulativa en el propio modelo.

## Capacidades

- Generacion de texto autoregresiva y completado de secuencias cortas en ingles.
- Prediccion del siguiente token con latencia muy baja, adecuada para prototipos de autocompletado.
- Modelo base sin ajuste por instrucciones: no mantiene conversaciones ni responde preguntas de forma fiable.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito (etiquetas think ausentes).
- Multilingue: solo ingles; el resto de idiomas no estan cubiertos.
- Capacidad de servir como modelo borrador en esquemas de decodificacion especulativa por su tamano reducido.

## Casos de uso

- Experimentacion educativa con arquitecturas SSM: sirve para estudiar el comportamiento de Mamba2 en un modelo pequeno, inspeccionar los pesos y comparar con implementaciones transformer de tamano similar sin necesidad de GPU de gama alta.
- Prediccion ultrarrápida del siguiente token en dispositivos embebidos: con menos de 7 M de parametros, el modelo cabe en memoria de microcontroladores o SBC y puede ejecutarse en CPU para tareas de completado muy acotadas.
- Modelo borrador para decodificacion especulativa: su bajo coste de inferencia permite generar candidatos que un modelo mayor verifica, reduciendo la latencia efectiva en pipelines de generacion.
- Generacion de texto de relleno en pruebas de integracion: util para validar pipelines de transformers, llama.cpp o servidores compatibles con endpoints sin incurrir en costes de modelos grandes.
- Investigacion sobre calidad de datos: al estar entrenado sobre subconjuntos concretos de Common Pile, permite analizar como influye la composicion del corpus en la perplejidad y en la coherencia de las salidas.
- Base para ajuste fino ligero: su licencia MIT y su tamano permiten adaptarlo a dominios especificos (por ejemplo, texto tecnico o literario) en hardware de consumo, aunque la calidad final sera limitada por la escala.
- Prototipado de autocompletado en editores o formularios: integrable via llama.cpp para sugerencias de texto cortas en ingles alli donde no se requiera un modelo conversacional.

## Benchmarks y rendimiento

| Benchmark | Amir: tiny-llm (13 M) | MooLLM-1.0-Air (6,76 M) |
|---|---|---|
| CoderPPL | -43,49689 | -76,8079 |
| HellaSwag | 27,00 | 24,85 |
| MMLU | 22,739 | 24,96 |
| WikiText-2 (-ppl) | -162,4178 | -218,9829 |

El autor advierte que CoderPPL esta fuera de distribucion para MooLLM-1.0-Air, ya que no se incluyeron conjuntos de datos de codigo durante el entrenamiento. Con aproximadamente la mitad de parametros que tiny-llm, el modelo supera a este en MMLU y se mantiene competitivo en el resto de pruebas de modelado del lenguaje, aunque queda por detras en HellaSwag y WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos publicados; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el entrenamiento se realizo en una AMD Radeon RX6600, lo que confirma que hardware de consumo es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp mediante el fichero model.gguf incluido, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles de forma numerica; el autor describe la inferencia como "ultra fast next-token prediction" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MooLLM-1.0-Air | 6,76 M | no disponible | 24,96 | 24,85 | MIT | Hugging Face (safetensors, GGUF) |
| Amir: tiny-llm | 13 M | no disponible | 22,739 | 27,00 | no disponible | Hugging Face |
| MooLLM-1.0-Tiny (anunciado) | ~15 M | no disponible | no disponible | no disponible | MIT (previsto) | no disponible aun |

La comparativa directa se limita al modelo tiny-llm citado por el propio autor, ya que los modelos de menos de 50 M de parametros con benchmarks publicados son escasos. La serie MooLLM anuncia ademas los niveles Tiny (~15 M), Flash (~30 M) y Pro (~50 M), pero solo Air esta disponible en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde preguntas ni mantiene conversaciones; las salidas muestran incoherencias y saltos tematicos frecuentes.
- Riesgo elevado de alucinacion y de texto gramaticalmente incorrecto, como evidencian los ejemplos de la model card.
- Solo soporta ingles; cualquier uso en castellano producira resultados deficientes.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas que requieran ventanas amplias.
- No se han documentado sesgos especificos, pero el corpus de Common Pile (YouTube, noticias, StackExchange, Wikimedia, Gutenberg) puede introducir sesgos de dominio y de registro que no han sido evaluados.
- CoderPPL no es representativo de su rendimiento en codigo, ya que no se entreno con datos de ese dominio.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero el modelo no ofrece garantias de calidad para produccion.
- El consumo y las emisiones reportadas corresponden a una unica configuracion de hardware y red electrica; no deben extrapolarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moomooai/moollm-1.0-air
- Dataset Common Pile (YouTube): https://huggingface.co/datasets/common-pile/youtube
- Dataset Common Pile (StackExchange filtrado): https://huggingface.co/datasets/common-pile/stackexchange_filtered
- Dataset Common Pile (noticias): https://huggingface.co/datasets/common-pile/news
- Dataset Common Pile (Wikimedia filtrado): https://huggingface.co/datasets/common-pile/wikimedia_filtered
- Dataset Common Pile (Project Gutenberg filtrado): https://huggingface.co/datasets/common-pile/project_gutenberg_filtered
- Framework Burn: https://github.com/tracel-ai/burn
- llama.cpp: https://github.com/ggml-org/llama.cpp
