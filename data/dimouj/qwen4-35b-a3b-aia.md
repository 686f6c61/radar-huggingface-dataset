# dimouj/qwen4-35b-a3b-aia

## Resumen

Qwen4-35B-A3B · AIA es un modelo multimodal de tipo MoE (mixture of experts) derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario dimouj. Se trata de un merge de pesos: se ha fusionado la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 dentro de los pesos del modelo base, modificando únicamente el tensor `lm_head.weight` del fichero `model-00032-of-00033.safetensors`. El resto de ficheros son los originales del modelo Qwen4-35B-A3B-FP8.

El objetivo del merge es corregir el comportamiento multilingüe del modelo base, con especial atención al griego (etiqueta `greek` y código de idioma `el`). El modelo conserva las capacidades originales de Qwen4-35B-A3B: arquitectura MoE con 35B de parámetros totales y aproximadamente 3B activos, contexto de 32 768 tokens en la configuración de despliegue recomendada, soporte de tool calling y entrada image-text-to-text.

Es relevante ahora porque permite desplegar un modelo multimodal y multilingüe (griego e inglés) con licencia Apache-2.0 y pesos FP8 sin necesidad de cargar un adaptador LoRA adicional en el servidor de inferencia (`--enable-lora` no es necesario). El repositorio ocupa 60,2 GB y los metadatos del Hub indican 56 823 261 843 parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 |
| Parámetros totales | 56 823 261 843 (metadatos del Hub); 35B nominales según el nombre del modelo |
| Parámetros activos | aproximadamente 3B (según la nomenclatura A3B del nombre) |
| Longitud de contexto | 32 768 tokens (configuración recomendada en la model card) |
| Tipos de cuantización | FP8 (pesos); KV cache nvfp4 en la configuración recomendada |
| Idiomas soportados | griego (el), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, `model-00001-of-00033` a `model-00033-of-00033`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B de parámetros totales y aproximadamente 3B activos por token. Los pesos están en FP8 y provienen directamente de Qwen/Qwen4-35B-A3B-FP8. Sobre esa base se ha aplicado un merge de la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2, que afecta exclusivamente a `lm_head.weight`. No se ha realizado un reentrenamiento completo ni se han modificado los tensores del cuerpo del modelo.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se menciona soporte de decodificación especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens` igual a 3 y `index_share_for_mtp_iteration` activado, así como un parser de razonamiento (`--reasoning-parser qwen4`) y un parser de tool calling (`--tool-call-parser qwen4`) específicos para la familia Qwen4.

## Capacidades

- Generación de texto y razonamiento en griego e inglés, con el ajuste multilingüe aplicado en la capa de salida (`lm_head`).
- Entrada multimodal image-text-to-text: acepta imágenes junto con texto según el pipeline declarado en el Hub.
- Tool calling y function calling nativo, con parser dedicado (`qwen4`) y auto-selección de herramientas (`--enable-auto-tool-choice`).
- Razonamiento multi-paso con modo de razonamiento configurable mediante el parámetro `reasoning_effort` (la model card recomienda enviar `"reasoning_effort": "low"` en cada petición).
- Decodificación especulativa con MTP para reducir latencia en inferencia.
- Soporte de prefix caching para reutilizar prefijos de contexto en conversaciones multi-turno.
- Capacidades de agente y uso de herramientas en pipelines multi-paso.

## Casos de uso

- Atención al cliente en griego: el merge corrige el comportamiento multilingüe del `lm_head`, lo que permite gestionar conversaciones multi-turno en griego con 32 768 tokens de contexto y prefix caching para reutilizar el historial entre turnos.
- Asistentes con acceso a herramientas en producción: el soporte nativo de tool calling con parser `qwen4` y auto-selección de herramientas permite integrar el modelo en agentes que consultan APIs, bases de datos o servicios internos sin capas intermedias de parsing manual.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios o diagramas y combinarla con texto en inglés o griego para tareas de extracción estructurada.
- Generación de código y asistencia técnica en inglés: el modelo conserva las capacidades del Qwen4-35B-A3B base, adecuadas para autocompletado, revisión y generación de código en pipelines de CI/CD con tool calling.
- Traducción y localización griego-inglés: el ajuste multilingüe en la capa de salida mejora la coherencia en ambos idiomas, útil para localización de contenido o soporte bilingüe.
- Despliegue en clúster con vLLM: la configuración recomendada (tensor-parallel-size 1, KV cache nvfp4, decodificación especulativa MTP) permite servir el modelo en una sola GPU de gran memoria con baja latencia.
- Razonamiento con esfuerzo configurable: el parámetro `reasoning_effort` permite ajustar el coste computacional por petición, útil para entornos donde se necesita equilibrar precisión y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 60 GB en disco (tamaño del repo), por lo que se requiere una GPU con al menos 80 GB de VRAM para cargar los pesos completos más la KV cache.
- GPU recomendadas: A100 80GB, H100 80GB o superiores. La configuración de la model card usa `--tensor-parallel-size 1`, lo que implica que el modelo cabe en una sola GPU de 80 GB.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM es la opción documentada en la model card, con `VLLM_USE_RUST_FRONTEND=1`, `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y decodificación especulativa MTP. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B · AIA (este modelo) | 56,8B totales / ~3B activos | 32 768 tokens | Apache-2.0 | Hugging Face (2 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B nominales / ~3B activos | no disponible | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 | LoRA sobre el base | no disponible | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es el merge de la LoRA multilingüe en `lm_head.weight`, que elimina la necesidad de cargar el adaptador por separado. Frente a la LoRA original, este modelo ofrece los pesos ya fusionados en un único repositorio de safetensors.

## Limitaciones y advertencias

- El merge solo modifica `lm_head.weight`; cualquier limitación del cuerpo del modelo Qwen4-35B-A3B-FP8 se mantiene intacta.
- Los idiomas declarados son únicamente griego e inglés; no hay garantía de comportamiento correcto en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- La model card recomienda enviar `"reasoning_effort": "low"` en cada petición; no se documenta el comportamiento con otros valores.
- El repositorio tiene solo 2 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la LoRA deben cumplir también sus respectivas condiciones (ambas Apache-2.0 según la model card).
- El despliegue requiere GPU de 80 GB o superior; no hay cuantizaciones alternativas documentadas para hardware de consumo.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimouj/qwen4-35b-a3b-aia
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
