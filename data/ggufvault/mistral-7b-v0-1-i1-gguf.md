# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen

`ggufvault/Mistral-7B-v0.1-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo base `mistralai/Mistral-7B-v0.1`, publicadas por el usuario ggufvault. El modelo subyacente es un transformer causal de 7.241.732.096 parámetros (7,24B) desarrollado por Mistral AI, con una ventana de contexto máxima de 32.768 tokens y arquitectura `MistralForCausalLM`. El repositorio ofrece tres perfiles de cuantización no lineal: `IQ4_NL`, `IQ4_XS` e `IQ3_M`, pensados para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación reside en que aplica cuantización con calibración por importancia (iMatrix) sobre un corpus híbrido multi-dominio (chat, tool calling, código y chain-of-thought), en lugar de las cuantizaciones K-quant estándar. El resultado son ficheros de 3,40 GB a 4,25 GB que permiten ejecutar un modelo de 7,24B en GPUs de consumo con 4-5 GB de VRAM. Se trata, no obstante, de un modelo base preentrenado (etiqueta `pretrained`), no de un modelo afinado para instrucciones, con lo que su comportamiento en diálogo depende del formato de prompt Mistral aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`MistralForCausalLM`) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `IQ4_NL` (~4,50 bpw), `IQ4_XS` (~4,25 bpw), `IQ3_M` (~3,66 bpw); protección de tensores de salida/embedding con `Q8_0`; perfil `sota_protect` sobre corpus de referencia `bartowski_v6` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `IQ4_NL` de 4,25 GB, `IQ4_XS` de 4,05 GB, `IQ3_M` de 3,40 GB); el modelo base está en PyTorch/safetensors |
| Tamano del repositorio | 11,7 GB |
| Tokens de parada (EOS) | `[/INST]`, `</s>` |
| Formato de prompt | `<s>[SYSTEM_PROMPT]{system_prompt}[/SYSTEM_PROMPT][INST]{prompt}[/INST]` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7,24B parámetros de Mistral AI. El repositorio no aporta detalles adicionales sobre la arquitectura interna (número de capas, dimensiones de atención, uso de sliding-window attention o GQA) más allá de la etiqueta `MistralForCausalLM` y la ventana de 32.768 tokens. Tampoco se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO; el modelo está etiquetado como `pretrained`.

La innovación técnica del repositorio es la cuantización i1-GGUF con iMatrix: cuantización no lineal de 3 y 4 bits guiada por importancia de tensores, con protección en `Q8_0` de las capas de embedding y de salida. La calibración se realizó sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). El autor declara que `IQ4_NL` supera a `Q4_K_S` a tamaño similar y que `IQ3_M` supera a `Q3_K_M` gracias a la calibración por importancia.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo de modelo base (no afinado para instrucciones).
- Razonamiento y matemáticas: el corpus de calibración incluye GSM8K, lo que orienta la preservación de capacidades aritméticas durante la cuantización, aunque el modelo no tiene un modo de razonamiento dedicado.
- Generación de código: el corpus de calibración incluye instrucciones de Python (`python_code_instructions_18k_alpaca`).
- Soporte de conversación multi-turno mediante el formato de prompt Mistral (`[SYSTEM_PROMPT]` / `[INST]`), aunque el modelo base no fue entrenado con RLHF de instrucciones.
- Compatibilidad con tool calling y agentes: la calibración incluye datos de función/tool calling (`OpenHermes-2.5`), pero no se documenta un protocolo de tool calling específico en el modelo base.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Sin capacidades de visión, audio ni modos de thinking dedicados.

## Casos de uso

- Inferencia local en equipos de consumo: con `IQ4_XS` (4,05 GB) el modelo cabe en GPUs de 6-8 GB de VRAM y permite ejecutar generación de texto offline con llama.cpp u Ollama sin depender de APIs externas.
- Prototipado de pipelines de generación de texto: sirve como modelo de referencia para validar prompts, longitudes de contexto y formatos de salida antes de migrar a modelos afinados para instrucciones.
- Evaluación comparativa de cuantizaciones: los tres perfiles (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) permiten medir el impacto de la cuantización iMatrix frente a K-quants estándar en tareas de código, matemáticas y chat.
- Generación de código asistida en entornos aislados: el corpus de calibración con instrucciones de Python favorece la preservación de capacidad de generación de código, útil en entornos sin conexión o con requisitos de privacidad.
- Fine-tuning posterior sobre base cuantizada en flujos de trabajo con LoRA: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para adaptaciones específicas de dominio.
- Servidor OpenAI-compatible local: `llama-server` expone el modelo en el puerto 8080 con contexto de hasta 32.768 tokens, integrable en aplicaciones que consuman la API de OpenAI.
- Razonamiento matemático de un solo paso: el modelo puede resolver problemas aritméticos sencillos, aunque sin garantías de consistencia por tratarse de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan tablas con métricas (MMLU, HumanEval, GSM8K u otras) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según el autor: `IQ4_NL` ~5,2 GB, `IQ4_XS` ~5,0 GB, `IQ3_M` ~4,1 GB.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de fichero, caben en GPUs de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: sí, con las cuantizaciones `IQ4_XS` e `IQ3_M` en tarjetas de 6 GB o más; `IQ4_NL` requiere aproximadamente 5,2 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI. El autor recomienda `-ngl 99 -fa auto` para descarga completa en GPU con Flash Attention.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/Mistral-7B-v0.1-i1-GGUF` (este) | 7,24B | 32.768 | Apache 2.0 | GGUF i1 (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix con calibración híbrida chat/código/CoT |
| `ggufvault/Mistral-7B-v0.1-GGUF` | 7,24B | 32.768 | Apache 2.0 | GGUF K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantizaciones estáticas K-quant |
| `mistralai/Mistral-7B-v0.1` | 7,24B | 32.768 | Apache 2.0 | PyTorch/safetensors | Modelo base original sin cuantizar |
| `mistralai/Mistral-7B-Instruct-v0.1` | 7,24B | 32.768 | Apache 2.0 | PyTorch/safetensors | Variante afinada para instrucciones; no es objeto de este repositorio |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base (`pretrained`), no afinado para instrucciones: sin un formato de prompt adecuado o sin fine-tuning, las respuestas pueden ser incoherentes en tareas conversacionales.
- Solo soporta inglés según la etiqueta `language: en`; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a modelos de 7B sin RLHF; no debe usarse en producción para tareas factuales sin verificación.
- La ventana de contexto de 32.768 tokens es nominal; el rendimiento efectivo en contextos largos no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Mistral AI tiene sus propios términos; conviene revisar la licencia del modelo original antes de desplegar en producción.
- Las cuantizaciones de 3 y 4 bits introducen pérdida de precisión frente a los pesos originales; `IQ3_M` es la más agresiva y puede degradar tareas de código y matemáticas.
- El modelo no incluye protección de contenido ni filtros de seguridad; el despliegue debe añadir capas de moderación si se expone a usuarios finales.
- No se proporcionan resultados de benchmarks en el repositorio, por lo que las afirmaciones del autor sobre superioridad frente a `Q4_K_S` y `Q3_K_M` no son verificables con datos incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Fichero `IQ4_XS`: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_XS.gguf
- Fichero `IQ4_NL`: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_NL.gguf
- Fichero `IQ3_M`: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
