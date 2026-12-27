# DictionLabs/whisperkit-coreml

## Resumen

DictionLabs/whisperkit-coreml es un repositorio de builds de Whisper en formato CoreML publicados por Diction Labs para transcripcion de voz en dispositivo (on-device) sobre hardware de Apple. El repositorio agrupa varias variantes derivadas de checkpoints de OpenAI (whisper-base, whisper-small y whisper-large-v3-turbo) y de ajustes de terceros bajo licencia Apache-2.0 (ivrit-ai/whisper-large-v3-turbo para hebreo y KBLab/kb-whisper-medium para sueco).

Incluye ademas una version comprimida del modelo turbo (dictionlabs_whisper-large-v3-turbo-q6q8) con cuantizacion mixta —encoder a 6 bits y decoder a 8 bits— que reduce el tamano al 45% (737 MB frente a 1,63 GB) manteniendo un WER practicamente identico al build en precision completa. Es relevante porque permite ejecutar Whisper large-v3-turbo localmente en Macs y dispositivos Apple sin conexion a red, con un rendimiento de aproximadamente 9,6x tiempo real mediante el Neural Engine en un Mac mini con M1.

La libreria es whisperkit y cada carpeta de variante incluye tokenizer.json y tokenizer_config.json propios, de modo que WhisperKit puede cargar el tokenizador desde la carpeta descargada y operar completamente offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CoreML |
| Parametros totales | No disponible en la informacion proporcionada (varia por variante: base, small, medium, large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision completa; cuantizacion mixta q6q8 (encoder 6 bits, decoder 8 bits) en las variantes comprimidas |
| Idiomas soportados | Multilingue en los builds de Whisper de OpenAI; modelos especificos para hebreo (ivrit-ai) y sueco (KBLab). Lista completa de idiomas no disponible |
| Licencia | MIT para los builds de checkpoints de OpenAI; Apache-2.0 para los builds de modelos ajustados de terceros |
| Formato de pesos | CoreML; tokenizer.json y tokenizer_config.json en cada carpeta de variante |

## Arquitectura y entrenamiento

Los modelos subyacentes son checkpoints de Whisper de OpenAI (arquitectura transformer encoder-decoder para reconocimiento automatico del habla) y ajustes de terceros sobre ellos: ivrit-ai/whisper-large-v3-turbo (hebreo) y KBLab/kb-whisper-medium (sueco, Biblioteca Nacional de Suecia). Diction Labs no ha entrenado estos modelos: el proceso realizado es de conversion a CoreML y, en las variantes comprimidas, de cuantizacion mixta (encoder 6 bits, decoder 8 bits), usando whisperkittools (MIT) de argmaxinc.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF, DPO) en la informacion proporcionada. Las variantes comprimidas han sido verificadas con pruebas de transcripcion reales frente al build en precision completa, no solo con metricas internas de fidelidad de pesos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre hardware de Apple mediante CoreML y el Neural Engine.
- Ejecucion on-device y offline una vez descargada la carpeta del modelo, con tokenizador incluido en cada variante.
- Variantes multilingues (Whisper base, small y large-v3-turbo) con soporte para en, de, fr, ja, ko, zh y otros idiomas de Whisper.
- Variantes especializadas de un solo idioma: hebreo (ivrit-ai) y sueco (KBLab).
- Cuantizacion q6q8 en las variantes comprimidas que reduce el tamano al 45% manteniendo el WER dentro del ruido de muestreo.
- Integracion con WhisperKit (argmax-oss-swift, MIT) mediante configuracion de modelo y repositorio.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio diarizado o modo thinking en la informacion proporcionada.

## Casos de uso

- Transcripcion en dispositivo de reuniones y notas de voz en apps de macOS: el modelo corre localmente con WhisperKit y el Neural Engine, sin enviar audio a servidores, lo que encaja con requisitos de privacidad y con escenarios offline.
- Subtitulado de video en tiempo real o casi real: con aproximadamente 9,6x tiempo real en un Mac mini M1 usando la variante turbo comprimida (737 MB), es viable generar subtitulos en directo o en postproduccion sobre equipos de sobremesa de Apple.
- Aplicaciones moviles e integradas para Apple: la cuantizacion q6q8 reduce el peso del paquete descargable al 45%, facilitando distribuir transcripcion multilingue en apps con almacenamiento limitado manteniendo una calidad equivalente al modelo en precision completa.
- Dictado y entrada de voz en sistemas profesionales en castellano-ingles u otros idiomas europeos: las variantes openai_whisper-small y openai_whisper-large-v3-turbo permiten alternar entre un modelo ligero y otro de mayor precision segun los recursos disponibles en el dispositivo.
- Archivado y accesibilidad para habla espontanea: la evaluacion sobre VoxPopuli (150 clips, 113 hablantes, en/de/fr) muestra un 11,14% WER en la version comprimida frente a 10,96% en precision completa, adecuado para indexar grabaciones y generar transcripciones accesibles.
- Transcripcion especializada en hebreo o sueco en contextos legales o bibliotecarios: los builds de ivrit-ai y KBLab permiten usar los modelos ajustados para esos idiomas en hardware de Apple sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion sobre habla espontanea real (VoxPopuli, 150 clips, 113 hablantes, en/de/fr):

