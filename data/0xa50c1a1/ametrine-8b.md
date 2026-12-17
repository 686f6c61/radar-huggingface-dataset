# 0xA50C1A1/Ametrine-8B

## Resumen

Ametrine-8B es un ajuste fino (fine-tune) orientado a roleplay y conversacion sin censura, desarrollado por el usuario 0xA50C1A1 sobre el modelo base Ministral-3-8B-Instruct-2512-abliterix. Se trata de un modelo denso de aproximadamente 8.918 millones de parametros, con arquitectura Mistral 3 y soporte multimodal de entrada imagen-texto (pipeline image-text-to-text), publicado bajo licencia Apache 2.0 y con soporte unicamente para ingles.

El modelo resuelve un caso de uso muy concreto: generacion de conversaciones de rol, personajes (charcards) y escritura creativa con un nivel reducido de rechazos, al estar construido sobre una base "abliterated" (sin mecanismos de rechazo). Su relevancia radica en que demuestra que los modelos densos pequenos siguen siendo objeto de experimentacion activa en 2026, y en que ofrece una alternativa de 8B con vision integrada y licencia permisiva para proyectos de roleplay y narrativa interactiva.

El entrenamiento se realizo mediante LoRA sobre dos datasets propios del autor (MiniMax-M3.1-Flash-WritingPrompts y DeepSeek-V4.1-Flash-Charcards-Roleplay), con unos 10.000 registros y 39 millones de tokens, manteniendo congelado el vision tower.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 3, multimodal imagen-texto) |
| Parametros totales | 8.918.026.240 (~8,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 17,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-abliterix, un transformer denso de la familia Mistral 3 con capacidad multimodal de entrada (image-text-to-text), es decir, incluye un vision tower y un proyector multimodal. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 y alpha 8, con `use_rslora=True`, `init_lora_weights="olora"` y dropout de 0,05, atacando los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, y excluyendo explicitamente el vision tower y el multi_modal_projector. El vision tower permanecio congelado durante el entrenamiento.

El entrenamiento utilizo aproximadamente 10.000 filas y 39 millones de tokens procedentes de dos datasets del autor: MiniMax-M3.1-Flash-WritingPrompts (escritura creativa) y DeepSeek-V4.1-Flash-Charcards-Roleplay (fichas de personaje y roleplay). No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales; la ausencia de censura proviene de la base abliterated, no de un proceso de entrenamiento especifico documentado. No se detalla la composicion exacta del dataset ni hiperparametros como tasa de aprendizaje, numero de epocas o precision de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y narrativa interactiva.
- Soporte de entrada multimodal imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Escritura creativa y generacion de prompts y fichas de personaje (charcards).
- Conversacion multi-turno con mantenimiento de personaje.
- Comportamiento "uncensored": menor tasa de rechazos en contenido sensible, al partir de una base abliterated.
- Capacidad de razonamiento y codigo heredada del modelo base Ministral 3, aunque no se documenta su rendimiento tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la documentacion (probablemente heredado del base, sin confirmar).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Roleplay conversacional con personajes persistentes: el modelo puede mantener personalidad y contexto en conversaciones multi-turno gracias a su entrenamiento especifico con charcards, siendo adecuado para plataformas de chat con personajes.
- Generacion de fichas de personaje (charcards): util para creadores que necesitan producir descripciones detalladas de personajes con consistencia narrativa, apoyandose en el dataset de roleplay usado en el entrenamiento.
- Escritura creativa y prompts narrativos: adecuado para generar relatos, dialogos y prompts de escritura, dado el dataset WritingPrompts empleado en el ajuste.
- Asistente de narrativa interactiva para juegos de rol de mesa: el modelo puede interpretar PNJ y responder a las acciones del jugador en ingles, con la ventaja de su tamano de 8B para despliegue local.
- Analisis de imagenes con descripcion conversacional: al conservar el vision tower del base, puede recibir imagenes y responder en formato de chat, util para herramientas de descripcion de imagenes o generacion de escenas a partir de una foto.
- Prototipado de chatbots sin filtros para investigacion: su licencia Apache 2.0 y su base abliterated lo hacen adecuado para experimentos academicos sobre comportamiento de modelos sin mecanismos de rechazo, siempre con las advertencias de contenido.
- Despliegue local en entornos con recursos limitados: con ~8,9B de parametros, puede ejecutarse en GPUs de consumo mediante cuantizacion, sirviendo como alternativa privada a APIs comerciales para aplicaciones de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una valoracion subjetiva del autor ("me parece menos descuidado que Gemma 4"), sin datos numericos que la respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa para un modelo denso de ~8,9B, en FP16 serian necesarios aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones generales y no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, el modelo encaja en GPUs de centro de datos como A100 o H100 en FP16, y en GPUs de consumo de gama alta (RTX 4090, 24 GB) en FP16 o cuantizado.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 16-24 GB en cuantizaciones de 8 o 4 bits; no confirmado por el autor.
- Opciones de despliegue: la libreria declarada es transformers. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Mistral 3 en safetensors es probable que sea compatible con esos runners; no disponible como dato confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Ametrine-8B | ~8,9B | No disponible | Si (entrada imagen) | Apache 2.0 | Fine-tune de roleplay sin censura sobre Ministral 3 8B |
| Ministral-3-8B-Instruct-2512-abliterix | ~8,9B | No disponible | Si (entrada imagen) | No disponible | Modelo base del que deriva Ametrine-8B |
| Gemma 4 | No disponible | No disponible | No disponible | No disponible | Mencionado por el autor como comparacion subjetiva, sin datos |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tune sobre una base abliterated, es esperable una menor alineacion de seguridad y una mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no evaluado; como todo modelo de 8B sin benchmarks publicados, el riesgo existe y no hay datos para cuantificarlo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base abliterated puede arrastrar obligaciones o caveats no documentados en esta ficha; conviene revisar la licencia del modelo base antes de produccion.
- Caveats para produccion: el autor no publica benchmarks, no documenta el proceso de evaluacion ni el contexto maximo, y el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria. El entrenamiento con solo ~39M tokens es ligero y puede implicar olvido catastrofico de capacidades del base (codigo, matematicas, tool calling). Se recomienda evaluacion propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Modelo base: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix
- Dataset WritingPrompts: https://huggingface.co/datasets/0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts
- Dataset Charcards-Roleplay: https://huggingface.co/datasets/0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay
