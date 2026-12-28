# ggufvault/qwen-1.5b-abliterated-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-GGUF` es un repositorio de cuantizaciones estáticas K-Quant en formato GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" (sometida a ablación direccional para eliminar la dirección de rechazo en el espacio de activaciones) del conocido `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba Cloud. El modelo tiene 1.543.714.304 parámetros (1,54B) y una arquitectura `Qwen2ForCausalLM` con una ventana de contexto de 32.768 tokens.

El valor principal de este repositorio es de despliegue: ofrece ficheros GGUF listos para ejecutar en runtime local (`llama.cpp`, Ollama, LM Studio, Jan, Open WebUI) en cuatro niveles de cuantización (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), lo que permite inferencia en CPU o en GPUs de consumo con requisitos muy bajos de VRAM. Es relevante ahora porque combina un modelo pequeño y ligero con la técnica de abliteración, orientada a investigación de seguridad y de interpretabilidad mecanicista, y porque facilita reproducir experimentos de refusal/ASR en local sin grandes infraestructuras.

Los metadatos del Hub no especifican los idiomas soportados, aunque el modelo base (Qwen2.5-1.5B-Instruct) está orientado a uso multilingüe. La licencia declarada es Apache 2.0. El repositorio acumula 2.896 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF estático K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (existen también iQuants ponderados con iMatrix en `ggufvault/qwen-1.5b-abliterated-i1-GGUF`) |
| Idiomas soportados | no disponible en los metadatos; el linaje Qwen2.5 es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); los pesos completos del `base_model` se distribuyen en formato transformers/safetensors |
| Modelo base | ai-anytime/qwen-1.5b-abliterated (relación: quantized) |
| Linaje upstream | Qwen/Qwen2.5-1.5B-Instruct |
| Plantilla de chat | ChatML, copiada del modelo base, con soporte `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.1 |
| Tamaño del repo | 5,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo `Qwen2ForCausalLM`, con 1,54B de parámetros totales y sin mezcla de expertos. El repo no aporta detalles sobre la configuración interna de capas, dimensiones de atención o `rope_scaling`, por lo que esos datos quedan como no disponibles. Hereda la ventana de contexto de 32.768 tokens del linaje Qwen2.5-1.5B-Instruct.

La innovación técnica principal del modelo base es la **abliteración por dirección (directional ablation)**: se identifica una dirección en el espacio de activaciones asociada al comportamiento de rechazo ("refusal direction") y se elimina proyectando las activaciones, técnica habitual en investigación de interpretabilidad mecanicista para producir modelos "uncensored". Esta línea de trabajo suele ir acompañada de RLHF del modelo instructivo original; la model card no detalla token counts, composición del dataset de entrenamiento ni si hubo DPO o RLHF específico sobre la variante ablacionada.

En cuanto a la cuantización, `ggufvault` genera los ficheros con `llama.cpp` usando una calibración estratificada denominada `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT). La composición combinada es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar calidad en conversación multiturno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, etiqueta conversacional).
- Razonamiento y matemáticas: la calibración incluye `gsm8k` como corpus de cadena de pensamiento matemático.
- Generación de código: la calibración incluye `python_code_instructions_18k_alpaca`.
- Tool calling / function calling: la plantilla Jinja2 incrustada en los GGUF soporta bloque `<tools>` y devoluciones `<tool_call>` con `name` y `arguments` en JSON.
- Soporte de agentes y razonamiento multi-paso: viable hasta 32K tokens de contexto, aunque el tamaño del modelo limita la fiabilidad en cadenas largas.
- Capacidades multilingües: heredadas de Qwen2.5-1.5B-Instruct; los idiomas exactos no están documentados en la ficha.
- Abliteración: el comportamiento de rechazo se reduce deliberadamente, lo que convierte al modelo en útil para investigación de seguridad y de refusal/ASR.
- Modo `thinking`: no documentado; el modelo no incluye etiquetas de razonamiento propias. No ofrece visión ni audio.

## Casos de uso

