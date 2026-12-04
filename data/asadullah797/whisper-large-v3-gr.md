# asadullah797/whisper-large-v3-gr

## Resumen

Whisper large-v3 el - Asad es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-large-v3, especializado en el idioma griego (codigo ISO `el`). Lo desarrolla el usuario asadullah797 y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y conserva sus 1.543 millones de parametros, por lo que mantiene la misma huella de inferencia que el modelo base.

El problema que aborda es la mejora de la transcripcion de audio en griego mediante un ajuste supervisado sobre el corpus Common Voice 27.0 de Mozilla Foundation. Frente al modelo multilingue original, un ajuste especifico de idioma suele reducir la tasa de error en dominios y acentos poco representados en el entrenamiento original.

Es relevante para quienes necesitan transcripcion en griego con un modelo de pesos abiertos y licencia permisiva, desplegable con la libreria transformers y compatible con endpoints de inferencia. La informacion publicada por el autor es escasa: la model card esta generada automaticamente y no incluye resultados de evaluacion ni detalles sobre la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, heredada de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a traves de herramientas externas) |
| Idiomas soportados | griego (el) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3: un encoder transformer que procesa espectrogramas mel logaritmicos de audio y un decoder autorregresivo que genera tokens de transcripcion. El modelo base emplea atencion multi-cabeza estandar y una ventana de audio de 30 segundos por segmento, con capacidad multilingue y de deteccion de idioma.

El ajuste fino se realizo sobre el dataset Common Voice 27.0 de Mozilla Foundation, restringido al idioma griego. Los hiperparametros documentados son: tasa de aprendizaje de 1e-5, tamano de lote efectivo de 16 (batch 8 con 2 pasos de acumulacion de gradiente), optimizador AdamW con betas (0.9, 0.999), scheduler lineal con 500 pasos de calentamiento y 4000 pasos de entrenamiento totales. Se uso precision mixta nativa (AMP) y semilla 42. El framework de entrenamiento fue Transformers 4.57.6 sobre PyTorch 2.8.0. No se documenta el numero de tokens de audio procesados ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en ASR).

## Capacidades

- Reconocimiento automatico del habla (ASR) en griego, con salida de texto transcrito.
- Transcripcion de audio de hasta 30 segundos por segmento, con posibilidad de procesar audios mas largos mediante segmentacion.
- Deteccion de marcas temporales a nivel de segmento (heredada de la arquitectura Whisper).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo puramente de transcripcion).
- Capacidades multilingues: limitadas al griego tras el ajuste fino; el comportamiento en otros idiomas no esta documentado.
- Capacidades especiales (modo thinking, vision, audio de entrada): unicamente entrada de audio y salida de texto.

## Casos de uso

- Transcripcion de reuniones y entrevistas en griego: el modelo convierte audio en texto con marcas temporales, util para generar actas y resumenes posteriores en entornos corporativos griegos.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline de segmentacion de audio, permite generar subtitulos en griego para videos, formacion interna o medios de comunicacion.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones telefonicas griegas para analisis de calidad, busqueda de palabras clave y cumplimiento normativo.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en griego, como podcasts o clases grabadas.
- Investigacion linguistica y corpus: construccion de corpus de habla griega transcrita a partir de grabaciones, aprovechando la licencia Apache 2.0 para uso academico y comercial.
- Documentacion clinica o legal dictada: transcripcion de notas de voz en griego en flujos donde se requiere un modelo desplegable en infraestructura propia por motivos de privacidad.
- Sistemas de busqueda sobre audio: indexacion de archivos de audio griegos mediante transcripcion previa, habilitando busqueda por texto.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 3-4 GB para los pesos de 1.543 millones de parametros, mas memoria para activaciones y buffers de audio; en la practica se recomienda al menos 8 GB para trabajar con comodidad.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegue en servidor; RTX 4090 o RTX 3090 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores), especialmente con cuantizacion o fp16.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM con soporte de audio, Hugging Face Inference Endpoints, y conversiones a otros formatos mediante herramientas de la comunidad (no documentadas por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asadullah797/whisper-large-v3-gr | 1.543 M | 30 s por segmento | Griego | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | 30 s por segmento | Multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por segmento | Multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | Multilingue | Apache 2.0 | Hugging Face |

El ajuste especifico para griego puede superar al modelo base en ese idioma, pero no hay datos publicados que lo confirmen. Frente a whisper-medium y whisper-small, este modelo ofrece mayor capacidad a costa de mas VRAM y menor velocidad de inferencia.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no incluye evaluacion ni descripcion de usos previstos; la calidad real del ajuste no esta verificada publicamente.
- Solo se ha ajustado para griego; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento comun en la familia Whisper.
- Sesgos potenciales derivados del corpus Common Voice 27.0: posible infrarrepresentacion de acentos regionales, hablantes mayores o audio de baja calidad.
- La ventana de 30 segundos por segmento requiere segmentacion previa para audios largos, lo que puede introducir errores en los cortes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de Common Voice para la redistribucion de datos derivados.
- No se documentan limitaciones especificas de contexto o idioma mas alla de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asadullah797/whisper-large-v3-gr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset Common Voice 27.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_27_0
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
