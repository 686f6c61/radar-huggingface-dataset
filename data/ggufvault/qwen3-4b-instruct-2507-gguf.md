# ggufvault/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo Qwen3-4B-Instruct-2507, publicado por el usuario ggufvault. El modelo original lo desarrolla el equipo Qwen (Alibaba) y esta variante ofrece los pesos en formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp, pensados para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Se trata de un transformer causal (Qwen3ForCausalLM) de 4.022 millones de parámetros (~4,02 B) con una ventana de contexto máxima de 262.144 tokens (256K) y licencia Apache 2.0. La cuantización K-quant reduce el peso en disco y la VRAM necesaria para que el modelo quepa en GPU de consumo, manteniendo el chat template ChatML y el soporte de tool calling del modelo base.

Su relevancia radica en combinar un contexto muy largo (256K) con un tamaño de 4B que puede ejecutarse en hardware modesto, lo que lo hace útil para despliegues locales de asistentes conversacionales, agentes con herramientas y tareas de código sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal decoder-only con 4,02 B de parámetros y ventana de contexto de 262.144 tokens. Esta ficha corresponde a la conversión a GGUF mediante cuantización estática K-Quant con llama.cpp (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El chat template ChatML se copia del modelo base (2.630 caracteres, compatible con `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`.

La calibración de las cuantizaciones usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto conversacional en formato ChatML, con plantilla de sistema/usuario/asistente.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` y esquema JSON de herramientas en el prompt de sistema.
- Razonamiento multi-paso y cadena de pensamiento (el corpus de calibración incluye CoT y matemáticas de GSM8K).
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: desplegado en Ollama o LM Studio con la plantilla ChatML, gestiona conversaciones multi-turno con hasta 256K tokens de contexto, útil para atención al usuario en escritorio sin conexión a la nube.
- Agentes con herramientas en local: el soporte de tool calling con `<tool_call>`/`<tool_response>` permite integrar el modelo en flujos donde debe invocar funciones (búsqueda, cálculo, APIs internas) desde un runtime llama.cpp.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite resumir o responder preguntas sobre contratos, informes o bases de código completas en una sola pasada.
- Generación y revisión de código en IDE: la cuantización Q4_K_M o Q5_K_M cabe en GPU de consumo y puede conectarse a extensiones que usen llama.cpp como backend para autocompletado y explicación de código.
- Razonamiento matemático asistido: el modelo base y la calibración con GSM8K lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de prototipado.
- Despliegue en estaciones de trabajo con recursos limitados: las variantes Q4_K_M y Q5_K_M reducen el peso en disco y la VRAM, permitiendo servir el modelo en portátiles con GPU modesta o incluso en CPU.
- Prototipado de pipelines de CI/CD con validación de código: integrado vía llama.cpp en scripts de revisión automática de parches o generación de pruebas unitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y el uso de GSM8K en el corpus de calibración, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada a partir de 4,02 B de parámetros):
  - Q8_0: ~4,3 GB de pesos, ~5-6 GB de VRAM con overhead de contexto.
  - Q6_K: ~3,3 GB de pesos, ~4-5 GB de VRAM.
  - Q5_K_M: ~2,9 GB de pesos, ~3,5-4,5 GB de VRAM.
  - Q4_K_M: ~2,5 GB de pesos, ~3-4 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, desde GPUs con 6-8 GB de VRAM en cuantizaciones Q4_K_M o Q5_K_M; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (GGUF, este repo) | 4,02 B | 262.144 | Apache 2.0 | GGUF | Cuantizaciones K-quant Q8_0 a Q4_K_M |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | 262.144 | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF (iQuant) | Variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M |

No se dispone en la información proporcionada de comparativas con otros modelos de 4B (por ejemplo, Llama, Gemma o Phi) en cuanto a benchmarks o rendimiento medido.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una cuantización del modelo base Qwen3, hereda los sesgos de su dataset de entrenamiento, no detallado aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos.
- Limitaciones de contexto o idioma: se anuncia contexto de 262.144 tokens, pero no se especifica el rendimiento efectivo a esa longitud ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- Caveats para producción: las cuantizaciones K-quant introducen pérdida de precisión respecto al modelo base; no se publican benchmarks que cuantifiquen esa degradación. La calibración se realizó con un corpus mixto de chat, tool, código y CoT, por lo que el rendimiento puede variar en dominios no representados.
- El repositorio tiene 0 likes y 2048 descargas en el momento de la consulta; la autoría de la cuantización es de un tercero (ggufvault), no del equipo Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
