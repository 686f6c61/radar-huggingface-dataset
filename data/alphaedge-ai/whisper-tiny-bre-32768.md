# alphaedge-ai/whisper-tiny-bre-32768

## Resumen

whisper-tiny-bre-32768 es un modelo de reconocimiento automático del habla (ASR) derivado de openai/whisper-tiny, adaptado al bretón mediante la técnica de *trimming* de vocabulario. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 51.865 tokens a 32.768, lo que se traduce en una disminución del 36,82 % en el tamaño del vocabulario y del 19,42 % en el número de parámetros (de 37.760.640 a 30.427.392). El objetivo es ofrecer un modelo ASR ligero y de bajo consumo de memoria para una única lengua de bajos recursos, el bretón, manteniendo un rendimiento cercano al del modelo original.

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcripción y traducción de voz. Este derivado no reentrena el modelo: únicamente recorta las filas del vocabulario no utilizadas para el bretón, conservando los pesos restantes. Por ello, el modelo sigue dependiendo de la calidad del whisper-tiny original y de la cobertura del bretón en su entrenamiento.

Su relevancia actual es doble: por un lado, demuestra un flujo de trabajo reproducible para adaptar modelos multilingües a lenguas minoritarias sin coste de entrenamiento; por otro, ofrece una alternativa de 0,1 GB de repositorio que cabe en cualquier entorno, incluso en CPU, para transcripción de bretón en aplicaciones de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 30.427.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | safetensors en precisión original; no se documentan variantes GGUF/INT8 en la model card |
| Idiomas soportados | bretón (br); el resto de lenguas puede degradarse por el recorte de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper: un encoder de audio que convierte espectrogramas mel en representaciones y un decoder autorregresivo que genera tokens de texto. Whisper se entrenó originalmente con 680.000 horas de audio débilmente supervisado (paper arXiv:2212.04356), y whisper-tiny es la variante más pequeña de la familia, con unos 39 millones de parámetros en su versión original.

Este derivado no añade entrenamiento nuevo. Aplica *trimming*: se seleccionan los tokens del vocabulario realmente útiles para el bretón a partir de 54.409 textos del dataset lbourdois/fineweb-2-trimming, se recortan las filas correspondientes de las matrices de embeddings y de la proyección de salida, y se conserva el resto de pesos. El resultado es un modelo más pequeño y con menor huella de memoria, pero sin cambios en el mecanismo de atención ni en el preprocesado de audio (16 kHz, ventanas de 30 s).

## Capacidades

- Transcripción de voz a texto en bretón con el pipeline `automatic-speech-recognition` de transformers.
- Reconocimiento de audio en formato array o fichero, con remuestreo obligatorio a 16 kHz.
- Soporte de la tarea `transcribe` y del parámetro `language="breton"` en `generate_kwargs`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No incluye tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- Capacidad multilingüe limitada: el recorte de vocabulario elimina tokens de otras lenguas, por lo que la transcripción fuera del bretón puede degradarse.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Transcripción de archivos de audio en bretón para radios comunitarias o podcasts: el modelo procesa ventanas de 30 s y devuelve texto plano, suficiente para generar subtítulos en un idioma con pocos recursos.
- Archivado y búsqueda de patrimonio oral: digitalización de entrevistas o grabaciones dialectales en bretón, con un modelo de 0,1 GB que puede ejecutarse en servidores modestos.
- Aplicaciones educativas de aprendizaje del bretón: transcripción de ejercicios orales de alumnos para comparar con la respuesta esperada.
- Prototipado rápido en CPU: al caber en cualquier portátil, permite validar un pipeline ASR antes de invertir en un modelo mayor.
- Investigación en lenguas minoritarias: base para experimentos de *trimming* o *fine-tuning* con vocabularios reducidos.
- Despliegue en dispositivos con poca memoria: el recorte del 19,42 % en parámetros reduce la huella frente a whisper-tiny original, útil en entornos embebidos o contenedores pequeños.
- Integración en servicios de accesibilidad: subtitulado en directo de eventos en bretón con latencia baja gracias al tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 30,4 M de parámetros; en la práctica, menos de 500 MB con overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias y aportan poco por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en GTX 1050, RTX 3050, RTX 4060 o superiores, y también en CPU.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, endpoints de Hugging Face; no se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real o más rápida en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-bre-32768 | 30,4 M | ventanas de 30 s | bretón | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | ventanas de 30 s | multilingüe (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | ventanas de 30 s | multilingüe | Apache 2.0 | Hugging Face |

Frente a whisper-tiny, este derivado sacrifica cobertura multilingüe a cambio de un 19,42 % menos de parámetros y un 36,82 % menos de vocabulario, con rendimiento esperado similar en bretón. Frente a whisper-base, ofrece menor precisión general pero una huella mucho menor.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otras lenguas: la transcripción fuera del bretón puede ser incorrecta o fallar.
- No hay evaluación publicada de la calidad en bretón; el rendimiento real puede diferir del whisper-tiny original.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencios largos o segmentos musicales.
- Sesgos heredados del entrenamiento original de Whisper, con posible infrarrepresentación de variedades dialectales del bretón.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de *trimming*.
- El modelo no incluye detección de idioma fiable tras el recorte; se recomienda fijar `language="breton"` explícitamente.
- Repositorio con 34 descargas y 0 likes: poca validación comunitaria, sin garantías de mantenimiento.
- No se documentan pesos cuantizados ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-bre-32768
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
