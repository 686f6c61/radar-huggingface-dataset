# LT-services/Zenko-mini-250m-base

## Resumen

Zenko mini 250M Base es un modelo de lenguaje denso de 249,6 millones de parametros desarrollado por LT Services, entrenado desde cero en una unica NVIDIA RTX 3060 de 12 GB durante aproximadamente una semana. Es un modelo base (continuacion de texto, sin ajuste de instrucciones) bilingue frances/ingles, con una arquitectura de decodificador denso de 22 capas, atencion con GQA (12 cabezas de consulta y 4 de clave/valor), QK-norm, RoPE con theta de 500.000 y normalizacion RMSNorm centrada en cero.

El modelo reutiliza los mismos bloques constructivos que las capas de atencion completa de Qwen3.5, por lo que carga directamente con la clase `Qwen3_5ForCausalLM` incluida en `transformers` (sin `trust_remote_code`). Emplea un tokenizador BPE propio de 98.304 tokens entrenado sobre frances e ingles, y una ventana de contexto de 2.048 tokens.

Su relevancia estriba en ser un ejemplo reproducible de entrenamiento de un LLM desde cero con un presupuesto de computo minimo: 8.000 millones de tokens procedentes de 61 conjuntos de datos abiertos del Hub, optimizador Muon combinado con AdamW y un schedule WSD. Con solo 8-10 B tokens de entrenamiento supera a Pythia-160M (300 B tokens) en 8 de 8 benchmarks y a GPT-2 en 7 de 8, aunque queda por detras de modelos entrenados con billones de tokens como SmolLM2-135M en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador denso tipo transformer (bloques Qwen3.5 full-attention), 22 capas, hidden size 768, FFN SwiGLU de 2.496 |
| Parametros totales | 249.631.232 (75,5 M en embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en float32; el repo ocupa 1,0 GB) |
| Idiomas soportados | Frances (fr) e ingles (en) principales; 3,6 % del corpus de entrenamiento corresponde a otros 26 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |
| Atencion | 12 cabezas de consulta, 4 cabezas KV (GQA), head size 64, puerta de salida sigmoide, QK-norm, RoPE (theta = 500.000) |
| Normalizacion | Pre-norm con RMSNorm centrada en cero (`x * (1 + w)`) |
| Vocabulario | 98.304 tokens, tokenizador BPE propio |
| Herramientas | `transformers >= 5.2`, clase `Qwen3_5ForCausalLM` nativa, sin `trust_remote_code` |
| Tokens especiales | `<|fin|>` (id 0) como token de fin de secuencia; sin token de inicio |

## Arquitectura y entrenamiento

Arquitectura transformer de decodificador denso con 22 capas, dimension oculta de 768 y FFN SwiGLU de 2.496 unidades intermedias. La atencion usa Grouped-Query Attention con 12 cabezas de consulta y 4 de clave/valor (ratio 3:1), dimension de cabeza 64, QK-norm y una puerta de salida sigmoide por cabeza de consulta. Las posiciones se codifican con RoPE de frecuencia base 500.000. La normalizacion es RMSNorm centrada en cero aplicada en modo pre-norm. Los embeddings de entrada y salida estan atados y concentran 75,5 M de los 249,6 M de parametros.

El entrenamiento consumio 8.000 millones de tokens extraidos de 61 conjuntos de datos abiertos del Hugging Face Hub, leidos en bloques premezclados de aproximadamente 1 B de tokens. La composicion es: 40,0 % texto web y de referencia en ingles; 27,3 % web, PDF, enciclopedias y libros en frances; 12,6 % codigo; 9,0 % matematicas; 7,4 % preguntas-respuestas sinteticas y razonamiento; 3,6 % otros 26 idiomas. Las fuentes principales incluyen FineWeb2-HQ French (14,6 %), FineWeb-Edu (11,5 %), DCLM-Edu (7,2 %), Ultra-FineWeb (5,6 %), FineWeb-HQ (5,1 %), FinePDFs French (4,8 %), FineWiki EN/FR (7,8 %), FineMath (5,0 %), FineWeb-2 French (3,2 %), FinePDFs-Edu (2,8 %) y SYNTH de PleIAs (2,7 %), junto a Stack-Edu, UltraData Code y Math, OpenCoder, Cosmopedia v2, StackExchange, Project Gutenberg, French-PD-Books, FineWeb2-HQ-QA, OpenMathReasoning, OpenThoughts3, peS2o y YouTube-Commons.