| Metrica | Precision completa | Comprimida q6q8 |
|---|---|---|
| WER | 10,96% | 11,14% |
| Coincidencia exacta de salida | Referencia | Identica en 141 de 150 clips |
| Diferencia con ruido hasta 0 dB SNR (240 clips) | Referencia | Dentro de 0,1 puntos |

Comprobacion sobre habla leida (FLEURS, 5 clips por idioma, numeros absolutos inflados por un normalizador simple):

| Idioma | Precision completa (WER/CER) | Comprimida (WER/CER) |
|---|---|---|
| Aleman | 2,8% | 3,4% |
| Ingles | 15,5% | 15,5% |
| Frances | 7,8% | 8,8% |
| Japones | 2,6% | 2,6% |
| Coreano | 18,1% | 22,5% |
| Chino | 9,0% | 9,0% |

Rendimiento: aproximadamente 9,6x tiempo real en un Mac mini M1 mediante el Neural Engine (variante dictionlabs_whisper-large-v3-turbo-q6q8).

## Requisitos de hardware

- Hardware objetivo: dispositivos Apple con aceleracion CoreML y Neural Engine (Macs con Apple Silicon, posteriores y otros dispositivos compatibles con CoreML).
- VRAM / memoria: no disponible. Los tamanos de paquete como referencia son 737 MB (turbo q6q8) y 1,63 GB (turbo en precision completa); base, small y medium en precision completa no tienen tamano especificado.
- Rendimiento de referencia: unos 9,6x tiempo real en Mac mini M1 con la variante turbo q6q8.
- Despliegue: WhisperKit (argmax-oss-swift, MIT) con WhisperKitConfig indicando model y modelRepo; ejecucion local y offline tras la primera descarga.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para estos builds CoreML.
- Compatibilidad con GPU de consumo tipo RTX 4090 o NVIDIA: no disponible; el repositorio es especifico de CoreML/Apple.

## Comparativa con modelos similares

| Modelo | Variante | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| openai_whisper-large-v3-turbo (Diction Labs) | Precision completa | 1,63 GB | Multilingue | MIT | Build CoreML del checkpoint de OpenAI |
| dictionlabs_whisper-large-v3-turbo-q6q8 | Comprimida q6q8 | 737 MB | Multilingue | MIT | 45% del tamano; WER 11,14% vs 10,96% |
| ivrit-ai_whisper-large-v3-turbo-q6q8 | Comprimida q6q8 | 730 MB | Hebreo | Apache-2.0 | Ajuste de ivrit.ai |
| kblab_kb-whisper-medium-q6q8 | Comprimida q6q8 | 750 MB | Sueco | Apache-2.0 | Ajuste de KBLab (Biblioteca Nacional de Suecia) |

No se dispone de informacion sobre modelos comparables fuera de este repositorio en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros de FLEURS son sobre solo 5 clips por idioma y, segun el autor, las cifras absolutas estan infladas por un normalizador simple: no deben compararse directamente con otras publicaciones.
- En idiomas concretos la cuantizacion introduce degradaciones mayores: coreano pasa de 18,1% a 22,5% y frances de 7,8% a 8,8% en FLEURS; conviene validar por idioma antes de desplegar la version comprimida.
- La diferencias en WER del 0,18 puntos en VoxPopuli son descritas por el autor como dentro del ruido de muestreo; no hay garantia de igualdad exacta de salida (141 de 150 clips identicos).
- El repositorio es especifico de CoreML y Apple; no es directamente desplegable en ecosistemas NVIDIA ni en servidores Linux.
- La lista completa de idiomas soportados no se detalla y las variantes especializadas solo cubren hebreo y sueco.
- Riesgo de alucinacion y sesgos del modelo base Whisper de OpenAI no estan documentados en la informacion proporcionada.
- Restricciones de licencia: MIT para los builds de OpenAI; Apache-2.0 para los builds de terceros, cada uno con su propio LICENSE y README de cambios. Los ficheros tokenizer.json y tokenizer_config.json provienen de OpenAI y se distribuyen bajo Apache-2.0.
- El uso comercial esta permitido bajo MIT y Apache-2.0, pero debe revisarse la licencia de cada carpeta y las condiciones de los modelos base de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/whisperkit-coreml
- Web de Diction Labs: https://diction.one
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- argmax-oss-swift: https://github.com/argmaxinc/argmax-oss-swift
- openai/whisper-base: https://huggingface.co/openai/whisper-base
- openai/whisper-small: https://huggingface.co/openai/whisper-small
- openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- ivrit-ai/whisper-large-v3-turbo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- KBLab/kb-whisper-medium: https://huggingface.co/KBLab/kb-whisper-medium
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
