# afsfdsasad/promocut-kazakh-whisper

## Resumen

`afsfdsasad/promocut-kazakh-whisper` es una conversion de formato del modelo `shyngys879/kazakh-whisper-large-v3-turbo` al formato CTranslate2, pensada para su uso con la libreria faster-whisper sin dependencia de PyTorch. El autor del repositorio no ha reentrenado ni modificado los pesos: se trata exclusivamente de una conversion a `float16` mediante `ctranslate2.converters.TransformersConverter` (version 4.9.0 de CTranslate2). El merito del entrenamiento corresponde al autor del modelo original.

El modelo resuelve el reconocimiento automatico del habla (ASR) en kazajo, con soporte adicional para habla mixta kazajo/ruso segun indica la model card. Su relevancia practica esta en el formato: al estar en CTranslate2, permite inferencia en CPU con cuantizacion `int8` y en GPU sin cargar el stack de PyTorch, lo que reduce requisitos de memoria y simplifica el despliegue en produccion.

La arquitectura subyacente es Whisper large-v3-turbo de OpenAI, un modelo encoder-decoder transformer con aproximadamente 809 millones de parametros, afinado para kazajo. El repositorio ocupa 1,6 GB y se distribuye bajo licencia Apache-2.0. El caso de uso declarado por el autor es PromoCut, una herramienta que genera borradores de promociones televisivas a partir de episodios de series.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer), convertido a CTranslate2 |
| Parametros totales | no disponible en la informacion proporcionada (la arquitectura base large-v3-turbo ronda los 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | pesos convertidos a `float16`; la model card muestra uso con `compute_type="int8"` en CPU |
| Idiomas soportados | kazajo (`kk`); la model card menciona habla mixta kazajo/ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF); incluye `manifest.json` con checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo original es un afinado de Whisper large-v3-turbo, la variante destilada del decoder de Whisper large-v3 que reduce el numero de capas del decoder (de 32 a 4) manteniendo el encoder, lo que rebaja la latencia de decodificacion de forma notable. La tarea es ASR multilingue con deteccion de idioma y marcas de tiempo a nivel de palabra.

Este repositorio concreto no aporta entrenamiento nuevo: es una conversion de pesos a CTranslate2 en `float16` con la herramienta oficial de conversion. No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de afinado, ni si hubo etapas de RLHF o ajuste supervisado mas alla del fine-tuning estandar de Whisper. Tampoco se detallan innovaciones tecnicas adicionales del autor de la conversion. La unica aportacion tecnica del repositorio es el empaquetado para faster-whisper, que habilita inferencia sin PyTorch y cuantizacion en tiempo de ejecucion.

## Capacidades

- Transcripcion de audio a texto en kazajo, con soporte declarado para habla mixta kazajo/ruso.
- Marcas de tiempo a nivel de palabra (`word_timestamps=True` en la API de faster-whisper).
- Deteccion automatica de idioma heredada de Whisper, aunque el uso recomendado fija `language="kk"`.
- Inferencia en CPU con cuantizacion `int8` y en GPU sin PyTorch.
- Integracion directa con la libreria faster-whisper mediante `WhisperModel`.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Generacion de subtitulos para contenido audiovisual en kazajo: el modelo produce marcas de tiempo por palabra, utiles para subtitulos sincronizados en plataformas de video o emision.
- Postproduccion de series y promociones televisivas: es el caso declarado por el autor (PromoCut), donde la transcripcion alimenta la seleccion de fragmentos para promos.
- Indexacion y busqueda de archivos de audio: transcribir un archivo de entrevistas o programas permite busqueda por texto completo sobre el contenido hablado.
- Despliegue en servidores sin GPU: la cuantizacion `int8` en CPU con faster-whisper permite ejecutar ASR en infraestructura modesta, adecuada para pipelines por lotes.
- Transcripcion de reuniones o llamadas en kazajo: la API de faster-whisper gestiona audio largo por segmentos de forma iterativa, lo que facilita procesar grabaciones extensas.
- Investigacion linguistica y creacion de corpus: la salida con timestamps por palabra sirve para alinear audio y texto en estudios de fonetica o para construir datasets de ASR en kazajo.
- Prototipado rapido en entornos Python sin PyTorch: al ser CTranslate2 puro, se integra en contenedores ligeros y en entornos donde instalar torch es costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo original (`shyngys879/kazakh-whisper-large-v3-turbo`) para metricas de entrenamiento y evaluacion, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con pesos en `float16` y un repositorio de 1,6 GB, la inferencia en GPU requiere del orden de 2-3 GB de VRAM, pero es una estimacion, no un dato publicado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para `float16`; no se especifican modelos concretos en la informacion disponible.
- CPU: la model card demuestra uso con `device="cpu"` y `compute_type="int8"`, por lo que es viable en CPU sin GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma con datos del autor.
- Opciones de despliegue: faster-whisper (libreria nativa del formato); al ser CTranslate2, tambien puede integrarse en servidores compatibles con CTranslate2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| afsfdsasad/promocut-kazakh-whisper | no disponible (base large-v3-turbo) | no disponible | kazajo, mixto kk/ru | Apache-2.0 | CTranslate2 |
| shyngys879/kazakh-whisper-large-v3-turbo (original) | no disponible (base large-v3-turbo) | no disponible | kazajo | no disponible en la informacion | Transformers/PyTorch |
| Whisper large-v3-turbo (OpenAI) | ~809 M | 30 s por segmento | multilingue | MIT (modelo base) | PyTorch, CTranslate2, GGUF |

La comparativa con otros modelos especificos de ASR en kazajo no esta disponible en la informacion proporcionada. La diferencia principal frente al original es el formato y la ausencia de dependencia de PyTorch, no la calidad de transcripcion, al no haberse reentrenado.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos al original; cualquier sesgo o limitacion del afinado se hereda sin cambios.
- La model card no documenta sesgos conocidos, tasa de alucinacion ni limitaciones de contexto o idioma; hay que consultar la del modelo original.
- El soporte de habla mixta kazajo/ruso se menciona de forma cualitativa, sin metricas de error por idioma.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y las condiciones de los datos de entrenamiento.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- El autor de la conversion es distinto del autor del entrenamiento; para produccion conviene auditar los checksums de `manifest.json` y considerar el modelo original como referencia.
- No se dispone de informacion sobre latencia, throughput ni calidad medida en benchmarks, por lo que la evaluacion en produccion debe hacerse con un conjunto de validacion propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/afsfdsasad/promocut-kazakh-whisper
- Modelo original: https://huggingface.co/shyngys879/kazakh-whisper-large-v3-turbo
- Libreria faster-whisper: https://github.com/SYSTRAN/faster-whisper
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
