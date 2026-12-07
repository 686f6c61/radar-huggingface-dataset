# micic-mihajlo/diffusiongemma-tweet-v5-lora

## Resumen

DiffusionGemma Tweet-v5 LoRA es un adaptador PEFT de bajo rango pensado para convertir notas breves en publicaciones de X/Twitter con un tono natural y humano. Lo desarrolla el usuario independiente micic-mihajlo sobre el modelo base `google/diffusiongemma-26B-A4B-it`, un transformer de difusion por bloques de 26.000 millones de parametros totales y 4.000 millones activos (arquitectura MoE). El adaptador tiene 74,82 millones de parametros entrenables (un 0,289 % del total) con rango 32 y alpha 64.

El problema que aborda es concreto: el modelo base, sin ajuste, produce textos que los clasificadores de deteccion de IA identifican facilmente como generados por maquina (probabilidad media de parecer humano de 0,2329). Tras el ajuste, esa metrica sube a 0,5898 sin fusionar y a 0,6604 en la version fusionada en 4 bits para MLX, acercandose a los tweets humanos reales (0,5950). Es relevante porque demuestra un pipeline de alineacion completo (SFT, ReST adversarial, SFT conjunto y VRPO) sobre un modelo de difusion, una familia menos explorada que los transformers autorregresivos clasicos.

El adaptador esta especializado exclusivamente en ingles y en la tarea de redaccion de posts cortos. No es un modelo de proposito general: hereda las capacidades del base, pero su ajuste esta orientado a un dominio muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion por bloques (block-diffusion) con encoder causal y decoder de difusion, base MoE |
| Parametros totales | 74,82 M entrenables en el adaptador (0,289 % del base de 26B) |
| Parametros activos | 4B en el modelo base (A4B); no aplica al adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (checkpoint MLX pre-fusionado); el adaptador se distribuye en safetensors bf16 |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); checkpoint MLX 4-bit separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre `DiffusionGemmaForBlockDiffusion`, un modelo que combina un encoder causal autorregresivo con un decoder de difusion por bloques. Los pesos base estan atados (`_tied_weights_keys`) entre encoder y decoder, lo que impide llamar a `merge_and_unload()` sin romper el modelo; el autor insiste en mantener el adaptador adjunto via PEFT y generar con `get_base_model().generate(...)`. El LoRA usa r=32 y lora_alpha=64.

El entrenamiento se ejecuto en Modal con GPUs NVIDIA H200 en cuatro etapas. Primero, SFT de difusion por bloques sobre 554 tweets humanos auditados (2 epocas, lr=9e-5, peso eos-fill de 0,10). Segundo, mineria ReST adversarial con 400 semillas y 6 borradores cada una, filtrados con `tweet_gate_v6`, un ensemble de detectores humanos y un juez JSON de tres ejes. Tercero, SFT conjunto (2 epocas, lr=5e-5). Cuarto, una epoca de VRPO uniforme con RPO-NLL sobre 1.573 pares de preferencia emparejados por longitud y sin fuga de datos, con doble ruido antitetico estratificado K=4 (beta=1,5, sft_alpha=0,45, lr=1,2e-5, encoder_ar_alpha=0,10). El dataset de partida es `poseljacob/tweet-human-vs-ai-v5`.

## Capacidades

- Generacion de texto corto en ingles: transforma notas esquematicas en posts de X con ritmo casual y directo.
- Estilo humano: reduce marcadores tipicos de texto generado por IA (evita taboo words, muletillas y estructuras antiteticas, segun las metricas del autor).
- Fidelidad a la nota de entrada: mantiene los hechos de la nota sin inventar cifras, menciones ni datos.
- Generacion por difusion con pasos de denoising configurables (`max_denoising_steps`, `t_min`/`t_max`, sampler con cota de entropia).
- No soporta tool calling ni function calling de forma nativa en el adaptador.
- No esta orientado a agentes ni a razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Redaccion de posts para creadores tecnicos: a partir de una nota con la idea central, genera un post listo para publicar con tono humano, util para quien escribe mucho y quiere acelerar el borrador sin que suene a IA.
- Gestion de cuentas corporativas en X: convierte notas internas de producto o anuncios en publicaciones breves y naturales, reduciendo el riesgo de que los seguidores detecten texto generado.
- Generacion de variantes A/B: el pipeline permite producir varias versiones de un mismo post para testear engagement, gracias a la naturaleza estocastica del sampler de difusion.
- Anonimizacion de estilo: reescribir notas propias para que no coincidan con el estilo del modelo base, util en flujos donde la deteccion de IA penaliza el alcance.
- Investigacion sobre alineacion en modelos de difusion: el pipeline SFT + ReST + VRPO sirve como referencia reproducible para estudiar preferencias en arquitecturas no autorregresivas.
- Prototipado de asistentes de microblogging: integrable en herramientas de programacion de publicaciones que necesiten un paso de "humanizacion" del texto antes de publicar.
- Evaluacion de detectores de IA: el adaptador y sus metricas permiten calibrar clasificadores tipo ModernBERT, DeBERTa o RoBERTa frente a texto generado con ajuste fino.

