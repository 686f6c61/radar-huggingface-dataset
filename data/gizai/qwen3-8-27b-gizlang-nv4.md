# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es un paquete de pesos cuantizados en NVFP4 del modelo denso Qwen/Qwen3.8-27B, publicado por gizai bajo licencia Apache-2.0. No se trata de un checkpoint estándar: emplea el formato propietario gizstack, con pesos ya convertidos a FP4 (W4A4, incluyendo atención y caché KV en NVFP4) y un cabezal de decodificación especulativa DFlash 2 de 5 capas integrado. El paquete incluye además capacidades de visión heredadas del modelo base, con pipeline image-text-to-text.

El objetivo declarado es ejecutar un modelo denso de 27B en una única GPU de consumo (RTX 5090, 32 GB) manteniendo contexto largo. Según la model card, el paquete alcanza unos 350 tok/s en decodificación de un solo flujo, 191-235 tok/s por chat con 8 peticiones concurrentes, 14.595 tok/s de prefill y 742.176 posiciones de caché KV compartidas en 32 GB de VRAM. Para ello retiene los pesos NVFP4 calibrados por NVIDIA ModelOpt del checkpoint nvidia/Qwen3.8-27B-NVFP4 y añade el drafter incoai/Qwen3.8-27B-DFlash2, sin conversión adicional al descargar.

