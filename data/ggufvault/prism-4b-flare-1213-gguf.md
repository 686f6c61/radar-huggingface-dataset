# ggufvault/Prism-4B-Flare-1213-GGUF

## Resumen

Prism-4B-Flare-1213-GGUF es la versión cuantizada en formato GGUF del modelo Prism-4B-Flare-1213 (4.022 millones de parámetros), publicado por el usuario ggufvault sobre el checkpoint base de saurabh4269, que a su vez deriva de Qwen/Qwen3-4B-Instruct-2507. La ficha cubre un modelo de generación de texto orientado a conversación, extracción de información en JSON y llamada a herramientas, con una ventana de contexto declarada de 262.144 tokens.

El valor de esta publicación es de despliegue: ggufvault distribuye cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, LM Studio, llama.cpp, Jan y Open WebUI, además de ser compatibles con endpoints de vLLM. El repositorio ocupa 20,2 GB en total y acumula 2.780 descargas.

Su relevancia ahora es práctica: ofrece un modelo de 4B con contexto muy largo, plantilla ChatML embebida y licencia Apache 2.0, lo que permite ejecutarlo en hardware de consumo y usarlo en tareas de extracción estructurada y agentes ligeros sin depender de API externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parámetros totales | 4.022.468.096 (~4,02B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M y otras iQuants en repo separado |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con librería declarada transformers) |
| Modelo base | saurabh4269/Prism-4B-Flare-1213 (linaje upstream: Qwen/Qwen3-4B-Instruct-2507) |
| Plantilla de chat | ChatML (33.920 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.0, top_p=1.0, top_k=-1 |
| Tamaño del repositorio | 20,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 (`Qwen3ForCausalLM`) con 4,02B de parámetros densos, derivado de Qwen3-4B-Instruct-2507 mediante un ajuste posterior publicado como saurabh4269/Prism-4B-Flare-1213. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni sobre el uso de RLHF o DPO en el modelo base.

La publicación de ggufvault no reentrena el modelo, sino que realiza una conversión cuantizada estática con llama.cpp. El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibración usó `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens. La plantilla Jinja2 de ChatML está embebida en el GGUF (`tokenizer.chat_template`) e incluye lógica específica para extracción de facturas y normalización de importes, fechas y JSON.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Extracción de información estructurada en JSON, con instrucciones de esquema embebidas en la plantilla.
- Llamada a herramientas y funciones (`tool_call` con `name` y `arguments` en JSON) según el formato documentado.
- Razonamiento de cadena de pensamiento y cálculo matemático, inferido del dataset de calibración (gsm8k) y del linaje Qwen3-Instruct.
- Generación de código, con soporte declarado en el tag y en el conjunto de calibración de instrucciones de Python.
- Capacidad de contexto largo: hasta 262.144 tokens declarados.
- Integración con runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y compatibilidad declarada con vLLM.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Extracción de datos estructurados de facturas y documentos administrativos: la plantilla embebida incluye macros de normalización de importes, fechas y tipos impositivos, y el modelo devuelve un único objeto JSON compacto con el esquema solicitado.
- Automatización de atención al cliente: conversaciones multi-turno con historial extenso gracias a la ventana de 256K tokens, sin truncar el contexto de la sesión.
- Agentes ligeros con llamada a herramientas: el formato `tool_call` permite encadenar pasos de razonamiento y ejecución de funciones en local, sin coste de API.
- Generación de código en pipelines de CI/CD: con 4B de parámetros y cuantización Q4_K_M puede ejecutarse en una GPU de consumo para generar o revisar parches dentro del flujo de integración.
- Clasificación y enriquecimiento de documentos en lote: procesar lotes de correos o contratos en formato JSON con temperatura 0,0 para obtener salidas deterministas.
- Despliegue en equipos de desarrollo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M se ejecutan en CPU vía llama.cpp u Ollama, adecuadas para prototipos y demos internas.
- Asistente de documentación técnica multilingüe: gestión de contextos largos (manuales completos) con resumen y preguntas y respuestas sobre el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B de parámetros): aproximadamente 4,5 GB en Q8_0, 3,5–4 GB en Q6_K, 3–3,5 GB en Q5_K_M y 2,5–3 GB en Q4_K_M, incluyendo sobrecarga de contexto. Con la ventana completa de 262.144 tokens la memoria de caché KV puede superar con holgura la memoria de pesos.
- GPU recomendadas: modelos de 24 GB (RTX 3090, RTX 4090) para contexto amplio en Q8_0; A100 40/80 GB o H100 para contextos muy largos y batching con vLLM.
- GPU de consumo: todas las cuantizaciones caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) si se limita el contexto; Q4_K_M cabe incluso en GPUs de 4–6 GB con contexto reducido.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI para uso local; vLLM para servicio con concurrencia (compatibilidad declarada en los tags).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Flare-1213-GGUF | 4,02B | 262.144 tokens | Apache 2.0 | GGUF en Hugging Face (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3-4B-Instruct-2507 (upstream) | ~4B | Contexto de la familia Qwen3 (no confirmado en la información proporcionada) | Apache 2.0 | Pesos originales en Hugging Face |
| Gemma 3 4B | ~4B | No disponible en esta ficha | Licencia Gemma (no Apache) | Pesos en Hugging Face y GGUF comunitarios |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | Licencia Llama (no Apache) | Pesos y GGUF en Hugging Face |

Comparativa centrada en disponibilidad y licencia, dado que no hay datos de benchmarks publicados para Prism-4B-Flare-1213 en la información disponible.

## Limitaciones y advertencias

- No se publican resultados de benchmarks; el rendimiento real frente a Qwen3-4B-Instruct-2507 u otros 4B no está verificado.
- Los idiomas soportados no están declarados en la ficha; no asumir cobertura multilingüe general.
- La cuantización introduce pérdida de precisión frente a los pesos en BF16 del modelo base, especialmente apreciable en Q4_K_M.
- El modelo hereda los sesgos y el riesgo de alucinación del modelo base y de su ajuste; conviene validar las salidas JSON en producción.
- La plantilla Jinja2 incluye lógica de dominio muy específica (facturas, GST, importes) que puede condicionar las respuestas si no se pasa un mensaje de sistema propio.
- Con muestreo a temperature=0.0 las salidas son deterministas pero menos creativas; para tareas abiertas habrá que ajustar los parámetros.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el linaje Qwen3 deben verificarse en sus respectivas fichas antes de redistribuir.
- El repositorio ocupa 20,2 GB, lo que puede ser problemático en entornos con cuota de almacenamiento reducida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante iQuant: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
