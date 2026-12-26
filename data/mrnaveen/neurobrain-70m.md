# MrNaveen/NeuroBrain-70M

## Resumen

NeuroBrain-70M es un modelo de lenguaje causal de 74,41 millones de parametros desarrollado por el usuario independiente MrNaveen y publicado en Hugging Face bajo licencia Apache-2.0. Se presenta como una arquitectura hibrida propia denominada HybridBrain-V2, disenada para lograr un escalado lineal O(N) en computo y un cache KV de memoria constante O(1), en contraste con la atencion completa cuadratica O(N²) de los transformers estandar.

El modelo combina atencion local de ventana deslizante de 128 tokens con RoPE para la sintaxis de corto alcance y una memoria asociativa de largo alcance basada en fast weights hebrianas de bajo rango troceadas. El vocabulario es de 16.384 tokens con un tokenizador SentencePiece BPE propio, la dimension oculta es de 640 y consta de 12 bloques hibridos con FFN SwiGLU.

Su relevancia actual es experimental: es un ejercicio de arquitectura desde cero en PyTorch, con preentrenamiento en dos fases (1.000 millones y 300 millones de tokens) seguido de SFT sobre 67.631 pares de instrucciones en ingles. Con 99 descargas y 0 likes en el Hub, su utilidad practica es limitada frente a modelos establecidos, pero sirve como referencia reproducible de diseno hibrido a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2: transformer hibrido con atencion local de ventana deslizante (128 tokens, RoPE) y memoria de fast weights hebrianas de bajo rango; FFN SwiGLU con RMSNorm |
| Parametros totales | 74.849.420 (embeddings de entrada y salida atados; la model card indica 74,41M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 con safetensors, aproximadamente 149 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); libreria propia `neurobrain-llm` distribuida en PyPI |

Especificaciones de detalle de la arquitectura indicadas por el autor:

| Componente | Valor |
|---|---|
| Tokenizador | SentencePiece BPE propio, vocabulario de 16.384 |
| embed_dim | 640 |
| num_layers | 12 bloques hibridos (res_scale = 1 / sqrt(2 * num_layers)) |
| Atencion local | 10 cabezas, head_dim 64, ventana de 128 tokens, RoPE |
| Memoria asociativa | Fast weights hebrianas de bajo rango troceadas: rank 192, decay 0,98, alpha 0,1, chunk_size 128, con puerta sigmoide aprendida |
| FFN | SwiGLU, mlp_ratio 2,8, hidden_dim 1792, RMSNorm |

## Arquitectura y entrenamiento

El modelo se entrena desde inicializacion aleatoria (loss de entropia cruzada inicial de aproximadamente 9,86) en tres fases. La fase 1 de preentrenamiento fundacional consume 1.000 millones de tokens de una mezcla de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, y reduce la loss de validacion de 9,86 a 3,0167 (loss de test 3,0966). La fase 2, un cooldown de gramatica y coherencia con 300 millones de tokens compuestos por 50 % Cosmopedia-v2, 30 % FineWeb-Edu y 20 % SimpleStories, mejora la loss de validacion a 2,6479 y la de test a 2,6284 (perplejidad 13,85). La fase 3 aplica SFT sobre 67.631 pares de instrucciones y preguntas y respuestas en ingles libres de `<unk>`, procedentes de yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots y mrdbourke/queensland-ai-meetup-sft-v2, con enmascarado de tokens de prompt.

La innovacion tecnica principal es la combinacion de dos mecanismos de mezcla: atencion causal de ventana deslizante para dependencias locales y una memoria de fast weights hebrianas de bajo rango aplicada por trozos de 128 tokens, con decaimiento 0,98 y puerta sigmoide aprendida, que proporciona recall asociativo de largo alcance con coste lineal. Segun la model card, esto permite un cache KV de tamano constante O(1) y un escalado computacional O(N). No se indica en la informacion disponible el uso de RLHF o DPO; el ajuste tras el preentrenamiento es exclusivamente SFT supervisado.

## Capacidades

