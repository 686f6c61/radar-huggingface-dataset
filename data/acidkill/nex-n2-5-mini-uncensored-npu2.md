# acidkill/Nex-N2.5-mini-Uncensored-NPU2

## Resumen

Nex N2.5 mini Uncensored NPU2 es una conversión de cuantización del modelo Nex-N2.5-mini-Uncensored, publicada por el usuario acidkill (bajo el paraguas de OpenFlowLM) para su ejecución en las NPU AMD XDNA2. Se trata de un modelo de lenguaje y visión de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.500 millones activos, construido sobre la base de Qwen3.5-MoE según la cadena de linaje que documenta el autor. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

La relevancia de esta ficha no reside en el modelo base, sino en el formato de distribución: un contenedor Q4NX optimizado para el motor de inferencia OFLM (OpenFlowLM) sobre aceleradores NPU AMD XDNA2, con tensores Q4_1 para expertos y Q8 para el resto. El autor documenta validación local en un Ryzen AI 7 350 con Radeon 860M y 32 GB de RAM, incluyendo pruebas de texto, imagen y tool calling, así como una comparativa secuencial frente a una ejecución GPU con cuantización Q2_K.

Es importante subrayar que se trata de una conversión con pérdida (lossy) y no de un reentrenamiento: no aporta capacidades nuevas respecto al modelo fuente y no revalida los benchmarks ni el comportamiento de rechazo del original. La licencia es Apache 2.0, heredada de Nex-AGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre base Qwen3.5-MoE; familia de runtime Qwen3.6-MoE |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3,5B (3.500 millones) |
| Longitud de contexto | 4.096 tokens (configurado en la validación local con `--ctx-len 4096`); máximo no establecido |
| Tipos de cuantizacion | Q4NX: Q4_1 en tensores de expertos, Q8 en tensores no expertos; repack de proyecciones no expertas a Q4_1 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Q4NX para OFLM (OpenFlowLM); no safetensors ni GGUF en este repo |

Datos adicionales de peso y memoria: pesos de lenguaje 23.235.412.536 bytes; pesos de visión 1.008.858.888 bytes; total 24,244 GB (22,58 GiB) antes de buffers de runtime. Vocabulario de runtime: 248.070 IDs (de 248.320 originales; los 250 IDs finales de audio/PAD no están implementados). Tokens especiales: BOS nulo, EOS 248046, PAD 248044. No hay cabeza MTP.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con 35B parámetros totales y 3,5B activos, derivado de la familia Qwen3.5-MoE y compatible con los kernels abiertos de la familia Qwen3.6-MoE que proporciona OFLM. Incluye un proyector de visión (1.008.858.888 bytes) para el procesamiento de imágenes, lo que habilita el pipeline image-text-to-text. El repositorio contiene 733 tensores de lenguaje y 333 de visión.

Esta publicación concreta no entrena nada: es una conversión de cuantización con pérdida a partir de los GGUF de origen (Q8_0 y proyector F16, con matrices en BF16). El autor documenta verificaciones SHA256 de las entradas, comparación inversa bit a bit de los 333 tensores de visión tras el redondeo a BF16 y ausencia de padding en las 110 matrices teseladas. Esas comprobaciones validan el empaquetado, no la precisión general de imagen. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni sobre si hubo RLHF o DPO en el modelo fuente. La plantilla de origen usa `reasoning_effort`; el runtime mapea `enable_thinking` a sus ramas `high`/`none`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante proyector de visión.
- Tool calling / function calling estructurado: validado con 2/2 aciertos en las pruebas locales del autor.
- Razonamiento con modo thinking: la plantilla admite `reasoning_effort` (`high`/`none`), aunque la calidad con thinking activado no está probada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modelo "uncensored" (derivado abliterado según el autor del modelo fuente): no se revalida el comportamiento de rechazo.
- Sin soporte de audio: los IDs de audio no están implementados en este runtime.
- Sin cabeza MTP (multi-token prediction).

## Casos de uso

