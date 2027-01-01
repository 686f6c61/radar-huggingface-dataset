# ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF

## Resumen

`ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `mistralai/Ministral-3-3B-Instruct-2512-BF16`, desarrollado por Mistral AI y empaquetado por el usuario ggufvault. El modelo base es un transformer Mistral 3 de aproximadamente 3.429 millones de parámetros (etiquetado como 3,85 B en la model card), ajustado con instrucciones y con soporte para conversación, tool calling y plantilla de chat Mistral.

La relevancia de este repositorio reside en que ofrece cuantizaciones compactas no lineales del tipo iMatrix (`IQ4_NL`, `IQ4_XS` e `IQ3_M`) con protección de tensores de embedding y salida (`Q8_0`), calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático (`bartowski_v6`). Está pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de ser compatible con vLLM. La licencia original Apache 2.0 se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, `Mistral3ForConditionalGeneration`) |
| Parametros totales | 3.429.006.336 (≈3,43 B; etiqueta de la model card: 3,85 B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (variantes iMatrix i1-GGUF) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en BF16 disponible aparte) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral 3 (etiqueta `mistral3`, `Mistral3ForConditionalGeneration`) con plantilla de chat Mistral y tokens EOS `[/INST]` y `</s>`. El linaje declarado es `mistralai/Ministral-3-3B-Base-2512` → `mistralai/Ministral-3-3B-Instruct-2512-BF16` → esta cuantización. La model card describe el modelo como un asistente conversacional de Mistral AI con fecha de corte de conocimiento en 2023-10-01 y capacidad de invocar herramientas cuando la respuesta requiere datos actualizados.

El proceso de cuantización aplicado por ggufvault emplea cuantizaciones no lineales `IQ*` con protección `Q8_0` sobre embeddings y tensores de salida, y un perfil denominado `sota_protect` calibrado sobre el corpus `bartowski_v6`. La composición del corpus de calibración indicada es: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se detallan en la información disponible los datos de preentrenamiento, número de tokens, ajustes RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla Mistral (`[SYSTEM_PROMPT]`, `[INST]`, `[/INST]`).
- Tool calling / function calling con bloque `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` en formato JSON.
- Razonamiento matemático y de cadena de pensamiento (el corpus de calibración incluye `gsm8k`, lo que sugiere ajuste a CoT, aunque no se detalla en la model card).
- Generación de código (calibración con `python_code_instructions_18k_alpaca`).
- Multilingüismo en 8 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés y chino.
- Compatibilidad con librerías de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (`--jinja` ready para plantilla Jinja2 embebida).
- No se indican capacidades de visión, audio ni modo de razonamiento explícito en la información disponible, pese al sufijo `Mistral3ForConditionalGeneration`.

## Casos de uso

- Asistente conversacional local en portátiles y estaciones de trabajo: con ~3,4 B de parámetros y cuantizaciones `IQ3_M`/`IQ4_XS`, cabe en GPUs de consumo de 8-12 GB de VRAM y permite mantener conversaciones privadas sin salida a la nube.
- Atención al cliente con tool calling: el formato `[TOOL_CALLS]` y la plantilla `[AVAILABLE_TOOLS]` permiten conectar el modelo a funciones de consulta (pedidos, estado de envíos, base de conocimiento) en flujos multi-turno.
- Generación de código asistida en IDE: sustituye a modelos más grandes en entornos con restricciones de VRAM, ofreciendo autocompletado y explicación de fragmentos Python con cuantizaciones `IQ4_NL`-`IQ4_XS`.
- Razonamiento matemático en pipelines de evaluación: la calibración con `gsm8k` sugiere un equilibrio razonable para problemas de aritmética escolar en tareas de agentes o validación de respuestas.
- Agentes multi-paso ligeros en edge computing: combinado con llama.cpp u Ollama sobre un framework de agentes (LangChain, LlamaIndex) permite ejecutar bucles de razonamiento y llamadas a herramientas con baja huella de memoria.
- Despliegue en servidores con vLLM como backend de aplicación: la compatibilidad con vLLM y la etiqueta `endpoints_compatible` facilitan exponer el modelo como API HTTP para aplicaciones internas o entornos con requisitos de soberanía del dato.
- Traducción y asistencia multilingüe en 8 idiomas sobre equipos modestos, aprovechando el soporte nativo declarado para es, fr, de, it, pt, nl y zh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización ni para el modelo base en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB para `IQ3_M`, ~2,5-3 GB para `IQ4_XS` y ~2,5-3 GB para `IQ4_NL`, más overhead de contexto KV. El repo completo ocupa 6,1 GB (incluye las tres variantes).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para ejecución cómoda con contexto moderado. En RTX 4060 Ti 8 GB, RTX 4070, RTX 4070 Ti, RTX 4090, A10G, L4 y GPUs integradas de Apple Silicon (M1/M2/M3 con ≥8 GB unificados) se ejecuta sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 12 GB, RTX 4090 24 GB y portátiles con iGPU dedicada de ≥6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiquetas `llama.cpp`, `ollama`, `lmstudio`, `vllm` en el repo).
- Latencia y throughput estimados: no disponible (no se aportan cifras concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (esta cuantización i1-GGUF) | ≈3,43 B | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face (this repo) y BF16 base en `mistralai/Ministral-3-3B-Instruct-2512-BF16` |
| `ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF` (K-Quants estándar) | ≈3,43 B | no disponible | no disponible | apache-2.0 | disponibilidad separada según la model card |
| Modelos de ~3 B comparables (p. ej., variantes instruct de 3 B de la familia Llama o Qwen) | No disponible en esta ficha | No disponible | No disponible | Varía según modelo | No disponible |

Solo se dispone de la comparativa directa con la variante K-Quants del mismo autor (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), que ofrece una relación calidad/tamaño distinta frente a las cuantizaciones iMatrix `IQ*`. No se aportan referencias numéricas frente a otros modelos de la competencia.

## Limitaciones y advertencias

- Fecha de corte de conocimiento en 2023-10-01 según la plantilla de sistema por defecto; preguntas sobre eventos posteriores pueden derivar en respuestas incorrectas o alucinaciones.
- Se desaconseja usar el modelo sin herramientas para preguntas que requieran datos actualizados o específicos: la propia plantilla pide invocar herramientas cuando estén disponibles.
- Riesgo de alucinación inherente a modelos de 3 B: la precisión factual y el seguimiento de instrucciones complejas son menores que en modelos 8B+.
- El repositorio es una cuantización de terceros (ggufvault) y no el modelo oficial; conviene validar calidad frente al BF16 original antes de usarlo en producción.
- No se especifica la longitud de contexto soportada en la información disponible, por lo que el uso con ventanas largas debe probarse empíricamente.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda revisar términos del modelo base en el repositorio oficial para confirmar condiciones adicionales (por ejemplo, política de uso aceptable de Mistral AI).
- El multilingüismo está declarado en 8 idiomas, pero no se aportan métricas de calidad por idioma.
- La model card no documenta sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Linaje upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Variante K-Quants: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
