# lumesec/lang-id-voxlingua107-ecapa-gguf

## Resumen

`lumesec/lang-id-voxlingua107-ecapa-gguf` es una conversion al formato GGUF del modelo de identificacion de idioma hablado `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por SpeechBrain. No es un modelo generativo de lenguaje, sino un clasificador de audio que recibe una muestra de voz y predice a cual de 107 idiomas corresponde. Con 21,2 millones de parametros, esta disenado para ser extremadamente ligero y apto para inferencia en dispositivo.

La relevancia de esta version concreta radica en el empaquetado: el autor (LumeSec Technologies GmbH) lo distribuye en formato GGUF cuantizado a F16 para su uso dentro de la aplicacion LumeSec Minutes, con ficheros fijados por revision y verificados mediante SHA-256. Esto lo convierte en una pieza de infraestructura para pipelines de transcripcion y enrutamiento linguistico, no en un modelo para generar texto.

Conviene subrayar que se trata de un artefacto derivado: los pesos no se han reentrenado, solo se han convertido y cuantizado. La ficha del repositorio no documenta detalles de entrenamiento propios, por lo que las especificaciones tecnicas se infieren del modelo base y de los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional con atencion de embeddings, sobre features acusticas; clasificador de idioma) |
| Parametros totales | 21.244.679 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; opera sobre segmentos de voz, no sobre tokens de texto) |
| Tipos de cuantizacion | F16 (GGUF) |
| Idiomas soportados | 107 idiomas hablados (segun el modelo base VoxLingua107) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,0 GB (redondeado en la ficha de Hugging Face) |
| Modelo base | speechbrain/lang-id-voxlingua107-ecapa |
| Relacion con el modelo base | quantized (conversion de formato) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una variante de red convolucional 1D disenada para embeddings de locutor que SpeechBrain reutiliza aqui como extractor de representaciones acusticas para clasificacion de idioma. La salida es una distribucion de probabilidad sobre 107 clases de idioma. No se trata de un transformer ni de un modelo autorregresivo: no genera texto ni mantiene contexto conversacional.

El entrenamiento original se realizo sobre VoxLingua107, un corpus de habla recolectado de YouTube que cubre 107 idiomas, con aproximadamente 6.628 horas de audio segun la documentacion publica del modelo base. Esta version GGUF no aporta informacion adicional sobre el proceso de entrenamiento: la model card solo indica que se convirtio a GGUF y se cuantizo a F16, manteniendo los pesos sin cambios. No se documentan etapas de RLHF, DPO ni ajuste fino adicional en este repositorio.

## Capacidades

- Identificacion de idioma hablado entre 107 clases, a partir de un segmento de audio.
- Clasificacion acustica pura: no transcribe, no traduce y no genera texto.
- Salida de probabilidades por idioma, util para umbrales de confianza y para descartar segmentos ambiguos.
- Inferencia en dispositivo gracias al formato GGUF y al reducido numero de parametros.
- Integracion prevista en la aplicacion LumeSec Minutes, con ficheros verificados por SHA-256.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Enrutamiento linguistico en pipelines de transcripcion: antes de invocar un modelo ASR, se ejecuta este clasificador sobre los primeros segundos de audio para seleccionar el modelo o el diccionario adecuado. Su tamano (21M de parametros) permite hacerlo en cada segmento sin coste apreciable.
- Deteccion de cambio de idioma en reuniones multilingues: al procesar ventanas de audio consecutivas, las etiquetas predichas permiten segmentar la conversacion por idioma y asignar cada tramo al transcriptor correcto.
- Filtrado y control de calidad de datasets de voz: al ingerir grabaciones para entrenamiento o evaluacion, el clasificador descarta muestras cuyo idioma declarado no coincide con el detectado, reduciendo ruido en el corpus.
- Moderacion y cumplimiento en plataformas de audio: identificar el idioma de contenido subido por usuarios para aplicar politicas, avisos legales o subtitulos en la lengua correspondiente.
- Preprocesado en aplicaciones de notas y actas: dentro de LumeSec Minutes, determinar el idioma dominante de una grabacion antes de generar el acta, evitando cargar modelos de transcripcion innecesarios.
- Analitica de audiencia en podcasts y medios: clasificar episodios o fragmentos por idioma para construir estadisticas de distribucion linguistica sin depender de metadatos manuales.
- Sistemas de atencion al cliente por voz: detectar el idioma del usuario en los primeros segundos de la llamada y derivar al agente o al flujo IVR adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de exactitud, y no se aportan cifras del modelo base en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en F16 para los 21,2 millones de parametros (aproximadamente 42 MB de pesos mas overhead de runtime y buffers de audio).
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 3050, RTX 4090, e incluso en CPU.
- Apropiado para despliegue en movil y edge si el runtime GGUF empleado soporta las operaciones del modelo.
- Opciones de despliegue: llama.cpp y derivados (Ollama, etc.) solo si el runtime implementa las capas ECAPA-TDNN; en caso contrario, es necesario un runtime GGUF especializado. La via nativa del modelo base es SpeechBrain sobre PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera del orden de milisegundos por segmento en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lumesec/lang-id-voxlingua107-ecapa-gguf | 21,2 M | 107 | GGUF (F16) | Apache 2.0 | Conversion del modelo SpeechBrain; orientado a inferencia en dispositivo |
| speechbrain/lang-id-voxlingua107-ecapa | no disponible en la informacion | 107 | PyTorch (SpeechBrain) | Apache 2.0 | Modelo original sin cuantizar |
| Alternativas de identificacion de idioma (p. ej. Whisper con deteccion de idioma, MMS-LID) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Precisión limitada en segmentos muy cortos o con ruido: la clasificacion de idioma depende de la calidad acustica y de la duracion de la muestra; no hay metricas publicadas en este repositorio.
- Sesgos del corpus de origen: VoxLingua107 se recolecto de YouTube, por lo que puede infrarrepresentar variedades dialectales, registros formales o habla no nativa.
- Idiomas proximos (por ejemplo, variedades ibericas o eslavas) pueden confundirse; se recomienda usar umbrales de confianza y no tratar la etiqueta como verdad absoluta.
- La model card no documenta el proceso de cuantizacion mas alla de indicar F16, ni incluye verificaciones de equivalencia numerica frente al modelo original.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar avisos de copyright y atribucion a SpeechBrain y a LumeSec Technologies GmbH.
- Dependencia del runtime: al ser un GGUF no estandar para arquitecturas de audio, la compatibilidad con herramientas genericas no esta garantizada; conviene validar el runtime antes de integrarlo en produccion.
- El repositorio tiene un tamano declarado de 0,0 GB y muy pocas descargas, lo que sugiere un artefacto reciente y poco contrastado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lumesec/lang-id-voxlingua107-ecapa-gguf
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Aplicacion LumeSec Minutes: https://lumesec.ai/minutes
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- SpeechBrain (proyecto): https://speechbrain.github.io/
