# Abhisingh-18/Sutra-1.3B-Chat

## Resumen

Sutra-1.3B-Chat es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 1.320 millones de parametros totales, con 280 millones activos por token, desarrollado por Abhisingh-18. Se trata de un entrenamiento desde cero en PyTorch puro, sin pesos preentrenados ni adaptaciones de arquitecturas existentes, que combina Multi-head Latent Attention (MLA) al estilo DeepSeek con enrutamiento de expertos sin perdida auxiliar. El modelo resuelve el problema de disponer de una arquitectura MoE dispersa y eficiente en computo para generacion de texto bilingue ingles-hindi, con un coste de inferencia muy reducido gracias a su baja activacion por token (4,7x de dispersion).

La relevancia actual del modelo reside en su caracter didactico y reproducible: el autor publica el tokenizador BPE propio (48k tokens, ingles y devanagari), el pipeline de datos en streaming, el bucle de entrenamiento, las etapas de SFT y DPO, la evaluacion y el codigo de servicio. El checkpoint por defecto corresponde a la etapa DPO (5,3 GB en bfloat16), con un checkpoint INT8 de 1,42 GB. El contexto maximo no esta especificado en la informacion disponible, aunque la arquitectura MLA con kv_lora_rank 256 sugiere una ventana amplia.

El modelo se distribuye con licencia Apache 2.0 y requiere `trust_remote_code=True` porque la arquitectura viaja con los pesos y no con `transformers`. Su publico objetivo son desarrolladores e investigadores que quieran estudiar o reutilizar un MoE entrenado de principio a fin, no tanto un modelo de produccion de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con Multi-head Latent Attention (MLA) |
| Parametros totales | 1.318.837.360 (1,32B) |
| Parametros activos | 0,28B por token (dispersion 4,7x) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoint `dpo_epoch_0.int8.pt`, 1,42 GB); bfloat16 por defecto |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 5,3 GB) y checkpoints PyTorch `.pt` por etapa |

Otros datos de arquitectura: 48 expertos enrutados mas 1 compartido, top-4; enrutamiento con scoring sigmoide y balanceo de carga basado en sesgo; kv_lora_rank 256; 16 capas (capa 0 densa); tokenizador BPE propio de 48k tokens con cobertura de devanagari.

## Arquitectura y entrenamiento

Sutra-1.3B es un transformer MoE de 16 capas con 48 expertos enrutados y uno compartido, activando los 4 mejores por token mediante scoring sigmoide y un mecanismo de balanceo de carga basado en sesgos (auxiliary-loss-free routing, al estilo DeepSeek). La atencion es Multi-head Latent Attention con kv_lora_rank 256, lo que comprime las claves y valores en un espacio latente y reduce el coste de memoria de la cache KV. La primera capa es densa. El modelo se entreno desde cero en PyTorch puro, sin `transformers` Trainer ni implementaciones de referencia, con tokenizador BPE propio de 48k tokens para ingles y devanagari.

El preentrenamiento consumio 18.000 millones de tokens. Sobre esa base se aplico un SFT de tres epocas, con la mejor perdida de validacion en la tercera (1,7033) y sin senales de sobreajuste, seguido de una etapa de DPO cuyo resultado es el checkpoint por defecto. El repositorio incluye todos los checkpoints intermedios (`base_pretrained.pt`, `sft_epoch_0/1/2.pt`, `dpo_epoch_0.pt`, `dpo_epoch_0.int8.pt`) para comparar el efecto de cada etapa. El codigo remoto verificado produce logits identicos a la implementacion de referencia con un error de 7e-06 en fp32.

## Capacidades

