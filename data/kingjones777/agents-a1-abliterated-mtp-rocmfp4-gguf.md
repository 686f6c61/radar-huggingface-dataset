# kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

Agents-A1-Abliterated-MTP-ROCmFP4-GGUF es una familia de cuantizaciones GGUF del modelo Agents-A1 de InternScience, un transformer de tipo mezcla de expertos (MoE) con 35.505.251.456 parámetros totales. Este repositorio, publicado por el usuario kingjones777, no entrena ni afina el modelo: se limita a combinar la versión abliterated de huihui-ai, injertar un bloque de Multi-Token Prediction (MTP) extraído del trabajo de SC117 y generar una escalera de cuantizaciones propietarias ROCmFP4/ROCmFPX orientadas a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 / Radeon 8060S).

La relevancia del artefacto es doble. Por un lado, el checkpoint original de InternScience no incluye capa MTP, de modo que ninguna build abliterated podía aplicar decodificación especulativa; aquí se injerta en BF16 antes de cuantizar y se reporta una tasa de aceptación de 0.963 con longitud media aceptada de 3.44 de 4, lo que supone entre un 19 % y un 20 % de mejora según backend. Por otro, los ficheros usan tipos de tensor ggml 100-119, inexistentes en llama.cpp estándar, y requieren una build ROCmFPX con HIP y Vulkan habilitados simultáneamente, seleccionables en tiempo de ejecución mediante el flag `-dev`.

El modelo se distribuye bajo licencia Apache 2.0, con un peso de repositorio de 122.2 GB repartido en cinco cuantizaciones más un proyector visual BF16. Está pensado para despliegue local en equipos con memoria unificada AMD, no para servidores con GPUs discretas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP injertado; sin confirmar número de expertos ni tamaño de atención en la información disponible |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como máximo del modelo; los ejemplos de despliegue usan `-c 8192` |
| Tipos de cuantizacion | Q4_0 ROCmFP4 (ftype 102 y 106), Q6_0 ROCmFPX (ftype 114 y 116), MTP en Q8_0 (ftype 106); tipos ggml propietarios 100-119 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `mmproj` BF16 para visión) |

Tabla de ficheros publicados:

| Fichero | ftype | Tamano | BPW | Bytes |
|---|---:|---:|---:|---:|
| `Q4_0_ROCMFP4_COHERENT` | 102 | 18,93 GiB | 4,65 | 20.327.318.464 |
| `Q4_0_ROCMFP4_STRIX_LEAN` | 106 | 17,88 GiB | 4,39 | 19.199.443.904 |
| `MTPq8-Q4_0_ROCMFP4_STRIX_LEAN` | 106 | 18,29 GiB | 4,49 | 19.643.352.160 |
| `Q6_0_ROCMFPX_AGENT` | 114 | 30,89 GiB | 7,58 | 33.169.605.568 |
| `Q6_0_ROCMFPX_LEAN` | 116 | 26,94 GiB | 6,61 | 28.931.523.520 |
| `mmproj-Agents-A1-Abliterated-BF16.gguf` | — | 0,84 GiB | — | no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 35,5 B parámetros totales, según los metadatos de safetensors. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La variante aquí publicada incorpora tres transformaciones en cadena: la abliteration realizada por huihui-ai sobre el checkpoint original, la extracción del bloque MTP de la build de SC117 y la cuantización con tipos ROCmFP4/ROCmFPX.

