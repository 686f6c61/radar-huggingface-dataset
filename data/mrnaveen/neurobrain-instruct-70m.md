# MrNaveen/NeuroBrain-Instruct-70M

## Resumen
NeuroBrain-Instruct-70M es un modelo de lenguaje de generacion de texto de 74,41 millones de parametros, desarrollado por MrNaveen, disenado y entrenado desde cero en PyTorch. Pertenece a la familia HybridBrain-V2, una arquitectura hibrida que combina atencion local de ventana deslizante con memoria asociativa hebbiana de bajo rango por bloques, con el objetivo de lograr un coste computacional lineal O(N) y un cache KV de memoria constante O(1).
Resuelve una de las limitaciones estructurales de los transformers clasicos — el crecimiento cuadratico del atencion y del cache KV con la longitud de la secuencia — sustituyendo parte del mecanismo de atencion por un mecanismo de pesos rapidos hebbianos con decaimiento. Proviene de una pipeline en tres fases (pretraining de 1.0B tokens, cooldown de 300M tokens y SFT sobre 67.631 pares filtrados) y se distribuye con licencia Apache 2.0.
Su relevancia es principalmente experimental: es un ejemplo abierto de arquitectura lineal hibrida a escala de 70M de parametros, con ventana de contexto de 1024 tokens en pretraining y 512 en SFT, distribuido en safetensors con una libreria propia (`neurobrain-llm`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida lineal HybryBrain-V2: atencion local de ventana deslizante (RoPE) + memoria hebbiana de pesos rapidos de bajo rango por bloques |
| Parametros totales | 74,41 M (metadatos del Hub: 74.849.420) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (pretraining) / 512 tokens (SFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB; pesos en bfloat16 de aproximadamente 149 MB) |

Parametros arquitectonicos detallados, segun la model card:

| Componente | Valor |
|---|---|
| Vocabulario | 16.384 (tokenizer SentencePiece BPE propio) |
| Dimensión oculta (`embed_dim`) | 640 |
| Capas | 12 bloques hibridos (res_scale = 1 / sqrt(2 * num_layers)) |
| Cabeceras de atencion | 10, `head_dim` 64, ventana 128 tokens, RoPE |
| Memoria hebbiana | `rank` 192, `decay` 0,98, `alpha` 0,1, `chunk_size` 128, con gating sigmoide aprendido |
| FFN | SwiGLU con `mlp_ratio` 2,8 (`hidden_dim` 1792) + RMSNorm |
| Embeddings | Entrada y salida enlazados (tied) |

## Arquitectura y entrenamiento
La arquitectura descrita en la model card es un bloque hibrido repetido 12 veces que separa la mezcla local de sintaxis (atencion causal de ventana deslizante de 128 tokens con RoPE) de la recuperacion asociativa de largo alcance (memoria de pesos rapidos hebbiana de bajo rango, en bloques de 128 tokens, con factor de decaimiento 0,98 y factor alpha 0,1, controlada por gating sigmoide aprendido). El resultado, segun el autor, es un escalado de computo lineal O(N) y un cache KV de memoria constante O(1), en lugar del escalado cuadratico O(N^2) de un transformer estandar. El FFN es SwiGLU con RMSNorm y los embeddings de entrada y salida estan enlazados, lo que explica los 74,41M de parametros totales.
El entrenamiento parte de inicializacion aleatoria (perdida inicial de aproximadamente 9,86) y consta de tres fases: la fase 1 de pretraining foundational usa 1.0B tokens de una mezcla educativa y narrativa (FineWeb-Edu, SimpleStories, Wikipedia y PG-19) y lleva la perdida de validacion a 3,0167 (perdida de test: 3,0966); la fase 2, un cooldown de gramatica y coherencia de 300M tokens con 50% Cosmopedia-v2, 30% FineWeb-Edu y 20% SimpleStories, reduce la perdida de test a 2,6284 (perplejidad 13,85); la fase 3 es un SFT con 67.631 pares de instrucciones y Q&A en ingles sin `<unk>`, con enmascaramiento de tokens de prompt, procedentes de Alpaca-Cleaned, Databricks Dolly-15k, No Robots y Queensland AI Meetup SFT v2, que fija la perdida de validacion en 2,2643 (perplejidad 9,62). No se informa en la informacion disponible de uso de RLHF ni de DPO; el unico alineamiento documentado es supervision sobre pares de instrucciones.

## Capacidades
- Generacion de texto causal en ingles con tarea de `text-generation`.
- Instrucciones y chat de un turno o multirreno corto mediante `generate_reply`, con mensaje de sistema configurable.
- Razonamiento fisico de sentido comun en nivel elemental (PIQA zero-shot, 63,5% de acierto) y ciencias escolares basicas (ARC-Easy zero-shot, 39,5% de acierto).
- Continuacion de texto y generacion narrativa (uso del modelo base con `generate_text`).
- Capacidad de recuperacion asociativa de largo alcance dentro de la ventana de contexto gracias a la memoria hebbiana, en lugar de atencion densa.
- Decodificacion controlada con `temperature`, `top_k`, `top_p` y `repetition_penalty`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes, de multi-step reasoning ni de modo de razonamiento tipo thinking.
- No se documentan capacidades de vision, audio ni otras modalidades.
- No se documentan capacidades multilingues; la model card declara solo ingles.

## Casos de uso
- Prototipado rapido de asistentes conversacionales de dominio acotado: con 512 tokens de contexto en SFT, encaja en dialogos de un turno o intercambios muy cortos y cabe en una sola GPU de consumo para pruebas iterativas.
- Experimentacion en arquitecturas lineales: es un punto de partida abierto (Apache 2.0, safetensors, PyTorch) para medir coste O(N) y cache KV constante frente a un transformer de tamano comparable en tareas de comparacion.
- Generacion de narrativa breve y continuacion de textos: el modelo base, entrenado con SimpleStories y FineWeb-Edu, permite completar prompts narrativos con `max_new_tokens` de 100 a 120 y parametros de decodificacion predefinidos.
- Clasificacion o evaluacion zero-shot en tareas de sentido comun elemental: el modelo declara resultados en PIQA, por lo que sirve como linea base didactica de evaluacion sin fine-tuning adicional.
- Ensenanza de pipelines de entrenamiento completos: la model card documenta inicializacion, pretraining, cooldown y SFT con datos, perdidas intermedias y pares de entrenamiento, util en cursos y talleres de LLM desde cero.
- Pruebas de cuantizacion y despliegue ligero en infraestructura minima: el repo ocupa 0,2 GB y los pesos bfloat16 son de unos 149 MB, lo que facilita empaquetar el modelo en entornos con recursos reducidos.
- Filtrado y generacion de pares pregunta-respuesta en ingles de baja complejidad: el SFT se hizo sobre pares limpios de Alpaca, Dolly y No Robots, orientado a respuestas concisas.
- Despliegue en entornos sin acceso a estado (edge): la memoria constante del cache KV reduce la huella a medida que crece la longitud de la secuencia, lo que resulta util para entornos de recursos acotados.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (metricas no verificadas: `verified: false`).

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), `test` | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), `test` | Test Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, `validation` | Zero-Shot Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, `test` | Zero-Shot Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, `validation` | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, `validation` | SFT Validation Perplexity | 9,62 |