- Asistente conversacional local en equipos con NPU AMD XDNA2: el modelo puede atender diálogos multi-turno con una ventana de 4.096 tokens, aprovechando la aceleración por NPU para reducir el consumo energético frente a GPU.
- Automatización de tool calling en flujos de trabajo: la validación local muestra que genera `tool_calls` estructurados correctamente, lo que permite integrarlo en agentes que invocan APIs o funciones del sistema.
- Procesamiento de documentos con imagen: al aceptar entradas image-text-to-text, puede extraer información de capturas, formularios o diagramas simples, aunque la precisión OCR no está garantizada (en la prueba sintética devolvió `NFU2` en lugar de `NPU2`).
- Prototipado de investigación sobre modelos abliterados: útil para estudiar comportamiento sin rechazo en entornos controlados, tal como declara el autor del modelo fuente.
- Inferencia en hardware de consumo con NPU integrada: el contenedor está pensado para hosts de 32 GB de RAM, lo que permite desplegar un MoE de 35B en un portátil o mini-PC con Ryzen AI.
- Evaluación comparativa de backends NPU frente a GPU: el autor incluye un perfil de benchmark reproducible que permite medir prefill, generación y TTFT en ambos entornos.
- Servicio local vía API compatible con OpenAI: OFLM expone un endpoint `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

El autor publica una comparativa secuencial NPU2 frente a GPU Q2_K (llama.cpp/ROCm, LlamaStash 0.11.0), con temperatura 0, thinking desactivado y 128 tokens generados. No son benchmarks académicos (MMLU, HumanEval, GSM8K), sino pruebas de aceptación locales.

| Perfil de texto | NPU2 | GPU Q2_K |
|---|---:|---:|
| Prefill, mediana de 3 | 158,03 tok/s | 147,02 tok/s |
| Generación, mediana de 3 | 14,28 tok/s | 25,83 tok/s |
| End-to-end, mediana de 3 | 16,892 s | 13,400 s |
| TTFT cliente, stream separado n=1 | 7,618 s | 8,449 s |

| Casos congelados | NPU2 | GPU Q2_K |
|---|---:|---:|
| Texto | 8/8 | 8/8 |
| Imágenes | 3/4 | 3/4 |
| Tool calls | 2/2 | 0/2 |

Umbrales de aceptación NPU: texto 7/8, imágenes 3/4, tools 2/2; todos superados. En la prueba OCR sintética, la salida esperada era `NPU2`; NPU devolvió `NFU2` y GPU `M4U2`. Los fallos de tool calling en GPU devolvieron contenido ordinario sin `tool_calls` estructurados. El autor advierte que estos 14 casos no establecen equivalencia amplia de calidad ni aíslan la cuantización de las diferencias de runtime.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: pesos totales de 24,244 GB (22,58 GiB) antes de buffers de runtime. En el host de prueba de 32 GB, el pico del cgroup de NPU fue de 25,42 GB, con 1,59 GB de swap en la instantánea final.
- Acelerador: NPU AMD XDNA2 obligatoria (probado en Ryzen AI 7 350 / Radeon 860M / Krackan1 XDNA2). Requiere driver/XRT funcional y kernels Qwen3.6-MoE de OFLM con verificación de hash (`sha256:32e980528551df6ae76741cce159c2e79a7a7daa6b0d01d78f665a1164b9f780`).
- GPU: no aplica a este contenedor; la comparativa GPU usó el GGUF Q2_K de origen con llama.cpp/ROCm y un buffer de modelo de 12.170,54 MiB, con 41/41 capas offloaded.
- Cabe en hardware de consumo: sí, en equipos con NPU XDNA2 y al menos 32 GB de RAM; conviene dejar margen para el sistema operativo.
- Despliegue: exclusivamente mediante OFLM 0.1.0 con `OPEN_KERNELS_FORCE_Q4_1=1` y `OFLM_QWEN36_ENGINE=open`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: prefill 158,03 tok/s, generación 14,28 tok/s, TTFT 7,618 s en el perfil fijo probado; los logs mostraron fallos de caché en NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Nex N2.5 mini Uncensored NPU2 (este) | 35B totales / 3,5B activos | 4.096 configurado; máximo no establecido | Apache 2.0 | Q4NX para NPU XDNA2 vía OFLM |
| Nex-N2.5-mini-Uncensored-GGUF (origen) | 35B totales / 3,5B activos | no disponible | Apache 2.0 | GGUF, ejecutable en llama.cpp/Ollama |
| Nex-N2.5-mini (nex-agi) | 35B totales / 3,5B activos | no disponible | Apache 2.0 | Pesos originales del linaje |

No se dispone de datos de benchmarks estandarizados que permitan comparar rendimiento de calidad entre estas variantes; la única comparación publicada es la de throughput y aceptación local descrita arriba. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Conversión con pérdida: no es un reentrenamiento y no añade capacidades; la calidad puede degradarse respecto al modelo fuente.
- Precisión OCR limitada: en la prueba sintética el modelo devolvió `NFU2` en lugar de `NPU2`, lo que sugiere errores en texto corto o caracteres aislados.
- Calidad con thinking activado no probada: la aceptación local se hizo con thinking desactivado.
- Contexto máximo no establecido: solo se validaron 4.096 tokens; no hay garantía más allá de esa ventana.
- Sin audio: los 250 IDs finales de audio/PAD no están implementados en el runtime.
- Dependencia fuerte de hardware y software: requiere NPU AMD XDNA2, driver/XRT operativo, OFLM 0.1.0 y kernels con hash concreto; no es portable a otros backends.
- Consumo de memoria ajustado: pico de 25,42 GB y swap en un host de 32 GB; en equipos con menos RAM puede no ser viable.
- Modelo abliterado ("uncensored"): el autor del modelo fuente declara uso previsto para investigación controlada; no se revalidan las afirmaciones sobre comportamiento de rechazo ni los benchmarks upstream.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los créditos y avisos de Nex-AGI y del modelo fuente.
- La descarga e instalación pública desde cero no fue verificada por el autor (waived); las pruebas se hicieron en local.
- Los 14 casos de aceptación no demuestran equivalencia amplia de calidad ni aíslan el efecto de la cuantización frente al runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acidkill/Nex-N2.5-mini-Uncensored-NPU2
- Modelo base GGUF: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored-GGUF
- Modelo fuente del linaje: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored
- Modelo original: https://huggingface.co/nex-agi/Nex-N2.5-mini
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
