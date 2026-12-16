# BuilderHelm/Indic-Transcribe-Flex-CoreML

## Resumen

Indic-Transcribe-Flex-CoreML es una conversión optimizada para Apple Silicon del modelo de reconocimiento automático de voz Indic-Transcribe Flex, desarrollado originalmente por Bodhan AI y AI4Bharat. BuilderHelm ha empaquetado el modelo en un formato híbrido: el codificador (encoder) se ejecuta en la Neural Engine mediante Core ML y el decodificador en la GPU mediante MLX, ambos con pesos cuantizados a INT8. El resultado es un sistema de transcripción offline capaz de funcionar íntegramente en dispositivo.

El modelo cubre 27 idiomas, con especial énfasis en lenguas índicas (hindi, tamil, telugu, bengalí, maratí, urdu, entre otras) y también inglés indio y hinglish. Su relevancia radica en que permite dictado y transcripción de archivos sin conexión en hardware de consumo de Apple, con una velocidad declarada de 37,2× tiempo real en un chip M5 y un tamaño de descarga de 1,28 GB.

La ficha se centra en la build INT8 actual (revisión `main`), aunque se menciona la revisión FP16 anterior por motivos de compatibilidad con el SDK BuilderHelmAudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (encoder Core ML en Neural Engine, decoder MLX en GPU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 3, 5, 10, 15 y 30 segundos) |
| Tipos de cuantizacion | INT8 (encoder Core ML y decoder MLX), frontend FP32 |
| Idiomas soportados | 27: as, bgc, bhb, bho, bn, brx, doi, en, gu, hi, hne, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Indic Open Model License |
| Formato de pesos | Core ML (`frontend.mlpackage`, `windows.mlpackage`) y safetensors (`decoder-int8.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Indic-Transcribe Flex de Bodhan AI / AI4Bharat. La build de BuilderHelm separa el pipeline en dos componentes: un frontend FP32 que extrae características de audio, un encoder INT8 exportado a Core ML con una función por longitud de clip (3, 5, 10, 15 y 30 segundos) sobre pesos compartidos, y un decoder INT8 en safetensors para MLX. El encoder se ejecuta en la Neural Engine (`CPU_AND_NE`) y el decoder en la GPU.

La optimización principal es que cada clip utiliza la función más corta que lo contiene, de modo que un clip de 4 segundos no paga el coste de procesar 30 segundos, y la función recibe la longitud real del clip para evitar padding en la atención. En el decoder, las matrices de query, key y value comparten un único producto matricial y cada paso se planifica en la GPU antes de leer el token anterior. El tokenizador original y los prompts de idioma no se han modificado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz (ASR) offline en 27 idiomas, con salida en el alfabeto nativo de cada lengua.
- Detección automática de idioma cuando se omite el código de idioma.
- Modo de salida romanizado para hindi (hinglish) y modo de salida mixta expuesto por el SDK.
- Transcripción de clips de audio de entre 3 y 30 segundos mediante funciones especializadas por longitud.
- Ejecución íntegra en dispositivo en Apple Silicon, sin necesidad de conexión a red.
- Selección explícita de idioma para lenguas que la requieren (bhili y haryanvi).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado offline en macOS: integrado en ZenVoice, el modelo transcribe voz a texto sin conexión en equipos Apple Silicon, aprovechando la Neural Engine para el encoder y la GPU para el decoder.
- Transcripción de archivos de audio en lote: con 37,2× tiempo real en M5, un archivo de una hora se procesa en menos de dos minutos, lo que lo hace adecuado para pipelines de transcripción masiva en local.
- Subtitulado de contenido en lenguas índicas: la cobertura de 27 idiomas y la salida en alfabeto nativo facilitan la generación de subtítulos para vídeo en hindi, tamil, telugu, bengalí y otras lenguas.
- Aplicaciones de accesibilidad en dispositivo: la ausencia de dependencia de red permite integrar dictado en herramientas de accesibilidad para usuarios de lenguas índicas en entornos sin conectividad.
- Procesamiento de audio sensible con privacidad: al ejecutarse completamente en local, es apto para transcripción de reuniones, notas clínicas o grabaciones legales que no deben salir del dispositivo.
- Integración en SDK de terceros: BuilderHelmAudio expone la clase `IndicTranscribeFlex` (revisión FP16) para incrustar la transcripción en aplicaciones macOS propias.
- Evaluación de calidad ASR en lenguas de bajos recursos: los resultados publicados en FLEURS permiten usar el modelo como referencia para comparar sistemas en hindi, tamil, telugu, bengalí e inglés.

## Benchmarks y rendimiento

Resultados de WER sobre 2.000 clips de test de FLEURS (400 por idioma), sin puntuación ni mayúsculas:

| Idioma | WER INT8 | WER FP16 |
|---|---:|---:|
| Hindi | 10,98 % | 10,97 % |
| Tamil | 24,05 % | 24,05 % |
| Telugu | 21,74 % | 22,05 % |
| Bengalí | 15,26 % | 15,26 % |
| Inglés (EE. UU.) | 8,37 % | 8,37 % |
| Todos (2.000 clips) | 15,20 % | 15,25 % |

El intervalo de confianza al 95 % para la diferencia es de −0,17 a +0,04 puntos porcentuales, por lo que ambas builds se consideran equivalentes en precisión. En velocidad, la build INT8 alcanza 37,2× tiempo real en un Apple M5, frente a 8,4× de la build FP16.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M5 medido en la documentación; no se especifican otros chips).
- Descarga de la build INT8: 1,28 GB (tamaño del repositorio: 3,7 GB, que incluye también la revisión FP16).
- Descarga de la build FP16: 2,45 GB.
- Ejecución: encoder en Neural Engine (`CPU_AND_NE`) y decoder en GPU vía MLX; no requiere GPU dedicada ni CUDA.
- Despliegue: ZenVoice (versiones hasta 1.6.5 usan la revisión FP16) y SDK BuilderHelmAudio (`IndicTranscribeFlex`, solo revisión FP16).
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato Core ML/MLX específico de Apple.
- Latencia y throughput: 37,2× tiempo real en M5 para INT8; 8,4× para FP16.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La comparativa más directa es entre las dos builds del propio modelo:

| Build | Pesos | Descarga | Velocidad (M5) | WER global |
|---|---|---:|---:|---:|
| INT8 (`main`) | INT8 Core ML + INT8 MLX | 1,28 GB | 37,2× RT | 15,20 % |
| FP16 (`fp16`) | FP16 Core ML | 2,45 GB | 8,4× RT | 15,25 % |

## Limitaciones y advertencias

- El modelo está restringido a Apple Silicon; no hay builds para CUDA, CPU genérica ni otros aceleradores.
- La build INT8 no es compatible con BuilderHelmAudio ni con ZenVoice hasta 1.6.5, que solo cargan la revisión FP16.
- El WER en tamil (24,05 %) y telugu (21,74 %) es notablemente superior al de hindi o inglés, lo que refleja una precisión desigual entre idiomas.
- Bhili y haryanvi requieren selección explícita de idioma; la detección automática no los cubre.
- La licencia Indic Open Model License es de tipo "other"; deben revisarse sus términos en `LICENSE.md` antes de un uso comercial.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio con ruido o solapamiento de hablantes.
- El modelo base no publica detalles de entrenamiento (tokens, dataset, alineamiento), lo que limita la evaluación de riesgos de sesgo.
- La información de benchmarks se limita a FLEURS con cinco idiomas; no hay datos para el resto de la cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
- Revisión FP16: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML/tree/e0fb867958841bda98cb29ddbed6b47d6ec87ec3
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
