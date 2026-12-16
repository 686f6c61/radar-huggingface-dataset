# ggufvault/Prism-4B-Flare-1213-i1-GGUF

## Resumen

Prism-4B-Flare-1213-i1-GGUF es una colección de cuantizaciones GGUF del modelo Prism-4B-Flare-1213, publicada por el usuario ggufvault. El modelo base, desarrollado por saurabh4269, es un ajuste de Qwen3-4B-Instruct-2507 con arquitectura Qwen3ForCausalLM, 4.022 millones de parámetros y una ventana de contexto máxima de 262.144 tokens. Esta versión i1-GGUF emplea cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp e imatrix, y está orientada a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia del modelo reside en su combinación de tamaño compacto (4B), contexto muy largo (256K) y licencia Apache 2.0, lo que lo hace apto para entornos con recursos limitados que requieren procesar documentos extensos o conversaciones multi-turno. La plantilla de chat ChatML incluye una instrucción de sistema orientada a extracción de información estructurada en JSON, lo que sugiere un enfoque hacia tareas de information extraction, tool calling y generación de código.

El repositorio ocupa 6,9 GB e incluye únicamente los ficheros cuantizados; las cuantizaciones estándar K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen por separado en ggufvault/Prism-4B-Flare-1213-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); Q8_0 en tensores de salida/embedding |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atención completa y las optimizaciones propias de la familia Qwen3. Cuenta con 4.022 millones de parámetros y soporta hasta 262.144 tokens de contexto. La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y está lista para su uso con `--jinja` en llama.cpp.

El proceso de cuantización emplea el corpus de calibración bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se ejecutó con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración), con protección de tensores de salida/embedding en Q8_0 (perfil `sota_protect`). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO o innovaciones técnicas).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Extracción de información estructurada en JSON (la plantilla incluye una instrucción de sistema específica para devolver un único valor JSON compacto con esquema exacto).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus de calibración incluye Python Code Instructions).
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Extracción de datos estructurados de facturas y documentos: la plantilla de chat incluye macros Jinja para normalizar importes, tipos de IVA y fechas, lo que permite convertir texto no estructurado en JSON con esquema fijo. Adecuado por su contexto de 256K y su orientación explícita a information extraction.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 256K tokens), lo que permite mantener historiales extensos sin truncar. Su tamaño de 4B reduce costes de inferencia en producción.
- Generación de código asistida en local: con cuantización IQ4_XS o IQ4_NL cabe en GPUs de consumo y puede integrarse en editores o pipelines de CI/CD mediante llama.cpp u Ollama.
- Agentes con tool calling: el soporte de bloques `<tool_call>` con argumentos JSON permite construir agentes que invocan funciones externas, encadenando múltiples pasos de razonamiento.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto se pueden analizar contratos, informes o expedientes completos sin fragmentación, usando LM Studio o Ollama en equipos con 8-16 GB de VRAM.
- Resumen y Q&A sobre bases de conocimiento: el modelo puede responder preguntas sobre corpus extensos en entornos con requisitos de privacidad, al ejecutarse íntegramente en local.
- Prototipado de pipelines de extracción JSON: con temperatura 0.0 por defecto (según generation_config.json), es adecuado para tareas deterministas de extracción y clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parámetros):
  - IQ3_M: aproximadamente 2,5-3 GB.
  - IQ4_XS: aproximadamente 3-3,5 GB.
  - IQ4_NL: aproximadamente 3,5-4 GB.
  - Con overhead de contexto KV cache, añadir 1-4 GB según longitud de contexto utilizada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cabe en GPUs de consumo con 6-8 GB para cuantizaciones IQ3_M/IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (etiqueta `vllm` presente en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Flare-1213 (i1-GGUF) | 4,02B | 262.144 | apache-2.0 | GGUF (este repo) + K-Quants separados |
| Qwen3-4B-Instruct-2507 | ~4B | 262.144 (upstream) | Apache 2.0 (según upstream) | safetensors y GGUF |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | safetensors y GGUF |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | safetensors y GGUF |

Nota: los datos de contexto y licencia de los modelos comparables se basan en conocimiento general; no se dispone de resultados de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3-4B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; la temperatura por defecto es 0.0, lo que reduce variabilidad pero no elimina errores factuales.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto máximo de 262.144 tokens puede degradar la calidad en extremos muy largos y aumenta el consumo de VRAM por KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; verificar compatibilidad con la licencia del modelo base upstream (Qwen3-4B-Instruct-2507).
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión frente a FP16; para tareas de extracción JSON estricta conviene validar el cumplimiento de esquema. La plantilla de chat contiene macros Jinja complejas que requieren soporte `--jinja` en el runtime. El repo solo contiene cuantizaciones IQ; para Q4_K_M/Q5_K_M usar el repo separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
