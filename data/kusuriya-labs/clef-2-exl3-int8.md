# kusuriya-labs/Clef-2-EXL3-INT8

## Resumen

Clef-2-EXL3-INT8 es una cuantización en formato EXL3-INT8 (4 bits efectivos, 4.01 bpw) del modelo multimodal Cloudflare/clef-2, cuyo backbone es Qwen/Qwen4-35B-A3B. El trabajo lo publica kusuriya-labs y está pensado específicamente para su runtime propio `shelf`, no para el ecosistema estándar de Transformers, vLLM o ExLlamaV3. El modelo resuelve el problema de servir un modelo multimodal de gran tamaño en un único GPU con un presupuesto de memoria reducido, manteniendo en BF16 las partes críticas (cabeza de salida, mixer de hiperconexión y cabezas de decisión).

La particularidad principal es que no es un modelo generativo de propósito general en el sentido habitual: el paquete incluye `joint_head.safetensors`, `joint_head_config.json` y `joint_schema_model.py`, que habilitan el endpoint `POST /v1/systemone` de `shelf-server` para tareas de decisión estructurada sobre entradas multimodales o de texto (elección entre categorías, puntuación ordinal y preguntas de sí/no). El repositorio ocupa 20.5 GB e incluye solo los pesos del backbone y las cabezas; las tablas PLE (Per-Layer Embedding, n-gramas de 4) se descargan por separado desde otro repositorio del mismo autor.

