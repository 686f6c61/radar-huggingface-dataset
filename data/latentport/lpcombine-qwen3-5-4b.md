# latentport/LPCombine-Qwen3.5-4B

## Resumen

LPCombine-Qwen3.5-4B es un artefacto de combinación de estados publicado por LatentPort (autor: Simon P. Villani) sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo entrenado desde cero ni un fine-tune clásico: su propósito es permitir la fusión de dos contextos capturados de forma independiente en un único estado reanudable, anexando el contexto derecho a la caché KV del contexto izquierdo y respetando el orden de concatenación.

La pieza publicada consiste en un readout en FP32 almacenado en `model.safetensors`, ajustado sobre 18.432 tokens sintéticos con el modelo base congelado en cuantización NF4. El repo ocupa 0.0 GB y el número de parámetros reportado por los metadatos del Hub es 5.245.440, muy por debajo de los ~4B del modelo base, lo que confirma que los pesos del checkpoint base no se incluyen en este repositorio.

Su relevancia práctica es de gestión de contexto en inferencia: permite capturar dos contextos por separado (por ejemplo, una ficha de usuario y un documento de referencia) y combinarlos sin volver a prefillar la secuencia completa, con soporte declarado para backends BF16, NF4 y GGUF a través de la librería LatentPort 0.4.11 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible como modelo autónomo; artefacto de combinación de estados sobre Qwen/Qwen3.5-4B (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | 5.245.440 según metadatos del Hub (corresponden al readout FP32, no al modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, NF4 y GGUF (compatibilidad declarada con los tres backends) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos del modelo base sujetos a sus términos upstream) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura de red neuronal propia: opera sobre el modelo base Qwen/Qwen3.5-4B (revisión fijada en `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y sobre su caché KV. La operación `combine` anexa el contexto derecho a la caché izquierda en ese orden, produciendo un estado reanudable. LatentPort 0.4.11 introduce el almacenamiento de activaciones de embeddings de entrada en los snapshots nuevos, de modo que el modo `cache` (cache-only) empareja esas activaciones con la tabla de embeddings del modelo activo y reproduce el contexto derecho recuperado.

El único componente entrenado en este repositorio es un readout en FP32 ajustado sobre 18.432 tokens sintéticos con el modelo fijado en NF4. No se documenta entrenamiento con RLHF, DPO ni SFT sobre el modelo base. La validación publicada se centra en la fidelidad del estado combinado: en las pruebas de cache-only (con los metadatos de token y texto del snapshot derecho eliminados antes de combinar), el siguiente token greedy coincidió con el de un append nativo en 4 de 4 ensayos en BF16, NF4 y GGUF, y los snapshots superaron guardado y carga. En un split separado de prompts de HumanEval y GSM8K repartidos entre los dos estados, NF4 y GGUF coincidieron en 4 de 4 completions greedy nativas, con puntuación de tarea 1/4 tanto para `combine()` como para el prefill nativo de control.

## Capacidades

- Combinación de dos contextos capturados por separado en un único estado reanudable, con anexado del contexto derecho al izquierdo.
- Recuperación de tokens del contexto derecho en modo cache-only mediante emparejamiento de activaciones de embedding frente a la tabla de embeddings del modelo activo.
- Reproducción de tokens retenidos cuando se captura el estado derecho con `model.live()` y `retain_replay=True`.
- Persistencia de estados: guardado y carga de snapshots, con CLI `latentport combine LEFT RIGHT OUTPUT --method cache`.
- Compatibilidad con backends BF16, NF4 y GGUF (este último mediante runtime nativo de LatentPort y `model_path` local).
- Instalación directa del resultado en la sesión en curso mediante `session.combine(right)`.
- No se documentan capacidades de generación, razonamiento, código, visión o tool calling propias: son las heredadas de Qwen3.5-4B y no se detallan en la información disponible.

## Casos de uso

- Gestión de memoria en agentes multi-sesión: capturar por separado el estado de una conversación previa y el de un documento de referencia y combinarlos antes de responder, evitando re-prefillar ambos contextos completos en cada turno.
- Sistemas RAG con caché persistente: precalcular el estado de cada fragmento documental recuperado y combinar solo los fragmentos relevantes en tiempo de consulta, reduciendo el coste de prefill proporcional al número de documentos.
- Escenarios con roles separados: capturar el contexto de usuario en una sesión y el de una herramienta o tarea en otra, y fusionarlos para una consulta puntual sin contaminar las cachés originales.
- Evaluación reproducible de prompts: repartir un prompt (por ejemplo, un problema de código o de matemáticas) entre dos estados y combinar, permitiendo comparar la fidelidad de la fusión frente a un prefill de control en un solo paso.
- Aislamiento de datos sensibles: mantener los contextos dañoso y específicos en snapshots independientes y combinar solo cuando la política lo permita, con la opción cache-only de eliminar los metadatos de token y texto del snapshot derecho.
- Despliegue en entornos con VRAM limitada: usar el backend NF4 o GGUF para mantener estados combinables en GPUs de consumo, dado que los tres backends están validados para retención de tokens y cache-only.
- Reanudación de tareas largas en pipelines por lotes: guardar snapshots intermedios y reanudar con contextos añadidos sin recalcular la parte izquierda del historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación publicada mide fidelidad de la combinación de estados, no calidad del modelo:

| Prueba | BF16 | NF4 | GGUF |
|---|---|---|---|
| Siguiente token greedy idéntico a append nativo | 4/4 | 4/4 | 4/4 |
| Guardado y carga de snapshot | Superado | Superado | Superado |
| Completions greedy nativas coincidentes (split HumanEval/GSM8K) | No disponible | 4/4 | 4/4 |
| Puntuación de tarea con `combine()` | No disponible | 1/4 | 1/4 |
| Puntuación de tarea con prefill nativo (control) | No disponible | 1/4 | 1/4 |

## Requisitos de hardware

- El repositorio no contiene los pesos del modelo base (0.0 GB), por lo que la VRAM depende de Qwen3.5-4B y del backend elegido.
- Inferencia en BF16: requiere cargar el modelo base en BF16; la VRAM concreta no está disponible en la información proporcionada.
- Inferencia en NF4: cuantización de 4 bits del modelo base; el ajuste de VRAM exacto no está disponible, pero NF4 está validado por el autor.
- Inferencia en GGUF: validada con el archivo `Qwen3.5-4B-Q4_K_M.gguf` de lmstudio-community y el runtime nativo de LatentPort, mediante `model_path` local.
- GPUs recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el autor validó los tres backends en pruebas con GPU, sin especificar modelo de tarjeta.
- Opciones de despliegue: LatentPort (`pip install "latentport[nf4]>=0.4.11"`, con extras `bf16`, `nf4` y `gguf`) y CLI `latentport combine`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se documentan recuentos de tokens por ensayo en `runtime-validation.json`, pero no cifras de latencia.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible: LPCombine-Qwen3.5-4B no es un modelo de lenguaje completo, sino un artefacto de combinación de estados acoplado a Qwen3.5-4B. Como referencia del modelo base sí aparece Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y el GGUF de lmstudio-community.

| Aspecto | LPCombine-Qwen3.5-4B | Qwen/Qwen3.5-4B | Qwen3.5-4B-GGUF Q4_K_M (lmstudio-community) |
|---|---|---|---|
| Tipo | Artefacto de combinación de estados | Modelo base | Cuantización GGUF del base |
| Contenido del repo | Readout FP32 (~5,2M parámetros) | Pesos del modelo | Pesos cuantizados Q4_K_M |
| Licencia | Apache-2.0 | Sujeta a términos upstream (no disponible aquí) | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Backend validado | LatentPort 0.4.11+, BF16/NF4/GGUF | No disponible | LatentPort runtime nativo |

## Limitaciones y advertencias

- La operación reproduce el contexto derecho: cada activación almacenada debe mapear a un token único en el checkpoint activo.
- Los snapshots antiguos carecen de caché de embeddings; es necesario recapturarlos para usar el modo cache-only.
- Requiere LatentPort 0.4.11 o superior y que ambos estados de entrada compartan modelo, pesos, tokenizador, backend y política de posiciones.
- Cualquier separador deseado entre contextos debe insertarse antes de la captura; la combine no lo añade.
- Los pesos del modelo base no están incluidos en el repositorio: hay que resolverlos por separado y cumplir sus términos de licencia upstream, distintos de la licencia Apache-2.0 del artefacto.
- En el split de HumanEval/GSM8K la puntuación de tarea fue 1/4 tanto con `combine()` como con el prefill nativo de control; no hay evidencia publicada de mejora de calidad, solo de fidelidad de estado.
- No hay datos publicados sobre sesgos, idiomas soportados, riesgo de alucinación ni comportamiento fuera de las pruebas descritas; cualquier riesgo del modelo base aplica sin medir en esta ficha.
- El readout se ajustó con el modelo congelado en NF4; no se documenta comportamiento equivalente en configuraciones no probadas.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- GGUF usado en pruebas: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF/blob/f9f88ac3e234be915e23811a6d28ea287bdb927e/Qwen3.5-4B-Q4_K_M.gguf
- Web de LatentPort: https://latentport.com
- Repositorio fuente: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- LinkedIn del autor: https://au.linkedin.com/in/simon-villani
- Validación cache-only (referenciada en la model card): `cache-only-validation.json`
- Validación de runtime (referenciada en la model card): `runtime-validation.json`
- Contacto: simon@latentport.com
