# ggufvault/granite-4.2-3b-i1-GGUF

## Resumen

`granite-4.2-3b-i1-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.2-3b` de IBM, publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo original es un transformer causal de 3,66 mil millones de parámetros con arquitectura `GraniteForCausalLM`, ventana de contexto de 131.072 tokens y licencia Apache 2.0, orientado a generación de texto conversacional con soporte de razonamiento (thinking) y tool calling.

La relevancia de esta variante concreta está en la cuantización: ggufvault aplica cuantizaciones no lineales `IQ*` (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) calibradas con un corpus híbrido propio (`bartowski_v6`, con chat, tool calling, código y chain-of-thought) y protección `Q8_0` en tensores de salida y embeddings mediante `sota_protect`. El resultado son archivos que caben en GPU de consumo y ejecutan en llama.cpp, Ollama, LM Studio, Jan y Open WebUI manteniendo la plantilla ChatML y el soporte de tool calling del modelo original.

El repositorio ocupa 6,6 GB e incluye archivos para distintas cuantizaciones, con 2.469 descargas acumuladas. No se ha publicado información sobre el entrenamiento del modelo base en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (`GraniteForCausalLM`) |
| Parámetros totales | 3,66 B (3.659.737.600 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (esta repo); `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en el repo hermano |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp/Ollama/LM Studio) |

Datos adicionales de la model card: plantilla de chat ChatML (Qwen / thinking-ready), tokens de parada `<|im_end|>` y `<|im_start|>`, ajustes de muestreo por defecto `temperature=1.0` y `top_p=0.95`. La plantilla Jinja2 completa está embebida en el campo `tokenizer.chat_template` del GGUF y es compatible con `--jinja`.

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `GraniteForCausalLM`, un transformer decoder-only denso de 3,66 B de parámetros. La model card de esta repo no aporta detalles sobre capas, dimensiones, número de cabezas de atención ni mecanismos de atención lineal o decodificación especulativa, por lo que esos datos no están disponibles. La ventana de contexto declarada es de 131.072 tokens.

En cuanto al entrenamiento del modelo original (número de tokens, composición del dataset, etapas de preentrenamiento, SFT, preferencias RLHF/DPO), no se ha publicado información en la documentación disponible. Lo que sí detalla la model card es el procedimiento de cuantización: se usa llama.cpp con cuantizaciones `IQ*` no lineales y protección de tensores de salida y embeddings a `Q8_0`. El corpus de calibración es una mezcla híbrida (chat multi-turno, tool calling, matemáticas de GSM8K y código de Python) combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla incluye variables de control para razonamiento (`enable_thinking`, `low_effort`, `reasoning_effort`, `truncate_history_thinking`).

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131K tokens).
- Razonamiento explícito con etiquetas think (modo thinking controlable mediante la plantilla).
- Tool calling y function calling con formato estructurado `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` y definición de herramientas en `<tools>...</tools>`.
- Ejecución de flujos agénticos multi-paso gracias a la combinación de tool calling y contexto largo.
- Soporte multilingüe en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Cuantizaciones IQ para despliegue local con bajo uso de VRAM manteniendo degradación acotada de calidad.
- Compatible con los principales runtimes GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente multi-turno en local: con 131K tokens de contexto se pueden mantener conversaciones largas con historial e instrucciones de sistema extensas sin truncar, y el tool calling permite consultar APIs internas de pedidos o incidencias.
- Asistentes de código offline: el modelo maneja código (fue calibrado con Python) y puede integrarse en un editor vía formato ChatML, usando `IQ4_XS` o `IQ3_M` en portátiles con GPU de 6-8 GB.
- Agentes de automatización de escritorio: el soporte de `<tool_call>` permite encadenar llamadas a herramientas locales (búsqueda, ejecución de scripts) en entornos sin conexión externa.
- Chat interno en empresas con restricciones de datos: la licencia Apache 2.0 y el formato GGUF permiten desplegar en infraestructura propia sin enviar datos a terceros y sin restricciones de uso comercial.
- Procesamiento de documentos largos en apps de escritorio: 128K de contexto para resumen, extracción y Q&A sobre contratos, informes o transcripciones en entornos de desarrollo de bajo presupuesto.
- Soporte multilingüe en mercados europeos: combinación de español, alemán, francés, portugués, italiano no incluido, japonés, árabe y checo para chatbots internos o herramientas de traducción con contexto.
- Generación de asistentes de matemáticas y razonamiento paso a paso: el modo thinking y la calibración con GSM8K ofrecen respuestas razonadas cuando se activa `enable_thinking`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona los datasets de calibración (GSM8K, OpenHermes-2.5, Python code instructions) pero no reporta métricas (MMLU, HumanEval, GSM8K u otras) para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia (3,66 B parámetros densos, incluyendo KV cache para contexto moderado):
  - `IQ3_M`: aproximadamente 1,8-2,0 GB de pesos; caben en GPU de 4 GB con contexto corto-medio.
  - `IQ4_XS`: aproximadamente 2,0-2,2 GB de pesos; cómodo en GPU de 6 GB.
  - `IQ4_NL`: aproximadamente 2,2-2,4 GB de pesos; recomendado para GPU de 6-8 GB.
  - Contexto completo de 128K exige KV cache adicional significativo (del orden de varios GB), por lo que en GPU de consumo es habitual reducir el contexto efectivo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para contexto largo; A100 40/80 GB o H100 para cargas concurrentes y contexto máximo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6-8 GB de VRAM o superior con cuantizaciones IQ.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos soportados explícitamente). Compatibilidad con vLLM/TGI no documentada en la información disponible, aunque exista la versión original en safetensors del modelo base para usar en esos motores.
- Latencia y throughput: no disponibles en la model card; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-i1-GGUF (este) | 3,66 B | 131.072 | Apache 2.0 | GGUF (IQ*) | Thinking, tool calling, 8 idiomas |
| ibm-granite/granite-4.2-3b (base) | 3,66 B | 131.072 | Apache 2.0 | safetensors | Pesos originales en BF16/FP16 |
| ggufvault/granite-4.2-3b-GGUF | 3,66 B | 131.072 | Apache 2.0 | GGUF (K-quants) | Cuantizaciones `Q4_K_M` a `Q8_0` |
| Qwen3-4B (referencia de categoría) | ~4 B | 32.768 nativo | Apache 2.0 | safetensors / GGUF | Contexto nativo menor que Granite 4.2 |

Los datos de rendimiento de los modelos comparados no están disponibles en la información proporcionada, por lo que no se puede establecer una comparación de benchmarks.

## Limitaciones y advertencias

- Riesgo de alucinación propio de modelos de 3,66 B; sin datos publicados de evaluación no se puede acotar su tasa en tareas abiertas.
- La cuantización `IQ3_M` reduce precisión en comparación con `IQ4_NL` o los K-quants; para tool calling y código se recomienda `IQ4_XS` o superior.
- Contexto largo: 128K tokens es la ventana declarada, pero en GPU de consumo el KV cache fuerza contextos efectivos mucho menores salvo que se use atención optimizada o cuantización del KV cache.
- Multilingüe: los idiomas listados (en, de, es, fr, ja, pt, ar, cs) pueden tener calidad desigual sin datos publicados de evaluación por idioma.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero las salidas del modelo deben ser evaluadas por el usuario.
- La plantilla tiene variables (`enable_thinking`, `reasoning_effort`, `truncate_history_thinking`) cuya interacción correcta depende del cliente; usar motores que no respeten la plantilla Jinja puede desactivar el tool calling.
- No se han documentado sesgos específicos del modelo en la información disponible.
- Es una cuantización comunitaria de terceros (ggufvault), no oficial de IBM; para producción con SLA conviene validar contra el modelo base original.

## Enlaces

- [Hugging Face: ggufvault/granite-4.2-3b-i1-GGUF](https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF)
- [Modelo base: ibm-granite/granite-4.2-3b](https://huggingface.co/ibm-granite/granite-4.2-3b)
- [Linaje upstream: ibm-granite/granite-4.1-3b-base](https://huggingface.co/ibm-granite/granite-4.1-3b-base)
- [Versión con K-quants de ggufvault](https://huggingface.co/ggufvault/granite-4.2-3b-GGUF)
- [Perfil del autor en Hugging Face](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Dataset de calibración: teknium/OpenHermes-2.5](https://huggingface.co/datasets/teknium/OpenHermes-2.5)
- [Dataset de calibración: openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
- [Dataset de calibración: iamtarun/python_code_instructions_18k_alpaca](https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
