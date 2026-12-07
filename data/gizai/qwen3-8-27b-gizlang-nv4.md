# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es un paquete preconvertido y cuantizado del modelo Qwen/Qwen3.8-27B, publicado por gizai. Combina los pesos NVFP4 calibrados con NVIDIA ModelOpt (procedentes de nvidia/Qwen3.8-27B-NVFP4) con el drafter especulativo incoai/Qwen3.8-27B-DFlash2 y capacidades de vision, todo bajo licencia Apache-2.0. El objetivo es ejecutar un modelo denso de 27B en una unica GPU de consumo manteniendo pesos, activaciones y cache KV en NVFP4 de extremo a extremo.

El modelo base emplea una arquitectura Qwen3.8 con componentes DeltaNet (hibrida, segun los tags) y soporte image-text-to-text. El paquete incluye un runtime propietario (`giz`) distribuido como binario de 66 MB sin dependencias de Python, PyTorch ni CUDA toolkit, con APIs compatibles con OpenAI y Anthropic y soporte MCP.

La relevancia actual radica en que demuestra inferencia de un 27B denso a aproximadamente 350 tok/s en una RTX 5090 de 32 GB, con 742.176 posiciones KV compartidas (8 slots x 262K de contexto) y prefill de 14.595 tok/s, superando el cuello de botella de ancho de banda tipico de los modelos densos en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.8 con DeltaNet (hibrida); vision-language; atencion NVFP4 QK·PV Tensor Core |
| Parametros totales | 16.118.562.816 (segun safetensors); el nombre comercial indica 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por slot (hasta 8 slots, 742.176 posiciones KV compartidas) |
| Tipos de cuantizacion | NVFP4 (W4A4), KV en NVFP4; variante 8-bit/modelopt; KV 4-bit en GPUs sin FP4 nativo |
| Idiomas soportados | Ingles, chino, coreano, japones, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 19,5 GB); runtime propietario `giz` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso con componentes DeltaNet (arquitectura hibrida segun los tags del autor) y capacidad de vision (pipeline image-text-to-text). La cuantizacion NVFP4 fue calibrada con NVIDIA ModelOpt y preserva los pesos de nvidia/Qwen3.8-27B-NVFP4. El paquete anade un drafter especulativo DFlash 2 de 5 capas (incoai/Qwen3.8-27B-DFlash2) para decodificacion especulativa por bloques.

La innovacion principal es mantener pesos, activaciones (W4A4) y cache KV en NVFP4 de extremo a extremo, con atencion QK·PV en Tensor Cores FP4 nativos en GPUs Blackwell (sm_120) y dequantizacion en kernel en arquitecturas anteriores (sm_89). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y codigo (la model card menciona suite de razonamiento/codigo para benchmarks).
- Matematicas: el ejemplo de la API solicita demostraciones formales (suma de los primeros n impares).
- Vision: entrada de imagenes en el endpoint compatible con OpenAI Chat Completions.
- Tool calling / function calling y gramatica JSON schema.
- Compatibilidad con agentes y APIs: OpenAI Chat Completions, OpenAI Responses API, Anthropic Messages API (Claude Code), MCP.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Modo de razonamiento (reasoning) en las respuestas.
- Decodificacion especulativa integrada (DFlash 2) con aceptacion variable segun entropia del texto.

## Casos de uso

- Asistente de codigo en local: con ~350 tok/s de decodificacion y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD sin depender de la nube, manteniendo el codigo en la maquina.
- Analisis de documentos largos con vision: los 262K tokens de contexto por slot permiten procesar contratos, informes o manuales con imagenes incrustadas en una sola pasada.
- Agente autonomo multi-paso: la compatibilidad con MCP y las APIs OpenAI/Anthropic permite conectarlo a herramientas externas y orquestadores de agentes existentes.
- Atencion al cliente multilingue: cubre conversaciones multi-turno en ingles, chino, coreano y japones con contexto largo y 8 slots concurrentes.
- Despliegue en estaciones de trabajo con una sola GPU: el binario de 66 MB sin dependencias simplifica la instalacion en Linux, macOS y Windows en entornos sin Python ni CUDA toolkit.
- Razonamiento matematico y verificacion: el modo reasoning y la temperatura 0 permiten usarlo para demostraciones y comprobaciones reproducibles.
- Procesamiento por lotes de alto rendimiento: el prefill de 14.595 tok/s y la concurrencia 8x lo hacen adecuado para tareas de resumen o extraccion sobre volumenes grandes.

