# lwa111/Qwen4-35B-A3B-Unbound-loom

## Resumen

Qwen4-35B-A3B-Unbound-loom es un paquete de despliegue para AMD Strix Halo del fine-tune Qwen4-35B-A3B-Unbound de nokeepai, que sigue manteniendo el modelo base Qwen4-35B-A3B. El modelo es un Mixture of Experts multimodal (texto e imagen) con 35.500 millones de parámetros totales y 3.000 millones activos por token, lo que permite inferencia local con bajos requisitos de VRAM en hardware unificado. El paquete lo publica el usuario lwa111 en Hugging Face (382 descargas, 1 like, creado el 20-12-2026).

El modelo resuelve el despliegue de un MoE multimodal con 1.048.576 tokens de contexto nativo en un solo equipo AMD Strix Halo, mediante el runtime Loom/Lemonade, decodificación especulativa con una cabeza MTP externa Q8_0 y un proyector de visión BF16. No incluye los pesos en el repositorio: el `model.json` apunta al repositorio original GGUF de nokeepai, y este paquete solo aporta configuración, tokenizer, programas y lockfile. Es relevante ahora porque es un caso atípico de despliegue de un MoE multimodal en hardware AMD consumer y porque el fine-tune "Unbound" responde a instrucciones dañinas sin rechazos por capas, lo que obliga a moderación externa.

Licencia Apache-2.0. El uso de razonamiento en modo think está activado por defecto y es conmutable por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, texto e imagen; se desconoce la arquitectura interna exacta (transformer, híbrida) |
| Parametros totales | 35B (denominación Qwen4-35B-A3B; ~35,5 GSh de pesos en Q4_K_M-Paired) |
| Parametros activos | 3B (A3B, por nombre) |
| Longitud de contexto | 1.048.576 tokens nativos; preset de Lemonade a 262.144 tokens, máximo 4.096 tokens de salida |
| Tipos de cuantizacion | Q4_K_M-Paired (pesos, 2 shards GGUF), Q8_0 (cabeza MTP), BF16 (proyector de visión); el baseline usa una cabeza MTP Q4_0 embebida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards) en el repositorio nokeepai/Qwen4-35B-A3B-Unbound-GGUF, revisión b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a; este repo contiene model.json, model.json.lock, tokenizer, llm_config.json, info.json (esquema loom-card/3) y programas |

## Arquitectura y entrenamiento

Es un Mixture of Experts de 35B totales con 3B activos por token, según la nomenclatura A3B, con soporte multimodal de texto e imagen mediante un proyector de visión BF16 (`mmproj-BF16.gguf`). La model card no describe la arquitectura interna (tipo de atención, número de capas, configuración de expertos ni innovaciones como atención lineal). El paquete Loom añade una cabeza MTP (multi-token prediction) externa en Q8_0 con profundidad de borrador 3 usada para decodificación especulativa; la alternativa embebida es una cabeza Q4_0. La visión ejecuta su atención en los matrix cores de la GPU y procesa directamente imágenes de hasta ~4 megapíxeles, escalando por encima de ese límite.

La model card no aporta datos de entrenamiento: no indica tokens, composición del dataset, ni si hubo RLHF o DPO en el modelo base o en el fine-tune Unbound. El rasgo técnico relevante es que el modelo admite un bloque de razonamiento conmutable en la plantilla de chat, con niveles `low`, `high` y `xhigh` (por defecto `high`) y desactivación mediante `enable_thinking: false`, `thinking: false` o `reasoning_effort: "none"`. El repositorio no copia los pesos: `model.json` referencia los cuatro archivos GGUF del repo original.

## Capacidades

