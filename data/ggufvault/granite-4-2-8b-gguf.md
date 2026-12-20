# ggufvault/granite-4.2-8b-GGUF

## Resumen

`granite-4.2-8b-GGUF` es la versión cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 8.791.592.960 parámetros (8,79B) con arquitectura `GraniteForCausalLM`, pensado para generación de texto, razonamiento con modo thinking, tool calling y conversación multi-turno.

El modelo base pertenece a la familia Granite 4.2 de IBM y está disponible bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Soporta ocho idiomas (inglés, alemán, español, francés, japonés, portugués, árabe y checo) y una ventana de contexto de 131.072 tokens, lo que lo sitúa en la categoría de modelos de tamaño medio con contexto largo.

La relevancia de esta ficha concreta radica en que ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que facilita el despliegue local en hardware de consumo sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `GraniteForCausalLM`, un transformer decoder-only de 8,79B parámetros. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card de `ibm-granite/granite-4.2-8b`, que no se incluye en la información disponible.

La innovación destacable de esta publicación es el proceso de cuantización: conversión estática K-Quant mediante llama.cpp con un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matemático chain-of-thought y fragmentos de código, lo que busca preservar la calidad en esos dominios tras la cuantización. La plantilla de chat es ChatML (Qwen / Thinking-Ready), compatible con `--jinja`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking / razonamiento con etiquetas think, configurable mediante los parámetros `enable_thinking`, `low_effort` y `reasoning_effort` de la plantilla Jinja.
- Tool calling / function calling con formato `<tool_call>` y definición de herramientas en bloque `<tools>`.
- Razonamiento matemático y chain-of-thought (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Capacidades multilingües en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Contexto largo de hasta 131.072 tokens.
- Compatible con endpoints y con el ecosistema llama.cpp/Ollama/LM Studio.
- No se mencionan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con cuantización Q4_K_M el modelo cabe en GPUs de consumo y gestiona diálogos multi-turno con contexto de hasta 128K tokens, adecuado para asistentes personales o internos sin enviar datos a la nube.
- Agente con tool calling en pipelines internos: la plantilla ChatML con soporte de `<tools>` y `<tool_call>` permite integrar el modelo en flujos que invocan APIs, bases de datos o funciones locales, con el modo thinking activado para tareas de varios pasos.
- Generación y revisión de código en IDE local: el corpus de calibración incluye instrucciones de código Python, y el modelo puede ejecutarse vía Ollama o LM Studio como backend de extensiones de autocompletado o revisión.
- Atención al cliente automatizada multiidioma: cubre ocho idiomas y contexto largo, lo que permite mantener historiales extensos de conversación y documentación de producto en el prompt.
- Procesamiento de documentos largos con razonamiento: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento extensas, con el modo thinking para tareas analíticas.
- Evaluación y prototipado de investigación: al ser Apache 2.0 y estar disponible en GGUF, sirve para experimentar con cuantizaciones (Q8_0 frente a Q4_K_M) y medir el impacto en calidad antes de decidir un despliegue en producción.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con llama.cpp, cumple escenarios donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización únicamente describe el corpus de calibración y los parámetros de muestreo por defecto (`temperature=1.0`, `top_p=0.95`), sin incluir métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (8,79B parámetros): aproximadamente 9,5 GB en Q8_0, 7,5 GB en Q6_K, 6,5 GB en Q5_K_M y 5,5 GB en Q4_K_M, sumando overhead de contexto KV cache (que crece con la ventana de 128K tokens).
- GPU recomendadas para Q8_0: A100 40GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen amplio.
- GPU de consumo: Q4_K_M y Q5_K_M caben en RTX 4070 (12 GB), RTX 3060 (12 GB) y GPUs de 8 GB con contexto reducido; Q8_0 requiere al menos 12 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos mencionados en la model card). El modelo base también es compatible con transformers y, presumiblemente, con vLLM/TGI en su versión safetensors, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.
- El repositorio ocupa 29,1 GB porque incluye las cuatro cuantizaciones; conviene descargar solo el archivo deseado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-8b-GGUF (este) | 8,79B | 131.072 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Thinking, tool calling, 8 idiomas |
| ibm-granite/granite-4.2-8b (base) | 8,79B | 131.072 | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| granite-4.1-8b-base (lineage) | no disponible | no disponible | Apache 2.0 | safetensors | Generación anterior de la familia |
| Alternativas de ~8B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone en la información proporcionada de métricas comparativas de rendimiento frente a otros modelos de tamaño similar; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión respecto al modelo base; Q4_K_M es la variante más agresiva de las publicadas y puede degradar tareas de razonamiento o código.
- No se han publicado benchmarks que permitan verificar la calidad tras cuantizar; conviene evaluar en el dominio propio antes de producción.
- Riesgo de alucinación inherente a modelos de 8,79B; el modo thinking no elimina este riesgo.
- La model card no detalla sesgos conocidos del modelo base; se recomienda revisar la ficha de `ibm-granite/granite-4.2-8b`.
- El soporte multilingüe está declarado para ocho idiomas, pero no se aportan métricas por idioma; el rendimiento en árabe o checo puede ser inferior al del inglés.
- La ventana de 131.072 tokens exige un KV cache considerable; en GPUs de consumo habrá que reducir el contexto efectivo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se debe conservar el aviso de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (diciembre de 2026) sin validación comunitaria extensa.
- La plantilla de chat es ChatML (Qwen / Thinking-Ready) y no la plantilla nativa de Granite; verificar compatibilidad con el stack de inferencia elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Lineage del modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Cuantizaciones iMatrix iQuants: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
