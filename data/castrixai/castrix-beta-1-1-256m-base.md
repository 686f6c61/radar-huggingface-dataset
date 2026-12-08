# CastrixAI/castrix-beta-1.1-256m-base

## Resumen

castrix-beta-1.1-256m-base es un modelo de lenguaje de tipo base (pretrained, sin ajuste por instrucciones) desarrollado por CastrixAI. Se trata de un transformer decoder-only de 259.042.816 parametros (aproximadamente 259M) con arquitectura propia, tokenizer propio y bucle de entrenamiento propio, entrenado desde cero en una unica GPU de portatil NVIDIA RTX 5070 Ti durante unas 30 horas. Es el segundo modelo from-scratch de Castrix y el primero entrenado en GPU.

El modelo se publica como registro de existencia y como pieza de experimentacion, no como herramienta de produccion. Usa una ventana de contexto de solo 1.024 tokens, un tokenizer byte-level BPE propio de 32.768 tokens (`castrix-32k-v1`) y fue preentrenado con 2.500 millones de tokens sobre una mezcla de FineWeb-Edu, FineWeb, codigo Python de GitHub y FineMath. Carga en `transformers` como `Qwen3ForCausalLM` pese a no ser un modelo Qwen.

Su relevancia es acotada pero clara: demuestra que con ~2,5B tokens y una GPU de consumo se puede superar ligeramente en promedio a GPT-2 (124M) y a Pythia-160M en la bateria de lm-eval usada por el autor, con una fraccion del presupuesto de computo. No obstante, el propio autor lo declara fuera de alcance para cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (carga como `Qwen3ForCausalLM`) |
| Parametros totales | 259.042.816 (~259M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/fp16; no se publican GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos), con atribuciones de datos de entrenamiento |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 capas, anchura de modelo 1.024, 16 cabezas de atencion con 4 cabezas key/value (grouped-query attention), MLP SwiGLU con dimension intermedia 2.816, RoPE con theta = 10.000, QK-norm, RMSNorm, embeddings de entrada y salida atados (tied) y sin sesgos (no biases). El tokenizer es un byte-level BPE propio de 32.768 tokens denominado `castrix-32k-v1`.

El preentrenamiento se realizo durante 9.536 pasos (2.499.805.184 tokens, aproximadamente una pasada sobre la mezcla) con contexto de 1.024 y un schedule warmup-stable-decay. La mezcla de datos en la fase estable fue 65% FineWeb-Edu, 20% FineWeb, 10% Python y 5% FineMath; en la fase de decaimiento final paso a 60/10/15/15. El codigo Python proviene de `codeparrot/github-code-clean` filtrado a repositorios con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, Unlicense, CC0-1.0), eliminando ficheros que declaren copyleft. No se uso datos de instrucciones, datos de herramientas, texto generado por modelos ni datos de usuarios. El autor indica que los pesos exportados reproducen exactamente el checkpoint original (diferencia maxima de logits 0.0 en fp32). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto por continuacion (text completion) a partir de un prefijo; no es un modelo de chat.
- Razonamiento basico y conocimiento factual limitado, propio de un modelo de 259M entrenado con 2,5B tokens.
- Generacion de codigo Python a nivel de continuacion, gracias al 10-15% de datos de codigo en la mezcla.
- Aritmetica y matematicas elementales por continuacion, con el 5-15% de FineMath en la mezcla.
- Capacidades multilingues: solo ingles.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin modo thinking, sin vision, sin audio y sin plantilla de chat.
- Decodificacion greedy funcional pero propensa a bucles; se recomienda muestreo con `temperature=0.8` y `repetition_penalty` en torno a 1.2.

## Casos de uso

- Docencia e investigacion sobre entrenamiento desde cero: sirve para ilustrar el ciclo completo (tokenizer propio, bucle de entrenamiento, schedule warmup-stable-decay) con un coste de computo de una sola GPU de portatil.
- Experimentos de scaling laws a pequena escala: con 259M parametros y 2,5B tokens, es un punto de referencia util para comparar recetas de mezcla de datos o schedules alternativos.
- Pruebas de infraestructura de inferencia: al cargar como `Qwen3ForCausalLM` en `transformers`, permite validar pipelines de despliegue (TGI, vLLM, endpoints compatibles) sin coste de GPU significativo.
- Benchmarking de harnesses de evaluacion: el autor publica resultados con lm-eval 0.4.13 y ajustes identicos para todas las filas, lo que facilita reproducir la evaluacion de modelos pequenos.
- Generacion de texto de relleno o sintetico para pruebas de software: continuaciones cortas en ingles para poblar fixtures o tests de UI.
- Estudio de sesgos y seguridad en modelos pequenos: al no tener ajuste de seguridad, es un caso de estudio de que tipo de texto toxico aprende un modelo de web data sin filtrado adicional.
- Base para fine-tuning experimental: punto de partida barato para probar tecnicas de instruction tuning o LoRA en un modelo que cabe en cualquier GPU de consumo.