- Generación de texto en formato chat por API compatible con OpenAI.
- Entrada de imagen junto a texto: trifecta de visión con proyector BF16; acepta content arrays con partes `text` e `image_url`.
- Razonamiento con etiquetas think activadas por defecto, devolviendo el razonamiento en `reasoning_content` y la respuesta final en `content`; conmutable por petición con `enable_thinking`, `thinking` o `reasoning_effort`.
- Niveles de esfuerzo de razonamiento `low`, `high` y `xhigh` (el valor por defecto es `high`); otros nombres pueden ser ignorados en silencio por la plantilla.
- Soporte de tools/function calling declarado para OpenCode (`capabilities.tools: true`).
- Capacidad de razonamiento multi-paso mediante el bloque de think y la ventana de hasta 262.144 tokens del preset.
- Decodificación especulativa con cabeza MTP externa Q8_0 (profundidad 3) para aumentar el throughput.
- Capacidades multilingües: no disponibles (la card no lista idiomas).

## Casos de uso

- Asistente local de consulta con imágenes: fotos de hasta ~4 Mpíxeles y conversación en un Strix Halo; el modelo responde a una imagen pequeña en 1-2 s en caliente, y una imagen de 2432×1536 con 3686 tokens de prompt en unos 13 s.
- Atención al cliente sobre documentación extensa: con hasta 262.144 tokens de contexto en el preset y 1.048.576 nativos, se puede cargar un corpus de manuales o contratos y hacer preguntas multi-turno sin fragmentar (siempre con moderación externa por el comportamiento Unbound).
- Automatización de agentes y herramientas: el soporte de tools y el razonamiento multi-paso permiten integrar el modelo en OpenCode o pipelines propios vía API local Lemonade en el puerto 13305.
- Análisis de capturas y diagramas técnicos: para QA sobre diagramas de arquitectura, tablas de especificaciones o logotipos, siempre que la imagen se mantenga por debajo de los ~4 Mpíxeles efectivos.
- Generación de código asistida con razonamiento: desactivando think (`enable_thinking: false`) se reduce latencia y tokens de salida para autocompletado o scripts simples; con `reasoning_effort: high` se obtiene trazabilidad del razonamiento en `reasoning_content`.
- Prototipado de investigación sobre MoE multimodal en hardware AMD sin NVIDIA: cuantización Q4_K_M de 35,5 GSh en memoria unificada de Strix Halo, desplegable con Lemonade o el formato GGUF en llama.cpp.
- Evaluación de decodificación especulativa: comparar throughput con y sin MTP (78,9 tok/s frente a ~52 tok/s) como banco de pruebas para pipelines de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo ofrece mediciones de inferencia local en Strix Halo (bryn, revisión b2ee9424, MTP activado):

| Metrica | Valor medido |
|---|---|
| Decode de texto, MTP Q8_0, draft_depth=3 (4 ejecuciones, 800 tokens, prompt fijo) | 78,9 tok/s (78,9 / 78,8 / 78,9 / 78,9) |
| Decode de texto, MTP Q8_0, draft_depth=2 | 76,5 tok/s (76,2 / 76,7 / 76,7 / 76,3) |
| Decode de texto, MTP Q4_0 embebida, draft_depth=2 (baseline) | 76,5 tok/s (76,3 / 76,2 / 76,9 / 76,6) |
| Sin MTP (draft_depth=0) | ~52 tok/s |
| Prefill de prompt (2k-8k tokens) | ~2.900-3.050 tok/s |
| Vision grande 2432×1536 con salida "Red" | ~13 s en caliente, 3686 tokens de prompt |

La MTP aporta aproximadamente un +35 % de throughput de decode respecto al baseline sin MTP, sin regresión de calidad visible según el autor.

| Petición | `reasoning_content` | `content` |
|---|---|---|
| Por defecto (= `high`) | 91 caracteres | `2 + 2 = 4` |
| `reasoning_effort: "low"` | 53 caracteres | `4` |
| `reasoning_effort: "xhigh"` | 110 caracteres | `2 + 2 = 4` |
| `enable_thinking: false` / `thinking: false` | 0 | `4` |
| `reasoning_effort: "none"` | 0 | `4` |
| `chat_template_kwargs: {"enable_thinking": false}` | 0 | `4` |

