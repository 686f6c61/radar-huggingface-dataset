# justanurag/ashLM-base

## Resumen

ashLM-base es el modelo base preentrenado de la familia ashLM, un modelo de lenguaje pequeno entrenado desde cero por Anurag (@oganuragmaurya). Se trata de un transformer pre-norm de 26 capas y anchura 1664, con aproximadamente 918 millones de parametros en matrices de pesos y 1,68 mil millones contando las tablas de embeddings. Su funcion es la de un modelo de continuacion de texto: no ha sido ajustado para conversar ni para seguir instrucciones.

El modelo se entreno sobre 7,35 mil millones de tokens del dataset ClimbMix (karpathy/climbmix-400b-shuffle), lo que supone unos 8 tokens por parametro, durante 7007 pasos de aproximadamente 1 millon de tokens cada uno. El entrenamiento completo requirio 181 minutos en 8 GPU H200, alcanzando en torno al 51 % del throughput pico en bf16, y obtuvo una perdida de validacion de 0,699 bits por byte. Emplea el optimizador Muon (con Polar Express, NorMuon y cautious weight decay) para las matrices y AdamW para embeddings y escalares.

Es relevante como ejemplo reproducible de entrenamiento from-scratch de un modelo de ~1B con tecnicas modernas de optimizacion y arquitectura (RoPE, QK-norm, atencion de ventana deslizante, value embeddings y logit soft-cap), con codigo propio inspirado en el diseno de nanochat de Andrej Karpathy y publicado bajo licencia Apache 2.0. El modelo esta en fase inicial de publicacion (0 descargas, 0 likes en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm con RoPE, QK-norm, MLP ReLU², atencion de ventana deslizante (3 capas cortas de 512 tokens, luego 1 completa), value embeddings, residual lambdas, embeddings no atados y logit soft-cap |
| Parametros totales | 1.681.786.938 (1,68B) incluyendo tablas de embeddings; ~918M en matrices de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en dtypes de entrenamiento: fp32 para matrices, bf16 para embeddings) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), config.json, tokenizer.tiktoken |

## Arquitectura y entrenamiento

El modelo es un transformer pre-norm de 26 capas con anchura 1664 y 13 cabezas de atencion de 128 dimensiones. Incorpora RoPE para codificacion posicional, normalizacion QK, activacion ReLU² en el MLP, atencion de ventana deslizante con un patron de 3 capas de 512 tokens seguidas de 1 capa de atencion completa, value embeddings, lambdas residuales, embeddings de entrada y salida no atados y un logit soft-cap. El vocabulario es de 32.768 tokens con un tokenizador BPE propio (tokenizer.tiktoken).

El entrenamiento se realizo sobre 7,35 mil millones de tokens del dataset ClimbMix, durante 7.007 pasos de aproximadamente 1 millon de tokens cada uno, con cada fila de 2.048 tokens comenzando al inicio de un documento. Se empleo el optimizador Muon (variantes Polar Express y NorMuon, con cautious weight decay) para las matrices y AdamW para embeddings y escalares. El coste computacional fue de 181 minutos en 8 H200 al ~51 % del throughput pico en bf16, con una perdida de validacion de 0,699 bits por byte. No se reporta RLHF, DPO ni ajuste por instrucciones en esta version base. El diseno sigue el de nanochat de Andrej Karpathy, con codigo escrito desde cero.

## Capacidades

- Generacion de texto por continuacion (modelo base, no conversacional).
- Modelado de lenguaje autorregresivo con contexto de 2.048 tokens.
- Capacidad limitada de conocimiento de hechos comunes (frecuentemente incorrecto, segun el autor).
- No soporta tool calling ni function calling de forma nativa.
- No esta ajustado para agentes ni razonamiento multi-paso.
- Monolingue: solo ingles.
- Sin modo de pensamiento, vision ni audio.
- Sin entrenamiento de seguridad: continua cualquier texto que se le proporcione, incluido texto danino.

## Casos de uso

