# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es una distribución cuantizada y empaquetada del modelo denso Qwen/Qwen3.8-27B, publicada por gizai. No se trata de un modelo entrenado desde cero, sino de una conversión a NVFP4 (FP4 de NVIDIA) que preserva los pesos calibrados con NVIDIA ModelOpt del paquete nvidia/Qwen3.8-27B-NVFP4 e incorpora el cabezal de decodificación especulativa DFlash 2 de incoai/Qwen3.8-27B-DFlash2, además de las capacidades de visión del modelo base. El repositorio ocupa 19,5 GB y contiene 16.118.562.816 parámetros en formato safetensors.

El objetivo es permitir inferencia de un modelo denso de 27B con ventana de contexto muy larga en una única GPU de consumo. Según la model card, el motor propietario de gizai mantiene pesos, activaciones (W4A4) y caché KV en NVFP4 de extremo a extremo, lo que permite alcanzar aproximadamente 350 tok/s en decodificación de un solo flujo y 742.176 posiciones KV compartidas en una RTX 5090 de 32 GB. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

La relevancia actual reside en la combinación de cuantización FP4 nativa con decodificación especulativa y soporte de visión en un único paquete listo para servir, con APIs compatibles con OpenAI y Anthropic. Conviene señalar que el rendimiento anunciado depende del binario cerrado @giz/llm, no de un runtime estándar como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con módulos DeltaNet según tags; cuantización NVFP4 con atención FP4 y decodificación especulativa DFlash 2 |
| Parametros totales | 16.118.562.816 (según safetensors); el nombre comercial indica 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens por slot (configuración `--context 262144`); 8 slots compartiendo 742.176 posiciones KV en 32 GB |
| Tipos de cuantizacion | NVFP4 (W4A4), caché KV NVFP4 o 4-bit; pesos calibrados con NVIDIA ModelOpt; tag 8-bit |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 19,5 GB); pesos NVFP4 de 17,41 GB según la model card |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen (familia Qwen3.8) con 16.118.562.816 parámetros almacenados. Los tags del repositorio mencionan DeltaNet, lo que sugiere componentes de atención lineal o híbrida en la arquitectura original, aunque la model card no detalla la composición exacta de capas. La conversión a NVFP4 parte de los pesos ya calibrados por NVIDIA ModelOpt en nvidia/Qwen3.8-27B-NVFP4, de modo que no se realiza una cuantización posterior con pérdida adicional por parte del publicador.

Sobre esa base se añade un borrador de bloques DFlash 2 de 5 capas procedente de incoai/Qwen3.8-27B-DFlash2, que habilita decodificación especulativa con verificación por el modelo principal. La model card indica que la aceptación del borrador varía según el contenido: hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa de alta entropía y alrededor de 60 tok/s con `--drafts 0`. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Generación de código y matemáticas, con rendimiento medido en el conjunto de pruebas `prompts8.json` de razonamiento y programación.
- Visión: pipeline image-text-to-text, admite imágenes en las peticiones de chat.
- Tool calling y function calling con soporte de esquema JSON.
- Compatibilidad con APIs de OpenAI Chat Completions y de Anthropic (mencionada para Claude Code).
- Soporte de MCP (Model Context Protocol) para integración con herramientas externas.
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Decodificación especulativa integrada mediante DFlash 2 para acelerar la generación.
- Gestión de contexto largo con caché KV NVFP4 y múltiples slots concurrentes.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto por slot, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentación de producto adjunta sin truncar.
- Generación de código en producción: el soporte de tool calling y esquema JSON permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y corrección automática.
- Análisis de documentos largos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de informes escaneados, diagramas y capturas junto con texto extenso.
- Asistentes de agentes con MCP: la compatibilidad con MCP y las APIs estilo OpenAI/Anthropic facilitan conectarlo a orquestadores de agentes que ejecutan herramientas y razonamiento multi-paso.
- Despliegue local con privacidad: al funcionar sin telemetría ni login y de forma offline, encaja en entornos con requisitos de confidencialidad donde no se permite enviar datos a la nube.
- Servicio multi-usuario en una sola GPU: con 8 slots y 191-235 tok/s por chat en concurrencia 8, es adecuado para equipos pequeños que necesitan un endpoint compartido en una RTX 5090.
- Procesamiento por lotes de código y texto: el prefill de 14.595 tok/s a 8K permite clasificar, resumir o transformar grandes volúmenes de documentos en poco tiempo.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de throughput, no resultados de benchmarks académicos:

| Metrica | Gizlang (1x RTX 5090, 32 GB) | SGLang (1x H200, 141 GB, BF16) |
|---|---|---|
| Decodificación un flujo (c1) | 349-353 tok/s, 17 ms TTFT | 184-236 tok/s |
| Concurrencia 8 (c8) | 191-235 tok/s por chat (~1.768 tok/s total) | 1.090-1.368 tok/s total |
| Prefill 8K / 32K / 128K | 14.595 / 13.097 (2,5 s) / 9.097 tok/s (14,4 s) | No disponible |
| Capacidad KV | 742.176 posiciones NVFP4 (8 slots x 262K) | 141 GB HBM3e |
| Runtime | Binario único, sin Python | Python + PyTorch + CUDA |

La metodología indicada usa `temperature=0`, el conjunto `prompts8.json` y needle-in-a-haystack al 50% de profundidad. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan 17,41 GB; con caché KV y overhead, el paquete requiere al menos 24 GB para contexto moderado y 32 GB para la configuración completa de 262K por slot.
- GPU recomendadas: RTX 5090 (32 GB, sm_120) o B200/Blackwell para FP4 nativo; RTX 4090 (24 GB, sm_89) funciona con dequantización en kernel y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 5090 con la configuración completa y en RTX 4090 con `--slots 4 --context 32768 --kv 4`.
- AMD ROCm/HIP: soportado, por ejemplo Strix Halo Radeon 8060S con 32+ GiB de memoria unificada, usando `--drafts 3`.
- Opciones de despliegue: el runtime propio `giz serve` (binario @giz/llm) mediante npm `@gizai/cli` o instalador directo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 17 ms de TTFT y 349-353 tok/s en un flujo; 14.595 tok/s de prefill a 8K; el rendimiento de decodificación depende de la aceptación del borrador especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Gizlang-NV4 | 16,1B (safetensors) | 262K por slot | ~350 tok/s c1 en RTX 5090 | Apache-2.0 | Hugging Face, runtime gizlang |
| Qwen/Qwen3.8-27B (base) | 27B (nominal) | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (nominal) | No disponible | No disponible | No disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 27B (nominal) | No disponible | 184-236 tok/s en H200 BF16 | No disponible | Hugging Face |

La comparación se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de benchmarks frente a otras familias.

## Limitaciones y advertencias

- El rendimiento anunciado depende del binario cerrado @giz/llm; el resto de la cadena (compilador, runtime, CLI) es Apache-2.0, pero el motor de inferencia no es auditable ni modificable.
- No se documenta integración con runtimes estándar (vLLM, llama.cpp, TGI), lo que limita la portabilidad y el despliegue en infraestructura existente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad ni de tasas de error.
- Sesgos: no se detalla la composición del dataset de entrenamiento ni evaluaciones de sesgo del modelo base.
- El contexto máximo práctico depende de la VRAM: en RTX 4090 se reduce a 32K con 4 slots.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del binario @giz/llm y de los pesos de NVIDIA ModelOpt antes de producción.
- El número de parámetros del repositorio (16,1B) no coincide con la denominación comercial (27B); conviene validar la configuración real antes de dimensionar hardware.
- La model card incluye afirmaciones de rendimiento no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Borrador DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del toolchain: https://github.com/gizai/gizlang
- Servicio giz.ai: https://giz.ai
- Documentación de inferencia: https://gizstack.com/inference
- Manifiestos de releases: https://gizstack.com/api/releases
- Paquetes: https://gizstack.com/packages
- Instalador: https://gizstack.com/install