## Benchmarks y rendimiento

Evaluacion sobre 71 prompts estrictamente no vistos (10 autores no vistos), `max_new_tokens=256`, `max_denoising_steps=48`, t=0,4 a 0,8, sin dcfg:

| Variante | p_human medio (3 modelos) | ModernBERT / DeBERTa / RoBERTa | Limpio y >=0,55 | Gate v6 limpio | Con hechos | Caracteres medios |
|---|---:|---:|---:|---:|---:|---:|
| Base (`google/diffusiongemma-26B-A4B-it`) | 0,2329 | 0,341 / 0,062 / 0,300 | 0,0 % | 73,2 % | 97,2 % | 204,3 |
| v4b LoRA sin fusionar (este repo) | 0,5898 (mediana 0,6036) | 0,690 / 0,393 / 0,705 | 50,7 % | 85,9 % | 95,8 % | 142,6 |
| v4b fusionado `sum` (MLX 4-bit) | 0,6604 | 0,766 / 0,504 / 0,709 | 56,3 % | 81,7 % | 97,2 % | 160,9 |
| Referencia `poseljacob/Inkling-2-Mini-tweet-v5` | 0,4050 | no disponible | no disponible | no disponible | 95,8 % | no disponible |
| Tweets humanos reales (n=71) | 0,5950 | 0,687 / 0,483 / 0,606 | 56,3 % | 94,4 % | 98,6 % | 185,7 |

Comparado con el base, el adaptador logra un 93,0 % de victorias en p_human bruto (+0,3569 de delta medio), un 88,7 % en la metrica compuesta, 100 % libre de taboo words y muletillas, y 98,6 % sin estructuras antiteticas. Los 10 autores no vistos superan la referencia de 0,4050, con un rango de 0,464 a 0,698.

## Requisitos de hardware

- El adaptador en si ocupa 0,6 GB (safetensors bf16); el modelo base de 26B en bf16 requiere aproximadamente 52 GB de VRAM.
- El checkpoint MLX 4-bit pre-fusionado ocupa 16,55 GB y esta pensado para Apple Silicon.
- GPU recomendadas para el base en bf16: A100 80 GB, H100 80 GB o H200; el entrenamiento se hizo en H200.
- En consumer GPU: el base completo no cabe en RTX 4090 (24 GB) en bf16; seria necesario cuantizar a 4 bits (unos 13-16 GB) o usar el checkpoint MLX en Mac con memoria unificada suficiente.
- Opciones de despliegue: `transformers` con PEFT (via oficial), MLX para Apple Silicon. No hay soporte documentado para vLLM, llama.cpp ni Ollama, dado que el modelo base es de difusion y no autorregresivo.
- Latencia y throughput: no disponibles; el sampler de difusion con 48 pasos de denoising anade coste frente a la generacion autorregresiva clasica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | p_human (3 modelos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma Tweet-v5 LoRA (este) | 74,82 M entrenables sobre base 26B-A4B | no disponible | 0,5898 (sin fusionar) / 0,6604 (MLX 4-bit) | Apache 2.0 | Hugging Face |
| `google/diffusiongemma-26B-A4B-it` (base) | 26B totales, 4B activos | no disponible | 0,2329 | no disponible en la informacion | Hugging Face |
| `poseljacob/Inkling-2-Mini-tweet-v5` | no disponible | no disponible | 0,4050 | no disponible | Hugging Face |
| Tweets humanos reales (referencia) | no aplica | no aplica | 0,5950 | no aplica | no aplica |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador; la evaluacion publicada se centra en metricas de estilo y deteccion de IA.

## Limitaciones y advertencias

- Solo ingles: no soporta castellano ni otros idiomas.
- Dominio muy estrecho: ajustado exclusivamente para posts de X; su uso fuera de ese formato degrada la calidad.
- Riesgo de alucinacion: aunque el autor reporta 95,8-97,2 % de fidelidad a los hechos de la nota, puede inventar detalles en notas ambiguas.
- No se debe llamar a `merge_and_unload()`: los pesos estan atados y la fusion rompe el modelo; hay que mantener el adaptador PEFT adjunto.
- La generacion requiere limpiar manualmente las etiquetas think y los tokens especiales del output (el ejemplo del autor usa expresiones regulares para ello).
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base `google/diffusiongemma-26B-A4B-it` antes de uso comercial.
- Los detectores de IA evolucionan: las metricas p_human son relativas a los tres clasificadores usados (ModernBERT, DeBERTa, RoBERTa) y pueden no generalizar.
- Repo con solo 61 descargas y 1 like: poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-lora
- Checkpoint MLX 4-bit: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Modelo de referencia: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Evaluacion completa: `eval_summary.md`, `eval_comparison.json` y `merge_ablation.json` en el repositorio del adaptador