- Investigacion y reproduccion de recetas de entrenamiento: el modelo y su codigo sirven para estudiar el uso de Muon y arquitecturas modernas en un modelo de ~1B, gracias a la reproducibilidad del pipeline (7.007 pasos, 181 minutos en 8 H200).
- Punto de partida para fine-tuning: al ser un modelo base con licencia Apache 2.0 y pesos en safetensors, es adecuado como inicializacion para ajustes supervisados (SFT) o entrenamiento de instrucciones en dominios concretos en ingles.
- Experimentos academicos de escala pequena: su tamano (1,68B totales) permite ejecutar experimentos de ablation o comparativas de optimizadores en hardware de un solo nodo.
- Generacion de texto de dominio especifico tras ajuste: con un contexto de 2.048 tokens, puede emplearse para completar texto tecnico o documental en ingles una vez adaptado con datos del dominio.
- Evaluacion de tecnicas de atencion: el patron de ventana deslizante mixta (3 capas de 512 tokens + 1 completa) lo hace util para estudiar el efecto de la atencion hibrida en calidad y coste.
- Base para destilacion: los pesos base y su tokenizador BPE propio pueden servir como profesor o alumno en experimentos de destilacion en ingles.
- Demostracion educativa de inferencia: el codigo ashlm permite cargar el modelo en CUDA o CPU y ejecutar generacion por lotes con temperatura, util para ensenar conceptos de modelado de lenguaje a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrique reportado es la perdida de validacion de 0,699 bits por byte.

## Requisitos de hardware

- VRAM estimada: los pesos completos en fp32/bf16 ocupan aproximadamente 5,2 GB (tamano del repositorio). En fp16/bf16 la inferencia requiere en torno a 3,5 GB solo para pesos, mas activaciones y cache KV para 2.048 tokens; en cuantizacion de 8 bits serian ~1,7 GB y en 4 bits ~0,9 GB (estimaciones, no reportadas por el autor).
- GPU recomendadas: se valida FlashAttention-3 en GPU Linux (el entrenamiento uso 8 H200); para inferencia pequena basta una GPU consumer con >=8 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en bf16/fp16; en cuantizaciones menores cabria en GPUs de 8 GB o menos.
- Opciones de despliegue: el codigo oficial ashlm (loader hub y motor Engine con generacion por lotes); en GPU Linux usa FlashAttention-3 y en Mac/CPU cae a atencion de PyTorch. Soporte en vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada (los pesos son safetensors y el tokenizador es tiktoken, por lo que requeririan conversion).
- Latencia y throughput: no disponibles; solo se reporta el throughput de entrenamiento (~51 % pico bf16 en 8 H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ashLM-base | 1,68B totales (~918M en matrices) | 2.048 | Apache 2.0 | Base, solo ingles, from-scratch, Muon |
| nanochat (Karpathy) | No disponible en la informacion | No disponible | No disponible | Referencia de diseno del que deriva ashLM |
| ashLM-sft | No disponible | No disponible | Apache 2.0 (segun familia) | Version instruct de la misma familia |
| ashLM | No disponible | No disponible | Apache 2.0 (segun familia) | Version final tras RL en matematicas |

Otros modelos comparables de ~1B no se detallan en la informacion proporcionada. No se dispone de datos de benchmarks para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo base pequeno: conoce hechos comunes pero con frecuencia se equivoca y no realiza aritmetica de forma fiable, segun el propio autor.
- Solo ingles y contexto maximo de 2.048 tokens.
- No esta ajustado para instrucciones ni tiene entrenamiento de seguridad: continua cualquier texto, incluido contenido danino.
- Riesgo de alucinacion elevado por su escala y porque la perdida de validacion (0,699 bpb) no se compara con benchmarks de tareas.
- Sesgos no evaluados en la informacion disponible; el dataset ClimbMix (MIT) puede introducir sesgos propios de su fuente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de salvaguardas, por lo que su uso en produccion requiere filtrado y evaluacion adicionales.
- El tokenizador es BPE propio en tiktoken, lo que complica la integracion directa con stacks estandar sin conversion.
- Estado del repositorio recien publicado (0 descargas, 0 likes): soporte de la comunidad y compatibilidad de terceros no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/justanurag/ashLM-base
- Modelo instruct (ashLM-sft): https://huggingface.co/justanurag/ashLM-sft
- Modelo final (ashLM): https://huggingface.co/justanurag/ashLM
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Repositorio de codigo: https://github.com/justanuragmaurya/ashLM
- Perfil del autor en X: https://x.com/oganuragmaurya
- nanochat (referencia de diseno): https://github.com/karpathy/nanochat
