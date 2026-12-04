# informedviewz/Gemma4-Gutenberg-31B-Heretic-Comfy

## Resumen

Gemma4-Gutenberg-31B-Heretic-Comfy es una conversión de formato del modelo nbeerbower/Gemma4-Gutenberg-31B-Heretic, un fine-tune de Gemma 4 31B instruct orientado a ficción literaria mediante ORPO (Odds Ratio Preference Optimization). El modelo original lo desarrolla nbeerbower y esta conversión la publica el usuario informedviewz con el objetivo de hacerlo consumible directamente desde ComfyUI.

La aportación de esta variante no es de entrenamiento sino de empaquetado: los shards safetensors originales se fusionan en un único fichero con los nombres de tensor que espera ComfyUI (`model.layers.*`, `vision_model.*`, `multi_modal_projector.*`) y con el `tokenizer.json` embebido como `tokenizer_json`. Los pesos, incluida la torre de visión, se mantienen sin cambios en bf16.

Se distribuyen dos ficheros: una versión bf16 de 62,6 GB y una versión int8 con cuantización ConvRot de 31,4 GB, pensada para reducir requisitos de VRAM en el nodo Load CLIP de ComfyUI. La relevancia es práctica: permite usar un modelo de 31B afinado para narrativa dentro de flujos de generación de texto en ComfyUI sin necesidad de pipeline transformers aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de vision y proyector multimodal |
| Parametros totales | 31B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y int8 + ConvRot |
| Idiomas soportados | no disponible (el modelo base es la variante "it" de Gemma 4) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors single-file con nombres de tensor de ComfyUI y tokenizer embebido |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 31B en su variante instruct, un transformer multimodal que incluye torre de visión y proyector multimodal, según se deduce de los nombres de tensor conservados en la conversión (`vision_model.*`, `multi_modal_projector.*`). El fine-tune original aplica ORPO sobre el modelo base para especializarlo en ficción literaria, partiendo de la variante "Heretic" de nbeerbower.

Esta publicación concreta no entrena ni modifica pesos: fusiona los shards del repositorio original en un único safetensors, renombra tensores al esquema de ComfyUI y embebe el tokenizer. El autor indica que verificó la conversión tensor a tensor contra coder3101/gemma-4-31B-it-heretic como referencia. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso ORPO más allá de la mención en la model card.

## Capacidades

- Generación de texto narrativo y de ficción literaria, objetivo principal del fine-tune ORPO.
- Generación de texto general y conversación, heredadas de Gemma 4 31B instruct.
- Procesamiento multimodal de imagen, ya que la torre de visión se conserva en los pesos convertidos.
- Integración nativa con los nodos Load CLIP y Generate Text de ComfyUI.
- Ejecución en dos precisiones: bf16 sin pérdida y int8 con ConvRot para menor huella de memoria.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Cobertura multilingüe concreta: no disponible.

## Casos de uso

- Generación de narrativa en ComfyUI: cargar el fichero int8 con Load CLIP y conectarlo a Generate Text para producir relatos o continuaciones con el estilo literario del fine-tune ORPO, sin salir del grafo de ComfyUI.
- Prototipado de flujos texto-imagen con descripciones ricas: usar el modelo como text encoder para generar prompts descriptivos y detallados que alimenten un pipeline de difusión en el mismo entorno ComfyUI.
- Escritura asistida de ficción: emplear la versión bf16, sin pérdida de precisión, para tareas donde la calidad estilística es crítica y hay VRAM suficiente.
- Descripción de imágenes en flujos multimodales: aprovechar la torre de visión conservada para tareas de captioning o análisis visual dentro de ComfyUI, siempre que el nodo empleado soporte entrada de imagen.
- Experimentación con cuantización int8: comparar salidas bf16 frente a int8 ConvRot en el mismo grafo para evaluar la degradación en tareas creativas.
- Despliegue en estaciones de trabajo con GPU de 24-48 GB: la variante int8 de 31,4 GB permite cargar el modelo en GPUs de gama alta de consumo o profesional sin recurrir a bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 62,6 GB para el fichero bf16 (tamaño del fichero) y en torno a 31,4 GB para el int8 ConvRot, más overhead de activaciones y contexto.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S 48 GB o RTX 6000 Ada para int8.
- GPU de consumo: el int8 de 31,4 GB no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading; requiere GPUs de 32 GB o más, o descarga parcial a RAM.
- Opciones de despliegue: ComfyUI con Load CLIP + Generate Text (probado con ComfyUI v0.46.0 según el autor); otros runners no documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-Gutenberg-31B-Heretic-Comfy | 31B | no disponible | safetensors bf16 / int8 ConvRot | apache-2.0 | Conversión para ComfyUI, fine-tune literario ORPO |
| nbeerbower/Gemma4-Gutenberg-31B-Heretic | 31B | no disponible | safetensors (shards) | apache-2.0 (según base) | Modelo original, uso con transformers |
| coder3101/gemma-4-31B-it-heretic | 31B | no disponible | safetensors | no disponible | Referencia usada para validar la conversión |

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda íntegramente los sesgos y limitaciones del fine-tune original.
- El fine-tune está orientado a ficción literaria; puede no ser óptimo para tareas técnicas, código o razonamiento estructurado.
- Riesgo de alucinación y de contenido sensible propio de un modelo "Heretic" sin los filtros de alineamiento estándar; consultar las advertencias de la model card original.
- El fichero int8 ConvRot introduce pérdida de precisión respecto a bf16; validar la calidad en el caso de uso concreto.
- El tamaño de 31,4 GB en int8 impide su carga completa en GPUs de 24 GB sin offloading.
- Solo se ha probado con ComfyUI v0.46.0 según el autor; otras versiones o runners pueden requerir ajustes.
- No se documentan idiomas soportados ni longitud de contexto; verificar antes de usarlo en producción multilingüe o con contextos largos.
- La licencia apache-2.0 se declara en el repo, pero conviene revisar los términos de Gemma 4 de Google por si aplican restricciones adicionales al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/informedviewz/Gemma4-Gutenberg-31B-Heretic-Comfy
- Modelo original: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-31B-Heretic
- Modelo de referencia para la conversión: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Herramientas de cuantización de ComfyUI: https://github.com/Comfy-Org/comfy-model-tools
