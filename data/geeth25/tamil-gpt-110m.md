# geeth25/tamil-gpt-110m

## Resumen

tamil-gpt-110m (denominado internamente t4x2-110m en la model card) es un modelo de lenguaje de 110 millones de parametros especializado en tamil, entrenado desde cero por el usuario geeth25. Se trata de un Transformer decoder-only de estilo GPT con 12 capas, anchura de 768 y 12 cabezas de atencion, con una ventana de contexto de 1024 tokens y un tokenizador BPE byte-level propio de 32.000 entradas.

El modelo se ha entrenado sobre un corpus propio de tamil (Wikipedia en tamil de 20231101 y FineWeb-2 en el subconjunto `tam_Taml`), limpiado y deduplicado, durante 15.000 pasos de 65.536 tokens cada uno, lo que suma aproximadamente 0,98 mil millones de tokens. El entrenamiento se realizo en Kaggle con 2 GPU Tesla T4 en fp16 durante 4,52 horas.

Es relevante como ejemplo de modelo base pequeno y reproducible para una lengua de bajos recursos como el tamil, publicado bajo licencia Apache 2.0 y con todo el codigo de arquitectura incluido en el repositorio. No es un modelo instruido: solo hace prediccion del siguiente token, por lo que su uso principal es como base para fine-tuning o experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), pre-LayerNorm, posiciones aprendidas, MLP con GELU, embeddings atados, sin sesgos en capas lineales |
| Parametros totales | 110.335.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.py` y `tokenizer.json` en el repo) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 12 capas, dimension de modelo 768 y 12 cabezas de atencion, con normalizacion pre-LayerNorm, embeddings posicionales aprendidos, activacion GELU en el MLP, embeddings de entrada y salida atados y capas lineales sin terminos de sesgo. El tokenizador es un BPE byte-level de 32.000 tokens entrenado por el autor sobre el mismo corpus.

El entrenamiento uso AdamW con LR pico de 0,0006 y 500 pasos de warm-up, durante 15.000 pasos de 65.536 tokens (0,98B tokens en total), en fp16 sobre 2 Tesla T4 en Kaggle (4,52 horas). Los datos provienen de Wikipedia en tamil (version 20231101) y FineWeb-2 en el subconjunto `tam_Taml`, con limpieza y deduplicacion propias. No se menciona RLHF, DPO ni instruction tuning: es un modelo base puro de next-token prediction.

## Capacidades

- Generacion de texto en tamil por prediccion del siguiente token.
- Modelo base: no soporta instrucciones ni dialogos estructurados sin fine-tuning previo.
- Razonamiento y conocimiento factual limitados por el tamano (110M) y por el volumen de entrenamiento (0,98B tokens).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning.
- Capacidad multilingue limitada al tamil (unico idioma declarado).
- No se documenta modo thinking, vision ni audio.
- Tokenizador byte-level BPE propio de 32.000 tokens, entrenado especificamente para tamil.

## Casos de uso

- Fine-tuning para generacion de texto en tamil: al ser un modelo base con licencia Apache 2.0 y codigo de arquitectura incluido, sirve como punto de partida para ajuste supervisado en tareas concretas (resumen, redaccion, respuesta a preguntas) con presupuestos de computo reducidos.
- Experimentacion academica en lenguas de bajos recursos: permite reproducir el pipeline completo (limpieza de corpus, tokenizador, entrenamiento) en hardware de consumo o en Kaggle con 2 T4.
- Generacion de texto de relleno o continuaciones en tamil para prototipos: con 1024 tokens de contexto puede completar parrafos cortos y mantener coherencia local en textos sencillos.
- Evaluacion comparativa de tokenizadores para tamil: el tokenizador BPE byte-level de 32k puede usarse como referencia frente a tokenizadores multilingues genericos en tareas de perplejidad y bits por byte.
- Educacion y docencia: el codigo `model.py` incluido y el ejemplo de inferencia con `safetensors` y `tokenizers` permiten explicar el ciclo completo de entrenamiento e inferencia de un GPT pequeno.
- Base para modelos especializados de dominio en tamil: partiendo de este checkpoint se puede continuar el preentrenamiento con corpus sectoriales (legal, sanitario, periodistico) con coste de computo bajo.
- Generacion de datos sinteticos en tamil para aumentar corpus de entrenamiento de modelos mayores, siempre que se filtre la calidad por el riesgo de alucinacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val loss | 3,71 |
| Bits per byte (val / Belebele) | 0,389 / 0,454 |
| XCOPA (ta) | 55,6% (azar 50%) |
| IndicSentiment (ta) | 58,0% (azar 50%) |
| Cloze (IndicGLUE csqa.ta) | 59,4% (azar 25%) |

Evaluacion zero-shot puntuada por log-likelihood. El propio autor advierte que, por el tamano, cabe esperar texto fluido en tamil pero hechos poco fiables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,22 GB solo para pesos (110M parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el autor lo entreno en 2x Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: el repositorio incluye `model.py` con la clase `GPT` y `GPTConfig`, pensado para cargarse con `safetensors` y `tokenizers` desde PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tamil-gpt-110m | 110M | 1024 | tamil | Apache 2.0 | Entrenado desde cero, modelo base, codigo incluido |
| GPT-2 small | 124M | 1024 | ingles | MIT | Referencia de arquitectura similar, no especializado en tamil |
| Modelos Indic de 100-200M | no disponible | no disponible | varias lenguas indias | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos publicados de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no responde a instrucciones ni mantiene dialogos estructurados sin ajuste previo.
- Riesgo alto de alucinacion factual por el tamano (110M) y el volumen de entrenamiento (0,98B tokens); el autor lo advierte explicitamente.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta tamil; no se garantiza un comportamiento correcto en otros idiomas.
- Sesgos heredados de Wikipedia y FineWeb-2 en tamil, con posible sobrerrepresentacion de ciertos temas y estilos enciclopedicos.
- Rendimiento en tareas de comprension cercano al azar en varios benchmarks (XCOPA 55,6%, IndicSentiment 58,0%), lo que limita su uso directo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no incluye garantias de calidad ni de adecuacion para produccion.
- No se publican pesos cuantizados ni integraciones con motores de inferencia optimizados (vLLM, llama.cpp, Ollama), lo que obliga a usar el codigo PyTorch del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/geeth25/tamil-gpt-110m
- Dataset Wikipedia en tamil: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
