# disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4

## Resumen

Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 es una cuantización en NVFP4 (4 bits) del modelo huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated, un fine-tune de tipo mixture-of-experts (MoE) basado en Qwen3.6-35B-A3B y orientado a seguridad ofensiva y pentesting. La cuantización la publica el usuario disillusioned, no huihui-ai, y se ha generado con llm-compressor 0.15.0 y compressed-tensors 0.20.1.

El interés principal de esta versión es que reduce el peso del modelo a unos 20,9 GiB, lo que permite servirlo en una GPU de consumo como la RTX 5090 (32 GB) manteniendo una ventana de contexto de 131.072 tokens y un rendimiento medido de 176 tok/s en decodificación. El modelo base es una variante "abliterated" (sin mecanismos de rechazo) del fine-tune CyberStrike-OffSec-35B de oyildirim, pensado para tareas de ciberseguridad ofensiva, tool calling y razonamiento multi-paso.

Nota importante: la primera subida del repositorio (revisión 35a7322, del 18 de noviembre de 2026) era defectuosa; las capas 13-39 tenían expertos con escalas a cero y pesos vacíos, lo que producía salida incoherente. La versión corregida se volvió a subir el 27 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6-35B-A3B MoE híbrida (capas de atención completa + capas de atención lineal Gated DeltaNet), con torre de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (MoE, tamaño activo no declarado en la información) |
| Longitud de contexto | 131.072 tokens (probado en vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en grupos de 16 con escalas FP8-E4M3); capas de atención lineal, routers, gates, embeddings, `lm_head`, torre de visión y cabeza MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); repo de 25,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización NVFP4 de un fine-tune MoE de Qwen3.6-35B-A3B con 40 capas. Se cuantizan los 256 expertos y el experto compartido de cada capa, además de las 10 capas de atención completa. Permanecen en BF16 las capas de atención lineal (Gated DeltaNet), los routers y gates de expertos, los embeddings, `lm_head`, la torre de visión y la cabeza MTP. La calibración usó 256 muestras de hasta 4.096 tokens, la mitad procedentes de oyildirim/cyberstrike-sft-120k y la mitad de mlabonne/open-perfectblend, calibrando cada experto sobre todos los tokens.

El modelo base huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated se generó mediante abliteration sobre oyildirim/CyberStrike-OffSec-35B, una técnica que elimina direcciones de rechazo del modelo sin usar TransformerLens (implementación de prueba de concepto del repositorio remove-refusals-with-transformers). La cabeza MTP procede de Qwen/Qwen3.6-35B-A3B y se usa para decodificación especulativa; si no se necesita, puede eliminarse del índice de safetensors.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con separación de razonamiento (parser `qwen3` en vLLM).
- Tool calling y function calling nativos (parser `qwen3_xml`, con `--enable-auto-tool-choice`).
- Capacidades de visión: el modelo es image-text-to-text (pipeline de la model card) y la torre de visión se mantiene en BF16.
- Razonamiento multi-paso y uso en agentes, con seguimiento de resultados de herramientas.
- Recuperación de información en contexto largo: 4/4 códigos recordados en un prompt de 120.000 tokens.
- Capacidades específicas de seguridad ofensiva y pentesting por su ajuste (CyberStrike-OffSec).
- Decodificación especulativa mediante la cabeza MTP (559 tok/s frente a 393 tok/s en el mismo test).
- Capacidades multilingües: no disponible.

## Casos de uso

- Pentesting asistido y análisis de vulnerabilidades: el modelo está ajustado para seguridad ofensiva y puede razonar sobre hallazgos, proponer vectores de ataque y redactar informes técnicos, con tool calling para invocar scripts y herramientas de reconocimiento.
- Automatización de agentes de seguridad en SOC: con ventana de 131.072 tokens puede ingerir logs extensos y correlacionar eventos en un único prompt, manteniendo el razonamiento multi-paso.
- Generación y revisión de código de explotación o PoC en entornos de laboratorio controlados, aprovechando el tool calling para ejecutar y validar scripts.
- Análisis de documentos técnicos largos (informes de auditoría, RFC, código fuente) con recuperación fiable en prompts de 120k tokens, como demuestra la prueba 4/4 de recuperación.
- Investigación en alineación y seguridad de IA: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo en condiciones controladas.
- Despliegue en estación de trabajo con GPU de consumo: con 20,9 GiB de pesos cabe en una RTX 5090 y permite servir un asistente de seguridad local sin depender de la nube.
- Evaluación de cuantización NVFP4: sirve como referencia para medir el impacto de FP4 en modelos MoE con atención híbrida y decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia del autor:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificación (un flujo) | 393 tok/s | vLLM 0.34.0, NVIDIA B300 |
| Decodificación con MTP (1 token especulativo) | 559 tok/s | vLLM 0.34.0, NVIDIA B300 |
| Prefill | 92.676 tok/s | Prompt de 11k tokens, B300 |
| Decodificación | 176 tok/s | RTX 5090 (32 GB), `--language-model-only` |
| Prefill | 14.340 tok/s | RTX 5090, prompt de 11k tokens |
| Recuperación en contexto | 4/4 códigos en 120k tokens | B300 y RTX 5090 |

## Requisitos de hardware

- VRAM de inferencia: 20,9 GiB de pesos en NVFP4; en RTX 5090 con `--gpu-memory-utilization 0.82` y `--max-num-seqs 2` se retienen 214.812 tokens de caché KV.
- GPU recomendadas: NVIDIA B300 (probado, con soporte NVFP4 nativo), RTX 5090 (probado, solo texto con `--language-model-only`). Se requiere hardware con soporte NVFP4 (Blackwell o superior); no se ha probado en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) en modo solo texto. En GPUs con menos VRAM no hay datos.
- Opciones de despliegue: vLLM 0.34.0 (probado, con `--kv-cache-dtype fp8`); llama.cpp se menciona solo en relación con la cabeza MTP del modelo base, no hay prueba de esta cuantización en llama.cpp.
- Latencia y throughput: 176 tok/s de decodificación y 14.340 tok/s de prefill en RTX 5090; 393 tok/s (559 con MTP) y 92.676 tok/s de prefill en B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 (este) | 35B MoE | 131.072 | NVFP4 (4-bit) | Apache 2.0 | Hugging Face, 222 descargas |
| huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated (base) | 35B MoE | No disponible | BF16 | Apache 2.0 | Hugging Face |
| oyildirim/CyberStrike-OffSec-35B | 35B MoE | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B MoE | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo se han eliminado deliberadamente, por lo que puede generar contenido dañino o ilegal sin filtros. Su uso en producción exige controles externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el ajuste en seguridad ofensiva puede aumentar la confianza en respuestas incorrectas sobre vulnerabilidades.
- Revisión defectuosa: la primera subida (18 de noviembre de 2026) producía salida incoherente por expertos con escalas a cero en capas 13-39; hay que verificar que se descarga la revisión posterior al 27 de noviembre de 2026.
- Restricción de hardware: NVFP4 requiere GPUs con soporte nativo (Blackwell); no hay datos de funcionamiento en arquitecturas anteriores.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de calibración pueden tener condiciones adicionales no detalladas aquí.
- Modo visión: en RTX 5090 solo se ha probado con `--language-model-only` (texto); el rendimiento con la torre de visión en esa GPU no está medido.
- Calibración limitada: 256 muestras de hasta 4.096 tokens; la precisión en dominios muy alejados de los datasets de calibración no está evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated
- Modelo original: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B
- Dataset de calibración: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Método de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Perfil del autor: https://huggingface.co/huihui-ai