Perdidas intermedias declaradas en la model card: fase 1 de pretraining, perdida de validacion 3,0167 y perdida de test 3,0966; fase 2 de cooldown, perdida de validacion 2,6479, perdida de test 2,6284 y perplejidad 13,85. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia en precision publicada (bfloat16): pesos de aproximadamente 149 MB; con cache KV de memoria constante O(1) segun el autor, la VRAM necesaria se situa en el orden de unos 0,2-0,5 GB, aunque no se da una cifra oficial en la informacion disponible.
- GPU de datacenter: H100, A100 o equivalentes; sobredimensionadas para un modelo de 74,41M de parametros, utiles solo para comparar variantes de arquitectura.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer actual (RTX 4090, RTX 3090, RTX 3060 y similares) e incluso en iGPU y CPU; no se especifica un minimo oficial.
- Opciones de despliegue: la libreria propia `neurobrain-llm` (`pip install neurobrain-llm`) con `NeuroBrainForCausalLM` y `NeuroBrainTokenizer` en PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura es de clase personalizada, por lo que las herramientas de inferencia estandar no la reconocen.
- Latencia y throughput: no disponible.
- Cuantizacion: no se publican pesos GGUF ni AWQ/GPTQ; la unica precision documentada es bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroBrain-Instruct-70M | 74,41M | 1024 (pretraining) / 512 (SFT) | PIQA 63,5; ARC-Easy 39,5; perplejidad SFT 9,62 | Apache 2.0 | Hugging Face + PyPI (`neurobrain-llm`) |
| MrNaveen/NeuroBrain-Base-70M | 74,41M (misma arquitectura) | No especificado en la informacion disponible | Perdida de test 2,6284 (fase 2) | Apache 2.0 | Hugging Face (referenciado en la model card) |
| Alternativa de ~70M tipo GPT-2 small | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| Alternativa de ~70M tipo SmolLM / Qwen de escala minima | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No hay en la informacion disponible resultados de benchmarks publicados para los modelos de referencia de la misma escala, por lo que la comparativa numerica con alternativas no es posible sin inventar datos.

