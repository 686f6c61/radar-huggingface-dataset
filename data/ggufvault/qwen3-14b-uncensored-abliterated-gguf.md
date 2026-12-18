# ggufvault/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

`ggufvault/Qwen3-14B-uncensored-abliterated-GGUF` es un paquete de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo `yyyy614/Qwen3-14B-uncensored-abliterated`, una variante "abliterated" (sin rechazo) del Qwen3 de 14B parámetros. El modelo base pertenece a la familia Qwen3 de Alibaba, con arquitectura `Qwen3ForCausalLM`, 14.768.307.200 parámetros y una ventana de contexto máxima de 40.960 tokens.

El propósito del repositorio es ofrecer pesos listos para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. La cuantización estática K-Quant reduce el tamaño del repo (78,5 GB en total, repartido entre varios ficheros) hasta niveles compatibles con GPUs de consumo, manteniendo el chat template ChatML de Qwen con soporte de tool calling y modo de razonamiento.

Es relevante ahora porque combina tres demandas crecientes: despliegue local sin censura editorial, soporte de function calling en formato ChatML y cuantizaciones calibradas con corpus mixto (chat, herramientas, código y cadena de pensamiento), lo que permite usar el modelo en flujos agénticos sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (~14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

Datos adicionales: chat template ChatML (Qwen / Thinking-Ready) de 4.168 caracteres embebido en `tokenizer.chat_template`, compatible con `--jinja`; tokens de parada `<|im_end|>` e `<|im_start|>`; valores de muestreo por defecto del `generation_config.json` del modelo fuente: `temperature=0.6`, `top_p=0.95`, `top_k=20`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3 (`Qwen3ForCausalLM`), con 14,77B de parámetros densos y ventana de contexto de 40.960 tokens. El chat template incluye lógica explícita para separar el contenido de razonamiento del contenido final (etiquetas think), lo que indica que el modelo base soporta modo de pensamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base. La variante "abliterated" implica una modificación de los pesos orientada a eliminar los mecanismos de rechazo aprendidos, pero el repositorio no documenta el método exacto ni el dataset usado para ello. Sí se documenta el proceso de cuantización: conversión estática K-Quant mediante llama.cpp con corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) heredado del modelo base Qwen3.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con JSON de nombre y argumentos, y respuestas `<tool_response>`.
- Razonamiento multi-paso en flujos agénticos, con lógica en la plantilla para distinguir la última consulta del usuario.
- Generación de código, apoyada por el corpus de calibración de instrucciones Python.
- Razonamiento matemático, con calibración sobre GSM8K.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Comportamiento sin rechazo ("uncensored/abliterated"): el modelo no aplica las negativas estándar del Qwen3 original.
- Integración con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de propósito general sin conexión: desplegando el GGUF Q5_K_M o Q4_K_M en Ollama o LM Studio se obtiene un chatbot de 14,77B con 40.960 tokens de contexto que cabe en una GPU de consumo y no envía datos a terceros.
- Flujos agénticos con function calling: el chat template incluye soporte nativo de `<tool_call>` y `<tool_response>`, por lo que el modelo puede encadenar llamadas a herramientas (búsqueda, cálculo, APIs internas) en un bucle multi-paso gestionado por el orquestador.
- Generación de código en pipelines internos: la calibración con `python_code_instructions_18k_alpaca` y el soporte de tool calling permiten integrarlo en asistentes de revisión de código o generación de scripts, siempre que no se requiera licencia comercial clara.
- Razonamiento matemático asistido: el modo de pensamiento (etiquetas think) y la calibración con GSM8K lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de análisis cuantitativo local.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al eliminar los mecanismos de rechazo, comparando respuestas frente al Qwen3-14B original.
- Evaluación de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, lo que permite medir la degradación de calidad frente al tamaño en un mismo hardware.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden resumir o extraer información de contratos, informes o expedientes completos en una sola pasada local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (14,77B parámetros): Q8_0 aproximadamente 16-17 GB; Q6_K aproximadamente 12-13 GB; Q5_K_M aproximadamente 10-11 GB; Q4_K_M aproximadamente 9-10 GB. Añadir 1-3 GB adicionales para la caché KV según la longitud de contexto utilizada (hasta 40.960 tokens).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q8_0 con contexto largo; RTX 4090 (24 GB) para cualquier cuantización con margen; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, desde Q4_K_M en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) y con más holgura en 16-24 GB (RTX 4080, RTX 4090, RTX 3090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags del repositorio incluyen `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante abliterated cuantizada |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 | other | safetensors (modelo base) | Modelo fuente sin cuantizar |
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | 40.960 | other | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo en cuantizaciones ponderadas |
| Qwen3-14B original (Alibaba) | 14,77B | 40.960 (según familia Qwen3) | no disponible en esta ficha | safetensors y GGUF de terceros | Modelo sin modificación abliterated |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "abliterated", el modelo no aplica los mecanismos de rechazo del Qwen3 original; puede generar contenido sensible, ofensivo o inseguro sin filtros, lo que exige moderación externa en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados en el repositorio que cuantifiquen la fidelidad factual.
- La licencia es `other` sin texto detallado en la información disponible; es imprescindible revisar los términos del modelo base y del autor de la modificación antes de cualquier uso comercial.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe más allá del comportamiento heredado de Qwen3.
- El proceso de abliteration puede degradar capacidades de razonamiento o instrucción respecto al Qwen3-14B original; no hay datos que lo confirmen o descarten.
- La cuantización Q4_K_M y Q5_K_M introduce pérdida de precisión frente a Q8_0; para tareas sensibles conviene validar con Q6_K o Q8_0.
- El contexto de 40.960 tokens requiere memoria KV considerable; en GPUs de 12 GB habrá que limitar la longitud efectiva.
- El repositorio tiene 0 likes y 1.584 descargas en el momento de la consulta; es un paquete de terceros sin respaldo del equipo de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