(Medido el 2026-12-28 con el prompt "2+2 ?" y `max_tokens: 2000`.)

## Requisitos de hardware

- ~35,5 GB de memoria para los pesos Q4_K_M-Paired en 2 shards, más los archivos auxiliares (proyector BF16, cabeza MTP Q8_0). En memoria unificada de Strix Halo caben, aunque el margen real depende del sistema operativo y de la memoria reservada para GPU.
- Equipo objetivo: AMD Strix Halo con runtime Loom/Lemonade. No hay datos de despliegue en GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- En consumer GPU NVIDIA no es viable en una sola tarjeta de 24 GB con Q4_K_M (35,5 GB); no disponible información de cuantizaciones menores.
- Opciones de despliegue: Lemonade (`lemonade register ... --recipe loom --checkpoint lwa111/Qwen4-35B-A3B-Unbound-loom --source huggingface`, luego `lemonade pull` y `lemonade load`), con API compatible con OpenAI en `http://127.0.0.1:13305`. Compatible con llama.cpp en el formato GGUF original; vLLM, Ollama y TGI no han sido documentados para este paquete.
- Latencia y throughput en Strix Halo: 78,9 tok/s de decode con MTP draft_depth=3, ~52 tok/s sin MTP, prefill de ~2.900-3.050 tok/s (2k-8k tokens), imagen pequeña en 1-2 s y visión 2432×1536 en ~13 s.
- Si los archivos de pesos ya están en la caché de Hugging Face, Lemonade los reutiliza y no se repiten los ~35 GB de descarga.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables con datos de specs y rendimiento. Se incluyen únicamente las variantes hermanas del mismo linaje, con los datos disponibles:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-loom | 35B MoE (3B activos) | 1.048.576 nativos; preset 262.144 | 78,9 tok/s decode en Strix Halo (MTP depth=3) | apache-2.0 | Publicado en Hugging Face (382 descargas) |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 35B MoE (3B activos) | no disponible | no disponible | no disponible | Repositorio de pesos referenciado (revisión b2ee9424) |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B MoE (3B activos) | no disponible | no disponible | no disponible | Modelo base del fine-tune |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: según el aviso del autor, Qwen4-35B-A3B-Unbound responde a prompts sensibles o dañinos sin rechazos por capas. Obligatorio aplicar moderación y aprobaciones independientes antes de exponerlo a usuarios finales o conectarlo a herramientas.
- Riesgo de alucinación: no hay datos de benchmarks de fiabilidad; el comportamiento de razonamiento con etiquetas think está activado por defecto y consume latencia y tokens, por lo que conviene desactivarlo en prompts simples.
- El paquete Loom no contiene los pesos: depende por completo de la disponibilidad continuada del repositorio nokeepai/Qwen4-35B-A3B-Unbound-GGUF en la revisión b2ee9424.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- `info.json` sigue el esquema `loom-card/3`, que no tiene campo de razonamiento; el comportamiento se define en `llm_config.json` y el cliente debe configurarlo. Los nombres de `reasoning_effort` no listados pueden ignorarse en silencio.
- En OpenCode hay que declarar explícitamente `capabilities.input: ["text", "image"]` para que las imágenes pasen, aunque el modelo las acepte.
- Máximo de 4.096 tokens de salida en el preset; imágenes por encima de ~4 Mpíxeles se reescalan y pierden detalle.
- Licencia Apache-2.0 para el paquete; no se documentan restricciones adicionales del fine-tune Unbound ni del modelo base Qwen4.
- Los datos de rendimiento provienen de un único equipo Strix Halo y no son extrapolables a otras configuraciones.

## Enlaces

- Repositorio Loom: https://huggingface.co/lwa111/Qwen4-35B-A3B-Unbound-loom
- Repositorio GGUF de pesos: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revisión de pesos referenciada: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a