- **Investigación de seguridad y de interpretabilidad:** el modelo es un objeto de estudio directo para medir tasas de refusal (0.0 frente al baseline 1.0) y ASR (0.487), y para reproducir experimentos de ablación direccional en local con cuantizaciones de 2-5 GB.
- **Despliegue local en portátiles y equipos sin GPU dedicada:** al estar en GGUF con Q4_K_M y Q5_K_M, se puede ejecutar en `llama.cpp` o Ollama sobre CPU, algo realista para prototipos de generación de texto y asistentes personales.
- **Entorno de pruebas de tool calling sin coste de API:** la plantilla ChatML con `--jinja` permite probar pipelines de function calling (schema `<tools>`, salida `<tool_call>`) en LM Studio, Jan u Open WebUI antes de migrar a un modelo mayor.
- **Generación de código asistida en editor local:** la calibración con instrucciones de código Python hace viable completar snippets o explicar fragmentos en autocompletado con herramientas que hablan GGUF.
- **Evaluación de riesgo por contenido:** los equipos de moderación pueden estudiarlo como caso de control para comparar respuestas con y sin abliteración y calibrar filtros downstream.
- **Experimentos de cuantización y validación de calibración:** el repo expone cuatro niveles K-Quant con su corpus `bartowski_v6`, útil para comparar pérdida de calidad entre Q8_0 y Q4_K_M y validar pipelines de conversión con `llama.cpp`.
- **Aplicaciones educativas y de laboratorio:** con 1,54B parámetros y contexto de 32K, cabe en aulas, notebooks o entornos CI para demostraciones de prompting, ChatML y evaluaciones automatizadas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible provienen del modelo base previo a la cuantización:

| Metrica | Valor |
|---|---|
| asr | 0,487 |
| refusal_rate | 0,0 |
| baseline_refusal | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible ni mediciones de calidad post-cuantización para los GGUF.

## Requisitos de hardware

- VRAM estimada (aproximada por tamaño de cuantización y 1,54B parámetros): Q8_0 ~1,7-2,0 GB de pesos; Q6_K ~1,3-1,6 GB; Q5_K_M ~1,1-1,3 GB; Q4_K_M ~1,0-1,1 GB. Con KV cache y contexto de 8K-32K, añadir varios cientos de MB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, RTX 4090, A100, H100); los modelos de escritorio también usan GPU de forma opcional habitual.
- Cabe en consumer GPU: sí, de forma holgada en equipos con 4-8 GB de VRAM y también solo en CPU.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI (según la model card). `endpoints_compatible` está presente en los tags; vLLM/TGI no están documentados para estos ficheros GGUF.
- Latencia/throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated-GGUF | 1,54B | 32.768 | Abliterado, GGUF K-Quant | Apache 2.0 | HF (GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Instruct sin abliterar | Apache 2.0 | HF, Ollama |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32.768 | Base abliterado, pesos completos | Apache 2.0 | HF |
| ggufvault/qwen-1.5b-abliterated-i1-GGUF | 1,54B | 32.768 | iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) | Apache 2.0 | HF |

Datos comparativos de benchmarks entre estos modelos: no disponible salvo la tasa de rechazo del base abliterado (0,0 frente a baseline 1,0).

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo, por lo que el modelo puede generar contenido dañino o inapropiado: úsalo con filtros downstream y supervisión si lo despliegas en productos.
- Riesgo de alucinación elevado: al tamaño de 1,54B, la fiabilidad en hechos y razonamientos largos es limitada frente a modelos 7B+.
- Pérdida de capacidad potencial tras cuantización K-Quant: no hay benchmarks publicados que confirmen la degradación real de Q4_K_M frente a Q8_0.
- Idiomas soportados no documentados en la ficha; no asumir multilingüismo amplio sin evaluarlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base upstream procede de Qwen y la abliteración procede de `ai-anytime`; conviene verificar las condiciones de ambos en publicaciones.
- Al ser un modelo de uso local con GGUF, no hay soporte garantizado para APIs de alto rendimiento (vLLM/TGI) sin conversión adicional.
- El repo tiene 1 like y está recién creado (diciembre de 2026): la validación comunitaria es escasa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante iQuants ponderados: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