## Benchmarks y rendimiento

Resultados zero-shot con lm-eval 0.4.13, segun el autor. `acc_norm` para HellaSwag, ARC, PIQA, SciQ y OpenBookQA; `acc` para WinoGrande y LAMBADA; wikitext en bits per byte (menor es mejor).

| Modelo | Tokens de entrenamiento | HellaSwag | ARC-e | ARC-c | PIQA | Wino | SciQ | OBQA | LAMBADA | Media | wikitext bpb |
|---|---|---|---|---|---|---|---|---|---|---|---|
| castrix-beta-1.1-256m-base | 2,5B | 33,3 | 45,5 | 24,6 | 63,9 | 51,1 | 65,7 | 31,0 | 29,9 | 43,1 | 0,979 |
| pythia-160m | 300B | 30,3 | 39,6 | 23,6 | 62,0 | 51,3 | 67,7 | 26,8 | 35,4 | 42,1 | 0,970 |
| gpt2 (124M) | ~10B | 31,1 | 39,5 | 22,7 | 62,5 | 51,6 | 64,4 | 27,2 | 32,6 | 41,5 | 0,977 |

Perdida de validacion final: 2,768 (FineWeb-Edu 2,94; FineWeb 3,15; Python 1,32; FineMath 1,93).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en fp16 (~0,52 GB de pesos) y en torno a 1 GB en fp32; el repo completo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el modelo fue entrenado en una RTX 5070 Ti de portatil.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (probado con la version 5.17), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cualquier runtime que acepte safetensors de un `Qwen3ForCausalLM`. No se publican pesos GGUF, por lo que llama.cpp/Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, la inferencia en una sola GPU de consumo es de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media lm-eval (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castrix-beta-1.1-256m-base | 259M | 1.024 | 43,1 | Apache-2.0 | Hugging Face |
| pythia-160m | 160M | 2.048 | 42,1 | Apache-2.0 | Hugging Face (EleutherAI) |
| gpt2 (124M) | 124M | 1.024 | 41,5 | MIT | Hugging Face (OpenAI) |

Comparado con Pythia-160M, castrix-beta-1.1-256m-base gana en media pese a usar ~120 veces menos tokens de entrenamiento, pero pierde en LAMBADA (29,9 frente a 35,4) y en wikitext bpb (0,979 frente a 0,970). Frente a GPT-2 (124M), gana en media con un contexto identico y un tokenizer mas moderno, aunque GPT-2 tiene licencia MIT y una comunidad de tooling mucho mayor.

## Limitaciones y advertencias

- Modelo base diminuto: continua texto, no sigue instrucciones, no responde preguntas de forma fiable y no usa herramientas.
- Alucinacion frecuente: inventa hechos y, con decodificacion greedy, repite frases en uno o dos enunciados.
- Sin ajuste de seguridad de ningun tipo: puede generar texto danino, sesgado u ofensivo aprendido de datos web.
- Solo ingles y contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Datos web y de codigo: FineWeb elimino correos electronicos y direcciones IP, pero no numeros de telefono; el codigo se filtro por licencia pero no se escaneo en busca de secretos como claves de API.
- Uso previsto: investigacion, docencia, experimentos con modelos pequenos y registro historico. Uso fuera de alcance: cualquier aplicacion real.
- La licencia Apache-2.0 de los pesos no exime de cumplir las condiciones de los datos de entrenamiento (CommonCrawl Terms of Use, ODC-By 1.0 en FineWeb/FineWeb-Edu/FineMath).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CastrixAI/castrix-beta-1.1-256m-base
- Organizacion CastrixAI: https://huggingface.co/CastrixAI
- Modelo mayor de la familia: https://huggingface.co/CastrixAI/castrix-tooluse-1.0-500m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu (doi:10.57967/hf/2497)
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de codigo: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Paper SmolLM2 (FineMath): https://arxiv.org/abs/2502.02737
