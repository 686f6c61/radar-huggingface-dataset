# johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom

## Resumen

`nokeepai-Inkling-2-Mini-Unbound-vision-loom` es un paquete de inferencia multimodal publicado por el usuario `johnlockejrr` para el runtime Loom (versión 0.3.0), orientado a GPUs AMD Strix Halo (APUs con memoria unificada). No es un modelo entrenado desde cero: es una adaptación del modelo base `nokeepai/Inkling-2-Mini-Unbound`, cuantizado a UD-Q4_K_XL y empaquetado junto con el proyector visual `mmproj-F16.gguf` para habilitar entrada de imágenes en el servidor `loom-serve`.

El paquete añade capacidad de visión sobre los pesos de texto del modelo base mediante la ruta `inkling2v`, que emplea un ViT con tokens CLS, alineación por padding y un merge de parches 2×2 que replica el `build_patch_merge_permute` de llama.cpp, más un proyector GELU-ERF. El chat usa bloques `<|content_image|>` por parte y admite inyección de esfuerzo de razonamiento (`reasoning_effort`).

Su relevancia es acotada pero concreta: ofrece una vía práctica de ejecutar un modelo multimodal cuantizado en hardware AMD con memoria unificada, con decodificación especulativa (drafter dflash) y un servidor compatible con la API de chat de OpenAI. El repositorio tiene 824 descargas y 1 like, y el tamaño declarado del repo es 0.0 GB (los pesos se descargan mediante `loom-fetch` desde el repositorio GGUF de origen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT con CLS + proyector GELU-ERF sobre modelo de texto; arquitectura interna del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); proyector visual en F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos de texto + `mmproj-F16.gguf`) dentro de un paquete Loom (`model.json`) |

## Arquitectura y entrenamiento

La ficha corresponde a un paquete de despliegue, no a un entrenamiento nuevo. Los pesos de texto provienen de `nokeepai/Inkling-2-Mini-Unbound`, cuantizados a UD-Q4_K_XL en el repositorio GGUF del mismo autor (`johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF`), que también aporta el drafter para decodificación especulativa. El componente visual es un ViT con token CLS, alineación por padding y merge de parches 2×2 en orden exterior que reproduce la permutación de merge de parches de llama.cpp; el proyector entre el encoder visual y el modelo de lenguaje usa activación GELU-ERF.

El empaquetado Loom define el grafo de inferencia y el servidor: `loom-serve` expone `/v1/chat/completions` con partes `image_url` al estilo de OpenAI, procesa las imágenes como bloques `<|content_image|>` por parte del mensaje y permite inyectar esfuerzo de razonamiento mediante `chat_template_kwargs.reasoning_effort`. La decodificación especulativa se apoya en el drafter dflash incluido en el paquete. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con la API de OpenAI.
- Comprensión de imágenes: entrada multimodal mediante partes `image_url` en la petición de chat.
- Razonamiento configurable: inyección de esfuerzo de razonamiento (`reasoning_effort`), con recomendación de usar `"none"` para respuestas cortas.
- Decodificación especulativa con drafter dflash para acelerar la generación.
- Ejecución en memoria unificada de AMD Strix Halo mediante el backend `amdgpu://` de hrx-loom.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente local con entrada de imágenes en un PC con APU Strix Halo: el paquete se sirve con `loom-serve` y permite enviar capturas o fotos junto a preguntas de texto mediante `image_url`, sin depender de la nube.
- Descripción y extracción de información de capturas de pantalla: útil para resumir interfaces, leer texto en imágenes o documentar errores visuales en un flujo de desarrollo local.
- Chat multimodal de bajo consumo en memoria unificada: al usar cuantización UD-Q4_K_XL y decodificación especulativa, encaja en equipos con memoria compartida entre CPU y GPU donde no cabe un modelo multimodal de mayor tamaño.
- Prototipado de aplicaciones con API compatible con OpenAI: permite sustituir un endpoint remoto por `loom-serve` en pruebas de integración de clientes que ya envían partes `image_url`.
- Evaluación de pipelines de visión sobre hardware AMD: sirve como banco de pruebas para comparar la ruta `inkling2v` frente a implementaciones de llama.cpp con el mismo modelo base.
- Respuestas rápidas con razonamiento desactivado: con `reasoning_effort: "none"` se obtienen contestaciones breves para tareas de clasificación o etiquetado visual sencillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está pensado para memoria unificada de AMD Strix Halo y usa cuantización UD-Q4_K_XL para reducir huella.
- GPU recomendadas: APUs AMD Strix Halo (backend `amdgpu://` de hrx-loom 0.3.0). No se indican GPU NVIDIA ni otras.
- Cabe en GPU de consumo: sí, en el sentido de que el destino declarado es una APU con memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `hrx-loom` (instalación con `pipx install "hrx-loom[hf]>=0.3.0"`), descarga con `loom-fetch huggingface:johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom` y servicio con `loom-serve --model=./model.json --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; el autor recomienda ejecutar un solo servidor ligado a GPU en Strix Halo para evitar contención.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokeepai-Inkling-2-Mini-Unbound-vision-loom | no disponible | no disponible | sí (mmproj-F16) | apache-2.0 | paquete Loom para AMD Strix Halo |
| nokeepai-Inkling-2-Mini-Unbound-GGUF (modelo base) | no disponible | no disponible | no (solo texto) | no disponible | GGUF, cuantización UD-Q4_K_XL |
| Alternativas multimodales GGUF de la misma categoría | no disponible | no disponible | sí | variable | no disponible |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con otros modelos multimodales.

## Limitaciones y advertencias

- Es un paquete de despliegue y cuantización, no un modelo nuevo: hereda las limitaciones del modelo base `nokeepai/Inkling-2-Mini-Unbound`, cuyas características no se detallan en la información disponible.
- Dependencia estricta de hrx-loom 0.3.0 y del backend `amdgpu://`: no es portable a otros runtimes sin conversión.
- Restricción operativa en Strix Halo: el autor indica servir solo un servidor ligado a GPU a la vez.
- La cuantización UD-Q4_K_XL introduce pérdida de precisión respecto a los pesos originales; no hay mediciones publicadas de esa degradación.
- Sin datos de idiomas, sesgos, riesgo de alucinación ni benchmarks: no se puede evaluar su comportamiento en producción más allá de lo declarado.
- Licencia Apache 2.0 en el paquete; la licencia del modelo base no se indica en la información proporcionada, por lo que conviene verificarla antes de uso comercial.
- El repositorio declara `inference: false` y tamaño 0.0 GB: los pesos se obtienen vía `loom-fetch` desde el repositorio GGUF de origen, no del propio repo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom
- Repositorio GGUF base: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF
- Modelo original: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
