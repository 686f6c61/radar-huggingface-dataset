# IteraCompute/Sage-Interaction-NVFP4

## Resumen

Sage-Interaction-NVFP4 es una cuantizacion de precision mixta del modelo internlm/Sage-Interaction (conocido como MiniCPMO), un modelo omni multimodal full-duplex desarrollado originalmente por Shanghai AI Laboratory (InternLM). La version cuantizada la publica IteraCompute, un proyecto especializado en compresiones FP4 de pesos abiertos. El modelo resuelve el problema de desplegar un agente de voz y video en tiempo real en GPUs de consumo: reduce el peso de los safetensors de 17,46 GiB (BF16) a 8,16 GiB, un 53,3 % menos, manteniendo intactos en BF16 los codificadores de vision, audio, el decodificador TTS y los embeddings.

La arquitectura combina un backbone LLM Qwen de 36 capas con un codificador visual SigLIP-so400m, un codificador de audio Whisper y un decodificador TTS neuronal en streaming. El modelo total tiene 9.371.795.858 parametros y esta pensado para interaccion conversacional simultanea (full-duplex) con entrada de video, audio y texto, y salida de voz sintetizada. La cuantizacion NVFP4 (W4A16) aplica solo a las proyecciones lineales del LLM, dejando el resto de modalidades en precision nativa.

Es relevante ahora porque permite ejecutar un agente multimodal omni en GPUs NVIDIA Blackwell de 12-16 GB (RTX 5070 Ti, 5080, 5090), un segmento de consumo que hasta hace poco no podia albergar este tipo de modelos. La licencia Apache 2.0 y el formato compatible con vLLM facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal omni (backbone LLM Qwen de 36 capas + SigLIP-so400m vision + Whisper audio + TTS en streaming) |
| Parametros totales | 9.371.795.858 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (group_size=16) con escalas FP8-E4M3 por bloque, W4A16, formato compressed-tensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM; tambien se menciona ONNX en los tags |

## Arquitectura y entrenamiento

El modelo base es MiniCPMO de InternLM, una arquitectura omni que integra un backbone LLM Qwen de 36 capas con un codificador visual SigLIP-so400m (0,78 GiB), un resampler Perceiver (0,17 GiB), un codificador de audio Whisper (0,57 GiB), un proyector de audio (0,04 GiB) y un decodificador TTS en streaming (0,65 GiB). Los embeddings de 151.749 tokens y el lm_head ocupan 2,32 GiB. El modelo esta disenado para interaccion full-duplex, es decir, percepcion y generacion simultaneas de audio, video y texto.

La cuantizacion de IteraCompute aplica NVFP4 a las 252 proyecciones lineales del backbone LLM (`llm.model.layers.0..35.{self_attn.(q,k,v,o)_proj, mlp.(gate,up,down)_proj}`), con escalas compartidas alineadas con vLLM en los grupos (gate_proj, up_proj) y (q_proj, k_proj, v_proj). El resto de componentes (vision, audio, TTS, embeddings) se preserva byte a byte en BF16, sumando 4,52 GiB de safetensors protegidos. El SQNR medio de los pesos del LLM es de 20,467 dB (minimo 20,43 dB). No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Percepcion visual: procesamiento de fotogramas de camara y capturas de pantalla mediante el codificador SigLIP-so400m.
- Percepcion de audio: reconocimiento de voz multilingue (ingles y chino) con Whisper.
- Sintesis de voz en streaming mediante decodificador TTS neuronal.
- Interaccion full-duplex: entrada y salida simultaneas de audio, video y texto.
- Capacidades any-to-any: combinacion de modalidades de entrada y salida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: el modelo puede gestionar conversaciones habladas full-duplex con sintesis de voz en streaming, adecuado para asistentes telefonicos o kioscos interactivos que requieran baja latencia en GPUs de 12-16 GB.
- Atencion al cliente multimodal: combinacion de entrada de audio y video (por ejemplo, camara del usuario) con respuestas habladas, gracias a los codificadores de vision y audio preservados en BF16.
- Asistencia remota con video: el modelo puede analizar fotogramas de camara y responder por voz, util para soporte tecnico guiado o teleasistencia.
- Transcripcion y respuesta hablada en ingles y chino: el codificador Whisper y el TTS permiten pipelines de reconocimiento y sintesis en estos dos idiomas sin componentes externos.
- Demos interactivas en GPUs de consumo: al caber en 8,16 GiB de pesos, se puede desplegar en RTX 5070 Ti, 5080 o 5090 para prototipos de agentes omni sin infraestructura de datacenter.
- Investigacion en interaccion full-duplex: el modelo permite experimentar con turn-taking, percepcion simultanea y generacion de voz en un solo checkpoint Apache 2.0.
- Despliegue en produccion con vLLM: al estar empaquetado en compressed-tensors y alineado con vLLM, se integra en pipelines de inferencia existentes con cuantizacion W4A16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo proporciona metricas de fidelidad de cuantizacion: SQNR medio de 20,467 dB (minimo 20,43 dB) sobre los pesos del LLM, y una reduccion del 53,3 % en el peso de safetensors (de 17,46 GiB a 8,16 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia: 8,16 GiB solo de pesos; con cache KV para audio y video se recomienda un tier de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell de consumo (RTX 5070 Ti, 5080, 5090) para despliegue en 12-16 GB; el modelo base BF16 requiere 24-32 GB (tight con cache KV de audio/video y token2wav).
- Cabe en GPU de consumo: si, en RTX 5070 Ti, 5080 y 5090 (Blackwell) con NVFP4.
- Opciones de despliegue: vLLM (libreria principal declarada), formato compressed-tensors; se menciona ONNX en los tags.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Sage-Interaction-NVFP4 | 9,37 B | no disponible | NVFP4 W4A16 (8,16 GiB) | Apache 2.0 | Hugging Face |
| internlm/Sage-Interaction (BF16) | 9,37 B | no disponible | BF16 (17,46 GiB) | Apache 2.0 | Hugging Face |
| IteraCompute/Sage-Interaction-MXFP4 | 9,37 B | no disponible | MXFP4 | Apache 2.0 | Hugging Face (hermano) |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla del tamano de pesos y el SQNR.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion, por lo que el impacto de NVFP4 en tareas downstream no esta cuantificado mas alla del SQNR de pesos.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La cuantizacion solo afecta al backbone LLM; las modalidades de vision, audio y TTS se mantienen en BF16, pero el impacto combinado en tareas omni no esta evaluado.
- Requiere GPU NVIDIA Blackwell para aprovechar NVFP4; en arquitecturas anteriores puede no ser compatible o degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base internlm/Sage-Interaction y de los componentes (SigLIP, Whisper) incluidos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sage-Interaction-NVFP4
- Modelo base: https://huggingface.co/internlm/Sage-Interaction
- Variante MXFP4: https://huggingface.co/IteraCompute/Sage-Interaction-MXFP4
- Coleccion FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- IteraBot Desktop: https://iteracompute.com/harness/
