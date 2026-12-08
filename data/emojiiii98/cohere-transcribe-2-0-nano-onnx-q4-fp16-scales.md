# emojiiii98/cohere-transcribe-2.0-nano-onnx-q4-fp16-scales

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por Cohere Labs y distribuido bajo licencia Apache 2.0. Esta ficha concreta, publicada por el usuario emojiiii98, no es el modelo original sino una conversion a ONNX con cuantizacion mixta: pesos de convolucion y de las proyecciones de embedding y salida en 4 bits por canal, con escalas de matmul almacenadas en FP16 y convertidas a FP32 antes de su uso. El objetivo es permitir inferencia directamente en el navegador mediante ONNX Runtime Web con backend WebGPU.

El paquete completo ocupa 247,73 MB repartidos en seis ficheros: tres grafos ONNX (encoder, inicializacion de cache y decoder) y sus correspondientes ficheros de pesos externos, mas unos 2 MB de configuracion, tokenizer y tablas del frontend. La arquitectura subyacente es la del modelo base de Cohere Labs, orientada a transcripcion de audio mono a 16 kHz sin alineamiento temporal ni marcas de tiempo en la salida.

La relevancia de esta version radica en que demuestra que un modelo ASR de calidad razonable puede ejecutarse en un navegador de escritorio con aceleracion WebGPU, sin servidor ni GPU dedicada en el lado del cliente. Las validaciones publicadas por el autor, sobre 60 clips de habla leida, muestran un WER del 2,23% en LibriSpeech test-clean (ingles) y un CER del 8,14% en AISHELL-1 (mandarin), con un WER del 10,11% en 11 idiomas de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atencion cruzada cacheada (modelo base Cohere Transcribe 2.0 Nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por canal en pesos de convolucion, embedding compartido y proyeccion de salida; escalas de matmul en FP16 con cast a FP32; resto de pesos sin especificar |
| Idiomas soportados | no disponible en la model card; las validaciones cubren ingles, mandarin, japones, coreano y 11 idiomas de FLEURS |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (.onnx_data), tablas de frontend en FP32 (frontend.f32) |
| Tamano del paquete | 247,73 MB (grafos ONNX mas pesos externos); ~2 MB adicionales de configuracion y tokenizer |
| Entrada de audio | Mono, 16 kHz, ajustes del extractor de caracteristicas en processor_config.json |
| Salida | Texto sin alineamiento de palabras ni marcas de tiempo |
| Runtime objetivo | ONNX Runtime Web con WebGPU |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de Cohere Labs. La exportacion ONNX divide la inferencia en tres grafos secuenciales: `encoder_model` procesa el audio de entrada, `cache_init_model` inicializa la cache de atencion cruzada y `decoder_model` genera un token por paso manteniendo la cache de auto-atencion entre iteraciones. Este esquema de decodificacion autoregresiva token a token es el que permite la ejecucion en navegador con estado persistente entre llamadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta conversion solo documenta el proceso de cuantizacion: pesos de 4 bits por canal para convoluciones, embedding compartido y proyeccion de salida, con escalas de las matmuls cuantizadas almacenadas en FP16 y promovidas a FP32 antes de cada operacion para preservar precision numerica. La conversion deriva de una exportacion ONNX directa del repositorio de whisperian, a su vez basada en el modelo original de Cohere Labs.

## Capacidades

- Transcripcion de voz a texto en ingles, mandarin, japones, coreano y otros idiomas cubiertos por los fixtures de FLEURS.
- Decodificacion verbatim codiciosa (greedy) con el idioma conocido de antemano; el paquete incluye prompts de idioma en `manifest.json`.
- Ejecucion completa en navegador mediante ONNX Runtime Web y WebGPU, sin backend remoto.
- Inferencia con cache de atencion cruzada y de auto-atencion para decodificacion incremental token a token.
- Procesamiento de audio mono a 16 kHz con el extractor de caracteristicas original.
- No soporta alineamiento de palabras ni marcas de tiempo en esta exportacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion en el navegador sin servidor: aplicaciones web que graban audio del microfono y lo transcriben localmente con WebGPU, evitando enviar datos de voz a un backend y reduciendo costes de infraestructura.
- Subtitulado de reuniones en tiempo real en herramientas de videoconferencia basadas en web, aprovechando la decodificacion incremental con cache para procesar fragmentos de audio conforme llegan.
- Dictado por voz en editores y formularios web: el modelo convierte el habla en texto dentro de la propia pagina, lo que permite ofrecer accesibilidad sin depender de APIs externas.
- Procesamiento por lotes en el cliente para aplicaciones de notas de voz: el usuario graba una nota y la transcripcion se genera en su dispositivo, manteniendo la privacidad del contenido.
- Prototipado rapido de pipelines ASR: investigadores pueden integrar los tres grafos ONNX en notebooks o scripts de Python con onnxruntime para evaluar el modelo sin montar un servidor de inferencia.
- Aplicaciones educativas y de aprendizaje de idiomas que necesitan transcripcion multilingue (ingles, mandarin, japones, coreano) en el navegador, con el prompt de idioma adecuado seleccionado desde `manifest.json`.
- Demos y pruebas de concepto de WebGPU en entornos con GPU de escritorio, donde el modelo sirve como referencia de ASR cuantizado de menos de 250 MB.

## Benchmarks y rendimiento

Validacion publicada por el autor sobre Chromium con WebGPU y una NVIDIA GeForce RTX 4090, decodificacion greedy verbatim con idioma conocido, comparando contra transcripciones humanas en 60 clips de habla leida:

| Subconjunto | Metrica | Resultado |
|---|---|---|
| AISHELL-1 test, 16 hablantes de mandarin | CER | 8,14% (21/258) |
| LibriSpeech test-clean, 16 hablantes de ingles | WER | 2,23% (8/359) |
| Cohere FLEURS fixtures, 11 idiomas | WER | 10,11% (73/722) |
| Cohere FLEURS fixtures, mandarin, japones y coreano | CER | 15,68% (61/389) |

No se han publicado resultados de benchmarks adicionales ni comparaciones directas con otros modelos en la informacion disponible. No se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete de pesos ocupa 247,73 MB, por lo que la huella en memoria es moderada, pero depende del runtime y de las activaciones intermedias.
- GPU recomendadas: el autor valido con una NVIDIA GeForce RTX 4090 bajo Chromium WebGPU. Cualquier GPU con soporte WebGPU estable deberia poder ejecutar el modelo, aunque el rendimiento no esta documentado.
- GPU de consumo: si, el tamano del paquete sugiere que cabe en GPU de consumo con WebGPU; no se especifican modelos concretos ni minimos.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador (Chromium); tambien es posible usar onnxruntime en Python u otros entornos que soporten ONNX con pesos externos, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX Q4 FP16 scales (esta ficha) | no disponible | no disponible | ONNX cuantizado | Apache 2.0 | Si, via WebGPU |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | No documentado |
| whisperian/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | ONNX | no disponible | No documentado |
| melser/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | ONNX | no disponible | No documentado |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. Las alternativas listadas son conversiones del mismo modelo base, no modelos distintos.

## Limitaciones y advertencias

- La salida no incluye alineamiento de palabras ni marcas de tiempo, lo que limita su uso en subtitulado sincronizado o analisis temporal fino.
- La decodificacion validada es greedy verbatim con el idioma conocido de antemano; no se documenta el comportamiento con deteccion automatica de idioma ni con decodificacion beam search.
- Los resultados de validacion se obtuvieron sobre solo 60 clips de habla leida con una RTX 4090; el rendimiento en audio espontaneo, ruidoso o con acentos no esta caracterizado.
- El CER del 15,68% en mandarin, japones y coreano de FLEURS indica un rendimiento notablemente inferior en esos idiomas frente al ingles.
- No se documentan sesgos conocidos, riesgo de alucinacion ni comportamiento en dominios especificos; al ser un modelo ASR, los errores tipicos son sustituciones, omisiones e inserciones de palabras.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a `LICENSE` y `NOTICE.md` para la atribucion de los componentes upstream; conviene revisarlos antes de redistribuir.
- El modelo es una conversion no oficial de un tercero, no una publicacion de Cohere Labs; la calidad de la cuantizacion y la integridad de los grafos dependen del autor de la conversion.
- La ruta de despliegue documentada esta limitada a ONNX Runtime Web con WebGPU en Chromium; otros navegadores o backends no estan validados.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/emojiiii98/cohere-transcribe-2.0-nano-onnx-q4-fp16-scales
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportacion ONNX directa de referencia: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx/tree/8b08c53298bcb9277bd25bdc16f86126a27a9449
- Conversion de whisperian: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
