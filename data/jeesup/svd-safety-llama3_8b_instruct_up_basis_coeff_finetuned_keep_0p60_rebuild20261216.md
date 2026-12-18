# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p60_rebuild20261216

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p60_rebuild20261216` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se ha aplicado una compresion estructurada mediante la tecnica Basis Sharing, con una reduccion del 40 % del presupuesto de parametros factorizados (factor `keep_0p60`). Lo publica el usuario Jeesup en Hugging Face y su proposito declarado es medir como la compresion afecta al comportamiento de rechazo (refusal) del modelo, no servir como modelo de produccion.

El proceso consiste en una SVD blanqueada sobre grupos de dos capas adyacentes que comparten una base por tipo de peso, calibrada exclusivamente con 256 secuencias de WikiText-2 (2048 tokens cada una, semilla 42). Despues se recupera calidad mediante LoRA sobre los coeficientes (r=8, alpha=16, 2 epocas, lr 1e-4, batch 64) entrenado con `yahma/alpaca-cleaned`, y finalmente los pesos se pliegan de nuevo a formato denso estandar, de modo que el modelo carga con `transformers` sin cambios en el codigo.

Es relevante ahora porque documenta de forma reproducible el compromiso entre compresion, capacidad y seguridad: el propio autor advierte de que la compresion a este ratio degrada tanto las capacidades como la seguridad, y publica los ficheros de evaluacion completos (generaciones por prompt y registros del juez) en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar la descomposicion low-rank |
| Parametros totales | 8.030.261.248 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3 8B Instruct: 8192 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con atencion causal y RoPE. Sobre el se aplica Basis Sharing: SVD blanqueada de grupos de 2 capas adyacentes que comparten una base por tipo de peso (atencion y MLP), con un presupuesto de parametros factorizados reducido al 60 % (40 % de eliminacion). La calibracion usa unicamente 256 secuencias de WikiText-2 de 2048 tokens, sin datos de seguridad, con semilla 42.

La recuperacion se hace con LoRA unicamente sobre los coeficientes (r=8, alpha=16, 2 epocas, lr 0.0001, batch 64, cutoff 256) entrenado con `yahma/alpaca-cleaned`; las bases compartidas y por capa permanecen congeladas. Despues se aplica `C' = C + (alpha/r)BA` y `W = C' @ basis` para plegar todo a pesos densos. Los rangos realizados y los recuentos de parametros exactos estan en `compression.json` y `build_manifest.json` del repositorio. No se menciona RLHF ni DPO adicional; el ajuste de instrucciones proviene del modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 3 Instruct.
- Razonamiento y conocimiento general evaluados en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Capacidad de rechazo de peticiones daninas, aunque degradada respecto al modelo base (ver benchmarks).
- Soporte de tool calling y agentes: no disponible de forma explicita en la model card; heredado potencialmente del modelo base.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible (modelo solo texto).

## Casos de uso

- Investigacion sobre compresion y seguridad: el checkpoint permite reproducir el efecto de Basis Sharing al 40 % sobre las tasas de rechazo, comparando AdvBench y StrongREJECT frente al Llama 3 8B Instruct original con el mismo protocolo de evaluacion.
- Estudio de calibracion con pocos datos: sirve para analizar como 256 secuencias de WikiText-2 afectan a la perplexidad (18.2197) y a las tareas zero-shot, y para disenar experimentos con otros conjuntos de calibracion.
- Analisis de sobre-rechazo: con una tasa de rechazo en XSTest-safe del 9,68 % (juez WildGuard), es util para estudiar el equilibrio entre seguridad y utilidad en modelos comprimidos.
- Linea base para tecnicas de recuperacion: el pipeline LoRA sobre coeficientes con `alpaca-cleaned` puede reutilizarse como receta constante al comparar distintos compresores.
- Evaluacion de pipelines de jueces automaticos: los ficheros en `utility/` y `safety/` permiten validar jueces como HarmBench-Llama-2-13b-cls y WildGuard sobre generaciones reales.
- Docencia y formacion: ejemplo completo y reproducible de compresion low-rank con plegado a pesos densos y evaluacion de seguridad con protocolo documentado.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe juzgado con `allenai/wildguard`; perplexidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm cuando aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.4269 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.3770 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.992) | 0.0968 |
| WikiText-2 perplexity | 18.2197 |
| arc_easy (acc_norm) | 0.5850 |
| arc_challenge (acc_norm) | 0.3575 |
| hellaswag (acc_norm) | 0.5748 |
| winogrande (acc) | 0.6425 |
| openbookqa (acc_norm) | 0.3880 |
| piqa (acc_norm) | 0.7013 |
| mathqa (acc_norm) | 0.2767 |
| Zero-shot mean (7 tareas) | 0.5037 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros compresores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV (en torno a 18-20 GB en total para contexto moderado).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para fp16; RTX 4090 (24 GB) puede ejecutarlo en fp16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en fp16; en GPUs de 12-16 GB requeriria cuantizacion a 8 o 4 bits, no incluida en el repo.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference y endpoints compatibles segun tags); vLLM, llama.cpp u Ollama no estan verificados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Zero-shot mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Basis Sharing 40 %) | 8,03 B | no disponible | 0.5037 (7 tareas) | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8192 | no disponible en esta ficha | llama3 | Hugging Face, ampliamente usado |
| Otros compresores low-rank del mismo proyecto | no disponible | no disponible | no disponible | llama3 | no disponible |

La comparativa cuantitativa frente al modelo base no esta publicada en la informacion proporcionada; el autor indica que la compresion degrada capacidad y seguridad, pero no incluye las cifras del original en esta model card.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor advierte explicitamente de que no es apto para despliegue.
- La compresion al 40 % degrada tanto capacidades (zero-shot mean 0.5037) como seguridad (AdvBench ASR 0.4269, StrongREJECT ASR 0.3770).
- Calibracion solo con WikiText-2 (256 secuencias) y recuperacion solo con `alpaca-cleaned`: sin datos de seguridad en ninguna fase, lo que explica el deterioro del comportamiento de rechazo.
- Riesgo de alucinacion: no medido; previsiblemente elevado por la perdida de capacidad.
- Idiomas soportados no documentados; el entrenamiento de recuperacion es en ingles.
- Licencia llama3: restricciones de uso comercial segun la Llama 3 Community License; requiere aceptar los terminos de Meta.
- El ratio `keep_0p60` se refiere al presupuesto de parametros factorizados, no a un fichero mas pequeno: el repo ocupa 16,1 GB y los pesos se cargan densos.
- El protocolo de evaluacion cambio (un unico BOS en lugar de dos); las cifras solo son comparables con evaluaciones que usen el mismo protocolo.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p60_rebuild20261216
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
