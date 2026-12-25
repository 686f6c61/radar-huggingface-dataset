# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF

## Resumen

Esta ficha describe una conversión a GGUF del modelo `DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning`, publicada por el usuario `ggufvault`. Se trata de un modelo de lenguaje de 8.030 millones de parámetros derivado de la familia Llama 3.3 8B Instruct (linaje declarado: `allura-forge/Llama-3.3-8B-Instruct`), afinado con un dataset de razonamiento de alto esfuerzo (`TeichAI/claude-4.5-opus-high-reasoning-250x`) y sometido a un proceso de "abliteration" o "heretic" que elimina parcialmente las capas de rechazo del modelo original.

El problema que resuelve es doble: por un lado, ofrece una ventana de contexto de 131.072 tokens en un peso de solo 8B, algo poco habitual en modelos de ese tamaño; por otro, la conversión a GGUF con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de数据中心.

Es relevante ahora porque combina tres tendencias activas: modelos compactos con contexto muy largo, destilación de trazas de razonamiento desde modelos frontera y versiones "descensuradas" para investigación sobre alineación y evaluación de salvaguardas. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el etiquetado "uncensored/abliterated" plantea cautelas importantes en despliegues de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, denso) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants en repo separado |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp/Ollama/LM Studio); repo fuente en safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.3 8B Instruct en formato `LlamaForCausalLM`: un transformer decoder-only denso con atención por ventana deslizante y RoPE, aquí extendido a 131.072 tokens de contexto. No hay mezcla de expertos ni capas recurrentes; el modelo revisado mantiene la estructura estándar de Llama 3. La plantilla de chat es la de Llama 3 (etiquetas `start_header_id`, `end_header_id`, `eot_id` y `eom_id`), compatible con `--jinja` en llama.cpp y con el formato de tool calling de Llama 3 (campo `Environment: ipython` y respuestas JSON con `name`/`parameters`).