## Benchmarks y rendimiento

| Metrica | Gizlang (1x RTX 5090, 32 GB) | SGLang (1x H200, 141 GB, BF16) |
|---|---|---|
| Decodificacion single-stream (c1) | 349-353 tok/s (TTFT 17 ms) | 184-236 tok/s |
| Concurrencia 8x (c8) | 191-235 tok/s por chat (~1.768 suma) | 1.090-1.368 tok/s total |
| Prefill 8K | 14.595 tok/s | no disponible |
| Prefill 32K | 13.097 tok/s (2,5 s) | no disponible |
| Prefill 128K | 9.097 tok/s (14,4 s) | no disponible |
| Capacidad KV | 742.176 posiciones NVFP4 | 141 GB HBM3e |

Notas de metodologia: mediciones con temperatura 0, suite de 8 prompts de razonamiento/codigo y needle-in-a-haystack al 50% de profundidad. La decodificacion escala con la aceptacion del drafter: hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa aleatoria de alta entropia y ~60 tok/s con `--drafts 0`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete ocupa 19,5 GB en disco; con pesos NVFP4 (17,41 GB) y KV en NVFP4 cabe en 32 GB con 742.176 posiciones. En 24 GB (RTX 4090) se recomienda `--slots 4 --context 32768 --kv 4`.
- GPU recomendadas: RTX 5090 (32 GB, sm_120) para FP4 nativo; B200/Blackwell; RTX 4090 (24 GB, sm_89) con dequantizacion en kernel; AMD ROCm/HIP (p. ej. Strix Halo Radeon 8060S, 32+ GiB UMA).
- GPU de consumo: si, en RTX 5090 y RTX 4090 con configuracion reducida de contexto y slots.
- Despliegue: runtime propietario `giz` (via npm `@gizai/cli` o binario directo); APIs compatibles con OpenAI y Anthropic; soporte MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT de 17 ms; ~350 tok/s single-stream; 191-235 tok/s por chat a 8x; prefill de 9.097-14.595 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Gizlang-NV4 | 16,1B (safetensors) | 262K por slot | ~350 tok/s en RTX 5090 | Apache-2.0 (runtime propietario) | Hugging Face, runtime `giz` |
| Qwen/Qwen3.8-27B (base) | 27B (nominal) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (nominal) | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 27B (nominal) | no disponible | 184-236 tok/s en H200 (BF16) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El runtime `giz` es un binario propietario, no de codigo abierto; la garantia de privacidad se basa en la afirmacion del autor (cero telemetria, verificable con strace) y en digests SHA-256 publicados.
- El rendimiento de decodificacion depende fuertemente de la aceptacion del drafter: cae a 135-157 tok/s en texto de alta entropia y a ~60 tok/s sin drafter.
- Los 349-353 tok/s se midieron en una RTX 5090 dedicada con configuracion especifica; en otras GPUs o con mayor concurrencia el rendimiento varia.
- El numero de parametros de safetensors (16,1B) no coincide con el nombre comercial (27B); conviene verificar el modelo base antes de comparaciones.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la informacion disponible.
- Cobertura idiomatica limitada a ingles, chino, coreano, japones y multilingue generico; el castellano no figura explicitamente.
- En GPUs sin FP4 nativo (RTX 4090, ROCm) se aplica dequantizacion en kernel, con menor eficiencia y contexto reducido.
- No hay datos publicados de benchmarks academicos ni de calidad del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Instalador: https://gizstack.com/ai/install
- Releases y digests: https://gizstack.com/ai/releases
