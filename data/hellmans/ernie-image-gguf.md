# hellmans/ERNIE-Image-GGUF

## Resumen

`hellmans/ERNIE-Image-GGUF` es una conversión a formato GGUF del modelo de generación de imágenes texto-a-imagen `baidu/ERNIE-Image`, publicada por el usuario hellmans. No se trata de un modelo entrenado desde cero, sino de una cuantización del modelo original de Baidu (Apache 2.0) pensada para su ejecución en entornos de inferencia local con herramientas compatibles con GGML, como ComfyUI-GGUF.

El modelo base `ERNIE-Image` es un Diffusion Transformer (DiT) de flujo único con 8B de parámetros, desarrollado por el equipo ERNIE-Image de Baidu. Destaca por su capacidad para renderizado de texto denso, seguimiento de instrucciones complejas y generación estructurada (pósters, cómics, paneles múltiples). La model card menciona el uso de la metodología Unsloth Dynamic 2.0 para las cuantizaciones, que reescala capas importantes a mayor precisión.

La relevancia de esta conversión radica en que permite ejecutar un modelo de generación de imágenes de 8B parámetros en GPUs de consumo (la model card del modelo base indica 24 GB de VRAM para el modelo sin cuantizar), reduciendo la barrera de entrada para investigación y despliegue local. El repositorio ocupa 123,5 GB, lo que sugiere que contiene múltiples variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo único con Prompt Enhancer ligero (según model card del modelo base) |
| Parametros totales | 8B (DiT, según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Varias cuantizaciones GGUF mediante metodología Unsloth Dynamic 2.0 (no se detallan los niveles exactos en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

El modelo base `ERNIE-Image` emplea un Diffusion Transformer (DiT) de flujo único, acompañado de un Prompt Enhancer ligero que expande las descripciones breves del usuario en descripciones estructuradas más ricas. Según la model card del modelo base, cuenta con 8B de parámetros en el DiT. Existen dos variantes: `ERNIE-Image` (modelo SFT, 50 pasos de inferencia) y `ERNIE-Image-Turbo` (optimizado con DMD y RL, 8 pasos de inferencia).

La conversión GGUF publicada por hellmans aplica la metodología Unsloth Dynamic 2.0, que reescala capas importantes a mayor precisión para preservar rendimiento. Utiliza las herramientas de ComfyUI-GGUF (proyecto de city96). No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento, ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen de alta calidad visual.
- Renderizado de texto denso y sensible al layout: pósters, infografías, imágenes tipo UI.
- Seguimiento de instrucciones complejas con múltiples objetos y relaciones detalladas.
- Generación estructurada: pósters, cómics, storyboards y composiciones de múltiples paneles.
- Cobertura de estilos: fotografía realista, diseño gráfico, estilos estilizados y tonos cinematográficos.
- Capacidad de Prompt Enhancer ligero (en el modelo base) para expandir indicaciones breves.
- No se especifica soporte de tool calling, agentes ni capacidades de audio/visión adicionales en la información disponible.

## Casos de uso

- Diseño de pósters comerciales: el modelo destaca en renderizado de texto sensible al layout, lo que permite generar carteles con tipografía legible y jerarquía visual correcta, evitando los problemas habituales de texto distorsionado en modelos texto-a-imagen.
- Creación de cómics y storyboards: su capacidad de generación estructurada en múltiples paneles con seguimiento de instrucciones complejas (relaciones entre objetos, atributos) lo hace adecuado para narrativas visuales secuenciales.
- Infografías y material educativo: el renderizado de texto denso y la fidelidad a instrucciones facilitan la generación de imágenes con información legible y estructura controlada.
- Prototipado de interfaces (UI-like images): útil para mocking de pantallas o assets de diseño con texto y componentes organizados.
- Investigación en generación de imágenes en entorno local: al estar cuantizado en GGUF, se puede ejecutar en GPUs de consumo, permitiendo experimentación sin depender de infraestructura en la nube.
- Generación de assets estilizados para contenido multimedia: la cobertura de estilos (fotografía realista, estética cinematográfica) permite producir material visual para campañas o proyectos creativos.
- Integración en pipelines de diseño automatizado: mediante ComfyUI-GGUF se puede encadenar con otros nodos para flujos de postprocesado, upscaling o variaciones controladas.

## Benchmarks y rendimiento

Resultados del modelo base `ERNIE-Image` en GENEval (según model card del modelo base):

| Model | Single Object | Two Object | Counting | Colors | Position | Attribute Binding | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| ERNIE-Image (w/o PE) | 1.0000 | 0.9596 | 0.7781 | 0.9282 | 0.8550 | 0.7925 | 0.8856 |
| ERNIE-Image (w/ PE) | 0.9906 | 0.9596 | 0.8187 | 0.8830 | 0.8625 | 0.7225 | 0.8728 |
| Qwen-Image | 0.9900 | 0.9200 | 0.8900 | 0.8800 | 0.7600 | 0.7700 | 0.8683 |
| ERNIE-Image-Turbo (w/o PE) | 1.0000 | 0.9621 | 0.7906 | 0.9202 | 0.7975 | 0.7300 | 0.8667 |
| ERNIE-Image-Turbo (w/ PE) | 0.9938 | 0.9419 | 0.8375 | 0.8351 | 0.7950 | 0.7025 | 0.8510 |
| FLUX.2-klein-9B | 0.9313 | 0.9571 | 0.8281 | 0.9149 | 0.7175 | 0.7400 | 0.8481 |
| Z-Image | 1.0000 | 0.9400 | 0.7800 | 0.9300 | 0.6200 | 0.7700 | 0.8400 |
| Z-Image-Turbo | 1.0000 | 0.9500 | 0.7700 | 0.8900 | 0.6500 | 0.6800 | 0.8233 |

Resultados parciales en OneIG-EN (truncados en la información disponible): Nano Banana 2.0 obtiene Overall 0.5780; Seedream 4.5 obtiene Text 0.9980. No se dispone de la puntuación completa de ERNIE-Image en OneIG-EN.

Nota: estos benchmarks corresponden al modelo base `baidu/ERNIE-Image`, no a la conversión GGUF. El impacto de la cuantización sobre estos números no se detalla en la información disponible.

## Requisitos de hardware

- VRAM estimada: la model card del modelo base indica que ERNIE-Image puede ejecutarse en GPUs de consumo con 24 GB de VRAM. Las cuantizaciones GGUF reducen ese requisito, pero no se especifican tamaños exactos por nivel de cuantización en la información disponible.
- GPU recomendadas: RTX 4090 (24 GB) para el modelo sin cuantizar en consumo; GPUs de datacenter (A100, H100) para inferencia a mayor escala o por lotes.
- Compatibilidad con GPU de consumo: sí, según la model card del modelo base cabe en 24 GB; las cuantizaciones GGUF permiten ir más allá (no se detallan cifras).
- Opciones de despliegue: ComfyUI-GGUF (city96), llama.cpp / herramientas GGML compatibles. No se menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | GENEval Overall | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-Image | 8B (DiT) | DiT single-stream | apache-2.0 | 0.8856 | HF (Baidu) |
| Qwen-Image | no disponible | texto-a-imagen | no disponible | 0.8683 | HF |
| FLUX.2-klein-9B | 9B | texto-a-imagen | no disponible | 0.8481 | HF |
| Z-Image | no disponible | texto-a-imagen | no disponible | 0.8400 | HF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como cualquier modelo de generación de imágenes, puede heredar sesgos del dataset de entrenamiento.
- Riesgo de alucinación visual: en generación de imágenes el riesgo se manifiesta como incoherencias en atributos, conteos o texto; el modelo es competitivo pero no perfecto (ver _Counting_ en GENEval).
- Limitaciones de idioma: la información sobre idiomas soportados no está disponible en esta ficha.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; el modelo base es también Apache 2.0 según los tags.
- Caveats de producción: la conversión GGUF puede degradar ligeramente la calidad respecto al modelo original; no se han publicado métricas del impacto de cuantización. El número de pasos de inferencia difiere entre variante SFT (50) y Turbo (8).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: disponibilidad de mantenimiento no garantizada.
- El recuento de parámetros no está verificado en el repositorio GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hellmans/ERNIE-Image-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-Image
- Variante Turbo: https://huggingface.co/Baidu/ERNIE-Image-Turbo
- Demo Hugging Face: https://huggingface.co/spaces/baidu/ERNIE-Image-Turbo
- Demo AI Studio: https://aistudio.baidu.com/ernieimage
- Blog: https://yiyan.baidu.com/blog/posts/ernie-image
- Galería de arte: https://ernieimageprompt.com/
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Documentación Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs
- Unsloth: https://github.com/unslothai/unsloth/