La relevancia del paquete es doble: por un lado, demuestra que un modelo denso de 27B puede superar la barrera de ancho de banda de memoria en GPU de consumo mediante cuantización FP4 de extremo a extremo y decodificación especulativa; por otro, introduce una dependencia fuerte de un runtime cerrado (@giz/llm) que no es compatible con vLLM, Transformers ni llama.cpp, lo que condiciona por completo su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con atención NVFP4 QK·PV Tensor Core y drafter especulativo DFlash 2 de 5 capas; etiquetas del Hub: qwen3_5, qwen3_8, deltanet |
| Parametros totales | 16.118.562.816 según metadatos del Hub (denominado 27B en la model card; discrepancia no resuelta en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens por slot; 8 slots × 262K = 742.176 posiciones KV compartidas en 32 GB |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos, activaciones y caché KV; opción de caché KV a 2 bits (--kv 2) y 4 bits (--kv 4) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (runtime @giz/llm bajo GizStack Inference Free License, binario cerrado) |
| Formato de pesos | gizstack fp4 (rama main); no compatible con safetensors estándar, GGUF, NVFP4 de vLLM ni FP8 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3.8. El paquete no entrena desde cero: parte de los pesos NVFP4 calibrados con NVIDIA ModelOpt (nvidia/Qwen3.8-27B-NVFP4) y los empaqueta en el formato gizstack, que mantiene pesos, activaciones y caché KV en NVFP4 de extremo a extremo. La atención usa NVFP4 QK·PV sobre Tensor Cores, lo que reduce el ancho de banda de memoria, principal cuello de botella de un denso de 27B en GPU de consumo.

La innovación central es la integración del drafter especulativo DFlash 2 (incoai/Qwen3.8-27B-DFlash2) de 5 capas, que acelera la decodificación aceptando borradores de tokens. La model card reporta hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa de alta entropía y unos 60 tok/s con --drafts 0 (sin drafter). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación de código y tareas de razonamiento (la suite de benchmarks usada es de razonamiento y coding).
- Visión: pipeline image-text-to-text, con soporte de imágenes y, desde v0.2.2, entradas de vídeo en las APIs OpenAI y Anthropic.
- Tool calling / function calling, con reporte de capacidades en /v1/models (vision, video, tool_calling, reasoning).
- Soporte de agentes y MCP (Model Context Protocol).
- APIs compatibles con OpenAI y Anthropic.
- Capacidades multilingües limitadas a en, zh, ko, ja y multilingüe.
- Modo de razonamiento con etiquetas think (el flag --script-guard preserva el thinking y el código).
- Decodificación especulativa integrada (DFlash 2) y caché KV configurable a 2 o 4 bits.

## Casos de uso

- Asistente de código en local: el paquete permite ejecutar un modelo de 27B en una RTX 5090 con ~350 tok/s de decodificación, suficiente para autocompletado y generación de funciones en un IDE sin depender de la nube.
- Agentes con tool calling: la compatibilidad con OpenAI y Anthropic y el soporte MCP permiten integrarlo en orquestadores de agentes existentes que ya hablan esos protocolos.
- Análisis de documentos largos con visión: la ventana de 262K tokens por slot y el pipeline image-text-to-text permiten procesar contratos, informes o capturas en una sola pasada.
- Atención al cliente automatizada: con 8 slots concurrentes y 191-235 tok/s por chat, un único servidor puede atender varias conversaciones simultáneas con contexto largo.
- Procesamiento de vídeo e imagen en pipelines internos: la entrada de vídeo añadida en v0.2.2 permite indexar o resumir material audiovisual en entornos con requisitos de privacidad (sin telemetría ni login).
- Prototipado de investigación en GPU de consumo: útil para evaluar modelos densos de 27B con cuantización FP4 extrema sin acceso a H100/H200, aunque con la limitación de que el runtime es cerrado.
- Despliegue en estaciones de trabajo con ROCm (Strix Halo u otras GPU AMD con memoria unificada), según los comandos de ejemplo de la model card.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento del runtime, no de calidad del modelo. Se reproducen a continuación tal como aparecen en la model card.

| Configuracion | Decodificacion 1 flujo | Concurrencia 8x | Prefill (8K/32K/128K) | KV en 32 GB | Runtime |
|---|---:|---:|---:|---:|---|
| Gizlang @giz/llm, 1x RTX 5090 (32 GB) | 349-353 tok/s (TTFT 17 ms) | 191-235 tok/s por chat (~1.768 suma) | 14.595 / 13.097 (2,5 s) / 9.097 tok/s (14,4 s) | 742.176 posiciones NVFP4 | Binario único + plugins |
| SGLang, 1x H200 (141 GB), drafter DFlash 2 externo | 184-236 tok/s (BF16) | 1.090-1.368 tok/s total | No disponible | 141 GB HBM3e | Python + PyTorch + CUDA |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La comparación con SGLang en H200 es de referencia ecosistémica: distinto hardware, distinta precisión (BF16 frente a NVFP4) y distinto muestreo, según la propia model card.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 19,55 GB en disco y 17,41 GB de pesos NVFP4 en VRAM; con caché KV NVFP4 y 8 slots de 262K caben en 32 GB.
- GPU recomendadas: RTX 5090 (32 GB, sm_120) para la configuración completa con FP4 nativo y KV NVFP4; RTX 4090 (24 GB, sm_89) con 4 slots, contexto 32K y KV a 4 bits; B200/Blackwell para FP4 nativo; ROCm/HIP en Strix Halo Radeon 8060S (32+ GiB UMA) con --drafts 3.
- Cabe en GPU de consumo: sí, en RTX 5090 con la configuración de referencia y en RTX 4090 con contexto y slots reducidos.
- Opciones de despliegue: exclusivamente gizstack (@giz/llm) mediante CLI `giz serve` o `giz ai chat`; no es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 17 ms en un solo flujo; prefill de 14.595 tok/s a 8K y 9.097 tok/s a 128K; decodificación variable según aceptación del drafter (1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa de alta entropía, ~60 tok/s sin drafter).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizai/Qwen3.8-27B-Gizlang-NV4 | 16,1B (metadatos; etiquetado 27B) | 262K por slot, 8 slots | gizstack FP4, runtime cerrado @giz/llm | Apache-2.0 (runtime con licencia propia) | Hugging Face, 93 descargas |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | No disponible en la información | Safetensors estándar, vLLM/Transformers | Apache-2.0 | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (según nombre) | No disponible en la información | NVFP4 ModelOpt, vLLM | No disponible en la información | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 27B (según nombre) | No disponible en la información | BF16 + drafter DFlash 2, SGLang | No disponible en la información | Hugging Face |

La comparación de rendimiento entre el paquete gizstack y SGLang en H200 aparece en la sección de benchmarks, pero no es una comparación equivalente por hardware y precisión.

## Limitaciones y advertencias

- Dependencia total del runtime cerrado @giz/llm: el binario es gratuito pero de código cerrado y con su propia licencia (GizStack Inference Free License); el compilador, runtime y CLI son abiertos, pero el motor de inferencia no.
- Incompatibilidad con el ecosistema estándar: no carga en vLLM, Transformers, llama.cpp, Ollama ni TGI, lo que bloquea su integración en pipelines existentes.
- Discrepancia de parámetros: los metadatos del Hub indican 16,1B de parámetros mientras la model card y el nombre hablan de 27B; conviene verificar antes de dimensionar hardware.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni composición del dataset de entrenamiento del modelo base.
- Cobertura idiomática limitada: en, zh, ko, ja y multilingüe; el castellano no figura entre los idiomas declarados.
- La cuantización FP4 agresiva (W4A4, KV a 2-4 bits) puede degradar la precisión en tareas sensibles; la model card menciona un fix de precisión para prompts largos en NVFP4 en v0.2.2, lo que sugiere problemas previos.
- Rendimiento dependiente del drafter: sin DFlash 2 la decodificación cae a ~60 tok/s, muy por debajo de las cifras titulares.
- Ecosistema joven: 93 descargas y 0 likes en el momento de la consulta; el proyecto ha publicado múltiples versiones en pocos días (v0.1.3 a v0.2.2), lo que indica inestabilidad.
- Restricciones de licencia: los pesos son Apache-2.0, pero el uso comercial del runtime está sujeto a la licencia de GizStack, que debe revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio gizlang: https://github.com/gizai/gizlang
- Documentación de formatos gizstack: https://gizstack.com/docs/platform/llm-formats
- Licencia del runtime: https://gizstack.com/license
- Changelog: https://gizstack.com/changelog
- Benchmarks GizBench: https://bench.gizstack.com
- Modelo insignia relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Plataforma giz.ai: https://giz.ai