La optimizacion uso Muon (lr 0,02) para las matrices y AdamW (lr 3e-3) para el resto de parametros, con un schedule WSD: 500 pasos de warmup, meseta constante y decaimiento lineal en el ultimo 20 % de los pasos, fase de decaimiento en la que se alimento el modelo con una mezcla de datos de mayor calidad (1,6 B de tokens separados). Batch de 128 secuencias x 2.048 tokens = 262.144 tokens por paso, durante 30.517 pasos. Precisión de autocast en bfloat16 con pesos en float32 (los pesos publicados conservan float32). No se menciona RLHF, DPO ni ningun tipo de ajuste por preferencias.

## Capacidades

- Continuacion de texto autorregresiva en frances e ingles; el modelo es base, no sigue instrucciones.
- Generacion de codigo (12,6 % del corpus de entrenamiento) y de contenido matematico (9,0 % del corpus), aunque sin garantias de correctitud aritmetica.
- Capacidad de razonamiento emergente limitada, apoyada en el 7,4 % de datos sinteticos de razonamiento y preguntas-respuestas.
- Multilingue parcial: frances e ingles principales, con exposicion residual a 26 idiomas adicionales (3,6 % del corpus).
- Rellenado y finalizacion de documentos; el fin de documento se marca con el token `<|fin|>` (id 0).
- No dispone de soporte documentado de tool calling, function calling, modo thinking, vision, audio ni comportamiento de agente.

## Casos de uso

- Autocompletado de texto en frances dentro de editores o formularios: con 2.048 tokens de contexto y un tokenizador BPE entrenado en frances, el modelo puede completar parrafos o campos a partir de un prefijo, con latencia muy baja por su tamano.
- Prototipado rapido de pipelines de generacion de texto: sirve como modelo de referencia en entornos de desarrollo (incluida CPU) para validar tokenizadores, plantillas de prompt y flujos de evaluacion antes de pasar a modelos mayores.
- Generacion de datos sinteticos de continuacion en frances e ingles: por su licencia Apache 2.0 y su naturaleza base, puede usarse para producir corpus de completado a escala con coste de computo minimo.
- Fine-tuning ligero en hardware de consumo: con 249,6 M de parametros y pesos de 1 GB, cabe en GPUs de 8-12 GB para ajuste supervisado (SFT) o LoRA sobre tareas especificas en frances.
- Investigacion sobre eficiencia de entrenamiento: el modelo y su receta (Muon + AdamW, WSD, 8 B tokens en una RTX 3060) sirven de linea base reproducible en estudios de escalado de datos y de optimizadores.
- Evaluacion comparativa de modelos pequenos: util como punto de control de bajo coste en suites de evaluacion tipo lm-evaluation-harness, tanto en tareas de ingles como en HellaSwag y ARC-Challenge traducidos al frances (Okapi).
- Aplicaciones de bajo presupuesto en el borde (edge): al caber en memoria de GPU de consumo o CPU y cargar con `transformers` sin `trust_remote_code`, es viable en demos locales, entornos educativos y pruebas de concepto offline.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks desglosados en la informacion disponible (la model card remite a una imagen `benchmarks.svg` sin cifras en texto). El autor indica cualitativamente que la evaluacion se realizo en modo zero-shot con scoring de verosimilitud (`acc_norm`) de lm-evaluation-harness, con los mismos prompts y sistema de puntuacion para todos los modelos comparados, usando el token de inicio que cada tokenizador anade por defecto; los conjuntos franceses son las traducciones Okapi de HellaSwag y ARC-Challenge, y Belebele se evalua como completado de texto.

