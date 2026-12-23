# cguldogan/ZONOS3-Small-MLX-8bit

## Resumen

ZONOS3-Small-MLX-8bit es una conversión a Apple MLX del modelo Zyphra/ZONOS3-Small, un modelo de audio de tipo mixture-of-experts (MoE) desarrollado por Zyphra. El modelo original combina síntesis de voz (text-to-speech), clonación de voz, reconocimiento automático de habla (ASR), traducción de voz, diálogo sobre audio y generación de efectos de sonido en un único modelo de 61.000 millones de parámetros totales con 3,9 mil millones activos. Esta versión, publicada por el usuario cguldogan, está cuantizada a 8 bits en los expertos y mantiene los pesos densos en bfloat16 para ejecutarse en silicio de Apple.

El modelo resulta relevante porque unifica múltiples tareas de audio en una arquitectura MoE de gran escala, algo poco habitual en el ecosistema open source. Además, la cuantización a 8 bits con expertos preservados sin recuantizar busca reducir el consumo de memoria sin degradar la fidelidad numérica. La ficha describe tanto el modelo base como esta conversión específica para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de audio, 48 capas |
| Parametros totales | 61.000 millones (modelo base); 18.055.497.152 en pesos completos según metadatos del Hub |
| Parametros activos | 3.900 millones (aproximado, según model card) |
| Longitud de contexto | No disponible (transcripción limitada a 300 s por llamada) |
| Tipos de cuantizacion | 8 bits en expertos (valores originales preservados); pesos densos en bfloat16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); librería mlx-audio |

## Arquitectura y entrenamiento

Se trata de un modelo de audio basado en una arquitectura mixture-of-experts con 48 capas, 61.000 millones de parámetros totales y 3,9 mil millones activos por token. La conversión a MLX mantiene los valores cuantizados a 8 bits de los expertos tal como los publicó Zyphra, sin recuantizar, y deja los pesos densos en bfloat16. El modelo base fue entrenado por Zyphra; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta conversión es la preservación exacta de los expertos cuantizados para Apple silicon. El autor verificó la conversión ejecutando las 48 capas una a una contra el código de referencia de Zyphra sobre un prompt de clonación de voz: con pesos densos en float32 las diferencias de logits son de hasta 0,0007 y coinciden todas las elecciones top; tal como se distribuye, en bfloat16, la coincidencia es del 94,2% en predicciones de audio y del 100% en predicciones de texto, comparable al 93,8% del código original en bfloat16.

## Capacidades

- Síntesis de voz (text-to-speech) con control de pausas (`[pause:1.5]`) y etiquetas expresivas como `[laughs]`.
- Clonación de voz a partir de una referencia de 1 a 240 segundos de audio.
- Diálogo con múltiples hablantes mediante listas de clips y etiquetas `[speaker:1]`, `[speaker:2]`.
- Control de estilo de voz mediante el parámetro `instruct`.
- Reconocimiento automático de habla (transcripción) con `model.transcribe`.
- Traducción de voz entre idiomas con `model.translate`.
- Capacidad de conversación sobre audio (chat multimodal con entrada de audio).
- Generación de efectos de sonido a partir de descripción textual con `generate_sound`.
- Soporte multilingüe.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Clonación de voz para accesibilidad: generar locuciones personalizadas en aplicaciones de lectura o asistentes usando una muestra de voz autorizada de 1 a 240 segundos, adecuada para usuarios que necesitan mantener su identidad vocal.
- Doblaje y traducción de contenidos: transcribir un audio en español y traducirlo a inglés con `model.translate`, útil para localización de pódcast o vídeos con un único modelo.
- Generación de efectos de sonido para producción audiovisual: crear sonidos ambientales como lluvia sobre chapa a partir de una descripción textual, reduciendo la dependencia de librerías de efectos.
- Atención al cliente con voz sintética: usar `instruct` para definir el tono y la personalidad de la voz en flujos de IVR o asistentes telefónicos.
- Análisis y resumen de grabaciones: combinar `transcribe` y `chat` para obtener transcripciones y responder preguntas sobre reuniones o entrevistas.
- Audiolibros y narración multihablante: generar diálogos con varios personajes etiquetados como `[speaker:1]` y `[speaker:2]` a partir de sus clips de referencia.
- Prototipado en Apple silicon: desarrolladores en Mac pueden integrar el modelo mediante mlx-audio sin depender de GPUs NVIDIA, aunque con requisitos de memoria elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de fidelidad de la conversión: coincidencia del 94,2% en predicciones de audio y 100% en texto frente al código de referencia, y diferencia máxima de logits de 0,0007 en float32. La velocidad no está medida porque la versión de 8 bits no cupo en el Mac de 64 GB usado para la conversión.

## Requisitos de hardware

- VRAM estimada: el autor indica que esta versión de 8 bits no cabe en un Mac de 64 GB y que se espera necesitar un Mac con 96 GB o más de memoria unificada.
- GPU recomendadas: Apple silicon con memoria unificada de 96 GB o superior (Mac Studio, Mac Pro). No está pensada para GPUs NVIDIA.
- Cabe en GPU de consumo: no en la configuración probada; el autor recomienda la versión de 4 bits (ZONOS3-Small-MLX-nvfp4) para equipos más pequeños, sin especificar cuáles.
- Opciones de despliegue: librería mlx-audio instalada desde una rama de GitHub (`cguldogan/mlx-audio@zonos3-small`), ya que el port no está aún en una release oficial.
- Latencia y throughput: no disponibles; no se ha ejecutado la generación de voz con esta versión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Small-MLX-8bit | 61B totales / 3,9B activos (18,05B en pesos según Hub) | No disponible | Apache 2.0 | Hugging Face (MLX) |
| Zyphra/ZONOS3-Small | 61B totales / 3,9B activos | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| ZONOS3-Small-MLX-nvfp4 | Mismo modelo base en 4 bits | No disponible | Apache 2.0 | Hugging Face (MLX) |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (audio MoE multilingüe) con datos verificables.

## Limitaciones y advertencias

- Esta versión no se ha ejecutado de forma normal: no se ha generado voz con ella y la velocidad no está medida, solo se verificó capa a capa frente al código de referencia.
- Requiere Apple silicon con 96 GB o más de memoria unificada; no cabe en el Mac de 64 GB donde se convirtió.
- No incluye el normalizador de texto de Zyphra (escritura de números como palabras cuando afecta a la lectura).
- No soporta texto en streaming hacia una emisión en curso ni continuación de audio existente.
- La transcripción está limitada a 300 segundos por llamada.
- La instalación requiere una rama de GitHub, no una release estable de mlx-audio.
- Riesgo de alucinación y sesgos: no se detallan en la información disponible; como modelo generativo de audio, conviene validar las salidas en producción.
- La licencia Apache 2.0 permite uso comercial, pero la clonación de voz exige contar con permiso sobre la voz de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/cguldogan/ZONOS3-Small-MLX-8bit
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Versión 4 bits: https://huggingface.co/cguldogan/ZONOS3-Small-MLX-nvfp4
- Repositorio mlx-audio (rama del port): https://github.com/cguldogan/mlx-audio@zonos3-small
