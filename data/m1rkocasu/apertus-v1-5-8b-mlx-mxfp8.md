# m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8

## Resumen

Apertus v1.5 8B MLX MXFP8 es una conversión comunitaria cuantizada del modelo multimodal Apertus v1.5 8B de Swiss AI Initiative (EPFL, ETH Zurich y CSCS). Se distribuye en formato MLX con cuantización MXFP8 de 8 bits, con el decoder cuantizado y las torres de visión y audio en float32, y está pensada para ejecutarse localmente en Apple Silicon mediante mlx-vlm y oMLX. El modelo base tiene 8.837.630.960 parámetros declarados y ocupa 9,15 GiB en el repositorio (9,8 GB de tamaño total).

El atractivo principal es que ofrece un modelo abierto y multilingüe con capacidades de imagen, audio, texto, razonamiento deliberativo y tool calling nativo del host, todo bajo licencia Apache 2.0 y ejecutable en hardware de consumo Apple con una sola GPU integrada. La conversión es independiente de la iniciativa oficial, pero aparece listada en la guía oficial de MLX de Apertus, lo que le da respaldo práctico.

Es relevante porque cubre un nicho poco poblado: multimodal completo (visión y audio) en local sobre Apple Silicon, con deliberación activada por defecto y API compatible con OpenAI a través de oMLX, sin depender de servicios en la nube ni de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `apertus1p5` (multimodal: decoder Apertus reutilizado de mlx-lm + torres de visión y audio en float32) |
| Parametros totales | 8.837.630.960 (según campo `num_parameters`; no inferido de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo de configuración en oMLX, `max_context_window`) |
| Tipos de cuantizacion | MXFP8 (8 bits) en el decoder; torres de visión y audio en float32 |
| Idiomas soportados | no disponible (etiquetas `multilingual`, sin lista concreta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 9,8 GB; build de 9,15 GiB |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo decoder más torres de modalidad. El decoder reutiliza la implementación Apertus de mlx-lm, mientras que las torres de visión y audio se mantienen en float32 para no degradar la percepción con la cuantización. La cuantización MXFP8 afecta únicamente al decoder. La arquitectura `apertus1p5` no está integrada upstream en mlx-vlm, por lo que el repositorio incluye un script `install.py` que la registra mediante un finder `.pth` sin modificar archivos del paquete.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros) en la información proporcionada. La model card menciona "deliberation" como mecanismo de razonamiento configurable mediante plantilla de chat, activado por defecto en este build (distinto del valor por defecto upstream, que es `off`) y desactivado automáticamente cuando se pasan herramientas. También menciona tool calling nativo del host y valores de muestreo recomendados de temperature 0,8 y top_p 0,9. Existe una referencia al artículo arXiv 2610.15542 asociado al modelo base, pero no se incluye su contenido.

## Capacidades

- Generación de texto y razonamiento con modo deliberativo (etiquetas think gestionadas por la plantilla de chat, expuestas en `reasoning_content` en la API compatible con OpenAI).
- Comprensión de imágenes: pipeline `image-text-to-text`, con torre de visión en float32.
- Comprensión de audio: transcripción y procesamiento de clips, con torre de audio en float32.
- Tool calling / function calling nativo del host; la deliberación se desactiva automáticamente al pasar herramientas.
- Soporte de agentes y razonamiento multi-paso a través de tool calling y modo deliberativo.
- Capacidades multilingües declaradas por etiquetas (`multilingual`), sin lista de idiomas en la información disponible.
- Streaming en la API compatible con OpenAI (oMLX), separando razonamiento y contenido.
- Configuración por defecto para Apple Silicon con decodificación local y sin dependencia de la nube.

## Casos de uso

