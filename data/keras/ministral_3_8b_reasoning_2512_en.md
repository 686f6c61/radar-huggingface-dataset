# keras/ministral_3_8b_reasoning_2512_en

## Resumen

Ministral 3 8B Reasoning es la variante de razonamiento del modelo de 8 mil millones de parametros de la familia Ministral 3, publicada por Mistral AI y portada a KerasHub por el equipo de Keras. Se trata de un modelo multimodal que combina un decodificador de texto de 8,4B de parametros con un codificador visual Pixtral de 0,4B, alcanzando un total de 8,92B de parametros en 34 capas. Acepta entradas de texto e imagen y soporta una ventana de contexto de 256k tokens.

La variante *reasoning* esta entrenada para razonar paso a paso, lo que la orienta a tareas de matematicas, programacion y STEM. Ademas, al igual que las variantes instruct, soporta system prompts, function calling nativo y salida en JSON, lo que la hace apta para flujos agenticos. El checkpoint aqui descrito es la conversión a KerasHub del modelo original de Mistral AI, servida mediante la arquitectura Mistral3 con embeddings rotatorios escalados por YaRN.

Este repositorio concreto (`keras/ministral_3_8b_reasoning_2512_en`) es una conversión de pesos para su uso con la libreria `keras-hub`, no el checkpoint original de Mistral AI. Su relevancia radica en que permite ejecutar el modelo con Keras sobre backends JAX, TensorFlow o PyTorch, lo que facilita la integracion en pipelines ya existentes en el ecosistema Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (Mistral3) con codificador visual Pixtral y embeddings rotatorios escalados por YaRN |
| Parametros totales | 8,92B (8,4B decodificador de texto + 0,4B codificador visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (segun la model card de la familia) |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | no disponible (repositorio de 18,7 GB para KerasHub) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 34 capas con 8,4B de parametros en el decodificador de texto, acoplada a un codificador visual Pixtral de 0,4B que procesa imagenes como tokens adicionales. La familia Ministral 3 emplea embeddings rotatorios escalados mediante YaRN, lo que permite extender la ventana de contexto hasta 256k tokens. La variante *reasoning* ha sido entrenada especificamente para generar cadenas de razonamiento paso a paso antes de la respuesta final, orientada a matematicas, codigo y tareas STEM.

La model card de la familia indica que existe una version base (pretrained), una instruct y una reasoning para cada tamano (3B, 8B, 14B). No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas para la variante reasoning. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento paso a paso (thinking mode) orientado a matematicas, programacion y STEM.
- Procesamiento multimodal: acepta imagenes junto a texto mediante el marcador `[IMG]` en el prompt.
- Soporte de system prompts para definir el rol y las restricciones del modelo.
- Function calling nativo y salida estructurada en JSON, apto para flujos agenticos.
- Capacidades multilingues en mas de una decena de idiomas, incluyendo espanol, frances, aleman, italiano, portugues, chino, japones, coreano y arabe.
- Generacion por lotes (batched prompts) y muestreo configurable (greedy, top-k con temperatura).
- Ajuste fino sobre lotes mediante `fit()` en KerasHub.

## Casos de uso

- **Razonamiento matematico asistido**: el modelo puede resolver problemas paso a paso y explicar el procedimiento, util en herramientas educativas o de validacion de calculos en entornos financieros.
- **Generacion y revision de codigo**: gracias a su entrenamiento en razonamiento y su soporte de function calling, puede integrarse en pipelines de CI/CD para sugerir parches, explicar errores o generar tests.
- **Analisis de documentos con imagenes**: al aceptar entradas visuales, puede extraer informacion de capturas, diagramas o formularios y combinarla con texto en un mismo prompt.
- **Agentes automatizados multi-paso**: la salida JSON y el function calling nativo permiten encadenar llamadas a herramientas en flujos agenticos con contexto largo de hasta 256k tokens.
- **Atencion al cliente tecnica**: con 256k de contexto puede gestionar conversaciones multi-turno extensas y mantener el hilo de incidencias complejas, incluyendo capturas de pantalla del usuario.
- **Investigacion y prototipado en Keras**: su integracion con `keras-hub` permite experimentar con fine-tuning y despliegue sobre backends JAX, TensorFlow o PyTorch sin salir del ecosistema Keras.
- **Traduccion y localizacion multilingue**: cubre los principales idiomas europeos y asiaticos, adecuado para tareas de traduccion tecnica con matices.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18 GB solo para pesos, mas overhead de KV cache para contextos largos; con 256k de contexto la memoria adicional puede ser muy elevada.
- Cuantizacion a 8 bits: en torno a 9-10 GB; a 4 bits: en torno a 5-6 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo en fp16; RTX 4090 (24 GB) viable en fp16 para contextos moderados o con cuantizacion para contextos largos.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) si se usa cuantizacion y se limita la longitud de contexto.
- Opciones de despliegue: KerasHub (`keras_hub.models.Mistral3CausalLM`), con backends JAX, TensorFlow o PyTorch. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral 3 8B Reasoning (este) | 8,92B | 256k | Si (Pixtral) | Apache 2.0 | Variante reasoning, function calling y JSON |
| Ministral 3 3B Reasoning | 3,85B | 256k | Si | Apache 2.0 | Menor huella, mismo contexto |
| Ministral 3 14B Reasoning | 13,95B | 256k | Si | Apache 2.0 | Mayor capacidad, mas VRAM |
| Ministral 3 8B Instruct | 8,92B | 256k | Si | Apache 2.0 | Orientado a chat, sin thinking mode explicito |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos generativos, especialmente en cadenas de razonamiento largas; conviene validar las salidas en produccion.
- La variante reasoning puede generar cadenas de pensamiento extensas, lo que incrementa el consumo de tokens y la latencia.
- No se detalla en la informacion proporcionada la composicion del dataset de entrenamiento ni los sesgos conocidos; se recomienda auditoria previa a usos sensibles.
- El contexto de 256k es amplio pero el coste de KV cache crece con la longitud; no equivale a comprension perfecta de documentos muy largos.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del checkpoint original de Mistral AI por si hubiera condiciones adicionales no reflejadas aqui.
- Este repositorio es una conversion para KerasHub; para produccion a gran escala puede ser preferible el checkpoint original de Mistral AI con soporte de motores de inferencia especializados.
- El soporte de cuantizacion y de motores como vLLM o llama.cpp no esta confirmado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/ministral_3_8b_reasoning_2512_en
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Model card de la familia Ministral 3 (Mistral AI): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Sitio de Mistral AI: https://mistral.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
