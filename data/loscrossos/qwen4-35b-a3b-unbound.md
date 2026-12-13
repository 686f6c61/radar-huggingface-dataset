# loscrossos/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba Qwen, desarrollado por nokeep labs y publicado en Hugging Face bajo el identificador `loscrossos/Qwen4-35B-A3B-Unbound`. Se trata de una variante "uncensored" (sin capa de rechazo) que elimina las negativas del modelo base ante temas creativos y politicos, elimina las fugas de chino simplificado en respuestas no chinas y refuerza el uso de herramientas, el codigo y el roleplay. La version documentada es la v1.3, publicada el 11 de diciembre de 2026.

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B: 35B parametros totales con 3B activos, capacidad multimodal (vision), contexto nativo de 1M tokens y modo de razonamiento (thinking) activable o desactivable. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, aunque el autor advierte explicitamente de que el modelo sigue instrucciones daninas que el base rechaza y no incorpora ninguna capa de seguridad.

Es relevante ahora porque combina un MoE eficiente (solo 3B activos) con contexto de 1M y vision, y porque su ajuste fino esta orientado a usos creativos y de rol que el modelo base filtra. El repositorio principal contiene los pesos en BF16 (106 GB), con variantes oficiales en FP8, NVFP4, GGUF, MLX y otros formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida Mamba/DeltaNet y vision; modo thinking ON/OFF |
| Parametros totales | 56.823.261.843 (segun safetensors; la model card indica 35B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo (vLLM documentado a 131.072 en el ejemplo de despliegue) |
| Tipos de cuantizacion | BF16, FP8 (block-128), NVFP4, GGUF (imatrix), MLX 4/6/8 bit, Strata (q4-lite), Basalt (NVFP4) |
| Idiomas soportados | Ingles, chino y multilingue (evaluado en 18 idiomas para pureza de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, FP8, NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida que combina capas Mamba/DeltaNet con atencion clasica, lo que reduce el coste de estado en contextos largos (la model card menciona 760 slots de estado Mamba/DeltaNet, lo que limita `--max-num-seqs` a 256 en GPUs de 96 GB). Incluye vision, contexto nativo de 1M tokens, un cabezal de decodificacion especulativa MTP actualizado (`1207`) y una tabla PLE de n-gramas que vLLM descarga a RAM del host.

El ajuste fino de nokeep labs se realizo en tres iteraciones (v1.0, v1.1, v1.2) y culmina en v1.3, que combina el cabezal de salida de v1.0 con el cuerpo de v1.2 mas una ronda ligera de preference tuning centrada en uso agentico de herramientas, pureza de idioma, codigo y roleplay. El autor publica un kit de reproducibilidad (LoRA, 12.2 GB) que permite reconstruir los pesos BF16 bit a bit desde el modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modo thinking activable (`reasoning_effort` en `low`, `high` u `off`).
- Vision: el modelo base es multimodal y el finetune conserva esa capacidad.
- Tool calling y function calling, con parser `qwen4` en vLLM y soporte de `--enable-auto-tool-choice`.
- Razonamiento agentico multi-paso y uso de herramientas en pipelines.
- Roleplay y escritura creativa sin rechazos (puntuacion 4.19 en RP-Bench R4).
- Multilingue: respuestas en 18 idiomas con 0.0% de fuga de chino simplificado segun el autor.
- Contexto largo: 100% en RULER-32K.
- Decodificacion especulativa MTP integrada para acelerar inferencia.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste elimina los rechazos del base y mantiene coherencia de personaje con temperature 0.6-0.8 y `reasoning_effort="low"`, adecuado para plataformas tipo SillyTavern (el autor publica un preset).
- Escritura creativa y generacion de ficcion: el modelo escribe prosa sin las negativas del base y con supresion de bucles integrada en los pesos, por lo que conviene mantener `repetition_penalty` en 1.0.
- Agentes de codigo en produccion: con `reasoning_effort="high"`, tool calling y 96.34% en HumanEval, puede integrarse en pipelines de CI/CD y asistentes de IDE que requieran ejecucion de herramientas.
- Analisis de documentos largos: el contexto de 1M tokens y el 100% en RULER-32K permiten procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Atencion al cliente multilingue: la pureza de idioma en 18 lenguas y el soporte de tool calling permiten construir bots que consulten APIs y respondan en el idioma del usuario sin fugas de chino.
- Procesamiento de imagenes con texto: la capacidad de vision permite describir capturas, extraer datos de formularios o responder preguntas sobre documentos escaneados.
- Despliegue en hardware de consumo: las variantes GGUF, MLX y Strata permiten ejecutar el modelo en Macs de 32-96 GB o GPUs de 16-32 GB, util para prototipado local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| unboundBench v3 | 78.9% | 0.2% de rechazos |
| RP-Bench R4 | 4.19 | Roleplay |
| HumanEval | 96.34% | Codigo |
| RULER-32K | 100% | Contexto largo |
| Fuga de chino (18 idiomas) | 0.0% | Pureza de idioma |
| Throughput vLLM (RTX PRO 6000, mxfp4_hybrid) | 340-346 tok/s | Configuracion de alta concurrencia |

No se han publicado resultados de MMLU, GSM8K ni otras comparativas estandar en la informacion disponible. Los datos anteriores proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- BF16 completo: 96 GB+ de VRAM (1x RTX PRO 6000, H200 o 2x 48 GB con tensor parallelism).
- FP8 (60.2 GB): H100, 2x 48 GB, RTX 5090 o L40S.
- NVFP4 (46.9 GB): GPUs Blackwell (RTX 5090, B200) o multiples GPUs de 24 GB.
- GGUF: llama.cpp, LM Studio, Ollama y Unsloth Desktop; cabe en GPUs de consumo segun cuantizacion.
- Strata q4-lite: 6-32 GB de VRAM o Macs con 16 GB+ de RAM.
- MLX 4/6/8 bit: Apple Silicon con 32-96 GB de RAM unificada.
- vLLM: pasar `--max-num-seqs 256` en GPUs de 96 GB (el valor por defecto de 1024 supera los 760 slots de estado Mamba/DeltaNet); la tabla PLE se descarga a RAM del host.
- Throughput documentado: 340-346 tok/s en solitario con vLLM 0.35 nightly, mxfp4_hybrid y MTP adaptativo en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound | 35B total / 3B activos | 1M | Apache-2.0 | Finetune uncensored con vision y MTP |
| Qwen4-35B-A3B (base) | 35B total / 3B activos | 1M | Apache-2.0 | Rechaza temas creativos y politicos; fugas de chino en ~1/3 de respuestas no chinas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas que el base rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en el finetune.
- Con `reasoning_effort="low"`, aproximadamente el 21% de los prompts de codigo dificiles agotan el presupuesto de thinking y devuelven respuesta vacia si no se cierra la etiqueta `</think>` a unos 5.000 tokens.
- Mantener `repetition_penalty` en 1.0 (nunca por encima de 1.05); subirlo degrada prosa y codigo.
- El numero de parametros reportado por safetensors (56.8B) difiere del "35B" de la model card; conviene verificar el conteo real antes de dimensionar hardware.
- La licencia Apache-2.0 permite uso comercial, pero el autor incluye un aviso `NOTICE` que debe respetarse.
- El rendimiento en benchmarks procede del autor y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loscrossos/Qwen4-35B-A3B-Unbound
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Kit LoRA de reproducibilidad: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