- Generacion de texto causal en ingles, con modo base de continuacion de texto y modo instruct/chat mediante `generate_reply`.
- Seguimiento basico de instrucciones y conversacion de un solo turno o multi-turno corto tras el SFT (contexto de 512 tokens en el ajuste).
- Razonamiento de sentido comun fisico basico en evaluacion zero-shot (PIQA, 63,5 % de precision).
- Respuestas de ciencias de primaria en evaluacion zero-shot (ARC-Easy, 39,5 % de precision).
- Generacion de texto narrativo y educativo, coherente con su mezcla de preentrenamiento (cuentos e contenido educativo).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- Multilingue: no; solo ingles.
- Capacidad especial: arquitectura hibrida de memoria asociativa de largo alcance con ventana local, y paquete Python propio `pip install neurobrain-llm`.

## Casos de uso

- Prototipado de arquitecturas lineales en investigacion: el modelo sirve para validar empiricamente el diseno HybridBrain-V2 (atencion local mas fast weights hebrianas) a una escala pequena (74,8M) y con licencia permisiva. Su codigo y pesos permiten reproducir, modificar y ablar el mecanismo de memoria de bajo rango sin necesidad de grandes recursos.
- Generacion de texto narrativo corto en ingles: con 1.024 tokens de contexto en preentrenamiento, es adecuado para continuar cuentos o parrafos; la continuacion con `generate_text` y una temperatura de 0,65 produce fragmentos coherentes dentro de su ventana de 1.024 tokens.
- Asistente de preguntas y respuestas en ingles para dominios educativos muy acotados: el SFT sobre Alpaca, Dolly y no_robots le permite responder preguntas sencillas con prompts de sistema y de usuario, siempre que las respuestas no requieran conocimiento factual extenso ni contexto largo.
- Evaluacion comparativa de mecanismos de atencion: como el modelo declara un cache KV de tamano constante, sirve para medir costes reales de memoria y tiempo de inferencia en secuencias que se acercan a su limite de 512-1.024 tokens frente a transformers cuadraticos del mismo tamano.
- Demostracion educativa y docencia: la estructura hibrida explicada en la model card (ventana de 128, fast weights de rango 192, decay 0,98) y el codigo en PyTorch permiten ilustrar en clase el funcionamiento de atencion local y memoria asociativa, junto con el flujo de preentrenamiento en fases y SFT.
- Generacion de texto de relleno o borradores en ingles en pipelines experimentales: con sus 149 MB de pesos en bfloat16 y un paquete Python ligero, puede desplegarse en entornos sin GPU para datos sinteticos o pruebas de formatos de prompt, siempre que no se exija fiabilidad factual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el model-index de la model card:

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling (fase 2 base) | MrNaveen/HybridBrain, split de test education and stories (16K BPE) | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (fase 2 base) | MrNaveen/HybridBrain, split de test education and stories (16K BPE) | Test Perplexity | 13,85 |
| Razonamiento fisico de sentido comun zero-shot | baber/piqa, split validation | Zero-Shot Accuracy | 63,5 |
| Ciencias de primaria zero-shot | allenai/ai2_arc, split test (ARC-Easy) | Zero-Shot Accuracy | 39,5 |
| Instrucciones y chat (SFT) | MrNaveen/HybridBrain, split de validacion multi-fuente filtrado | SFT Validation Loss | 2,2643 |
| Instrucciones y chat (SFT) | MrNaveen/HybridBrain, split de validacion multi-fuente filtrado | SFT Validation Perplexity | 9,62 |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K, HellaSwag u otros benchmarks estandar, ni comparaciones contra modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 149 MB en bfloat16 (74,85M parametros). En float32 serian aproximadamente 300 MB; con cuantizacion de 8 bits o 4 bits (si se implementara, no disponible) las cifras rondarian los 75 MB y 40 MB respectivamente.
- Cabe en cualquier GPU de consumo actual, incluida una RTX 3060 de 12 GB, una RTX 4060 de 8 GB o incluso GPU integradas con memoria compartida; tambien en CPU.
- GPU recomendadas: no hay requisitos especificos indicados; para entrenamiento o fine-tuning, las 149 MB de pesos permiten usar RTX 4090, A100 o H100 sin limitacion de memoria, aunque el tamano de lote y la longitud de secuencia de 1.024 condition el consumo.
- Opciones de despliegue: la libreria oficial `neurobrain-llm` en PyPI (clase `NeuroBrainForCausalLM` y `NeuroBrainTokenizer`), con inferencia en PyTorch; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF no esta disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles; no se incluyen mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

