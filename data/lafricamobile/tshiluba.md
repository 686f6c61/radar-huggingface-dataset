# LAfricaMobile/tshiluba

## Resumen

Tshiluba es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino de `openai/whisper-small` sobre el conjunto de datos `abdouaziz/tshiluba`, publicado por LAfricaMobile. Su propósito es transcribir audio en tshiluba, una lengua bantú hablada principalmente en la República Democrática del Congo, para la que existen muy pocos recursos de voz etiquetados y prácticamente ningún modelo ASR específico de código abierto.

El modelo conserva la arquitectura Whisper-small (transformer encoder-decoder con 241.734.912 parámetros) y se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar las condiciones en Hugging Face. Con un WER declarado de 0,1515 sobre el dataset de evaluación, resulta relevante como punto de partida para aplicaciones de transcripción y para la investigación en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a tshiluba) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR multilingüe que procesa espectrogramas log-Mel de ventanas de 30 segundos. El ajuste fino se realizó con la librería `transformers` (marcado como `generated_from_trainer`) sobre el dataset `abdouaziz/tshiluba`, con seguimiento mediante TensorBoard.

No se dispone de información detallada sobre el número de tokens de audio, la composición del dataset, la duración total de las grabaciones ni si se aplicaron técnicas de regularización, aumentación de datos o ajuste con decodificación con prefijo de idioma. Tampoco consta si se empleó algún esquema de evaluación adicional al WER declarado.

## Capacidades

- Transcripción de audio a texto en tshiluba.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Compatible con la librería `transformers` y con endpoints de inferencia (`endpoints_compatible`).
- No consta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el ajuste está orientado a una única lengua.

## Casos de uso

- Transcripción de grabaciones de radio comunitaria en tshiluba: el modelo convierte audio de programas locales en texto para archivo o subtitulado, aprovechando que Whisper-small procesa ventanas de 30 segundos sin necesidad de GPU de gran tamaño.
- Digitalización de entrevistas y testimonios orales: investigadores y ONG pueden transcribir corpus de historia oral en tshiluba para su posterior análisis lingüístico o etnográfico.
- Subtitulado de vídeos educativos y sanitarios: permite generar subtítulos en tshiluba para contenidos formativos dirigidos a comunidades donde esta lengua es mayoritaria.
- Sistemas de atención ciudadana por voz: integrado en un pipeline de ASR más traducción o clasificación, puede canalizar consultas habladas en tshiluba hacia sistemas de gestión de casos.
- Evaluación lingüística y preservación: sirve como línea base para medir calidad de transcripción y comparar futuros modelos ASR en tshiluba.
- Prototipado de asistentes de voz de bajo coste: al ser un modelo de 241 millones de parámetros, puede desplegarse en infraestructura modesta para experimentar con interfaces conversacionales en tshiluba.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Automatic Speech Recognition | abdouaziz/tshiluba | WER | 0,1515 | No |

No se han publicado en la información disponible resultados comparativos con otros modelos ASR en tshiluba.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parámetros) más overhead de activaciones; en fp16 alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en práctica totalidad de GPU consumer actuales e incluso en CPU con latencia aceptable para audio corto.
- Opciones de despliegue: `transformers` (pipeline de ASR), servidores compatibles con endpoints de Hugging Face, y conversión a otros formatos de inferencia si se requiere (no documentada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en tshiluba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAfricaMobile/tshiluba | 241,7 M | 30 s (Whisper) | 0,1515 (declarado) | Apache 2.0 | Gated en Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | no disponible | MIT | Publico |
| openai/whisper-small (fine-tunes de otras lenguas bantúes) | ~241,7 M | 30 s | no disponible | variable | variable |

La comparación con otros ajustes específicos de tshiluba no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El WER declarado (0,1515) no está verificado y procede únicamente del autor; conviene reproducirlo antes de usarlo como referencia en producción.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar pipelines automatizados.
- No se documentan los idiomas soportados ni el comportamiento fuera de tshiluba; es previsible un rendimiento degradado en otras lenguas o en audio con ruido, acentos no representados o mezcla de idiomas.
- Riesgo de alucinación típico de Whisper en segmentos silenciosos o de baja calidad: pueden generarse transcripciones plausibles pero incorrectas.
- No hay información sobre sesgos, composición demográfica del dataset de entrenamiento ni evaluación por subgrupos (género, edad, dialecto).
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el dataset de origen (`abdouaziz/tshiluba`) no imponga restricciones adicionales.
- No se especifican requisitos de atribución ni limitaciones de redistribución más allá de las condiciones gated de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/tshiluba
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/abdouaziz/tshiluba
- Organización autora: https://huggingface.co/LAfricaMobile