| Comparativa (segun el autor) | Resultado |
|---|---|
| Zenko mini 250M (8-10 B tokens) vs Pythia-160M (300 B tokens) | Por delante en 8 de 8 benchmarks |
| Zenko mini 250M vs GPT-2 | Por delante en 7 de 8 benchmarks |
| Zenko mini 250M vs SmolLM2-135M (2 T tokens) en frances | Por delante en los 3 benchmarks franceses |
| Zenko mini 250M vs SmolLM2-135M en ingles | Por detras |
| Zenko mini 250M vs modelos con billones de tokens (SmolLM2, LFM2.5, Qwen2.5 18 T) | Claramente por detras en conjunto |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float32 (los pesos publicados suman 249,6 M de parametros); en bf16/fp16 alrededor de 0,5 GB y en cuantizacion de 8 bits alrededor de 0,25 GB. Con cache KV para 2.048 tokens (22 capas, 4 cabezas KV de dimension 64) el overhead adicional es de decenas de MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entreno el modelo en una NVIDIA RTX 3060 de 12 GB. Tambien es viable en RTX 4090, RTX 3090, T4 o A100/H100 (sobrada), y en CPU para inferencia de baja concurrencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, incluidas GTX 1650, RTX 3050 y equipos integrados con suficiente memoria compartida.
- Opciones de despliegue: `transformers >= 5.2` con `Qwen3_5ForCausalLM` (nativa, sin `trust_remote_code`); conversion a GGUF para llama.cpp/Ollama no documentada por el autor pero tecnicamente posible; vLLM y TGI no documentados para esta arquitectura recien introducida; el tag `endpoints_compatible` del Hub indica compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. En la practica, por debajo de 1 ms por token en GPU moderna en batch 1 es esperable en modelos de este tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Idiomas | Licencia | Rendimiento segun Zenko mini |
|---|---|---|---|---|---|---|
| Zenko mini 250M Base | 249,6 M | 2.048 | 8-10 B | fr, en (+26 residuales) | Apache 2.0 | Referencia |
| Pythia-160M | 162 M | 2.048 | 300 B | en | Apache 2.0 | Zenko por delante en 8/8 |
| GPT-2 (124M) | 124 M | 1.024 | ~40 B | en | MIT (pesos) | Zenko por delante en 7/8 |
| SmolLM2-135M | 135 M | 2.048 | 2 T | en (+ datos multilingues) | Apache 2.0 | Zenko mejor en frances, peor en ingles |
| Qwen2.5 (18 T) | 0,5 B-1,5 B | 32.768 | 18 T | multilingue | Apache 2.0 | Claramente por delante en conjunto |

Nota: los datos de contexto y tokens de entrenamiento de los modelos comparados provienen de la informacion general del sector y no del material proporcionado; el autor solo reporta los resultados relativos anteriores.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no esta alineado y no tiene ajuste de seguridad ni de rechazo; no debe exponerse directamente a usuarios finales.
- Sesgos conocidos: no disponible en detalle, pero las fuentes son en su mayoria web en ingles (40 %) y frances (27,3 %), por lo que hereda sesgos de esos corpus; el 3,6 % de datos en otros 26 idiomas implica cobertura muy marginal fuera de frances e ingles.
- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo produce texto fluido pero a menudo afirma hechos falsos; no debe usarse para decisiones o datos que importen sin verificacion.
- Airtmetica no fiable: a pesar del 9,0 % de datos matematicos, el autor indica que no hace calculo aritmetico fiable.
- Repeticion: el autor advierte de que el modelo puede repetirse.
- Ventana de contexto muy corta (2.048 tokens): no apto para tareas de contexto largo sin recorte o ventanas deslizantes.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las condiciones habituales de atribucion y aviso de cambios; no hay restricciones adicionales documentadas.
- Requier `transformers >= 5.2` y su clase `Qwen3_5ForCausalLM`; en versiones anteriores no carga sin adaptar la arquitectura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-27: sin validacion independiente de la comunidad.
- Pesos en float32: mayor consumo de disco y memoria que una version en bf16; no se ofrecen cuantizaciones preconvertidas.
- Sin datos numericos de benchmarks en texto, solo una imagen de referencia en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Zenko-mini-250m-base
- Conjunto de datos de evaluacion Okapi (referenciado para los benchmarks franceses): no disponible como enlace directo en la informacion proporcionada
- FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Ultra-FineWeb (openbmb): https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FinePDFs-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- SYNTH (PleIAs): https://huggingface.co/datasets/PleIAs/SYNTH
- Stack-Edu: https://huggingface.co/datasets/HuggingFaceTB/stack-edu
- UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- French-PD-Books: https://huggingface.co/datasets/PleIAs/French-PD-Books
- lm-evaluation-harness (framework de evaluacion citado): https://github.com/EleutherAI/lm-evaluation-harness
- Paper, blog o demo del autor: no disponible en la informacion proporcionada