Se compara con modelos de la misma categoria (modelos de lenguaje pequenos, alrededor de 70M de parametros, en ingles y con licencia permisiva). Los datos de los modelos alternativos se dan a partir de especificaciones publicas conocidas; para cualquier dato no verificado en esta informacion se indica no disponible.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroBrain-70M (HybridBrain-V2) | 74,85M | 1.024 preentrenamiento / 512 SFT | Perplejidad 13,85 (split propio); PIQA 63,5; ARC-Easy 39,5 | Apache-2.0 | Hugging Face (99 descargas) y PyPI |
| Pythia-70M (EleutherAI) | 70M | 2.048 | Benchmarks publicos no comparables directamente; no disponible en esta fuente | Apache-2.0 | Hugging Face, ampliamente usado |
| GPT-2 124M (OpenAI) | 124M | 1.024 | No disponible en esta fuente | Licencia MIT (pesos modificados) | Hugging Face y multiples frameworks |
| SmolLM-135M (Hugging Face) | 135M | 2.048 | No disponible en esta fuente | Apache-2.0 | Hugging Face, soporte en llama.cpp y Transformers |

La principal diferencia de NeuroBrain-70M frente a las alternativas es su arquitectura hibrida de coste lineal, pero tambien su menor contexto (1.024 y 512 tokens) y la ausencia de un ecosistema de despliegue estandar (no soporta Transformers). Una comparativa numerica de rendimiento contra Pythia-70M o SmolLM no esta disponible en la informacion proporcionada, y los datos propios de NeuroBrain-70M no estan verificados por terceros.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue ni datos de evaluacion en castellano; su uso para contenido en espanol produciria resultados deficientes.
- Ventana de contexto muy limitada: 1.024 tokens en la fase base y 512 tokens en la version SFT, lo que restringe conversaciones multi-turno, documentos largos y tareas de recuperacion dentro del prompt.
- Riesgo elevado de alucinacion: con 74,85M de parametros y 1.300 millones de tokens de preentrenamiento, el conocimiento factual es muy escaso; no debe usarse para preguntas factuales sin verificacion.
- Rendimiento modesto en tareas de razonamiento: ARC-Easy zero-shot en 39,5 % y PIQA en 63,5 % estan por debajo o cerca de lo esperable en modelos de este tamano, lo que limita aplicaciones que exijan razonamiento.
- Licencia Apache-2.0 permisiva, sin restricciones conocidas para uso comercial; sin embargo, el autor no ofrece garantias ni soporte y los benchmarks declarados no estan verificados.
- Dependencia de una libreria propia poco extendida (`neurobrain-llm`) y de una arquitectura custom: no es compatible de forma nativa con Transformers, vLLM, llama.cpp, Ollama ni TGI, lo que complica la integracion en infraestructura estandar.
- No dispone de tool calling, agentes, vision ni modo de razonamiento; no sirve para pipelines que requieran function calling o capacidades multimodales.
- Adopcion muy baja (99 descargas, 0 likes) y modelo recien creado (diciembre de 2026), por lo que la comunidad no ha reportado casos de uso en produccion ni erratas.
- El SFT se realizo con 512 tokens de contexto y enmascarado de prompt; el comportamiento fuera de ese formato de chat puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-70M
- Modelo instruct: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo base: https://huggingface.co/MrNaveen/NeuroBrain-Base-70M
- Paquete PyPI: `pip install neurobrain-llm` (no se proporciona URL directa en la informacion disponible)
- Dataset del autor: MrNaveen/HybridBrain (referenciado en el model-index; no se proporciona URL directa)
- Datasets de entrenamiento: HuggingFaceFW/fineweb-edu, SimpleStories/SimpleStories, HuggingFaceTB/cosmopedia-v2, yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots, mrdbourke/queensland-ai-meetup-sft-v2
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada
