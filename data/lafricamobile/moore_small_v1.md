# LAfricaMobile/moore_small_V1

## Resumen

`moore_small_V1` es un modelo de reconocimiento automático del habla (ASR) desarrollado por LAfricaMobile mediante ajuste fino de `openai/whisper-small`. Su propósito es transcribir audio en lengua moore (también conocida como mossi), un idioma de la familia voltaico-nigeriana hablado mayoritariamente en Burkina Faso, para el que existen pocos recursos de reconocimiento de voz de calidad. El modelo parte de los 241,7 millones de parámetros de Whisper Small y se ha entrenado sobre el corpus `abdouaziiz/moore_clean`.

La ficha pública declara un WER de aproximadamente 0,1004 (10,04 %) sobre el conjunto de datos de entrenamiento/evaluación `abdouaziiz/moore_clean`, un resultado que, aunque no verificado, resulta relevante para una lengua de bajos recursos. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y es compatible con la librería `transformers` y con endpoints de inferencia.

Su relevancia radica en que cubre un hueco poco atendido: la transcripción automática de una lengua africana con escasa representación en los grandes corpus multilingües, lo que permite construir aplicaciones de voz en moore sin depender de modelos genéricos que no la soportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | moore (mossi); no se declaran otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con 241,7 millones de parámetros, diseñado para recibir espectrogramas mel de audio de hasta 30 segundos y generar secuencias de tokens de texto. Se ha obtenido mediante ajuste fino supervisado del checkpoint base `openai/whisper-small` sobre el dataset `abdouaziiz/moore_clean`, según los metadatos de la model card (`generated_from_trainer`).

No se dispone de información sobre el número de tokens de audio utilizados, la composición exacta del dataset, la duración total de las grabaciones ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco consta el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del propio ajuste fino. El entrenamiento se registró con TensorBoard, pero los registros no están detallados en la información disponible.

## Capacidades

- Transcripción de audio a texto en lengua moore.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Compatible con la librería `transformers` y con endpoints de inferencia de Hugging Face.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingüe más allá del moore.
- No se declara modo de pensamiento (etiquetas think), visión ni audio adicional.

## Casos de uso

- Transcripción de reuniones comunitarias en moore: el modelo convierte grabaciones de audio en texto para actas y documentación, aprovechando su ajuste específico a la lengua.
- Subtitulado de contenido audiovisual local: permite generar subtítulos en moore para vídeos educativos o informativos dirigidos a hablantes de esta lengua.
- Atención ciudadana por voz: integración en servicios de atención telefónica o mensajería de voz para transcribir consultas de usuarios en moore antes de derivarlas a un operador.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones o anuncios en moore.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de la lengua moore y para ampliar datasets de bajos recursos.
- Educación y alfabetización: transcripción de clases o materiales orales en moore para su posterior traducción o indexación.
- Archivado de patrimonio oral: digitalización y transcripción de grabaciones de tradición oral en moore para su preservación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | abdouaziiz/moore_clean | WER | 0,1004 (10,04 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros, la inferencia en fp32 ronda los 1 GB de pesos, y en fp16 aproximadamente 0,5 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y también en A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se ha confirmado en la información disponible.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia de Hugging Face; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAfricaMobile/moore_small_V1 | 241,7 M | no disponible (audio 30 s) | WER 10,04 % en `abdouaziiz/moore_clean` (no verificado) | apache-2.0 | Gated en Hugging Face |
| openai/whisper-small | 244 M | audio 30 s | no disponible en la información | MIT (según el modelo base) | Público en Hugging Face |
| Otros modelos ASR para lenguas africanas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El WER declarado (10,04 %) no está verificado y procede del propio autor; puede no reflejar el rendimiento en audio fuera del dataset de entrenamiento.
- El modelo está ajustado exclusivamente a moore; no se declara soporte para otros idiomas y su uso fuera de esa lengua no está garantizado.
- Riesgo de alucinación en transcripciones: como todo modelo generativo de ASR, puede producir texto plausible pero incorrecto en audio ruidoso o con acentos no vistos.
- Sesgos conocidos: no disponible; el dataset de entrenamiento puede no representar toda la variación dialectal del moore.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No se declaran requisitos de atribución adicionales ni cláusulas de uso responsable más allá de la licencia.
- Para producción, conviene validar el WER en datos propios y considerar el tamaño del dataset de entrenamiento, no detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/moore_small_V1
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/abdouaziiz/moore_clean
- Perfil del autor: https://huggingface.co/LAfricaMobile
