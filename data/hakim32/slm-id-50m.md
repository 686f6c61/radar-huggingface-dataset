# hakim32/slm-id-50m

## Resumen

SLM-ID-50M es un modelo de lenguaje de tipo base (no instruido, no chatbot) con arquitectura decoder-only estilo Llama, desarrollado desde cero por el autor independiente hakim32 para el idioma indonesio. Cuenta con aproximadamente 58 millones de parametros y fue entrenado integramente sobre el corpus abierto AksaraLLM/aksara-pretrain-id, compuesto por Wikipedia en indonesio y CulturaX, sin partir de ningun modelo preexistente.

El modelo se posiciona como una base experimental para investigadores y desarrolladores que quieran estudiar el modelado del indonesio o aplicar fine-tuning supervisado (SFT) segun sus necesidades. Su tamano reducido permite entrenarlo y ejecutarlo en hardware modesto: el autor lo entreno en 2 GPU NVIDIA Tesla T4 en Kaggle, y los pesos van desde unos 57 MB en INT8 hasta 223 MB en FP32.

Es relevante por su caracter completamente abierto (licencia Apache 2.0) y por ofrecer una alternativa ligera y reproducible para la investigacion en lenguas de bajos recursos como el indonesio. No obstante, al ser un modelo base de 58M de parametros con contexto de solo 512 tokens, sus capacidades practicas son limitadas y no debe confundirse con un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer estilo Llama |
| Parametros totales | ~58 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | INT8, FP16, FP32 (checkpoints precalculados) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 13 capas, dimension oculta de 512, 8 cabezas de atencion (dimension por cabeza de 64), dimension intermedia FFN de 1408, activacion SwiGLU, vocabulario de 16.000 tokens con tokenizador BPE, codificacion posicional RoPE (theta=10000), normalizacion RMSNorm (eps=1e-5) y weight tying entre embedding y capa de salida.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con las innovaciones habituales de la familia Llama: RoPE para posiciones, RMSNorm para normalizacion, SwiGLU en la FFN y weight tying. Con 13 capas y 512 de dimension oculta, es un modelo compacto disenado para experimentacion mas que para produccion.

El entrenamiento se realizo desde cero sobre el dataset AksaraLLM/aksara-pretrain-id, que combina Wikipedia en indonesio y CulturaX. Tras deduplicacion SHA-1 se obtuvieron 765.815 documentos limpios, con un total de aproximadamente 1.040 millones de tokens procesados durante 3 epocas. El entrenamiento se ejecuto en 2 GPU NVIDIA Tesla T4 en Kaggle. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineacion, coherente con su naturaleza de modelo base. El checkpoint principal reportado es el step 280.000, y se incluye un checkpoint secundario en el step 188.000.

## Capacidades

- Prediccion de siguiente token (next-token prediction) sobre texto en indonesio.
- Generacion de texto libre coherente a nivel local, util para estudiar modelado del lenguaje.
- Modelado de sintaxis basica del indonesio: reporta un 90,0% de acierto en un test de pares minimos sintacticos de 200 items.
- Punto de partida para fine-tuning supervisado (SFT) y ajuste por instrucciones.
- No dispone de soporte nativo de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Multilingue limitado: entrenado exclusivamente en indonesio.

## Casos de uso

- Investigacion academica sobre modelado del indonesio: sirve como base reproducible para estudiar tecnicas de preentrenamiento en lenguas de bajos recursos, dado que es entrenado desde cero y con receta abierta.
- Fine-tuning supervisado para tareas especificas: al ser un modelo base, es un punto de partida economico para SFT en clasificacion de texto, analisis de sentimiento o extraccion de entidades en indonesio.
- Experimentacion educativa: su tamano (57-223 MB) permite cargarlo y ejecutarlo en portatiles y entornos como Google Colab, ideal para docencia sobre transformers.
- Generacion de texto de relleno o autocompletado simple: util en prototipos donde se necesita completar frases cortas en indonesio sin requisitos de calidad alta.
- Evaluacion de tecnicas de cuantizacion: al ofrecer checkpoints INT8, FP16 y FP32 del mismo paso, permite comparar el impacto de la precision numerica en perplexity y calidad.
- Baseline para comparativas de modelos pequenos: sirve como referencia en estudios que comparan arquitecturas o tamanos en indonesio con presupuesto de computo limitado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Validation loss (step 280.000) | 2,9412 | Checkpoint principal |
| Perplexity | 18,94 | Sobre validacion |
| Precision en pares minimos sintacticos | 90,0% | 200 items de test sintactico |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la puntuacion de pares minimos no debe interpretarse como precision general del modelo en comprension del lenguaje o conocimiento factico.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las precisiones ofrecidas (INT8 ~57 MB, FP16 ~112 MB, FP32 ~223 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor uso 2 x NVIDIA Tesla T4 para el entrenamiento, pero la inferencia cabe en GPU integradas o incluso CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con AutoModelForCausalLM (soporte nativo), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera latencia muy baja en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SLM-ID-50M | ~58M | 512 | indonesio | Apache 2.0 | Entrenado desde cero, base, sin SFT |
| SmolLM-135M | 135M | 2048 | multilingue (incluye indonesio parcial) | Apache 2.0 | Mayor tamano y contexto, entrenado en web multilingue |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache 2.0 | Mucho mayor, contexto amplio, con versiones instruct |
| Gemma-2B | 2B | 8192 | multilingue | Gemma license | Mayor escala, requiere mas recursos |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada. La comparativa se basa en caracteristicas publicas de cada modelo; el SLM-ID-50M es el mas pequeno y el unico entrenado especificamente desde cero para indonesio en esta lista.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni alineacion: no sigue instrucciones ni se comporta como chatbot.
- Propension a alucinaciones: puede generar informacion facticamente incorrecta.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado exclusivamente en indonesio; no soporta castellano ni otros idiomas.
- Capacidad de conocimiento factico muy reducida por su tamano (58M) y volumen de entrenamiento (~1.040M tokens).
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace poco recomendable su uso en produccion sin fine-tuning y evaluacion previas.
- El rendimiento reportado en pares minimos (90%) procede de un test sintetico de 200 items y no es extrapolable a tareas generales.
- No se han publicado evaluaciones de sesgos; se desconoce el sesgo del corpus Wikipedia/CulturaX en indonesio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hakim32/slm-id-50m
- Dataset de entrenamiento: https://huggingface.co/datasets/AksaraLLM/aksara-pretrain-id
- CulturaX (fuente del corpus): no disponible en la informacion proporcionada
- Paper o blog tecnico del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