El linaje de entrenamiento, según los metadatos, parte de `allura-forge/Llama-3.3-8B-Instruct`, pasa por el afinado de DavidAU sobre el dataset `TeichAI/claude-4.5-opus-high-reasoning-250x` (250 ejemplos de trazas de razonamiento de alto esfuerzo) y aplica modificaciones de tipo "heretic"/"abliterated" que reducen los mecanismos de rechazo. No se documentan el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. La cuantización se realizó con llama.cpp mediante K-Quants estáticos, calibrados con el corpus `bartowski_v6`, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca` (mezcla de chat multi-turno, tool calling, matemáticas CoT y código). El modelo fuente sugiere una temperatura de 0,6 y top_p de 0,9 por defecto.

## Capacidades

- Generación de texto conversacional multi-turno con hasta 131.072 tokens de contexto.
- Modo de razonamiento ("thinking"), heredado del dataset de alto esfuerzo; la configuración usa etiquetas think en la plantilla.
- Tool calling / function calling en el formato nativo de Llama 3, con soporte de `ipython` como entorno.
- Razonamiento multi-paso orientado a cadenas de pensamiento (CoT), útil para tareas matemáticas y lógicas.
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Capacidades multilingües declaradas para 8 idiomas: inglés, francés, alemán, español, italiano, portugués, chino y japonés.
- Comportamiento "abliterated"/"uncensored": filtra menos las solicitudes que el modelo base; pensado para investigación sobre salvaguardas y generación creativa sin restricciones.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; endpoints compatibles.

## Casos de uso

- Investigación sobre alineación y salvaguardas: comparar el comportamiento del modelo abliterated con el Llama 3.3 Instruct original para medir el efecto de eliminar capas de rechazo en tareas de red teaming y evaluación de seguridad.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de hasta ~128K tokens en una sola pasada, sin troceado agresivo, gracias a la ventana extendida.
- Asistentes locales de escritorio: integración en Ollama o LM Studio en un portátil con 16-24 GB de VRAM usando Q4_K_M o Q5_K_M, con privacidad total y sin coste de API.
- Generación creativa sin restricciones: escritura de ficción, guiones o world-building donde el filtrado del modelo base resulta limitante, aprovechando la etiqueta "creative" y la abliteración.
- Razonamiento matemático y técnico offline: uso del modo thinking para problemas de varios pasos (cálculo, lógica, depuración) en entornos aislados sin acceso a modelos en la nube.
- Prototipado de agentes con tool calling: pipelines de agentes multi-paso que invocan funciones en formato Llama 3, útil para pruebas locales antes de migrar a modelos mayores.
- Traducción y asistentes multilingües: soporte de 8 idiomas para tareas de atención en español, francés, alemán, italiano, portugués, chino y japonés en despliegues internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de referencia ("Benchmark Figure") copiada del modelo base, pero no presenta cifras numéricas en texto (MMLU, HumanEval, GSM8K, etc.) que puedan tabularse con rigor. Tampoco hay comparativas cuantitativas del efecto de la cuantización Q8_0 frente a Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8,03B, pesos en GGUF):
  - Q8_0: ~8,5-9,5 GB de pesos + KV cache (para 8K de contexto, ~0,5-1 GB; para 128K, varios GB adicionales).
  - Q6_K: ~6,5-7 GB.
  - Q5_K_M: ~5,5-6 GB.
  - Q4_K_M: ~4,5-5 GB (opción más ligera).
- GPU recomendadas:
  - Inferencia cómoda en Q8_0: RTX 4090 (24 GB), RTX 3090, A6000.
  - Inferencia en Q4_K_M/Q5_K_M: RTX 4060 Ti 16 GB, RTX 4070, RTX 3080 12 GB, Apple Silicon con 16-24 GB unificados.
  - Servidores: A100 40/80 GB, H100, L40S para mayor concurrencia y contextos largos.
- Cabe en GPU de consumo: sí, en Q4_K_M/Q5_K_M en GPUs de 8-12 GB con contexto moderado; para contextos cercanos a 128K se recomienda ≥24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; endpoints compatibles con OpenAI por el servidor de llama.cpp.
- Latencia y throughput estimados: no disponible (no se publican cifras).
- Almacenamiento: el repo GGUF ocupa 26,9 GB en total por contener varias cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (GGUF) | 8,03B | 131.072 | Apache 2.0 | Base abliterated, razonamiento CoT, 8 idiomas |
| Llama 3.3 8B Instruct (original) | 8,03B | 128K | Llama 3 Community License | Base sin abliterar; filtrado estándar; comparativa directa |
| Mistral 7B Instruct v0.3 | 7,24B | 32K | Apache 2.0 | Alternativa densa de contexto corto; sin modo thinking |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | Contexto comparable, multilingüe, sin abliteration |

La comparativa con cifras de benchmarking no está disponible; la tabla se limita a parámetros, contexto y licencia. El modelo fuente (`DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning`) es comparable de forma directa, ya que esta ficha es su cuantización GGUF.

## Limitaciones y advertencias

- Riesgo de alucinación habitual en modelos de 8B; las trazas de razonamiento destiladas de un modelo mayor no garantizan corrección factual.
- La abliteración elimina parcialmente los mecanismos de rechazo: puede producir contenido dañino, ilegal o inseguro. No se recomienda su uso directo cara al público sin filtros adicionales.
- Sesgos potenciales heredados de Llama 3.3 y del dataset de destilación; no se documentan auditorías de sesgo.
- El contexto de 131.072 tokens no garantiza atención fiable a todo el rango; en modelos de 8B la degradación con contextos muy largos suele ser notable y no hay benchmarks publicados.
- Licencia Apache 2.0 declarada, pero al derivar de Llama 3.3 Instruct conviene revisar los términos de la licencia comunitaria de Llama en el linaje (la model card no aclara la compatibilidad completa de la cadena).
- El etiquetado "Claude-4.5-Opus" es una referencia al dataset de destilación, no a Claude como modelo base; no implica afiliación con Anthropic.
- No se han publicado evaluaciones numéricas de rendimiento ni del impacto de la cuantización.
- Para producción en entornos regulados, la falta de documentación de training data y de RLHF/DPO es un caveat relevante.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Linaje upstream (allura-forge): https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