La relevancia actual reside en la combinación de cuantización agresiva con preservación selectiva de precisión en capas sensibles, más un formato propietario que requiere tooling específico. Es un artefacto de despliegue para un stack concreto (ROCm, `shelf-server`), no una alternativa plug-and-play a los pesos originales de Cloudflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal, clase del backbone Qwen4-35B-A3B) |
| Parametros totales | no disponible (el conteo del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8, 4.01 bpw efectivos en el backbone; visión a 6 bpw; MTP a 4 bpw; `lm_head` en BF16; capas HC híbridas (L0–19 en F16, L20–39 en int8_w32); `embed_tokens` en int8_w32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con esquema EXL3-INT8 específico de `shelf` (`mul1 = 0x00DCD12D`, `out_scales = always`); no cargable por Transformers, vLLM ni ExLlamaV3 upstream |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 (clase `Qwen4MoeForConditionalGeneration`), con pipeline `image-text-to-text`. La cuantización emplea EXL3-INT8 con calibración empaquetada (`bundled`, 250 muestras de 2048 tokens, `sigma_reg = 0.025`) y una estrategia de precisión mixta: el backbone se comprime a 4.01 bpw con `min_attn_shared_5bit = true`, la torre de visión se mantiene a 6 bpw y el módulo MTP a 4 bpw. La cabeza de salida `lm_head.weight` (forma `[248320, 2048]`) se conserva en BF16, y el `hyper_connection_mixer` se mantiene íntegro en BF16 mediante `--hc-no-mixer` (tres tensores: `hc_norm.weight`, `input_mix_weight_down.weight`, `input_mix_weight_up.weight`).

El backbone cuantizado se reparte en tres shards que suman 20 238 160 136 bytes (18.85 GiB, 31 922 tensores EXL3). Las capas de hiperconexión usan un esquema híbrido: capas 0–19 en F16 y capas 20–39 en int8_w32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card de Cloudflare/clef-2, que no se ha proporcionado. Las tablas PLE (`ngram4`: `table_0000..0015.safetensors` más `ngram_manifest.json`, unos 9.83 GiB) son byte-idénticas a las de Qwen4-35B-A3B y se descargan aparte desde la revisión `ple-ngram4` del repositorio `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8`.

## Capacidades

- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y la torre de visión se conserva a 6 bpw.
- Decisión estructurada vía `POST /v1/systemone` con tres tipos de consulta: `choice` (selección entre categorías con criterios definidos), `score` (puntuación ordinal sobre una lista de criterios) y `noul` (pregunta binaria de sí/no).
- Clasificación y enrutamiento sobre texto libre: el ejemplo de la model card enruta un mensaje de soporte a departamento (`billing`/`technical`), urgencia (`Can wait`/`This week`/`Today`) y detección de caída de servicio.
- Razonamiento multi-paso implícito en las consultas de decisión, con instrucciones y criterios por pregunta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el endpoint `/v1/systemone` permite clasificar un mensaje en departamento y urgencia en una sola llamada, con criterios declarativos por pregunta; encaja en un triaje previo a la cola humana.
- Detección de incidentes en producción: la consulta de tipo `noul` sobre el estado de un servicio sirve para disparar alertas o escalados automáticos cuando el texto describe una caída.
- Moderación y etiquetado de contenido: la consulta `choice` con criterios cerrados permite asignar categorías auditables sin generar texto libre, lo que simplifica la trazabilidad.
- Puntuación de severidad o prioridad: la consulta `score` con una escala ordinal (`Can wait`/`This week`/`Today`) produce una señal ordenada directamente consumible por un sistema de colas.
- Clasificación de imágenes con texto asociado: al ser un modelo image-text-to-text, puede alimentar decisiones `choice`/`score` sobre capturas, documentos escaneados o imágenes con pie de foto.
- Despliegue en un único GPU con ROCm: el formato EXL3-INT8 y el backend `shelf` están orientados a servir el modelo en una sola GPU AMD, lo que lo hace adecuado para entornos on-premise con presupuesto de VRAM ajustado.
- Evaluación comparativa de cuantizaciones: sirve como referencia de hasta dónde se puede comprimir un MoE multimodal preservando capas críticas en BF16/F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone cuantizado ocupa 18.85 GiB en tres shards; sumando las tablas PLE compartidas (~9.83 GiB) y las cabezas en BF16, el espacio en disco y en memoria supera los 28 GiB antes de overhead de runtime. La VRAM exacta de inferencia no está publicada.
- GPU recomendadas: no disponibles en la información proporcionada; el stack declarado apunta a ROCm (tag `rocm`), por lo que se orienta a GPUs AMD.
- GPU de consumo: no confirmado; el tamaño del backbone (18.85 GiB) más las tablas PLE hace improbable que quepa en GPUs de consumo de 16 GB o menos, pero no hay dato oficial.
- Opciones de despliegue: exclusivamente `shelf-server` (`./build/shelf-server --model-dir "$MODEL_DIR" --port 8080`). No es cargable por Transformers, vLLM ni ExLlamaV3 upstream según la propia model card.
- Latencia y throughput: no disponibles.
- Nota operativa: es necesario descargar por separado las tablas PLE (`ngram4`) desde `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8` (revisión `ple-ngram4`) al mismo `$MODEL_DIR`, y verificar con `sha256sum -c SHA256SUMS` y `sha256sum -c SHA256SUMS.ngram4.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-EXL3-INT8 | no disponible (backbone Qwen4-35B-A3B) | no disponible | EXL3-INT8 (shelf) | Apache-2.0 | Hugging Face, requiere shelf-server |
| Cloudflare/clef-2 (original) | no disponible | no disponible | BF16 (presumible) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | safetensors estándar | no disponible | Hugging Face |
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8 | no disponible | no disponible | EXL3-INT8 (shelf) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con `shelf-server` y su herramienta `tools/quantize/validate_exl3.py`.
- Dependencia de descarga externa: sin las tablas PLE (`ngram4`, ~9.83 GiB) del repositorio hermano, el modelo no queda completo; hay que verificar los checksums SHA256 de ambos conjuntos.
- Cuantización agresiva: 4.01 bpw en el backbone implica pérdida de precisión frente al original BF16; no hay benchmarks publicados que cuantifiquen esa degradación.
- Alcance de decisión, no generación libre: el valor del paquete está en `/v1/systemone`; usarlo como modelo conversacional no es el caso de uso previsto.
- Sesgos y alucinación: no hay información sobre sesgos conocidos ni tasas de alucinación en la información proporcionada; al ser un modelo de decisión, los errores se manifiestan como clasificaciones incorrectas y conviene validar con conjuntos propios.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y el cumplimiento de las licencias del modelo original y del backbone Qwen4 deben revisarse en los repositorios de origen.
- Fecha de creación del repositorio: 2026-12-14, con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación comunitaria.
- El conteo de parámetros del repo está marcado como no verificado; no debe inferirse el tamaño total del modelo a partir del tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Clef-2-EXL3-INT8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime `shelf`: https://github.com/kusuriya-labs/shelf
- Tablas PLE compartidas: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8/tree/ple-ngram4
- Model card del original (referenciada): `SOURCE_MODEL_CARD.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