- Asistente local en Mac para consultas sobre imágenes: usar `mlx_vlm.generate --image photo.jpg --prompt ...` para describir, resumir o extraer información de fotografías sin enviar datos a servicios externos, aprovechando la torre de visión en float32 para mayor fidelidad.
- Transcripción y análisis de audio en local: procesar clips con `--audio clip.wav` para transcribir o resumir contenidos, útil en flujos de trabajo privados donde no se puede subir audio a la nube.
- Agente con herramientas sobre oMLX: cargar el modelo en oMLX y exponer una API compatible con OpenAI con streaming; el tool calling nativo permite integrarlo en pipelines de automatización (consultas a bases de datos, llamadas a APIs internas) con deliberación desactivada automáticamente cuando se pasan herramientas.
- Razonamiento asistido con modo deliberativo: activar deliberación por defecto para tareas de análisis, planificación o resolución de problemas, separando el razonamiento (`reasoning_content`) del contenido final en la respuesta.
- Atención al cliente multilingüe autoalojada: desplegar en un Mac mini o Mac Studio con oMLX y servir conversaciones multi-turno con contexto de hasta 32.768 tokens, manteniendo los datos dentro de la organización.
- Prototipado de aplicaciones multimodales para Apple Silicon: usar el build como base de pruebas en desarrollo de apps macOS/iOS que necesiten visión, audio y texto en un solo modelo, con licencia Apache 2.0 permisiva para uso comercial.
- Evaluación de modelos abiertos suizos: investigadores que quieran reproducir resultados del Apertus v1.5 8B en local y comparar con el modelo base completo, sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 9,15 GiB en el repositorio (9,8 GB de tamaño total), con decoder cuantizado a MXFP8 y torres de visión y audio en float32.
- VRAM/unified memory: se necesita al menos el tamaño del modelo más overhead de contexto; no se proporcionan cifras oficiales de memoria pico, pero el tamaño del build marca un mínimo práctico superior a 9 GiB.
- GPU recomendadas: Apple Silicon (chips M-series con memoria unificada suficiente para alojar el modelo y el contexto); el modelo no está pensado para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon de gama alta con suficiente memoria unificada; no se facilitan probados concretos.
- Opciones de despliegue: mlx-vlm (multimodal completo, requiere `mlx-vlm` 0.8.5 y `mlx-lm` 0.32.2, más el script `install.py` para registrar la arquitectura), oMLX (imagen y texto, sin configuración extra; la carpeta debe ir en `~/.omlx/models/<autor>/<modelo>`), y el build solo texto para LM Studio.
- Limitación de LM Studio: su runtime MLX todavía no carga la arquitectura multimodal `apertus1p5`; si solo se necesita texto, existe un build alternativo sin torres de 8,31 GB.
- Latencia y throughput: no disponibles.
- Advertencia de memoria: en imágenes grandes el prefill puede acercarse a los límites de oMLX, que estrangula o rechaza limpiamente si se supera el umbral.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX MXFP8 (este) | 8.837.630.960 | 32.768 (config de oMLX) | sin benchmarks publicados | Apache 2.0 | MLX, mlx-vlm y oMLX; solo texto en LM Studio |
| Apertus v1.5 8B (base, swiss-ai) | 8.837.630.960 (num_parameters del build; del base no disponible) | no disponible | sin datos en la información disponible | Apache 2.0 | Hugging Face; pesos completos sin cuantizar |
| Apertus v1.5 8B text MLX MXFP8 | no disponible | no disponible | sin datos | Apache 2.0 | MLX y LM Studio (sin torres de visión/audio) |
| Otros modelos multimodales 8B locales | no disponible | no disponible | sin datos | no disponible | no disponible |

Los únicos comparables con datos disponibles son las otras variantes del propio Apertus v1.5 8B. No se dispone de datos de benchmarks ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de sesgos, benchmarks ni listas de idiomas; el uso en producción debe validarse empíricamente.
- Riesgo de alucinación inherente a modelos de 8B; la deliberación activada por defecto puede aumentar la latencia y el consumo de tokens.
- La arquitectura `apertus1p5` no está upstream en mlx-vlm; es necesario ejecutar `install.py` y repetirlo tras actualizar mlx-vlm u oMLX.
- LM Studio no soporta el modelo multimodal; si se necesita LM Studio, hay que usar el build solo texto.
- El prefill de imágenes grandes puede superar los límites de memoria de oMLX y provocar rechazo de la petición.
- La cuantización MXFP8 es de 8 bits; se degrada respecto al modelo base en tareas sensibles a precisión numérica.
- La conversión es comunitaria, no oficial de Swiss AI Initiative, aunque figure en la guía oficial de MLX de Apertus.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse la documentación del modelo base para condiciones adicionales de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp8
- Proyecto Swiss AI Initiative: https://apertus-ai.org/
- Guía oficial de MLX de Apertus: https://apertus-ai.org/docs/guides/mlx/
- Artículo arXiv: https://arxiv.org/abs/2610.15542
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