La innovación técnica central es el injerto MTP. El checkpoint `InternScience/Agents-A1` no incluye capa de predicción multi-token, por lo que ningún derivado abliterated podía especular. Este repositorio añade el bloque en BF16 antes de cuantizar y lo expone a llama.cpp mediante `--spec-type draft-mtp`, con `--spec-draft-n-max 4` y `--spec-draft-p-min 0.0`. El resultado declarado es una tasa de aceptación de 0.963 y una longitud media aceptada de 3.44 tokens de 4, con ganancias de +19,0 % en Vulkan y +20,0 % en ROCm. Adicionalmente, la build ROCmFPX permite conmutar backend HIP o Vulkan en el mismo binario con `-dev`, sin recompilar.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja`.
- Razonamiento extendido mediante modo thinking, activable por plantilla; requiere `enable_thinking: false` en la práctica (ver limitaciones).
- Decodificación especulativa con bloque MTP propio, con hasta 4 tokens de borrador por paso.
- Entrada de imágenes a través del proyector visual `mmproj-Agents-A1-Abliterated-BF16.gguf` pasado con `--mmproj`.
- Comportamiento "uncensored" derivado de la abliteration, con menor rechazo a peticiones que el checkpoint original rechazaría.
- Ejecución dual HIP (ROCm) y Vulkan sobre el mismo fichero y binario.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: la model card menciona cargas de trabajo "agentic", pero sin detallar soporte nativo de herramientas.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: el fichero `STRIX_LEAN` de 17,88 GiB cabe en la memoria unificada del Ryzen AI Max+ 395 y permite servir chat multi-turno con llama-server en `-c 8192` sin GPU discreta.
- Procesamiento por lotes de prompts largos y RAG: la model card indica que el backend HIP/ROCm ofrece el mejor prefill, por lo que conviene para arranques en frío y contextos extensos donde la latencia de prefill domina.
- Generación de texto de un solo disparo con máxima velocidad: usando el backend Vulkan con las flags MTP (`--spec-draft-n-max 4 --spec-draft-p-min 0.0`) se obtiene la mejor decodificación, adecuada para resúmenes, redacción y respuestas puntuales.
- Análisis de imágenes en local: con el `mmproj` BF16 y `-fa off` para el scoring visual, se pueden describir o extraer información de imágenes sin salir del equipo, aunque el proyector no fue abliterado ni cuantizado.
- Investigación sobre abliteration y alineación: al ser una variante sin censura de un modelo de 35 B, sirve para estudiar la degradación de capacidades tras la abliteration y comparar contra el checkpoint original de InternScience.
- Evaluación de decodificación especulativa: el bloque MTP con tasa de aceptación 0.963 y las métricas por backend lo convierten en un banco de pruebas reproducible para medir el impacto de la especulación en latencia y throughput.
- Despliegue de agentes conversacionales de dominio acotado: para flujos multi-turno conviene descartar las flags MTP, ya que la propia model card reporta que la especulación cuesta un 31 % end-to-end en trabajo agéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son internos de la cuantización y la especulación:

| Metrica | Valor |
|---|---|
| Tasa de aceptación MTP | 0.963 |
| Longitud media aceptada | 3.44 de 4 tokens |
| Ganancia por MTP en Vulkan | +19,0 % |
| Ganancia por MTP en ROCm | +20,0 % |
| Coste de especulación en multi-turno | −31 % end-to-end |

## Requisitos de hardware

- VRAM/memoria estimada: entre 17,88 GiB (`STRIX_LEAN` Q4_0) y 30,89 GiB (`Q6_0_ROCMFPX_AGENT`), más 0,84 GiB del proyector visual si se usa visión.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395, objetivo de compilación `gfx1151`; memoria unificada, no VRAM dedicada.
- Cabe en GPU de consumo: sí, en el sentido de que los ficheros Q4 caben en los 128 GB de memoria unificada de Strix Halo; no hay datos de ejecución en RTX 4090, A100 o H100, y los tipos ggml 100-119 exigen la build ROCmFPX.
- Despliegue: llama-server de la build ROCmFPX con `-DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151`; no funciona con llama.cpp estándar, que rechaza los tipos de tensor con el error `invalid ggml type 101. should be in [0, 43)`.
- Flags recomendadas: `-ngl 999 -fa on -fit off -np 1 -c 8192 --jinja`, más `-dev Vulkan0` para decodificación o `-dev ROCm0` para prefill.
- Throughput y latencia: no disponibles en cifras absolutas; solo se publican ganancias relativas del MTP.
- Requisitos de compilación: Unix Makefiles con gmake (no Ninja), compilador HIP en `/opt/rocm-7.2.4/lib/llvm/bin/clang` y `glslc` para Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agents-A1-Abliterated-MTP-ROCmFP4 (este) | 35,5 B totales | no disponible | Apache 2.0 | GGUF ROCmFP4/FPX | MTP injertado, abliterated, solo build ROCmFPX |
| `InternScience/Agents-A1` | 35,5 B totales | no disponible | no disponible | safetensors | Checkpoint original, sin capa MTP, sin abliteration |
| `huihui-ai/Huihui-Agents-A1-abliterated-GGUF` | 35,5 B totales | no disponible | no disponible | GGUF | Abliterated sin MTP; cuantizaciones estándar |
| `SC117/Agents-A1-Uncensored-MTP-APEX-GGUF` | 35,5 B totales | no disponible | no disponible | GGUF | Fuente del bloque MTP; sin datos de cuantización ROCmFP4 |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Con thinking activado el modelo devuelve un campo `content` vacío en la mayoría de prompts no de código: no termina de razonar dentro de un presupuesto de tokens razonable. La model card indica que el checkpoint upstream sin abliterar hace exactamente lo mismo. Es obligatorio enviar `chat_template_kwargs: {"enable_thinking": false}`.
- Las flags MTP están pensadas para un solo disparo; en flujos multi-turno o agénticos la especulación degrada el rendimiento un 31 % end-to-end y deben eliminarse.
- Los ficheros no cargan en llama.cpp estándar ni en la mayoría de runtimes (Ollama, vLLM, TGI) sin soporte para los tipos ggml 100-119; el ecosistema de despliegue queda reducido a la build ROCmFPX.
- La abliteration reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto; no hay evaluación de sesgos publicada.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a los modelos de 35 B sin benchmarks publicados.
- El proyector visual `mmproj` no fue abliterado ni cuantizado, por lo que conserva el comportamiento del modelo original en la ruta de imagen.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- El ftype 105 (`STRIX`) se omite deliberadamente por dejar `output.weight` y los tensores `*_shexp` a 4 bits, lo que sugiere problemas de coherencia en esa configuración.
- La licencia Apache 2.0 se hereda del repositorio, pero las licencias de los modelos base intermedios no están confirmadas en la información disponible; conviene verificar antes de uso comercial.
- El repositorio acumula 7621 descargas y 0 likes, con última actualización en diciembre de 2026; es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Abliteration de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Agents-A1-abliterated-GGUF
- Fuente del bloque MTP (SC117): https://huggingface.co/SC117/Agents-A1-Uncensored-MTP-APEX-GGUF
- Build ROCmFPX: https://github.com/charlie12345/ROCmFPX
