# d06921018/whisper-large-v2-hakka-hat4

## Resumen
`whisper-large-v2-hakka-hat4` es un ajuste fino de OpenAI Whisper large-v2 para reconocimiento automatico del habla en hakka de Taiwan (variantes sixian, nansixian y haillu), con salida en caracteres chinos hakka. Lo publica el usuario d06921018 en Hugging Face y se apoya en los corpus de FormoSpeech. Resuelve un hueco de cobertura: Whisper original no reconoce de forma fiable esta lengua minoritaria de Taiwan, mientras que este modelo se ha entrenado especificamente con unas 310.000 frases de 3 a 30 segundos.

El modelo mantiene la arquitectura encoder-decoder de Whisper large-v2 (1.543.304.960 parametros) y la interfaz estandar de transformers, por lo que sustituye al modelo base sin cambios de pipeline. En la evaluacion del autor sobre `formospeech/hakkaradio_news_clean` obtiene un CER normalizado del 5,53 % en sixian y del 7,61 % en haillu, lo que lo hace inmediatamente util para transcripcion de audio en hakka dentro de flujos ya basados en Whisper.

Aunque la model card esta en chino, la ficha se redacta con datos verificables de la publicacion. El modelo no declara licencia en el repositorio, lo que condiciona su uso comercial hasta que el autor la aclare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v2 (encoder-decoder transformer) |
| Parametros totales | 1.543.304.960 (~1,54 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de 30 segundos (limite nativo de Whisper) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Hakka (sixian, nansixian y haillu); token de idioma `zh` |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento
Es un fine-tuning completo de `openai/whisper-large-v2`, un modelo transformer encoder-decoder con 1.543.304.960 parametros que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos. El entrenamiento utilizo cuatro conjuntos de FormoSpeech: `hat_asr_sixian_reading_clean`, `hat_asr_sixian_broadcast_clean`, `hat_asr_nansixian_reading_clean` y `hat_asr_hailu_reading_clean`, filtrando solo frases de entre 3 y 30 segundos, con un total de 310.042 frases.

La configuracion fue de 5 epocas (3.030 pasos), learning rate 0,0001, batch efectivo 512 y optimizador schedule-free RAdam. El token de idioma empleado durante el entrenamiento es `zh`, y el codigo de entrenamiento deriva de `txya900619/whisper-finetune-hakka`. No se indica el numero total de tokens de audio ni si se aplicaron tecnicas adicionales como decodificacion especulativa o attention linear. La evaluacion se hizo con el ultimo checkpoint, sin seleccion de modelo con el conjunto de test.

## Capacidades
- Reconocimiento automatico del habla en hakka de Taiwan en las variantes sixian, nansixian y haillu, con transcripcion directa a caracteres han.
- Transcripcion de audio de hasta 30 segundos por ventana, que es el limite nativo del modelo.
- Integracion directa mediante la libreria transformers, compatible con la API de pipeline (`automatic-speech-recognition`).
- Compatibilidad con el processor original de `openai/whisper-large-v2`, lo que permite cargar solo los pesos ajustados.
- Endpoints compatibles declarados en los metadatos del Hub.
- No se documentan capacidades de traduccion, tool calling, vision ni reasoning multi-paso: es un modelo puramente ASR.

## Casos de uso
- Transcripcion de archivos de radio y television en hakka: el modelo se ha evaluado precisamente sobre `formospeech/hakkaradio_news_clean`, un conjunto de noticias de radio; encaja en pipelines de archivado y subtitulado de medios.
- Generacion de subtitulos para contenidos en lenguas minoritarias: dividiendo el audio en segmentos de hasta 30 segundos y pasandolos por el pipeline, se obtienen subtitulos en caracteres hakka para difusion o archivo.
- Accesibilidad y documentacion linguistica: util para investigadores que quieran transcribir entrevistas o corpus orales en sixian, nansixian o haillu sin entrenar un modelo desde cero.
- Sustitucion directa de Whisper large-v2 en pipelines existentes: al mantener la misma arquitectura y el mismo processor, basta cambiar el identificador del modelo y fijar `language="zh"` para pasar a obtener salida hakka en un sistema que ya usaba Whisper.
- Prototipado rapido de aplicaciones de voz: el pipeline de transformers permite montar un servidor de transcripcion en pocas lineas, adecuado para demos y validaciones internas.
- Investigacion comparativa sobre ASR de lenguas minoritarias: el autor documenta como volver al modelo original para comparar; el ajuste sirve como linea base reproducible en evaluaciones de CER.

## Benchmarks y rendimiento

Evaluacion sobre el test split de `formospeech/hakkaradio_news_clean` (dataset no visto en entrenamiento):

| Variante | Frases evaluadas | CER normalizado (%) | CER (%) |
|---|---|---|---|
| Hakka_Hailu | 3.317 | 7,61 | 11,95 |
| Hakka_Sixian | 1.343 | 5,53 | 9,89 |

El CER normalizado elimina los signos `. ? ! ; , ， 。 ？ ！` y los espacios, y convierte a minusculas el texto en ingles. Se excluyeron las frases de mas de 30 segundos (10 en haillu y 167 en sixian). No hay comparacion directa con el modelo base ni con otros sistemas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos, mas overhead de activaciones y buffers, lo que en la practica exige del orden de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como RTX 2060/3050 de 6-8 GB, RTX 3060 12 GB, RTX 4070 o superiores; en centro de datos, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16; con cuantizacion de 8 bits el consumo baja a unos 2 GB, aunque el repo no publica pesos cuantizados.
- Opciones de despliegue: `transformers` (pipeline o carga manual con `WhisperForConditionalGeneration`), y en principio herramientas compatibles con Whisper como WhisperX o whisper.cpp si se convierte a GGUF; no se ofrecen checkpoints GGUF en el repositorio.
- Latencia y throughput: no disponible; el autor no publica mediciones. Con large-v2 en fp16 sobre GPU moderna suele ser del orden de decenas de veces tiempo real, pero no es un dato confirmado para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v2-hakka-hat4 | 1.543.304.960 | 30 s por ventana | CER norm. 5,53 % (sixian) y 7,61 % (haillu) | no disponible | Hugging Face |
| openai/whisper-large-v2 | 1.550 millones (1,54B) | 30 s por ventana | No orientado a hakka; no hay CER publicado para esta lengua | MIT (modelo base de OpenAI) | Hugging Face |
| whisper-large-v2-hakka-hat (posible variante anterior del mismo autor) | no disponible | 30 s | no disponible | no disponible | Referencia indirecta en el nombre del repo, sin datos confirmados |

El modelo base es la referencia natural de comparacion, pero la informacion disponible no incluye su CER en hakka, por lo que la comparativa cuantitativa queda limitada a los datos del propio ajuste.

## Limitaciones y advertencias
- Audio limitado a 30 segundos por ventana: las frases mas largas deben segmentarse; el propio autor excluye las de mas de 30 segundos de la evaluacion.
- El repositorio no declara licencia, por lo que no puede asumirse uso comercial libre hasta que el autor la especifique. El modelo base Whisper large-v2 es MIT, pero el ajuste no hereda necesariamente esa declaracion si el autor no la incluye.
- No hay evaluacion de sesgos ni de alucinacion en la model card; como todo Whisper, existe riesgo de inserciones hallucinadas en audio ruidoso o silencioso.
- Solo cubre hakka de Taiwan en variantes sixian, nansixian y haillu; no se documenta soporte para otras lenguas ni para otras variantes de hakka.
- La evaluacion se realiza unicamente sobre noticias de radio limpias, por lo que el rendimiento en audio conversacional, ruidoso o con distancia de microfono es desconocido.
- El token de idioma es `zh`, lo que puede confundir a usuarios que esperen un idioma `hak`; hay que respetar la configuracion indicada por el autor.
- No se publican cuantizaciones ni pesos optimizados para CPU, lo que limita el despliegue en entornos sin GPU.

## Enlaces
- Hugging Face: https://huggingface.co/d06921018/whisper-large-v2-hakka-hat4
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Repositorio de codigo de entrenamiento: https://github.com/txya900619/whisper-finetune-hakka
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/formospeech/hat_asr_sixian_reading_clean
  - https://huggingface.co/datasets/formospeech/hat_asr_sixian_broadcast_clean
  - https://huggingface.co/datasets/formospeech/hat_asr_nansixian_reading_clean
  - https://huggingface.co/datasets/formospeech/hat_asr_hailu_reading_clean
- Dataset de evaluacion: https://huggingface.co/datasets/formospeech/hakkaradio_news_clean