## Limitaciones y advertencias
- Sesgos: el entrenamiento usa FineWeb-Edu, Cosmopedia-v2, SimpleStories, Alpaca-Cleaned, Dolly-15k, No Robots y un dataset de un meetup, todos en ingles y de dominios concretos; no se documenta ninguna evaluacion de sesgos.
- Riesgo de alucinacion: alto en un modelo de 74,41M de parametros; los resultados de ARC-Easy (39,5%) indican conocimiento factual limitado, por debajo del cero-shot razonable de modelos mayores.
- Contexto muy limitado: 1024 tokens en pretraining y solo 512 en SFT, lo que restringe dialogos y documentos largos incluso aunque el modelo tenga coste lineal.
- Idioma: solo ingles declarado; no hay datos del comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de copyright y licencia; no se aplica ninguna clausula adicional en la informacion disponible.
- Despliegue no estandar: la arquitectura es personalizada y requiere la libreria `neurobrain-llm`; no hay pesos GGUF y no se documenta compatibilidad con vLLM, Ollama, llama.cpp o TGI, lo que complica la integracion en servidores de inferencia convencionales.
- Resultados de benchmarks no verificados: todas las metricas del `model-index` figuran con `verified: false`; las de PIQA y ARC-Easy se miden en configuracion zero-shot sobre un modelo de chat.
- Calidad conversacional sin evaluar: no se publican evaluaciones de satisfaccion humana, seguridad ni adherencia a instrucciones mas alla de la perdida de validacion SFT (2,2643) y la perplejidad (9,62).
- Trazabilidad de datos incompleta: no se detalla la composicion exacta del corpus de pretraining aparte de los nombres de datasets y los porcentajes de la fase 2; el modelo declara `SimpleStories`, Wikipedia y PG-19 sin volumenes por fuente.
- No hay datos de cuantizacion ni de latencia, por lo que las estimaciones de produccion no estan respaldadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo base: https://huggingface.co/MrNaveen/NeuroBrain-Base-70M
- Paquete PyPI: `neurobrain-llm` (instalacion via `pip install neurobrain-llm`)
- Datasets de entrenamiento citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/SimpleStories/SimpleStories, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2, https://huggingface.co/datasets/yahma/alpaca-cleaned, https://huggingface.co/datasets/databricks/databricks-dolly-15k, https://huggingface.co/datasets/HuggingFaceH4/no_robots, https://huggingface.co/datasets/mrdbourke/queensland-ai-meetup-sft-v2
- Datasets de evaluacion citados: https://huggingface.co/datasets/baber/piqa, https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/MrNaveen/HybridBrain
- Paper, blog, repositorio de codigo adicional o demo: no disponibles en la informacion proporcionada.
