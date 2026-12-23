# mlx-community/ZONOS3-Small-8bit

## Resumen

ZONOS3-Small-8bit es una conversión cuantizada a 8 bits, realizada por la comunidad mlx-community, del modelo de audio Zyphra/ZONOS3-Small, pensada para ejecutarse en Apple Silicon mediante la librería mlx-audio. Se trata de un modelo de mezcla de expertos (MoE) de audio con 61.000 millones de parámetros totales y 3.900 millones activos, capaz de sintetizar voz, clonar voces, transcribir, traducir voz, conversar sobre audio y generar efectos sonoros.

La relevancia de esta versión radica en que permite ejecutar localmente en Mac un modelo de audio de gran tamaño manteniendo los valores cuantizados de los expertos tal como los publicó Zyphra, sin recuantizarlos, mientras los pesos densos permanecen en bfloat16. El repositorio ocupa 70 GB y, según la propia model card, no cabe en un Mac de 64 GB, por lo que el requisito práctico es un equipo con 96 GB de memoria unificada o más.

Es importante señalar que esta conversión no se ha ejecutado de forma completa en generación de voz real: la validación se hizo capa por capa contra el código de referencia de Zyphra, con una coincidencia del 94,2 % en las predicciones de audio y del 100 % en las de texto en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de audio, 48 capas |
| Parametros totales | 61.000 millones (según model card); 18.055.497.152 según metadatos del Hub |
| Parametros activos | 3.900 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en los expertos (valores originales de Zyphra, sin recuantizar); pesos densos en bfloat16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx-audio) |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Small de Zyphra emplea una arquitectura de mezcla de expertos orientada a audio, con 61.000 millones de parámetros totales y 3.900 millones activos por token, distribuidos en 48 capas. Esta conversión de mlx-community mantiene intactos los valores cuantizados a 8 bits de los expertos publicados por Zyphra y conserva los pesos densos en bfloat16, lo que reduce el peso en memoria sin volver a cuantizar los expertos.

La conversión se realizó desde la revisión `80f532a0f8dbc597f04b5858cacd275b03902b6f` del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) con control de prosodia mediante etiquetas como `[laughs]` o `[pause:1.5]`.
- Clonación de voz a partir de audio de referencia de entre 1 y 240 segundos.
- Diálogos multi-hablante mediante listas de clips de referencia y etiquetas `[speaker:1]`, `[speaker:2]`.
- Control de estilo de voz mediante el parámetro `instruct`.
- Reconocimiento automático de voz (transcripción) de audio de hasta 300 segundos por llamada.
- Traducción de voz entre idiomas.
- Conversación sobre audio (chat multimodal con entrada de audio).
- Generación de efectos sonoros a partir de descripciones textuales.
- Soporte multilingüe.
- No se menciona soporte de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Audiolibros y narración local en Mac: el modelo puede generar voz con control de pausas y expresiones mediante etiquetas, ejecutándose íntegramente en Apple Silicon sin depender de servicios en la nube.
- Clonación de voz para doblaje: con clips de referencia de 1 a 240 segundos y el parámetro `instruct`, se puede replicar el timbre de un hablante autorizado para doblar contenido en varios idiomas.
- Traducción de contenido hablado: la función `translate` permite convertir audio en un idioma a voz en otro, útil para localización de pódcasts o vídeos.
- Generación de diálogos sintéticos: usando listas de clips de referencia y etiquetas de hablante, se pueden producir conversaciones multi-voz para entrenamiento de modelos de diálogo o pruebas de sistemas de atención al cliente.
- Transcripción de reuniones y entrevistas: la función `transcribe` procesa audio de hasta 300 segundos por llamada, adecuada para notas de voz y segmentos de reunión.
- Diseño de sonido para prototipos: `generate_sound` permite crear efectos sonoros descritos en texto (por ejemplo, lluvia sobre un tejado de hojalata) para prototipado rápido en desarrollo de videojuegos o aplicaciones.
- Análisis y descripción de audio: la función `chat` permite hacer preguntas sobre un archivo de audio, útil para indexación semántica o accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la validación de la conversión frente al código de referencia de Zyphra: con pesos densos en float32 las diferencias de logits son de 0,0007 como máximo y todas las elecciones top coinciden; en bfloat16 tal como se distribuye, la coincidencia es del 94,2 % en predicciones de audio y del 100 % en predicciones de texto.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 70 GB y, según la model card, no cabe en un Mac de 64 GB; se recomienda un Mac con 96 GB de memoria unificada o más.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior. No se mencionan GPU NVIDIA para esta conversión, que está orientada a MLX.
- Cabe en GPU de consumo: no en configuraciones típicas de 24-48 GB; requiere equipos Apple de gama alta.
- Opciones de despliegue: mlx-audio (instalación desde la rama `zonos3-small` del repositorio de cguldogan, ya que el port no está en una release). Existe una versión de 4 bits en `mlx-community/ZONOS3-Small-nvfp4` probada de extremo a extremo.
- Latencia y throughput: no medidas; la model card indica explícitamente que la velocidad no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlx-community/ZONOS3-Small-8bit | 61B totales / 3,9B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/ZONOS3-Small-nvfp4 | 61B totales / 3,9B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Zyphra/ZONOS3-Small | 61B totales / 3,9B activos | no disponible | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión no se ha ejecutado de forma completa en generación de voz: no se ha generado audio con ella y la velocidad no está medida.
- El repositorio ocupa 70 GB y no cabe en un Mac de 64 GB; se necesita un equipo con 96 GB o más de memoria unificada.
- No incluye el normalizador de texto de Zyphra (escritura de números como palabras cuando su lectura importa).
- No soporta texto en streaming hacia una locución en curso ni la continuación de audio existente.
- La transcripción está limitada a 300 segundos por llamada.
- La clonación de voz requiere permiso sobre la voz de referencia, según advierte la propia model card.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- La instalación depende de una rama no publicada en release de mlx-audio, lo que implica menor estabilidad que una versión oficial.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/ZONOS3-Small-8bit
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Versión 4 bits: https://huggingface.co/mlx-community/ZONOS3-Small-nvfp4
- Repositorio mlx-audio (rama zonos3-small): https://github.com/cguldogan/mlx-audio@zonos3-small
