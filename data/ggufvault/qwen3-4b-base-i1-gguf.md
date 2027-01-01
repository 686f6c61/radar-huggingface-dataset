# ggufvault/Qwen3-4B-Base-i1-GGUF

## Resumen

Qwen3-4B-Base-i1-GGUF es una coleccion de cuantizaciones GGUF en formatos `IQ4_NL`, `IQ4_XS` e `IQ3_M` del modelo base Qwen/Qwen3-4B-Base, publicada por el usuario ggufvault el 23 de diciembre de 2026. El modelo original lo desarrolla el equipo Qwen de Alibaba, tiene 4.022.468.096 parametros y una arquitectura `Qwen3ForCausalLM` con una ventana de contexto maxima de 32.768 tokens. Esta ficha describe la version cuantizada, no el modelo base original.

El repositorio resuelve el problema de desplegar un modelo de 4.000 millones de parametros en entornos locales con VRAM limitada. Las cuantizaciones IQ (non-linear, basadas en imatrix) comprimen los pesos manteniendo tensores criticos como el output y el embedding en `Q8_0` para limitar la perdida de calidad. Los ficheros funcionan directamente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Es relevante ahora porque combina un modelo base de licencia Apache 2.0, contexto de 32K y formato GGUF listo para usar con una plantilla de chat ChatML con soporte de tool calling, todo en un unico repositorio de 7,0 GB. El modelo base es un modelo "Base" (no instruct), por lo que las capacidades conversacionales dependen de la plantilla y del ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion `Q8_0` en output/embedding) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3-4B-Base`, una arquitectura transformer causal de tipo decoder-only con 4,02 B de parametros. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplico RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La cuantizacion se construyo con llama.cpp y una tecnica de calibracion iMatrix sobre un corpus propio denominado "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Es un perfil estratificado que mezcla chat multi-turno, function calling, razonamiento matematico (chain-of-thought) y codigo, con proteccion `sota_protect` (corpus de referencia `bartowski_v6`) de los tensores de salida y embedding en `Q8_0` para preservar calidad en cuantizaciones de baja precision. Se incluye una plantilla Jinja2 ChatML con soporte de tool calling y modo thinking (etiquetas think) embebida en `tokenizer.chat_template`, lista para `--jinja`.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 32.768 tokens.
- Soporte de function calling / tool calling mediante el formato XML `<tool_call>` y definiciones en `<tools>`.
- Soporte de conversaciones multi-turno con plantilla ChatML.
- Modo thinking (etiquetas think) en la plantilla de chat.
- Calibracion orientada a razonamiento matematico (GSM8K) y generacion de codigo (Python).
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas y capacidades multilingues: no disponibles (la model card no los detalla).

## Casos de uso

- Asistente local de chat multi-turno: con 32.768 tokens de contexto, el modelo puede mantener conversaciones largas con historial extenso en un portatil con 8-16 GB de VRAM, adecuado para asistencia personal sin conexion.
- Generacion de codigo en local: la calibracion incluye codigo Python y el modelo soporta tool calling, por lo que puede integrarse en flujos de autocompletado o revision de codigo en editores como Continue o en scripts de CI/CD.
- Razonamiento matematico asistido: la calibracion con GSM8K y el modo thinking permiten resolver problemas aritmeticos paso a paso, util en herramientas educativas offline.
- Agentes locales con tool calling: la plantilla Jinja2 implementa el protocolo `<tool_call>` con multiples pasos (multi-step tool use), adecuado para agentes que consultan APIs o bases de datos en entornos sin internet.
- Chat de atencion al cliente autoalojado: con licencia Apache 2.0 y despliegue via Ollama, se puede servir en una infraestructura propia con coste marginal bajo, aunque la calidad conversacional dependera del ajuste posterior del modelo Base.
- Pipeline de pruebas rapidas para LLMs: el formato GGUF y las cuantizaciones IQ permiten comparar `IQ4_NL`, `IQ4_XS` e `IQ3_M` en el mismo hardware para medir el impacto de la compresion antes de decidir un despliegue en produccion.
- Aplicaciones offline en edge: la cuantizacion `IQ3_M` reduce el peso a un tamaño manejable y permite ejecucion en mini-PCs o equipos con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el corpus de calibracion pero no incluye cifras de MMLU, HumanEval, GSM8K ni de perplexity antes y despues de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02 B de parametros):
  - `IQ3_M`: aproximadamente 2,5-3 GB de pesos; caben en GPU con 4-6 GB.
  - `IQ4_XS`: aproximadamente 3-3,5 GB de pesos; caben en GPU con 6-8 GB.
  - `IQ4_NL`: aproximadamente 3,5-4 GB de pesos; caben en GPU con 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10; tambien puede ejecutarse en CPU con llama.cpp si se dispone de RAM suficiente (8-16 GB).
- Cabe en GPU consumer: si, en todas las GPUs con 8 GB o mas, y en varias con 6 GB si se usa `IQ3_M`.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; `--jinja` necesario para la plantilla de chat completa.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-i1-GGUF (este) | 4,02 B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion Q8_0 |
| Qwen/Qwen3-4B-Base (original) | 4,02 B | 32.768 | Apache 2.0 | Safetensors | Peso completo; requiere mas VRAM (aprox. 8 GB en BF16) |
| ggufvault/Qwen3-4B-Base-GGUF | 4,02 B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos estandar del mismo autor |
| Otros modelos de 4 B (p. ej. Llama 3.2 3B, Gemma 2 2B) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- El modelo base es un modelo "Base", no un modelo instruido: la generacion conversacional y el seguimiento de instrucciones dependen de la plantilla de chat y pueden ser menos fiables que en versiones instruct.
- Riesgo de alucinacion propio de modelos de 4 B; no hay datos de benchmarks que lo cuantifiquen.
- La cuantizacion `IQ3_M` introduce mayor perdida de precision que `IQ4_NL`; no se publican metricas de perplexity que permitan estimar el impacto.
- La model card no especifica los idiomas soportados; se recomienda validar el comportamiento en castellano antes de su uso.
- La plantilla depende de `--jinja` en llama.cpp; sin esa opcion el formato de chat y el tool calling pueden fallar.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia del modelo base Qwen3-4B-Base y sus condiciones de uso.
- El repositorio tiene 3.196 descargas y 0 likes en el momento de la consulta; no hay evidencias independientes de calidad.
- La fecha de actualizacion (29 de diciembre de 2026) es muy reciente; puede haber cambios en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Perfil del autor: https://huggingface.co/ggufvault
- K-quants estandar del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
