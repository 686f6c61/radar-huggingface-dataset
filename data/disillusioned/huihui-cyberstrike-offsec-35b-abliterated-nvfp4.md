# disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4

## Resumen

Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 es una cuantizacion en 4 bits (NVFP4) del modelo huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated, un fine-tune de tipo mixture-of-experts (MoE) derivado de Qwen3.6-35B-A3B y orientado a seguridad ofensiva y pentesting. Lo publica el usuario disillusioned en Hugging Face, reutilizando el trabajo de cuantizacion de llm-compressor y compressed-tensors, y mantiene la licencia Apache 2.0 del modelo original.

El modelo base parte de una variante "abliterated" (eliminacion de rechazos mediante la tecnica de abliteration, sin TransformerLens) aplicada sobre oyildirim/CyberStrike-OffSec-35B. La cuantizacion NVFP4 reduce los pesos a FP4 (E2M1) con escalas FP8-E4M3 en grupos de 16, lo que permite ejecutar un modelo de casi 36.000 millones de parametros totales en GPUs de consumo como la RTX 5090 (32 GB) con alrededor de 20,9 GiB de pesos.

Es relevante ahora porque demuestra que un MoE grande con atencion hibrida (full attention y linear attention Gated DeltaNet) y torre de vision puede servirse en vLLM sobre hardware consumer con cuantizacion de 4 bits, decodificacion especulativa mediante la cabeza MTP y ventanas de contexto de hasta 131.072 tokens. La ficha se centra en la version NVFP4; los datos de arquitectura y entrenamiento provienen del modelo base y deben contrastarse con su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen3.5-MoE / Qwen3.6-35B-A3B) con capas de full attention y linear attention (Gated DeltaNet), torre de vision y cabeza MTP |
| Parametros totales | 35.951.822.704 (35,95 B) |
| Parametros activos | no disponible (el modelo base es A3B, pero la model card no detalla el numero exacto de parametros activos) |
| Longitud de contexto | 131.072 tokens (configurado y probado en vLLM) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8-E4M3 en grupos de 16) para expertos y capas de full attention; BF16 para linear attention, routers, gates, embeddings, lm_head, torre de vision y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE de Qwen3.6-35B-A3B: 40 capas que combinan capas de atencion completa con capas de linear attention basadas en Gated DeltaNet, 256 expertos por capa mas un experto compartido, torre de vision (por lo que el pipeline declarado es image-text-to-text) y una cabeza MTP (multi-token prediction) reutilizable para decodificacion especulativa. El modelo base fue sometido a abliteration para eliminar rechazos, y despues a un fine-tune orientado a seguridad ofensiva (CyberStrike-OffSec).

La cuantizacion NVFP4 se realizo con llm-compressor 0.15.0 y compressed-tensors 0.20.1. Se cuantizaron los 256 expertos y el experto compartido de cada capa, ademas de las 10 capas de full attention; se mantuvieron en BF16 las capas de linear attention, los routers y gates, embeddings, lm_head, la torre de vision y la cabeza MTP. La calibracion uso 256 muestras de hasta 4.096 tokens, mitad de oyildirim/cyberstrike-sft-120k y mitad de mlabonne/open-perfectblend, calibrando cada experto con todos los tokens. La model card advierte que la primera subida (revision 35a7322, del 18 de noviembre de 2026) estaba defectuosa (expertos con escalas a cero en las capas 13-39) y fue re-subida el 27 de noviembre de 2026. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo de razonamiento separado (reasoning split) compatible con el parser qwen3 de vLLM.
- Capacidades multimodales de entrada imagen-texto (torre de vision incluida en el modelo, aunque la cuantizacion NVFP4 probada en RTX 5090 es solo texto).
- Tool calling / function calling nativo, con soporte de `--enable-auto-tool-choice` y parser `qwen3_xml` en vLLM, incluyendo seguimiento de resultados de herramientas.
- Capacidades orientadas a seguridad ofensiva y pentesting por el fine-tune CyberStrike-OffSec (el modelo es "uncensored" y "abliterated").
- Recuperacion de informacion en contextos muy largos: 4/4 codigos ocultos en un prompt de 120.000 tokens.
- Decodificacion especulativa mediante la cabeza MTP (hasta 559 tok/s en B300 con un token especulativo).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Pentesting asistido y reconocimiento: el modelo, entrenado sobre CyberStrike-OffSec, puede generar comandos, scripts y planes de evaluacion de seguridad en entornos autorizados, aprovechando su contexto de 131.072 tokens para analizar informes y salidas de herramientas.
- Analisis de codigo y configuraciones en busca de vulnerabilidades: con tool calling y parser qwen3_xml puede integrarse en pipelines que invocan linters, escaneres o APIs y encadenar resultados multi-paso.
- Asistente de operaciones SOC: procesar logs y alertas extensas (hasta 120k tokens) y resumir indicadores, manteniendo el razonamiento separado del output final.
- Agentes autonomos de investigacion: la combinacion de tool calling, contexto largo y decodificacion especulativa MTP permite bucles de razonamiento multi-paso con latencia reducida en GPUs como la B300 o la RTX 5090.
- Despliegue en estacion de trabajo con GPU consumer: con 20,9 GiB de pesos en NVFP4 cabe en una RTX 5090 (32 GB) usando `--language-model-only`, lo que habilita prototipos locales de modelos de 36B sin infraestructura de datacenter.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision automatica, generacion de parches y explicacion de fallos, con throughput medido de 393 tok/s en B300.
- Evaluacion de robustez y red teaming de LLM: al ser una variante abliterated, sirve para estudiar comportamientos sin rechazos y medir riesgos de seguridad en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de serving medidas por el autor:

| Metrica | Hardware | Valor |
|---|---|---|
| Decode (single stream) | NVIDIA B300, vLLM 0.34.0 | 393 tok/s |
| Decode con MTP especulativo (1 token) | NVIDIA B300 | 559 tok/s |
| Prefill (prompt de 11k tokens) | NVIDIA B300 | 92.676 tok/s |
| Recuperacion en contexto largo | NVIDIA B300, 131.072 max-model-len | 4/4 codigos en prompt de 120k tokens |
| Decode | RTX 5090 (32 GB), texto solo | 176 tok/s |
| Prefill (11k tokens) | RTX 5090 | 14.340 tok/s |
| KV cache disponible | RTX 5090, 20,9 GiB de pesos | 214.812 tokens |

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,9 GiB de pesos en NVFP4 (medido en RTX 5090); el repo ocupa 25,1 GB.
- GPU recomendadas: NVIDIA B300 (probado con vLLM 0.34.0 a 131.072 tokens de contexto) y RTX 5090 de 32 GB (probado en modo solo texto).
- GPU consumer: si cabe en RTX 5090 (32 GB) con `--language-model-only --max-model-len 131072 --gpu-memory-utilization 0.82 --max-num-seqs 2`; no se documenta compatibilidad con GPUs de menos VRAM.
- Despliegue: vLLM es la opcion probada y recomendada (soporte NVFP4 via compressed-tensors); no se documenta soporte de llama.cpp, Ollama o TGI para esta cuantizacion NVFP4.
- Latencia y throughput: 393 tok/s de decode y 92.676 tok/s de prefill en B300; 176 tok/s de decode y 14.340 tok/s de prefill en RTX 5090; 559 tok/s con decodificacion especulativa MTP en B300.
- La cabeza MTP requiere `--speculative-config.method mtp --speculative-config.num_speculative_tokens 1`; en llama.cpp el archivo MTP puede eliminarse del index si no se usa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 | 35,95 B (MoE) | 131.072 | NVFP4 4-bit | Apache 2.0 | Version cuantizada y lista para vLLM; metricas de serving publicadas |
| huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated | no disponible | no disponible | BF16 (original) | Apache 2.0 | Modelo base sin cuantizar; requiere mas VRAM |
| oyildirim/CyberStrike-OffSec-35B | no disponible | no disponible | BF16 | no disponible | Fine-tune de seguridad ofensiva previo a la abliteration |
| Qwen/Qwen3.6-35B-A3B | no disponible | no disponible | BF16 | no disponible | Modelo original del que deriva la arquitectura y la cabeza MTP |

Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada; solo se confirma la relacion de derivacion.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se han eliminado los rechazos, por lo que puede generar contenido ofensivo o peligroso; su uso debe limitarse a entornos controlados y autorizados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la model card no reporta benchmarks que permitan cuantificarlo.
- La primera revision del repositorio (35a7322) estaba defectuosa y producia texto incoherente; es imprescindible descargar la version posterior al 27 de noviembre de 2026.
- La cuantizacion NVFP4 solo se ha probado en vLLM; no hay evidencia de funcionamiento en llama.cpp, Ollama o TGI, y el modo multimodal no se ha validado en la prueba con RTX 5090 (solo texto).
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune de origen deben verificarse por separado; la model card no detalla restricciones adicionales.
- El contexto de 131.072 tokens requiere configuracion explicita y suficiente KV cache; en GPUs de 32 GB limita el numero de secuencias concurrentes (`--max-num-seqs 2`).
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni proceso de alineacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated
- Fine-tune de origen: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B
- Modelo Qwen original (referencia MTP): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
