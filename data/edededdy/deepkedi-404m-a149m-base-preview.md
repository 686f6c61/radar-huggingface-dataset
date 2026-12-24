# edededdy/DeepKedi-404M-A149M-Base-Preview

## Resumen

DeepKedi-404M-A149M-Base-Preview es un checkpoint de preentrenamiento (stage 1) de una familia de modelos de lenguaje desarrollada desde cero por el autor edededdy dentro del marco de investigacion abierto DeepKedi. Implementa una arquitectura inspirada en DeepSeek-V3 que combina Multi-Head Latent Attention (MLA) con Mixture-of-Experts (MoE): 18 capas con d_model de 768, de las cuales 2 son capas densas SwiGLU iniciales y 16 son capas MoE con 10 expertos enrutados y 1 compartido.

El modelo tiene 375,7 millones de parametros totales y 149,2 millones activos por token (39,7 %), con vocabulario de 32K. Se ha entrenado con 21.000 millones de tokens unicos (2,79 veces la regla de Chinchilla) sobre un curriculum V2 de 25B tokens, en ~93 horas y con ~98 dolares de computo en una GPU NVIDIA L40S mas una RTX 4090.

Es relevante ahora como pieza de investigacion reproducible: el checkpoint esta deliberadamente "aparcado" en el pico de learning rate constante del esquema WSD (sin annealing ni SFT), pensado como punto de bifurcacion limpio para estudiar leyes de escalado, arquitecturas MoE/MLA y tecnicas de balanceo de expertos sin perdida auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA) y Mixture-of-Experts DeepSeekMoE |
| Parametros totales | 375,68 M (375.681.312 segun metadatos del Hub) |
| Parametros activos | 149,19 M (39,7 %); 124,02 M excluyendo la tabla de embeddings atada |
| Longitud de contexto | 2.048 tokens (con soporte YaRN para expansion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas / dimension oculta | 18 capas / d_model = 768 (2 densas SwiGLU + 16 MoE) |
| Cabezas de atencion | 12 cabezas, rank latente KV = 192, dim RoPE desacoplada = 32, head_dim = 64 |
| Cache KV | 8.064 bytes/token en bf16 (15,75 MB a 2.048 tokens) |
| Expertos | 10 enrutados (768 ocultos, top-2) + 1 compartido siempre activo |
| Enrutamiento | Sesgo aux-loss-free (0,001) + z-loss simetrico (0,001) + balanceo sigmoide (1e-4) |
| Vocabulario | 32K |
| Tokens de entrenamiento | 21,00 B unicos (2,79x Chinchilla) |

## Arquitectura y entrenamiento

DeepKedi-404M-A149M usa atencion MLA (Multi-Head Latent Attention) con QK-Norm, RoPE con theta = 100.000 (preparada para YaRN) y un cache KV compacto que almacena solo 192 + 32 = 224 elementos por capa, lo que reduce drasticamente el consumo de memoria en inferencia con contexto largo. Las dos primeras capas (L00-L01) son densas SwiGLU con intermediate_size de 2.304; las 16 restantes son capas DeepSeekMoE con 10 expertos SwiGLU enrutados (top-2) mas un experto compartido siempre activo y compuerta sigmoide.

El entrenamiento sigue un curriculum V2 de 25B tokens dividido en 21B de stage 1 y 4B de annealing (stage 2, aun no aplicado). Se completo el stage 1 en el paso 40.054 con LR pico constante (sin cooldown) en ~93 horas sobre 1x NVIDIA Ada (L40S + RTX 4090). El dataset combina FineWeb-Edu, Wikipedia, SmolLM-Corpus, Cosmopedia, CodeParrot Clean, OpenCodeInstruct, CodeFeedback-Filtered-Instruction y FineMath. No se ha aplicado SFT ni RL (GRPO) todavia. El balanceo de carga usa tecnicas sin perdida auxiliar clasica: bias update speed 0,001, z-loss simetrico y un peso ligero de balanceo sigmoide; la auditoria describe 0 expertos muertos de 160 en 4,20B tokens por experto enrutado. El tokenizador unificado incluye etiquetas para system prompt, bloques de razonamiento (etiquetas think) y tool calling (tags tool_call / tool_response), pensadas para fases posteriores de SFT y RL.

## Capacidades

- Generacion de texto en ingles, con especial soltura en prosa tipo libro de texto y codigo Python.
- Completado de codigo: cierra funciones y fragmentos correctamente, con resultados modestos en HumanEval en estado base.
- Razonamiento matematico basico: aritmetica sencilla (40,1 % en ArithMark-3.0), pero todavia alucina en problemas de varios pasos.
- Conocimiento general y cientifico a nivel de modelo base: 76,8 % en SciQ, 28,59 % en MMLU cloze.
- Sin seguimiento de instrucciones de chat todavia (el checkpoint no ha pasado por SFT).
- Sin tool calling operativo: el tokenizador reserva los tags tool_call / tool_response pero el modelo no ha sido afinado para usarlos.
- Sin capacidades de vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion de leyes de escalado y arquitecturas MoE/MLA: sirve como punto de partida reproducible para estudio de especializacion de expertos, util por sus 0 expertos muertos de 160.
- Fork de experimentos WSD: al estar en LR pico constante, investigadores pueden bifurcar annealing de 4B tokens y comparar curvas frente al checkpoint base.
- Comparaciones de arquitectura: DeepKedi expone presets (dense, GQA, MLA, MoE, Hybrid GLA, Looped) entrenados en condiciones comparables, util para experimentos controlados.
- Benchmarking de eficiencia de atencion: el cache KV reducido (8.064 bytes/token) permite medir throughput y consumo de VRAM frente a atencion MHA/GQA equivalente.
- Fine-tuning experimental en codigo: los datos de codigo (CodeParrot Clean, OpenCodeInstruct, CodeFeedback) y el buen completado de Python permiten partir de el para SFT sobre dominios concretos.
- Educacion e investigacion academica: la licencia Apache 2.0 y el bajo coste de ejecucion (~376M totales, 149M activos) lo hacen adecuado para laboratorios con una sola RTX 4090.
- Esquemas de evaluacion de modelos base: por su tamano, puede ejecutarse rapidamente en baterias de benchmarks y servir de referencia interna para equipos.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Resultado |
|---|---|
| Open SLM Intelligence Index | 22,73 (AM3-proxy: 22,21) |
| SciQ | 76,8 % (81,4 % accuracy bruta) |
| ARC-Easy | 52,2 % (57,1 % bruta) |
| ARC-Challenge | 28,2 % (+2,2 pts sobre Pythia-1.4B con 300B tokens) |
| HellaSwag | 37,5 % |
| PIQA | 65,6 % |
| ArithMark-3.0 | 40,1 % |
| MMLU Cloze (57 asignaturas) | 28,59 % (31,96 % Other, 29,99 % Bio & Medicine, 29,77 % Social Sciences) |
| OpenAI HumanEval Pass@1 | 12,2 % - 14,0 % (20-23/164); 9/9 en sondas Python unit-testeadas |
| Expertos MoE muertos | 0 de 160 (carga mediana 1,26x, peor capa 1,61x) |

## Requisitos de hardware

- VRAM estimada en bf16: ~0,75-1,0 GB para pesos (375,7M parametros), mas cache KV de 15,75 MB a 2.048 tokens de contexto, mas overhead de activaciones.
- En inferencia con cuantizacion de 8 bits o 4 bits el modelo quedaria por debajo de 0,5 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe en cualquier GPU consumer moderna: RTX 4090, RTX 3090, incluso RTX 4070 o inferiores; el entrenamiento completo uso L40S + RTX 4090.
- Puede ejecutarse en CPU con llama.cpp si se convierte a GGUF, aunque no se proporciona dicha conversion.
- Opciones de despliegue: transformers (pipeline text-generation, segun metadatos del Hub), vLLM y TGI en principio compatibles por formato safetensors; llama.cpp/Ollama requeririan conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Param. totales | Param. activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepKedi-404M-A149M (este) | 375,7M | 149,2M | 2.048 | Apache 2.0 | Base theta, MoE + MLA, 21B tokens |
| DeepKedi-216M-A98M | 215,6M | 97,6M | 2.048 | Apache 2.0 | Version menor de la misma familia, 8 expertos top-2 (+1 shared) |
| DeepKedi-300M-dense | 282M | 282M | 2.048 | Apache 2.0 | Variante GQA densa del mismo marco |
| Pythia-1.4B | 1.400M | 1.400M | 2.048 | Apache 2.0 | Referencia citada (300B tokens); DeepKedi le supera en ARC-Challenge (+2,2 pts) |
| Qwen/OLMo de ~400M | no disponible | no disponible | no disponible | no disponible | No comparable disponible en la informacion proporcionada para modelos MoE de este tamano |

## Limitaciones y advertencias

- Es un checkpoint base sin SFT: no sigue instrucciones de chat ni conversa naturalmente.
- Alucina en preguntas de trivia dificiles y en matematicas multi-paso.
- Resultados academicos bajos en MMLU (28,59 %) y HumanEval (12-14 %): no apto para tareas sensibles de razonamiento.
- Solo ingles; no soporta multilingue.
- Contexto limitado (2.048 tokens) hasta que se aplique el stage 2 con expansion de contexto.
- El autor advierte explicitamente que no se use para nada importante.
- No afiliado a DeepSeek.
- Sesgos: no se documentan analisis de sesgos; como base entrenada con datos web y codigo, hereda sesgos presentes en las fuentes.
- Riesgo de licencia: Apache 2.0 permite uso comercial, pero la calidad del modelo base lo hace inadecuado para produccion sin fases posteriores de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Repo GitHub del marco DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Version anterior de la familia: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
