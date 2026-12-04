# LeDissolution/Gemma-4-31B-it-Gewell_G32

## Resumen

Gemma 4 31B IT — Gewell G32 (ConvRot) es una cuantización del modelo multimodal Gemma 4 31B IT de Google, publicada por el usuario LeDissolution bajo el formato propietario Gewell. No se trata de un modelo entrenado desde cero, sino de un bundle de pesos cuantizados pensado para ejecutarse con el motor de inferencia Gewell desarrollado por el mismo autor. El paquete combina capas de atención y MLP en INT4 con escala de grupo de 32 (W4G32 con GPTQ por bloques de 256), proyecciones de clave y valor en INT8 por fila, y una torre de visión cuantizada a INT8 con rotaciones H128/H256 sin datos de calibración.

La relevancia de esta publicación es doble. Por un lado, demuestra que un modelo de 31B parámetros con capacidades de imagen-texto puede reducirse a unos 18,84 GiB en disco (16,22 GiB residentes en dispositivo tras mantener los embeddings en BF16 en RAM del host), lo que permite su despliegue en GPUs de consumo como la RTX 3090 de 24 GB. Por otro, introduce un formato de empaquetado propio (`weights.gwt` más `manifest.json` con esquema versión 7) que no es compatible con los runners habituales del ecosistema (llama.cpp, vLLM, TGI), lo que limita su uso al stack Gewell.

