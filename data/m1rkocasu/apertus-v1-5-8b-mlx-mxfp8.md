# m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8

## Resumen

Apertus-v1.5-8B-MLX-mxfp8 es una conversión cuantizada en formato MXFP8 para MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). La conversión la ha realizado el usuario independiente m1rkocasu, no el equipo original, y mantiene el decodificador cuantizado a 8 bits junto con las torres de visión y audio en float32, lo que da un total de 8.837.630.960 parámetros y un tamaño de repositorio de 9,8 GB (9,15 GiB según la model card).

El modelo resuelve el despliegue local en Apple Silicon de un modelo multimodal completo (texto, imagen y audio) con soporte de razonamiento deliberativo y tool calling nativo, ejecutándose mediante mlx-vlm y oMLX. Su relevancia actual radica en que permite inferencia multimodal de un modelo de ~8,8B parámetros en hardware de consumo Apple sin depender de GPUs dedicadas, con licencia Apache 2.0 y una ventana de contexto de 32.768 tokens según la configuración de ejemplo de oMLX.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | apertus1p5 (decodificador tipo transformer con torres de visión y audio; reutiliza el decodificador Apertus de mlx-lm) |
| Parametros totales | 8.837.630.960 (8,84B), incluyendo decodificador y ambas torres de medios |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (valor de `max_context_window` en la configuración de ejemplo de oMLX) |
| Tipos de cuantizacion | MXFP8 (8 bits) en el decodificador; torres de visión y audio en float32 |
| Idiomas soportados | no disponible (etiquetado como "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx; repo de 9,8 GB, 9,15 GiB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema multimodal completo con arquitectura `apertus1p5`: un decodificador de lenguaje que reutiliza la implementación Apertus de `mlx-lm` y dos torres de medios (visión y audio) que permanecen en float32 en esta conversión. El pipeline declarado es `image-text-to-text`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta conversión es de tipo práctico: el script `install.py` registra la arquitectura `apertus1p5` dentro de `mlx-vlm` mediante un finder `.pth`, sin modificar archivos del paquete, porque `mlx-vlm` descubre arquitecturas importando `mlx_vlm.models.<type>` sin hook de extensión. Además, la plantilla de chat (`chat_template.jinja`) activa la deliberación por defecto (`Deliberation: enabled`), a diferencia del valor por defecto del modelo original, y la desactiva automáticamente cuando se pasan herramientas, siguiendo la recomendación del autor original. Los valores de muestreo recomendados son temperature 0.8 y top_p 0.9.

## Capacidades

- Generación de texto y razonamiento con modo deliberativo (etiquetas think), activado por defecto en esta build y desactivable por petición con `enable_thinking: false`.
- Comprensión de imágenes: entrada de imagen con prompt de texto (`image-text-to-text`).
- Comprensión de audio: transcripción y procesamiento de clips de audio.
- Tool calling / function calling nativo, con desactivación automática de la deliberación cuando se pasan herramientas.
- Capacidades multilingües (etiquetado como "multilingual"; lista de idiomas no disponible).
- API compatible con OpenAI a través de oMLX, con streaming; la deliberación se entrega en `reasoning_content`, separada de `content`.
- Ejecución local en Apple Silicon mediante mlx-vlm y oMLX.

## Casos de uso

- Asistente multimodal local en Mac: el modelo permite consultas sobre imágenes y audio desde la línea de comandos con `mlx_vlm.generate`, sin salir del equipo y sin GPU dedicada, gracias a la conversión MXFP8 de 9,15 GiB.
- Transcripción y análisis de audio: con `--audio clip.wav` y un prompt de transcripción se puede integrar en flujos de actas de reuniones o notas de voz, usando la torre de audio en float32.
- Atención al cliente con razonamiento visible: la deliberación separada en `reasoning_content` permite auditar el razonamiento del modelo en conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Agentes con herramientas: el tool calling nativo y la desactivación automática de la deliberación al pasar herramientas lo hacen adecuado para pipelines de agentes que invocan APIs externas.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o figuras mediante el pipeline image-text-to-text en un servidor oMLX con API compatible con OpenAI.
- Desarrollo y prototipado en Apple Silicon: investigadores que necesitan probar un modelo multimodal multilingüe de ~8,8B parámetros en local pueden usar esta build con mlx-vlm 0.8.5 y mlx-lm 0.32.2.
- Integración en LM Studio: solo mediante la build text-only del mismo autor (8,31 GB), ya que el runtime MLX de LM Studio aún no carga la arquitectura multimodal `apertus1p5`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 9,8 GB (9,15 GiB en pesos); la inferencia requiere memoria adicional para el contexto (hasta 32.768 tokens) y el prefill de imágenes.
- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); no se mencionan GPUs NVIDIA ni AMD en la información disponible.
- En GPUs de consumo: no aplica según la información disponible; el formato MLX está orientado a Apple Silicon.
- Despliegue: mlx-vlm (CLI `mlx_vlm.generate`) y oMLX con API compatible con OpenAI; requiere `mlx-lm` instalado además de `mlx-vlm` (probado con mlx-vlm 0.8.5 y mlx-lm 0.32.2).
- Nota de memoria: con imágenes grandes, el prefill puede alcanzar el límite de oMLX, que limita o rechaza la petición; en ese caso hay que elevar `iogpu.wired_limit_mb` o reducir el contexto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Apertus-v1.5-8B-MLX-mxfp8 (este) | 8,84B (multimodal) | 32.768 tokens | MLX MXFP8, 9,15 GiB | Apache 2.0 | Decodificador 8 bits, torres visión/audio float32; deliberación activada por defecto |
| Apertus-v1.5-8B-text-MLX-mxfp8 (mismo autor) | no disponible | no disponible | MLX MXFP8, 8,31 GB | Apache 2.0 | Solo texto, sin torres; compatible con LM Studio |
| swiss-ai/Apertus-v1.5-8B (base) | 8,84B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar; deliberación desactivada por defecto |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Conversión independiente: realizada por m1rkocasu sin participación del equipo de Apertus; no es una release oficial de Swiss AI.
- Requiere un paso de instalación (`install.py`) que registra la arquitectura `apertus1p5` en mlx-vlm; hay que repetirlo tras actualizar mlx-vlm u oMLX hasta que la arquitectura se integre upstream.
- Dependencia no automática: `pip install mlx-vlm` no instala `mlx-lm`, y su ausencia provoca `ModuleNotFoundError: No module named 'mlx_lm'` al cargar.
- LM Studio no soporta aún la arquitectura multimodal `apertus1p5`; solo funciona la build text-only.
- La deliberación está activada por defecto en esta build (a diferencia del modelo original), lo que incrementa el consumo de tokens si no se desactiva.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; solo consta la etiqueta "multilingual".
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales en la información disponible.
- En imágenes grandes, el prefill puede agotar la memoria asignada en oMLX y provocar limitación o rechazo de la petición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp8
- Informe técnico: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
