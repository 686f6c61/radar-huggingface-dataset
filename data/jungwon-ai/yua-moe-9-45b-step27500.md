# jungwon-ai/YUA-MoE-9.45B-step27500

## Resumen

YUA-MoE-9.45B-step27500 es un modelo de lenguaje de tipo Mixture-of-Experts entrenado desde cero por un único autor (jungwon-ai) sobre Google TPU v4-32 mediante TPU Research Cloud, usando el framework MaxText. Se trata de un checkpoint de preentrenamiento (paso 27.500) de un modelo base multilingue que cubre coreano, ingles, japones y chino, con 9.450 millones de parametros totales y aproximadamente 2.700 millones activos por token.

El modelo emplea una arquitectura transformer densa convertida a MoE mediante "drop-upcycling" a partir de un modelo denso de 1,93B, seguida de preentrenamiento MoE. Su relevancia radica en que demuestra que un desarrollador individual puede entrenar un MoE multilingue de casi 10B en TPU de forma reproducible, y en que la model card documenta en detalle los errores de conversion que arruinaban exportaciones anteriores a Hugging Face (escalado de query, QK-Norm inexistente, vocabulario de 128.000 tokens). Es un modelo base sin ajuste de instrucciones ni de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (8 expertos enrutados, top-2, sin experto compartido) |
| Parametros totales | 9,45B |
| Parametros activos | ~2,7B por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 18,9 GB) |

Detalles adicionales de arquitectura: 32 capas, hidden size 2048, 32 cabezas de query y 8 cabezas KV (GQA), head_dim 64; FFN de experto SwiGLU con dimension 5461; RoPE con theta 500.000; RMSNorm pre-norm con eps 1e-5 y sin QK-Norm; vocabulario de 128.000 tokens con SentencePiece BPE (tokenizer yua_128k_v2).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención por grupos (GQA) y capas de mezcla de expertos en el bloque FFN: 8 expertos enrutados con selección top-2 y softmax sobre el top-k, sin experto compartido. El entrenamiento partió de un modelo denso de 1,93B mediante drop-upcycling, tras lo cual se continuó el preentrenamiento en modo MoE hasta el paso 27.500. El entrenamiento se realizó en un TPU v4-32 con MaxText.

La model card documenta correcciones críticas de exportación: MaxText pliega el factor 1/sqrt(head_dim) en la proyección de query y no lo reescala en ejecución, por lo que al exportar hay que multiplicar los pesos de query por sqrt(head_dim) = 8 (sin ello la perplejidad pasa de ~12 a 160-200); el checkpoint no tiene QK-Norm pese a que la configuración de MaxText la declaraba; y el vocabulario real es de 128.000 tokens, no 128.008. La verificación indica que los logits de HF coinciden con una reimplementación desde cero con semántica MaxText hasta 2e-6 de diferencia máxima absoluta, y que la generación con y sin caché KV es idéntica.

## Capacidades

- Generacion de texto autoregresiva multilingue en coreano, ingles, japones y chino.
- Continuacion de codigo: los ejemplos de la model card muestran una funcion `is_prime` en Python generada de forma coherente.
- Razonamiento basico y conocimiento enciclopedico en ingles (ejemplo: capitales europeas).
- No dispone de tool calling, function calling ni modo de razonamiento explicito: es un modelo base sin ajuste.
- No dispone de capacidades de vision, audio ni agentes multi-paso.
- Tokenizador SentencePiece BPE de 128.000 tokens; el autor recomienda usar el tokenizador lento (`use_fast=False`) porque el rapido divide espacios y sangrias de forma distinta.
- No se anade token BOS (los datos de entrenamiento no lo incluian; la perplejidad es menor sin BOS).

## Casos de uso

