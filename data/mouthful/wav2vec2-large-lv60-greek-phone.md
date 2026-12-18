# mouthful/wav2vec2-large-lv60-greek-phone

## Resumen

`mouthful/wav2vec2-large-lv60-greek-phone` es un modelo de reconocimiento de fonemas para griego moderno desarrollado por el usuario de Hugging Face `mouthful`. Se trata de un fine-tuning del modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft` sobre aproximadamente 12 horas de audio griego procedente de FLEURS (Google, CC BY 4.0) y Common Voice 17.0 (Mozilla, CC0). El modelo emite tokens en alfabeto fonetico internacional (IPA), empleando el mismo vocabulario que su modelo base.

El modelo fue creado para el juego de pronunciacion Mouthful, cuyo objetivo es identificar que sonidos ha pronunciado un jugador. Con 315,8 millones de parametros y una licencia Apache-2.0, es un modelo especializado de tamano medio-grande orientado a una unica tarea: la transcripcion fonetica de audio en griego moderno. Su relevancia radica en que cubre un idioma con relativamente pocos recursos en el ecosistema de reconocimiento fonetico open source, y lo hace con datos exclusivamente abiertos y un error de fonema del 10,97 % sobre clips de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | griego moderno (codigo `el`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 en su variante large, heredada de `facebook/wav2vec2-lv-60-espeak-cv-ft`, que fue preentrenado sobre Libri-Light y ajustado sobre Common Voice. El fine-tuning para griego se realizo sobre aproximadamente 12 horas de audio con licencias abiertas: FLEURS griego (CC BY 4.0) y Common Voice griego (CC0). El autor indica explicitamente que no se empleo ningun corpus privado ni de solo investigacion.

La salida del modelo son tokens IPA del mismo vocabulario que el modelo base, lo que permite una transcripcion fonetica directa sin necesidad de un decodificador de lenguaje especifico del idioma. El error de fonema (phone error rate) reportado sobre clips de FLEURS en held-out es del 10,97 %. No se dispone de informacion sobre hiperparametros de entrenamiento, numero exacto de pasos, esquema de RLHF/DPO (no aplica a un modelo de reconocimiento) ni detalles de la funcion de perdida mas alla de lo habitual en CTC para wav2vec2.

## Capacidades

- Reconocimiento de fonemas en griego moderno con salida en tokens IPA.
- Transcripcion fonetica de audio de voz (speech-to-phoneme), no de texto.
- Reutiliza el vocabulario IPA del modelo base, lo que facilita la comparacion con otros modelos de la misma familia.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de audio.
- No dispone de tool calling, function calling ni capacidades de agentes.
- Capacidad multilingue limitada al griego moderno (`el`); no se ha entrenado para otros idiomas.
- No incluye modo de pensamiento, vision ni audio generativo.

## Casos de uso

- Juegos de pronunciacion: el modelo identifica los fonemas emitidos por un jugador y los compara con la pronunciacion objetivo, tal como se usa en Mouthful. Su salida IPA directa simplifica la logica de puntuacion.
- Evaluacion de pronunciacion en aprendizaje de idiomas: permite obtener una transcripcion fonetica del habla del estudiante y compararla con la referencia para detectar errores concretos de fonema.
- Investigacion en fonetica computacional del griego: sirve para anotar automaticamente corpus de audio griego a nivel de fonema, reduciendo el trabajo manual de etiquetado.
- Sistemas de asistencia para logopedas: la transcripcion fonetica objetiva puede apoyar la evaluacion de trastornos del habla en griego, siempre con supervision profesional.
- Preprocesamiento para pipelines de reconocimiento de voz: la salida de fonemas puede alimentar un decodificador o un modelo de lenguaje para construir un ASR completo en griego.
- Analisis de calidad de grabaciones: comparar la transcripcion fonetica esperada con la obtenida permite detectar ruido, cortes o problemas de pronunciacion en un corpus.
- Prototipado de interfaces de voz en griego: integracion en aplicaciones que necesiten saber que sonidos se han pronunciado sin requerir un ASR de vocabulario completo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate (held-out) | 10,97 % | FLEURS griego (clips) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de texto ni de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos, mas overhead de activaciones; en la practica, entre 2 y 3 GB de VRAM.
- En fp16/bf16: alrededor de 0,65 GB de pesos, con un pico de VRAM inferior a 2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). En GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima y el cuello de botella sera el throughput de audio, no la memoria.
- Cabe en GPU consumer sin problemas, incluidas GPUs de gama media y algunas integradas con al menos 4 GB de VRAM compartida.
- Opciones de despliegue: `transformers` (con `Wav2Vec2ForCTC` o el cabezal correspondiente), `torchaudio` pipelines, ONNX Runtime, y `ctranslate2`/`faster-whisper`-style no aplica directamente; para CPU, exportacion a ONNX o quantizacion dinamica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Tarea | Licencia | Contexto / audio |
|---|---|---|---|---|---|
| `mouthful/wav2vec2-large-lv60-greek-phone` | 315,8 M | Griego | Reconocimiento de fonemas (IPA) | Apache-2.0 | no disponible |
| `facebook/wav2vec2-lv-60-espeak-cv-ft` | ~315 M | Multilingue (entrenado en Common Voice) | Reconocimiento de fonemas (IPA) | Apache-2.0 | no disponible |
| `facebook/wav2vec2-large-xlsr-53` | ~300 M | Multilingue (53 idiomas) | ASR (caracteres) | Apache-2.0 | no disponible |

El modelo de `mouthful` es un fine-tuning especializado del segundo, por lo que comparte arquitectura y vocabulario IPA, pero esta ajustado especificamente al griego. Frente a `wav2vec2-large-xlsr-53`, la diferencia clave es la salida: el modelo de `mouthful` produce fonemas IPA en lugar de caracteres, lo que es mas adecuado para evaluacion de pronunciacion. No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre FLEURS y Common Voice, puede heredar los sesgos de estos corpus (distribucion de hablantes, acentos y condiciones de grabacion).
- Riesgo de alucinacion: en modelos CTC de reconocimiento fonetico, el riesgo se manifiesta como fonemas espurios en audio ruidoso o silencios; no es una alucinacion generativa, pero puede producir transcripciones incorrectas.
- Limitaciones de contexto o idioma: el modelo solo cubre griego moderno; no se ha entrenado para otros idiomas ni para audio musical o no vocal.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor exige conservar el aviso de licencia y los creditos de los corpus (FLEURS CC BY 4.0 y Common Voice CC0) al redistribuir.
- Caveat para produccion: el error de fonema del 10,97 % sobre FLEURS puede degradarse en dominios distintos (audio telefonico, ruido de fondo, acentos no representados). Se recomienda validar sobre datos propios antes de desplegar.
- El modelo no incluye un decodificador de lenguaje; para tareas de ASR completo sera necesario anadir uno.
- No se dispone de informacion sobre el pipeline de inferencia ni sobre umbrales de confianza recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
