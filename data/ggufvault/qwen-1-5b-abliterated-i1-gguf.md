# ggufvault/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato IQ (imatrix) del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante del checkpoint `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba Cloud a la que se le ha aplicado abliteration (ablación direccional de la dirección de rechazo) para eliminar la tasa de negativas a responder. El trabajo de cuantización lo realiza la organizaci�n ggufvault con llama.cpp, y produce ficheros listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene 1.543.714.304 parámetros (1,54B) con arquitectura `Qwen2ForCausalLM`, ventana de contexto de 32.768 tokens y plantilla de chat ChatML. Es relevante porque combina un tamaño muy reducido —desplegable en tarjetas gráficas de consumo y incluso en CPU— con cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M protegidas por tensor de salida y embeddings a Q8_0, lo que reduce el impacto de la cuantización en modelos pequeños.

El interés principal es doble: por un lado, ofrece una alternativa práctica de generación de texto local para entornos con recursos limitados; por otro, el modelo base está orientado a investigación de seguridad y mechanistic interpretability, ya que se documenta como "uncensored" con tasa de rechazo 0.0 frente una línea base de 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix/i1-GGUF); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo hermano |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (distribucion cuantizada con llama.cpp); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura es `Qwen2ForCausalLM`, un transformer decoder-only denso con atención completa y 32.768 tokens de contexto máximo, heredada de `Qwen/Qwen2.5-1.5B-Instruct` vía `ai-anytime/qwen-1.5b-abliterated`. Sobre ese checkpoint se aplicó abliteration (ablación direccional, directional ablation) de la dirección de rechazo en las capas internas, técnica propia de mechanistic interpretability que busca eliminar la tendencia a negarse a responder sin reentrenar los pesos con RLHF adicional. La model card no detalla número de tokens de entrenamiento ni composición del dataset original.

La cuantización es el trabajo propio de este repositorio: se han generado ficheros IQ4_NL, IQ4_XS e IQ3_M con matrices de importancia (imatrix) calibradas sobre el corpus `bartowski_v6` de GGUFVault, una mezcla híbrida de chat, tool calling, código y cadena de pensamiento compuesta por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica protección de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`). La plantilla ChatML está embebida en la clave `tokenizer.chat_template` del GGUF, lista para `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y 32K tokens de contexto.
- Soporte de tool calling / function calling mediante bloques XML `<tool_call>` y `</tool_call>` con argumentos JSON, con plantilla Jinja2 embebida.
- Capacidad de razonamiento con cadena de pensamiento (el corpus de calibración incluye CoT matemático de GSM8K).
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Modo "uncensored": tasa de rechazo medida de 0.0 frente a 1.0 de línea base, según los datos del modelo base.
- Multilingüe: los idiomas no están documentados en la información disponible, aunque el modelo upstream Qwen2.5-Instruct declara soporte multilingüe sin detallar.
- Ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No dispone de visión, audio ni otras modalidades: pipeline `text-generation`.

## Casos de uso

- Atención al cliente local multi-turno: el modelo mantiene conversaciones con hasta 32.768 tokens de contexto, suficiente para hilos largos de soporte con historial extenso, desplegable en un portátil con Ollama.
- Asistente de código en el editor: soporta tool calling y ChatML con bloques XML, integrable en extensiones que invocan funciones como lectura de ficheros o ejecución de tests.
- Investigación en seguridad y mechanistic interpretability: el modelo base documenta una tasa de rechazo 0.0 frente a 1.0 de línea base, útil como sujeto experimental para estudiar direcciones de rechazo y comportamiento under refusal.
- Clasificación y extracción de información en pipelines offline: al ser un modelo de 1,54B cuantizado a IQ4_XS o IQ3_M, cabe en tarjetas de consumo y procesa volúmenes grandes por lotes.
- Generación de documentación técnica y resúmenes: el modelo hereda capacidades conversacionales de Qwen2.5-1.5B-Instruct con razonamiento básico, adecuado para tareas de transformación de texto repetitivas.
- Agentes sencillos multi-paso: el soporte de tool calling con formato JSON y plantilla Jinja lista para `--jinja` permite orquestar bucles cortos de lectura-acción en entornos con presupuesto de VRAM pequeño.
- Prototipado y evaluación de cuantizaciones IQ: al incluir varias cuantizaciones del mismo modelo en el mismo repo, es útil para comparar calidad IQ4_NL frente a IQ4_XS e IQ3_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente las cifras del modelo base (pre-cuantización) indicadas abajo, pero no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la model card.

| Metrica | Valor |
|---|---|
| asr | 0,487 |
| refusal_rate | 0,0 |
| baseline_refusal | 1,0 |

## Requisitos de hardware

- VRAM estimada: aproximadamente entre 0,8 y 1,1 GB para IQ3_M, IQ4_XS e IQ4_NL; el repo completo ocupa 2,8 GB, pero cada fichero de cuantización ronda 1 GB o menos. En CPU con llama.cpp, RAM equivalente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 3060, RTX 4060). En A100/H100 cabe con holgura pero es sobredimensionada para 1,54B.
- Cabe en GPU de consumo: sí, en GPUs de gama entrada (GTX 1650, RTX 3050 6 GB), portátiles con 4 GB y Raspberry Pi 5 con 8 GB (IQ3_M en CPU).
- Despliegue: llama.cpp (`--jinja` para la plantilla tool calling), Ollama, LM Studio, Jan, Open WebUI; no se menciona soporte específico de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponible; los ficheros IQ están diseñados para ejecutarse en hardware modesto, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Relevancia |
|---|---|---|---|---|---|
| ggufvault/qwen-1.5b-abliterated-i1-GGUF (este) | 1,54B | 32.768 | apache-2.0 | IQ4_NL, IQ4_XS, IQ3_M | Cuantización imatrix del base abliterated |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32.768 (heredado) | apache-2.0 | safetensors (fuente) | Checkpoint base abliterated |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | apache-2.0 | safetensors y GGUF de terceros | Modelo upstream original, con rechazo activo |
| ggufvault/qwen-1.5b-abliterated-GGUF | 1,54B | 32.768 | apache-2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Cuantizaciones K-quant estaticas del mismo base |

## Limitaciones y advertencias

- El modelo es un "abliterated" sin salvaguardas de rechazo: la tasa de rechazo documentada es 0.0, lo que implica que puede generar contenido perjudicial o no filtrado. Requiere un filtro externo en producción.
- Riesgo de alucinación: con 1,54B parámetros, la capacidad de razonamiento es limitada y la tasa de alucinación en dominios especializados será alta; el corpus de calibración incluye GSM8K pero no se han publicado métricas cuantitativas.
- Las cuantizaciones IQ3_M introducen pérdida de calidad mayor que IQ4_XS e IQ4_NL; para casos sensibles conviene IQ4_NL o mismas K-quants del repo hermano.
- La información de idiomas no está disponible; aunque Qwen2.5-Instruct declara soporte multilingüe, no se ha verificado para esta variante abliterada.
- Licencia Apache 2.0 permite uso comercial con atribución; sin embargo, el carácter "uncensored" y las posibles salidas pueden tener implicaciones de compliance en productos sujetos a regulación de contenido.
- El contexto de 32.768 tokens está declarado por el autor, pero el modelo base Qwen2.5-1.5B-Instruct nominalmente soporta hasta 32K; no hay verificación empírica publicada de calidad a esa longitud.
- La plantilla ChatML está copiada del modelo base y lista para `--jinja`, pero si se usa sin ese flag hay riesgo de mal formateo de tool calls.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo upstream Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repo hermano con K-quants estáticos: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