- Experimentacion e investigacion en arquitecturas MoE: el modelo sirve como caso de estudio reproducible de drop-upcycling de denso a MoE y de conversion MaxText a Hugging Face, con una implementacion de referencia en PyTorch puro incluida (`yua_eval_local.py`).
- Generacion de codigo asistida en entornos de desarrollo: con 2.048 tokens de contexto y buen comportamiento en Python (PPL 2,2 en el texto de codigo evaluado), es adecuado para autocompletado de funciones y fragmentos cortos, no para refactorizaciones de ficheros completos.
- Prototipado de asistentes multilingues para coreano, japones y chino: al cubrir cuatro idiomas con un unico modelo, permite construir demos de continuacion de texto o generacion de articulos breves en esos idiomas.
- Fine-tuning especifico de dominio: al ser un modelo base con licencia Apache-2.0, se puede ajustar con SFT o LoRA para tareas concretas (clasificacion, resumen, generacion de noticias en coreano) sin restricciones comerciales.
- Evaluacion comparativa de tokenizadores y pipelines: el checkpoint y su tokenizador SentencePiece permiten medir el impacto de tokenizadores rapidos frente a lentos en modelos multilingues.
- Educacion y divulgacion: el modelo cabe en una GPU de 24 GB en bf16, lo que facilita demostraciones locales de un MoE de 9,45B en portatiles con GPU consumer o en Kaggle con 2xT4.
- Generacion de texto en ingles enciclopedico: con PPL 13,7 en textos enciclopedicos, es util para continuar parrafos descriptivos o responder preguntas factuales simples en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor incluye unicamente una comprobacion de perplejidad sobre textos cortos, sin BOS, calculada con `yua_eval_local.py`:

| Texto | Perplejidad |
|---|---|
| Codigo (Python) | 2,2 |
| Japones | 5,6 |
| Ingles (enciclopedico) | 13,7 |
| Coreano (noticias) | 27,2 |
| Coreano (cotidiano) | 37,7 |
| Todos | 11,6 |

El autor califica explicitamente esta evaluacion como "small sanity check, not a benchmark".

## Requisitos de hardware

- VRAM estimada en bf16: ~19 GB (el propio autor indica que una GPU de 24 GB es suficiente).
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia en bf16; 2xT4 en Kaggle funciona con `device_map="auto"`; A100/H100 sobran para inferencia y permiten mayor throughput.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) en bf16 sin cuantizar; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo activa ~2,7B parametros por token, lo que reduce el coste computacional frente a un denso de 9,45B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparativa de rendimiento fiable. A continuacion se comparan caracteristicas estructurales con alternativas MoE de tamano similar:

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YUA-MoE-9.45B-step27500 | 9,45B / ~2,7B | 2.048 | ko, en, ja, zh | Apache-2.0 | Hugging Face (transformers, custom_code) |
| Mixtral 8x7B | ~46,7B / ~12,9B | 32.768 | multilingue | Apache-2.0 | Hugging Face, amplio ecosistema |
| Qwen1.5-MoE-A2.7B | 14,3B / 2,7B | 32.768 | multilingue | Apache-2.0 (segun version) | Hugging Face |
| OLMoE-1B-7B | 6,9B / ~1,3B | 4.096 | ingles principalmente | Apache-2.0 | Hugging Face |

La comparativa de rendimiento no esta disponible: el autor no publica benchmarks y no hay datos que permitan situar el modelo frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de chat: no sigue ordenes de forma fiable y no debe usarse directamente como asistente conversacional.
- Riesgo alto de alucinacion: el autor advierte que el modelo "inventa hechos" con facilidad; los ejemplos de la model card son continuaciones, no respuestas verificadas.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones multi-turno extensas.
- El conocimiento factual en coreano es mas debil que en ingles o codigo en este checkpoint (PPL 27,2 en noticias y 37,7 en coreano cotidiano frente a 2,2 en codigo).
- Evaluacion muy limitada: la unica metrica publicada es una perplejidad sobre unos pocos textos cortos, no un benchmark estandar.
- Requiere `trust_remote_code=True` y el tokenizador lento (`use_fast=False`); el tokenizador rapido produce tokenizaciones distintas.
- No se anade BOS; usar BOS puede degradar la perplejidad.
- Estado de checkpoint intermedio (paso 27.500): no es un modelo final y puede haber sido superado por versiones posteriores del autor.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero no hay garantias de calidad para produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; el dato de ~19 GB en bf16 proviene de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500
- MaxText (framework de entrenamiento): https://github.com/AI-Hypercomputer/maxtext
