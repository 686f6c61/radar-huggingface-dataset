# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-vision-loom

## Resumen

`orcarouter-Inkling-2-Mini-abliterated-vision-loom` es un paquete de inferencia multimodal publicado por el usuario johnlockejrr que combina los pesos de texto en GGUF (cuantización UD-Q4_K_XL) del modelo Inkling-2-Mini abliterated con un proyector de visión compartido (`mmproj-F16.gguf`). No es un modelo entrenado desde cero, sino un empaquetado orientado al runtime Loom (`hrx-loom` 0.3.0) para ejecutar el modelo con capacidad de imagen en hardware AMD Strix Halo (APUs con memoria unificada).

El paquete resuelve un problema de despliegue: ofrece una ruta de inferencia multimodal con decodificación especulativa (`dflash` + drafter) sobre un backend específico (Loom), con soporte de bloques `<|content_image|>` en el chat y una ruta de visión denominada `inkling2v` (ViT con CLS, pad-align, merge 2×2 de parches y proyector GELU-ERF). Su relevancia es acotada y práctica: permite ejecutar un modelo multimodal en local sobre Strix Halo sin depender de CUDA.

La información pública disponible es escasa: no se detallan el número de parámetros, la longitud de contexto, los idiomas ni los datos de entrenamiento. La licencia declarada es MIT y el repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos se resuelven desde el repositorio base en tiempo de descarga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + proyector GELU-ERF) según la model card; detalles de la arquitectura de texto no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-Q4_K_XL (pesos de texto); mmproj-F16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto y mmproj); empaquetado Loom (`model.json`) |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo base. La model card indica que los pesos de texto provienen de `johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF` en cuantización UD-Q4_K_XL, y que el proyector de visión es `mmproj-F16.gguf` del mismo repositorio. La ruta de imagen se denomina `inkling2v` y se describe como un ViT con token CLS, alineación por padding, fusión 2×2 de parches en orden externo compatible con `build_patch_merge_permute` de llama.cpp y proyector GELU-ERF.

El sufijo "abliterated" indica que el modelo base ha sido sometido a una técnica de ablación de direcciones de rechazo, aunque no se aportan detalles del procedimiento ni del dataset utilizado. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable del paquete es la integración de decodificación especulativa (`dflash` con un drafter del mismo repositorio base) y la inyección de `reasoning_effort` en la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (etiquetas think internas).
- Comprensión de imágenes: entrada multimodal con bloques `<|content_image|>` por parte y soporte de `image_url` en la API compatible con OpenAI.
- Decodificación especulativa con drafter (`dflash`) para reducir latencia en el backend Loom.
- Servidor HTTP compatible con `/v1/chat/completions`.
- Capacidades multilingües: no disponibles en la documentación.
- Tool calling, function calling y uso de agentes: no documentados en la información disponible.

## Casos de uso

- Asistente local con entrada de imágenes en Strix Halo: el paquete está diseñado para `hrx-loom` 0.3.0 sobre `amdgpu://`, de modo que permite consultar capturas, diagramas o documentos escaneados desde una APU AMD sin GPU dedicada.
- Análisis de capturas de pantalla en flujos de soporte técnico: el modelo acepta `image_url` por parte y puede describir o interpretar la imagen dentro de una conversación multi-turno gestionada por el servidor Loom.
- Prototipado de aplicaciones multimodales con API OpenAI-compatible: al exponer `/v1/chat/completions`, se puede integrar en clientes existentes que envían imágenes y texto sin adaptar el código cliente.
- Evaluación de cuantizaciones Q4 en memoria unificada: UD-Q4_K_XL reduce el espacio de pesos para caber en la memoria compartida de Strix Halo, útil para comparar calidad frente a otras cuantizaciones del mismo modelo base.
- Inferencia de baja latencia con decodificación especulativa: el drafter `dflash` incluido en el paquete permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en el mismo hardware.
- Despliegue de un servidor único en un equipo Strix Halo: la model card recomienda un solo servidor con acceso a GPU, lo que encaja en estaciones de trabajo locales dedicadas a experimentación con modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de una cuantización UD-Q4_K_XL con proyector F16, el consumo depende del tamaño del modelo base, que no se documenta.
- GPU recomendadas: AMD Strix Halo (memoria unificada) es el objetivo declarado del paquete; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete está orientado a `amdgpu://` en Strix Halo; no se documenta soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: `hrx-loom` >= 0.3.0 con `loom-fetch` y `loom-serve`; no se documenta vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa (`dflash`) y el parámetro `completion_spin_ns` del backend, pero sin cifras.
- Restricción operativa: ejecutar un único servidor con acceso a GPU en Strix Halo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de calidad; el sufijo "abliterated" implica que se han reducido las direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas no filtradas.
- No se especifican idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento multilingüe ni conversaciones largas.
- El paquete depende de `hrx-loom` 0.3.0 y de un backend AMD específico (`amdgpu://`); no es portable a otros runtimes sin conversión.
- El repositorio tiene tamaño 0.0 GB y los pesos se resuelven desde el repositorio base; la disponibilidad del paquete depende de que ese repositorio base siga accesible.
- La licencia MIT se declara en el paquete, pero no se detallan las condiciones del modelo base más allá de la referencia al repositorio GGUF.
- La model card recomienda servir un solo proceso con acceso a GPU en Strix Halo, lo que limita el despliegue concurrente.
- No hay benchmarks publicados que permitan validar la calidad de la cuantización UD-Q4_K_XL ni del proyector de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-vision-loom
- Repositorio base (GGUF): https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