El modelo base, Gemma 4 31B IT, es un modelo instruido de Google con pipeline `image-text-to-text`, licencia Apache 2.0 según la model card del bundle y con un `lm_head` desatado que también se cuantiza a W4G32. La ficha que sigue documenta exclusivamente lo que la información disponible permite afirmar; los datos ausentes se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 31B IT) con torre de visión y proyector multimodal; cuantización Gewell con rotaciones H256/H128 |
| Parametros totales | 31B (modelo base); el bundle cuantizado ocupa 20.231.729.152 bytes en `weights.gwt` |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 G32 (`int4_g32_u8`) en q_proj, o_proj, gate_proj, up_proj, down_proj y lm_head; INT8 por fila (`int8_row_fp32`) en k_proj y v_proj; BF16 en embeddings, normas y escalares de capa; torre de visión INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.gwt` propietario de Gewell, `manifest.json` (schema_version 7), `tokenizer.json`, `vision.safetensors` |

## Arquitectura y entrenamiento

El bundle no incluye entrenamiento propio: es una cuantización post-entrenamiento del modelo google/gemma-4-31B-it. La arquitectura subyacente es la del Gemma 4 31B IT, un transformer multimodal con torre de visión y proyector, del que la información disponible no detalla número de capas, dimensión oculta ni composición del dataset de entrenamiento original. Lo que sí documenta la model card es el esquema de cuantización: 60 capas con q_proj, o_proj, gate_proj, up_proj y down_proj en W4G32 mediante GPTQ por bloques de 256 con escalas de grupo en uint8 y escalas de fila en FP32; 60 k_proj y 50 v_proj en INT8 por fila con escala FP32; y un `lm_head` desatado también en W4G32.

La innovación técnica destacable es el uso de rotaciones Hadamard (H256 en pesos y H128/H256 en la torre de visión) aplicadas sin datos de calibración, lo que el autor denomina "data-less rotated" y que busca reducir el error de cuantización sin necesidad de un conjunto de calibración. Además, el bundle separa la torre de visión en un `vision.safetensors` independiente de 603.492.576 bytes (575,5 MiB) y mantiene los embeddings en BF16 en RAM del host durante la ejecución, lo que explica la diferencia entre los 18,84 GiB en disco y los 16,22 GiB residentes en dispositivo. El motor Gewell soporta además un modelo asistente separado (`Gemma-4-31B-it-assistant-Gewell_W8`) con profundidad MTP de 5, lo que sugiere decodificación especulativa multi-token, aunque la información disponible no detalla su funcionamiento interno.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Gemma 4 31B IT en su variante instruida.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión INT8 y el proyector multimodal permiten entrada de imágenes junto a texto.
- Cuantización mixta que preserva las proyecciones de clave y valor en INT8 para limitar la degradación en atención.
- Ejecución en GPUs Ampere (`sm_86`, p. ej. RTX 3090) y Blackwell (`sm_120a`) según la model card.
- Soporte de decodificación especulativa mediante un modelo asistente W8 separado con `--mtp-depth 5`.
- Gestión de caché KV en FP8 local y global (`--kv-local-format fp8`, `--kv-global-format fp8`) con límite configurable en MiB.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de 31B en una RTX 3090 de 24 GB: el bundle residente en dispositivo ocupa 16,22 GiB, dejando margen para caché KV en FP8 y lote pequeño (`--max-batch 2`), lo que permite inferencia imagen-texto en hardware de consumo.
- Prototipado de asistentes visuales en estaciones de trabajo con Ampere o Blackwell: la separación entre pesos, torre de visión y modelo asistente permite ajustar el uso de VRAM según el caso.
- Evaluación de técnicas de cuantización sin calibración: las rotaciones H256/H128 "data-less" son un caso de estudio para investigadores que comparan GPTQ clásico frente a rotaciones Hadamard en modelos multimodales.
- Servicio HTTP local mediante `gewell serve-http`: la model card documenta un comando de arranque con `--model-dir`, `--vision` y `--assistant`, adecuado para entornos de laboratorio o demos internas.
- Experimentación con decodificación especulativa: el modelo asistente W8 con `--mtp-depth 5` permite medir el impacto en latencia y throughput frente a decodificación autoregresiva estándar.
- Investigación sobre caché KV cuantizada: los flags `--kv-local-format fp8` y `--kv-global-format fp8` con `--kv-cache-gpu-mib 2048` permiten estudiar el equilibrio entre contexto efectivo y memoria en GPUs de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,22 GiB residentes en dispositivo para los pesos, más caché KV en FP8 (configurable, 2048 MiB en el ejemplo de la model card) y el modelo asistente W8 si se usa decodificación especulativa.
- Espacio en disco: 41,6 GB de repositorio total; `weights.gwt` 18,84 GiB; `vision.safetensors` 575,5 MiB.
- GPU recomendadas: NVIDIA Ampere `sm_86` (RTX 3090 24 GB) y NVIDIA Blackwell `sm_120a` según la model card. Otras GPUs no están documentadas.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB según el autor; no se documenta su funcionamiento en GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente el motor Gewell (`build/gewell serve-http`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.gwt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Gewell_G32 (este) | 31B | no disponible | `.gwt` Gewell | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (base) | 31B | no disponible | safetensors | licencia Gemma 4 | Hugging Face |
| Gemma-4-31B-it-assistant-Gewell_W8 | no disponible | no disponible | safetensors (W8) | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros bundles cuantizados comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Formato propietario: los pesos en `.gwt` y el `manifest.json` con `schema_version: 7` solo son legibles por el motor Gewell; no hay conversión documentada a safetensors, GGUF ni otros formatos estándar.
- Dependencia de un ecosistema de un solo autor: el motor, el formato y el bundle proceden del mismo desarrollador, con 0 descargas y 0 likes en el momento de la consulta, lo que implica un riesgo de mantenimiento y soporte.
- Compatibilidad de hardware restringida: la model card solo menciona Ampere `sm_86` y Blackwell `sm_120a`; no se documenta funcionamiento en Ada Lovelace, Turing ni GPUs de otros fabricantes.
- Degradación por cuantización: el paso a W4G32 en la mayoría de proyecciones y del `lm_head` puede afectar a tareas sensibles a precisión; no se publican evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: inherente al modelo base Gemma 4 31B IT; no se documentan mitigaciones específicas en el bundle.
- Idiomas soportados: no disponibles en la información proporcionada, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; el límite práctico dependerá de la configuración de caché KV en FP8 y de la VRAM libre.
- Licencia: la model card declara apache-2.0 y enlaza a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables al uso comercial del modelo base antes de desplegarlo en producción.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/LeDissolution/Gemma-4-31B-it-Gewell_G32
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio del motor Gewell: https://github.com/LeDissolution/gewell
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo asistente W8: https://huggingface.co/LeDissolution/Gemma-4-31B-it-assistant-Gewell_W8
