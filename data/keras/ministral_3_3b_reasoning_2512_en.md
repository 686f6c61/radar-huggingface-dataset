# keras/ministral_3_3b_reasoning_2512_en

## Resumen

Ministral 3 es una familia de modelos de lenguaje multimodales de pequeno tamano publicada por Mistral AI para despliegue en el borde y en entornos con recursos limitados. La variante recogida en esta ficha es el checkpoint de razonamiento de 3B, empaquetado por el equipo de Keras en formato KerasHub bajo el identificador `keras/ministral_3_3b_reasoning_2512_en`. El modelo combina un decodificador de texto de 3,4B parametros con un codificador visual Pixtral de 0,4B, alcanzando 3,85B parametros totales en 26 capas, y acepta imagenes junto a texto.

La relevancia de esta ficha radica en que ofrece una via de acceso al modelo original de Mistral AI a traves de Keras 3 y KerasHub, con soporte para los backends JAX, PyTorch y TensorFlow. Esto permite cargar los pesos con `Mistral3CausalLM.from_preset()` y ejecutar generacion de texto, generacion condicionada por imagen y ajuste fino ligero sin salir del ecosistema Keras. El modelo soporta una ventana de contexto de 256k tokens y decenas de idiomas, incluidos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.

La variante `reasoning` esta entrenada para razonar paso a paso en tareas de matematicas, codigo y STEM, y anade soporte de system prompts, function calling nativo y salida JSON para uso agentico. Los pesos originales se publican bajo licencia Apache 2.0, aunque la model card del repositorio de Keras no declara explicitamente la licencia del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3) con codificador visual Pixtral y embeddings rotatorios escalados con YaRN |
| Parametros totales | 3,85B (3,4B decodificador de texto + 0,4B codificador visual) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano, arabe (segun model card del modelo original) |
| Licencia | Apache 2.0 para los pesos originales; licencia del repo Keras no disponible |
| Formato de pesos | Preset KerasHub (no se especifica safetensors/GGUF en la model card) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral3 implementada en KerasHub: un decodificador causal de 26 capas con 3,4B parametros acoplado a un codificador visual Pixtral de 0,4B que transforma imagenes en tokens insertados en la secuencia de entrada mediante el marcador `[IMG]`. Los embeddings rotatorios estan escalados con YaRN, lo que habilita la ventana de contexto de 256k tokens. La familia completa se ofrece en tres tamanos (3B, 8B y 14B) y tres variantes por tamano: base, instruct y reasoning.

La variante `reasoning` se entrena especificamente para generar cadenas de razonamiento paso a paso antes de la respuesta final, orientadas a matematicas, programacion y tareas STEM. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la descripcion de la familia y a los presets ofrecidos por el equipo de Keras.

## Capacidades

- Generacion de texto autoregresiva con prompts simples y por lotes.
- Razonamiento paso a paso en matematicas, codigo y disciplinas STEM (variante reasoning).
- Comprension de imagenes: acepta una o varias imagenes por prompt mediante marcadores `[IMG]`.
- Soporte de system prompts, function calling nativo y salida JSON para flujos agenticos (segun la model card del modelo original).
- Capacidades multilingues en ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Ajuste fino ligero mediante `fit()` sobre lotes pequenos dentro del ecosistema Keras.
- Muestreo configurable: greedy, top-k con temperatura y otros samplers de KerasHub.
- Integracion con los backends JAX, PyTorch y TensorFlow a traves de Keras 3.

## Casos de uso

- Asistente de razonamiento matematico en el borde: el modelo puede resolver problemas paso a paso en dispositivos con recursos limitados, aprovechando su tamano de 3,85B y su entrenamiento especifico en reasoning.
- Analisis de documentos con imagenes: introduciendo capturas, diagramas o tablas como imagenes con `[IMG]`, el modelo responde preguntas sobre el contenido sin necesidad de OCR externo.
- Generacion de codigo asistida: la variante reasoning produce explicaciones y soluciones de codigo paso a paso, adecuada para integrarse en editores o pipelines de revision.
- Agentes con function calling: el soporte nativo de tool calling y salida JSON permite construir agentes que consulten APIs y devuelvan respuestas estructuradas.
- Atencion al cliente multilingue: la ventana de 256k tokens y el soporte de una decena de idiomas permiten gestionar conversaciones largas con contexto acumulado.
- Prototipado e investigacion en Keras: el preset de KerasHub facilita experimentar con ajuste fino y evaluacion sin gestionar conversiones de pesos manualmente.
- Tutoria STEM multimodal: combinando texto e imagenes de pizarras o graficos, el modelo puede explicar conceptos de fisica o matematicas con razonamiento detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo original de Mistral AI para consultar benchmarks, pero no incluye cifras en el repositorio de Keras.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 256k el consumo de cache KV crece de forma significativa.
- Cuantizacion: la model card no documenta formatos de cuantizacion; para despliegue en consumer GPU seria necesario convertir los pesos a formatos como GGUF o AWQ mediante herramientas externas.
- GPU recomendadas: para fp16, una GPU con 16 GB o mas (RTX 4090, A100 40GB, H100) permite cargar el modelo con margen; para contexto largo se recomienda A100/H100 por memoria.
- Consumer GPU: cabe en GPUs de 16-24 GB en fp16 con contexto moderado; en 8-12 GB requeriria cuantizacion a 8 o 4 bits no documentada en el repo.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch o TensorFlow; vLLM, llama.cpp, Ollama o TGI no estan documentados para este preset concreto y requeririan conversion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B reasoning (esta ficha) | 3,85B | 256k | Texto + imagen | Apache 2.0 (pesos originales) | KerasHub, HF |
| Ministral 3 8B reasoning | 8,92B | 256k | Texto + imagen | Apache 2.0 (pesos originales) | KerasHub, HF |
| Ministral 3 14B reasoning | 13,95B | 256k | Texto + imagen | Apache 2.0 (pesos originales) | KerasHub, HF |

La model card no proporciona comparaciones con modelos de otros fabricantes. Las alternativas mas directas dentro de la propia familia son los tamanos 8B y 14B, que comparten arquitectura, contexto y variantes, diferenciandose en capacidad y requisitos de hardware.

## Limitaciones y advertencias

- La model card del repositorio de Keras no declara licencia explicita para el empaquetado; verificar la licencia antes de uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos web es probable que herede sesgos de esos datos.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas factuales y en contextos largos.
- La ventana de 256k tokens requiere mucha memoria para cache KV; el rendimiento practico puede degradarse en contextos muy extensos.
- El soporte multilingue se declara para una decena de idiomas; idiomas fuera de esa lista pueden tener calidad reducida.
- No se documentan formatos de cuantizacion ni pipelines de despliegue alternativos (vLLM, llama.cpp), lo que limita el despliegue fuera de Keras.
- El modelo esta orientado a razonamiento paso a paso, lo que puede aumentar la latencia y el consumo de tokens frente a variantes instruct.
- La informacion sobre datos de entrenamiento, RLHF y evaluaciones es escasa en el repositorio de Keras; para produccion conviene consultar la model card original de Mistral AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/ministral_3_3b_reasoning_2512_en
- Model card original de Mistral AI: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Sitio de Mistral AI: https://mistral.ai/
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Codigo de KerasHub (licencia): https://github.com/keras-team/keras-hub/blob/master/LICENSE
