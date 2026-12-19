# m1rkocasu/Apertus-v1.5-8B-MLX-6bit

## Resumen

Apertus v1.5 8B MLX 6-bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zúrich y CSCS) y publicado en Hugging Face bajo el identificador `swiss-ai/Apertus-v1.5-8B`. La conversión la firma el usuario `m1rkocasu` de forma independiente al lanzamiento oficial, y está pensada para ejecutar el modelo localmente en Apple Silicon mediante `mlx-vlm` y oMLX.

El modelo es un transformer multimodal de 8.837.630.960 parámetros (unos 8,84B) que cubre texto, imagen y audio: el decodificador va cuantizado a 6 bits, mientras que las torres de visión y audio se mantienen en float32. El repositorio ocupa 14,9 GB y los pesos cuantizados pesan 7,39 GiB. Incorpora un modo de deliberación (etiquetas think) activado por defecto en esta build, tool calling nativo y una ventana de contexto configurable de hasta 32.768 tokens según la configuración recomendada.

Su relevancia práctica radica en que permite desplegar un modelo multilingüe con capacidades de visión y audio en portátiles y equipos de sobremesa con Apple Silicon, sin GPU dedicada, manteniendo una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador Apertus (reutilizado de `mlx-lm`) y dos torres de medios (visión y audio) |
| Parametros totales | 8.837.630.960 (8,84B), decodificador y ambas torres de medios |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 32.768 tokens (configuración de oMLX indicada por el autor); no se especifica el máximo nativo del modelo base |
| Tipos de cuantizacion | 6 bits (decodificador); torres de visión y audio en float32 |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); la lista concreta de idiomas no está disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`); tamaño cuantizado 7,39 GiB, repositorio 14,9 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Apertus 1.5, un modelo multimodal con decodificador tipo transformer y dos torres de medios independientes: una para imagen y otra para audio. En esta conversión, el decodificador se cuantiza a 6 bits mientras las torres de visión y audio permanecen en float32, lo que preserva la precisión de la codificación de medios a costa de un mayor tamaño de repositorio. La arquitectura se identifica internamente como `apertus1p5` y requiere registrarla en `mlx-vlm` mediante el script `install.py` del repositorio, ya que `mlx-vlm` descubre arquitecturas importando `mlx_vlm.models.<tipo>` sin gancho de extensión.

El modelo base procede de la Swiss AI Initiative y su informe técnico está referenciado como arXiv:2610.15542. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Como innovación destacable en esta conversión, la plantilla de chat (`chat_template.jinja`) activa la deliberación por defecto (`Deliberation: enabled`), a diferencia del valor por defecto del modelo original (desactivado), y la desactiva automáticamente cuando se pasan herramientas, siguiendo la recomendación del autor original. Los valores de muestreo recomendados son temperatura 0,8 y top_p 0,9.

## Capacidades

- Generación de texto y razonamiento con modo de deliberación (etiquetas think), que se expone en el campo `reasoning_content` separado de `content` en la API compatible con OpenAI.
- Comprensión de imagen (pipeline `image-text-to-text`) mediante la torre de visión.
- Procesamiento de audio, incluida la transcripción, según los ejemplos de la model card (`--audio clip.wav --prompt "Transcribe this."`).
- Tool calling / function calling nativo del host, con desactivación automática de la deliberación cuando se pasan herramientas.
- Capacidades multilingües declaradas mediante la etiqueta `multilingual`.
- Conversación multi-turno con plantilla de chat propia.
- Soporte de streaming en la API compatible con OpenAI a través de oMLX.

## Casos de uso

- **Transcripción de audio local en Apple Silicon**: el modelo incluye torre de audio y el ejemplo oficial permite transcribir un archivo WAV desde la línea de comandos con `mlx_vlm.generate --audio`, lo que lo hace adecuado para procesar reuniones o notas de voz sin enviar datos a la nube.
- **Descripción y análisis de imágenes en local**: con la torre de visión y el pipeline `image-text-to-text`, se puede preguntar por el contenido de una fotografía (`--image photo.jpg --prompt "What is in this picture?"`) en un portátil Mac, útil para clasificación de imágenes o accesibilidad.
- **Asistente conversacional con razonamiento explícito**: la deliberación activada por defecto y expuesta en `reasoning_content` permite separar el razonamiento interno de la respuesta final, útil en aplicaciones donde se necesita auditar el proceso de decisión del modelo.
- **Agentes con tool calling**: el modelo soporta llamadas a herramientas nativas y desactiva la deliberación automáticamente cuando se pasan herramientas, lo que encaja con flujos de agente multi-paso que consultan APIs o bases de datos.
- **Asistente multilingüe en aplicaciones de escritorio**: la etiqueta `multilingual` y la ventana de contexto de hasta 32.768 tokens permiten gestionar conversaciones largas en varios idiomas integradas en aplicaciones locales mediante oMLX y su API compatible con OpenAI.
- **Prototipado e investigación sin GPU dedicada**: al ejecutarse en Apple Silicon con `mlx-vlm` u oMLX, sirve para experimentar con un modelo multimodal de 8,84B en equipos de desarrollo sin acelerador NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos cuantizados ocupan 7,39 GiB; el repositorio completo ocupa 14,9 GB. La memoria efectiva en inferencia será mayor por el contexto y las activaciones, pero no se proporcionan cifras exactas.
- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); el modelo está diseñado para ejecutarse en memoria unificada de Mac.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; no se indica soporte para GPU NVIDIA.
- En imágenes grandes, el prefill puede empujar la memoria hacia el límite de oMLX, que limita o rechaza la petición; el autor sugiere aumentar `iogpu.wired_limit_mb` o reducir el contexto.
- Opciones de despliegue: `mlx-vlm` (CLI y librería) y oMLX (servidor con API compatible con OpenAI). LM Studio no carga la arquitectura multimodal `apertus1p5`; para ese caso existe una build solo de texto de 6,54 GB.
- Versiones probadas: `mlx-vlm` 0.8.5 y `mlx-lm` 0.32.2. Es necesario instalar `mlx-lm` aparte, ya que `mlx-vlm` no lo instala automáticamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 6-bit (esta ficha) | 8,84B | Hasta 32.768 tokens (config. oMLX) | Texto, imagen, audio | Apache 2.0 | Hugging Face, formato MLX |
| Apertus v1.5 8B (base, `swiss-ai`) | 8,84B | No disponible | Texto, imagen, audio | Apache 2.0 | Hugging Face, formato original |
| Apertus v1.5 8B text MLX 6-bit (`m1rkocasu`) | No disponible | No disponible | Solo texto | Apache 2.0 | Hugging Face, formato MLX, 6,54 GB |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La conversión es independiente del lanzamiento oficial de Apertus; no está avalada por la Swiss AI Initiative.
- Requiere un paso de instalación (`install.py`) para registrar la arquitectura `apertus1p5` en `mlx-vlm`; hay que repetirlo tras actualizar `mlx-vlm` u oMLX hasta que la arquitectura se integre upstream.
- LM Studio no soporta la arquitectura multimodal `apertus1p5`; solo funciona la build de texto.
- La deliberación está activada por defecto en esta build, lo que incrementa el consumo de tokens y la latencia; puede desactivarse por petición con `chat_template_kwargs`.
- En imágenes grandes, el prefill puede agotar la memoria y provocar rechazo o limitación en oMLX.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas concretos soportados ni detalles de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversión deben cumplir las condiciones de atribución de dicha licencia.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-6bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Informe técnico: https://arxiv.org/abs/2610.15542
- Sitio de Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Build solo de texto MLX 6-bit: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-6bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