- Generacion de texto conversacional en ingles y hindi, con etapa DPO para alinear respuestas.
- Continuacion de texto en el checkpoint base preentrenado (sin SFT), util para comparar el efecto del ajuste.
- Razonamiento basico y respuesta a preguntas de conocimiento general (el ejemplo de la model card es la capital de Francia).
- Capacidad multilingue limitada a ingles y hindi, con soporte de escritura devanagari en el tokenizador.
- Inferencia en CPU: aproximadamente 10 tokens por segundo en 2 nucleos gracias a los 0,28B parametros activos.
- Servicio mediante codigo propio (`inference.py`) y via `transformers` con `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de arquitecturas MoE: el repositorio permite cargar cada checkpoint y comparar el comportamiento del modelo base frente a SFT y DPO, lo que lo hace adecuado para docencia e investigacion sobre alineamiento.
- Despliegue en entornos con CPU: con 0,28B parametros activos y unos 10 tokens/s en 2 nucleos, es viable para demos y prototipos en hardware sin GPU.
- Generacion de texto bilingue ingles-hindi: util para borradores, resumenes o respuestas en aplicaciones dirigidas a usuarios de India, gracias al tokenizador con devanagari.
- Experimentacion con cuantizacion INT8: el checkpoint `dpo_epoch_0.int8.pt` (1,42 GB) permite medir el impacto de la cuantizacion en calidad y memoria en un modelo pequeno.
- Educacion en entrenamiento desde cero: el codigo de tokenizacion, pipeline de datos, pretraining, SFT, DPO y evaluacion sirve como base practica para cursos de LLM.
- Investigacion sobre enrutamiento sin perdida auxiliar: el modelo implementa balanceo de carga por sesgo, lo que permite reproducir y analizar el comportamiento de los expertos en un entorno de 1,3B.
- Chat de demostracion con busqueda web y subida de documentos: la demo publica en Vercel muestra un patron de integracion con recuperacion, replicable con los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion del SFT (1,7033 en la tercera epoca) y la equivalencia numerica del codigo remoto con la implementacion de referencia (7e-06 en fp32). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: unos 5,3 GB en bfloat16 para los pesos; aproximadamente 1,42 GB en INT8. La cache KV es reducida por MLA, aunque su tamano exacto no esta disponible.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para bfloat16; el checkpoint INT8 cabe en GPUs de 4 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de 6-8 GB o superiores.
- CPU: funciona sin GPU a unos 10 tokens/s en 2 nucleos, segun el autor.
- Opciones de despliegue: `inference.py` propio, `transformers` con `trust_remote_code=True`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el widget de Inference Providers no funciona por la arquitectura personalizada.
- Latencia y throughput: solo se documenta la cifra de CPU; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sutra-1.3B-Chat | 1,32B | 0,28B | no disponible | Apache 2.0 | Hugging Face, codigo propio |
| TinyLlama-1.1B | 1,1B | 1,1B (denso) | 2.048 tokens | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-1.5B | 1,5B | 1,5B (denso) | 32.768 tokens | Apache 2.0 | Hugging Face, transformers, vLLM |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32.768 tokens | licencia propia | Hugging Face |

Sutra-1.3B se diferencia por su naturaleza MoE con solo 0,28B activos, frente a los modelos densos de tamano similar, y por su soporte nativo de hindi. Sin embargo, carece de los datos de contexto, benchmarks e integraciones de ecosistema (vLLM, llama.cpp) que ofrecen TinyLlama y Qwen2.5. No se dispone de resultados de rendimiento comparativos.

## Limitaciones y advertencias

- Modelo de 1,3B entrenado con solo 18.000 millones de tokens: su conocimiento factual y su capacidad de razonamiento son limitados en comparacion con modelos mayores.
- Riesgo elevado de alucinacion en preguntas factuales, agravado por el escaso volumen de preentrenamiento.
- El modelo tiende a emitir la etiqueta de fin de turno de forma inmediata y devolver cadena vacia; la model card recomienda fijar `min_new_tokens` (por ejemplo, 12) para evitarlo.
- Cobertura linguistica restringida a ingles y hindi; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True` y ejecutar codigo remoto, lo que implica riesgos de seguridad en entornos de produccion; conviene auditar `src/` antes de desplegar.
- No compatible con Inference Providers ni con `AutoModelForCausalLM` estandar sin el codigo de arquitectura; tampoco se documenta soporte en vLLM, llama.cpp u Ollama.
- La longitud de contexto no esta especificada, lo que impide planificar aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor ni evaluaciones de sesgo publicadas.
- Los checkpoints `.pt` no incluyen estado del optimizador, por lo que no sirven para reanudar el entrenamiento.
- El modelo tiene solo 21 descargas y 1 like en el momento de la consulta; su madurez y soporte comunitario son minimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhisingh-18/Sutra-1.3B-Chat
- Repositorio de codigo: https://github.com/Abhisingh18/Sutra-1.3B-Model
- Demo en vivo: https://sutra-1-3-b-model-15co.vercel.app
- Descarga directa de `inference.py`: https://huggingface.co/Abhisingh-18/Sutra-1.3B-Chat/resolve/main/inference.py
