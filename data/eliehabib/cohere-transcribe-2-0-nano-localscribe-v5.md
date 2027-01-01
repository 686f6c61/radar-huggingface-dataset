# eliehabib/cohere-transcribe-2.0-nano-localscribe-v5

## Resumen

Local Scribe Nano (v5) es un paquete de reconocimiento automatico del habla (ASR) derivado de `CohereLabs/cohere-transcribe-2.0-nano` (Apache 2.0) y empaquetado especificamente para Apple Silicon con Metal, pensado para la aplicacion Local Scribe. El objetivo de esta version es corregir un sesgo de guion arabe que la version v4 introducia en el modo automatico (`<|unklang|>`) con enunciados cortos: respuestas breves en ingles como "Yeah" o "Mm-hmm" podian transcribirse en caracteres arabigos. El bundle ocupa 191 MB (`weights.bin`, `index.json`, `vocab.json`) y cubre 14 idiomas (ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko), con enfasis en el code-switching arabe-ingles.

El modelo es relevante porque demuestra una tecnica de ajuste muy quirurgica sobre un ASR base: mantiene los pesos del codificador identicos bit a bit (preservando la compatibilidad con la cabeza de timestamps por palabra) y solo recalibra el decodificador mediante LoRA anclado por divergencia KL (`r=32`) durante una epoca, ademas de calibrar el embedding del prompt `<|unklang|>`. El resultado es una reduccion de transcripciones espurias en arabe del 31,13% al 3,70% en turnos cortos de ingles de reuniones AMI no vistas, sin degradar las puertas oficiales de FLEURS en los 14 idiomas.

Es un modelo de transcripcion de voz, no de generacion de texto general: su ambito es ASR multilingue, ejecutable en local en Apple Silicon, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR derivada de CohereLabs/cohere-transcribe-2.0-nano (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en `weights.bin` orientados a Apple Silicon Metal; catalogo de cuantizaciones no disponible |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` (bundle de 191 MB para Local Scribe en Apple Silicon Metal) |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0-nano` y de los pesos de la version v4. La arquitectura es un modelo ASR de tipo encoder-decoder con cabeza de word timing; la v5 congela el codificador bit a bit para mantener la compatibilidad de esa cabeza. Sobre el decodificador se aplica una epoca de LoRA anclado por divergencia KL (`r=32`), junto con calibracion del embedding del prompt `<|unklang|>` (modo automatico de deteccion de idioma), usando clips cortos equilibrados en los 14 idiomas y pausas bilingues concatenadas para forzar el cambio de idioma.

Los datos adicionales de la pasada de calibracion son: `google/fleurs` (14 idiomas, clips cortos y completos equilibrados, CC-BY-4.0), AMI Meeting Corpus (solo reunion de entrenamiento disjunta, test excluido, CC-BY-4.0), `marioraafat10/arzen-clean` (split train, CC-BY-SA-4.0) y, heredados de v4, `espnet/yodas`, `facebook/omnilingual-asr-corpus`, `MohamedRashad/MASC-Arabic` e `ismaeeelxd/Egyptian-Arabic-Lectures`. El repositorio ocupa 0,2 GB.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (arabe, ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, vietnamita, chino, japones y coreano).
- Deteccion automatica de idioma por enunciado mediante el modo Auto (`<|unklang|>`), con seleccion explicita de idioma como alternativa.
- Soporte de code-switching bilingue arabe-ingles (evaluado en ArzEn y Casablanca Egypt).
- Compatibilidad con timestamps a nivel de palabra gracias a la cabeza de word timing, preservada al no modificar el codificador.
- Transcripcion de reuniones multi-ponente (calibrado con turnos del AMI Meeting Corpus).
- Ejecucion nativa en Apple Silicon con Metal mediante el bundle de Local Scribe.
- Finalidad estricta de ASR: no es un modelo de chat, razonamiento, generacion de codigo ni tool calling.

## Casos de uso

- Transcripcion local de reuniones en Apple Silicon: el modelo esta calibrado con turnos cortos del AMI Meeting Corpus y soporta timestamps por palabra, por lo que es adecuado para generar actas con marcas temporales sin subir audio a la nube gracias al bundle Metal de 191 MB.
- Asistentes de voz en off para aplicaciones macOS/iOS: el bundle de 191 MB y pesos orientados a Metal permiten transcripcion en tiempo real en portatiles Apple, con deteccion automatica de idioma como opcion por defecto.
- Transcripcion de audio multilingue en ingles y arabe con code-switching: los datos ArzEn y Casablanca Egypt evaluan exactamente este escenario, relevante para centros de atencion al cliente con hablantes bilingues.
- Subtitulado y postproduccion de video en 14 idiomas: la salida con timestamps por palabra y el modo Auto facilitan generar subtitulos sincronizados para contenido en espanol, frances, aleman, chino, japones, etc.
- Notas de voz y comandos cortos en dispositivos: tras la correccion de la v5, las vocalizaciones breves en ingles ("Yeah", "Mm-hmm") dejan de transcribirse en caracteres arabigos, haciendo viable el dictado de confirmaciones breves en entornos en ingles.
- Procesamiento batch de grabaciones academicas o de conferencias: con pesos Apache 2.0 se puede integrar en pipelines internos de transcripcion sin restricciones de licencia adicionales, usando el bundle via Local Scribe o exportando los pesos al formato de inferencia que requiera el equipo.

## Benchmarks y rendimiento

Las metricas publicadas en la model card son comparativas v4 vs v5:

| Metrica (modo Auto salvo indicacion) | Nano v4 | Nano v5 |
|---|---:|---:|
| Arabe espurio en turnos cortos de ingles no vistos (AMI TS3007, 514 clips) | 160 / 514 (31,13%) | 19 / 514 (3,70%) |
| Arabe espurio en otros turnos cortos de ingles (AMI, 686 clips) | 188 / 686 (27,41%) | 15 / 686 (2,19%) |
| Arabe espurio en turnos cortos no arabigos (12 idiomas, 720 clips) | 116 / 720 (16,11%) | 45 / 720 (6,25%) |
| Arabe conversacional corto mantenido en guion arabe (Casablanca, 354 clips) | 350 / 354 (98,9%) | 349 / 354 (98,6%) |
| Code-switching arabe-ingles ArzEn (WER Auto) | 18,35% | 17,09% |
| Bilingue Casablanca Egypt retenido (WER Auto) | 16,68% | 15,69% |
| Puertas oficiales FLEURS 14 idiomas + arabe | 72 / 72 correctas | 72 / 72 correctas |

## Requisitos de hardware

- Bundle de 191 MB (`weights.bin`, `index.json`, `vocab.json`), ejecutable integramente en Apple Silicon via Metal; no requiere GPU discreta.
- VRAM/RAM estimada: no disponible; el tamano del bundle (191 MB) sugiere que cabe en el nivel de memoria unificada de cualquier Mac moderno, pero no se publican cifras concretas.
- GPU recomendadas: Apple Silicon (M-series con Metal) por diseno; otras GPU o CPU no estan documentadas en la model card.
- Cabe en hardware de consumo: si, en equipos Apple Silicon; compatibilidad con RTX 4090, A100 o H100 no documentada.
- Opciones de despliegue: Local Scribe (https://localscribe.app) como destino principal; exportacion a vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Nano v5 (este) | no disponible | no disponible | WER Auto ArzEn 17,09%; Casablanca Egypt 15,69%; 72/72 FLEURS 14 idiomas | Apache 2.0 | Hugging Face, requerido via Local Scribe |
| Local Scribe Pro v5 (eliehabib) | no disponible | no disponible | Arabe espurio ~1,2% en turnos cortos de ingles; mas preciso en dialectos fuertes (segun model card) | no disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Base sobre el que se derivan v2–v5 | Apache 2.0 | Hugging Face |
| Local Scribe Nano v4 (eliehabib) | no disponible | no disponible | Arabe espurio 31,13% en turnos cortos de ingles AMI TS3007 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Persiste un arabe espurio residual del 2–4% en vocalizaciones inglesas muy cortas (<0,6 s) y ambiguas en modo Auto; se elimina seleccionando un idioma explicito o activando la guardia de sesion bilingue de Local Scribe.
- Para dialectos marcados se recomienda Local Scribe Pro v5 (~1,2% de arabe espurio en turnos cortos de ingles) frente al Nano.
- Los pesos estan empaquetados en el formato propio de Local Scribe (`weights.bin`, `index.json`, `vocab.json`); la conversion a safetensors/GGUF u otros formatos de inferencia no esta documentada.
- Licencia Apache 2.0: permite uso comercial y modificacion sin restricciones adicionales del modelo, aunque los datasets incluidos (FLEURS CC-BY-4.0, ArzEn CC-BY-SA-4.0, etc.) tienen sus propias condiciones para uso del datos.
- Modelo de ASR: no es apto para generacion de texto, razonamiento, codigo ni uso conversacional; no constan capacidades de tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni reportes independientes.
- No se publican detalles de arquitectura interna, parametros, contexto ni requisitos de hardware, lo que limita la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-v5
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante Pro v5: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v5
- Local Scribe: https://localscribe.app
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset arzen-clean: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset espnet/yodas: https://huggingface.co/datasets/espnet/yodas
- Dataset omnilingual-asr-corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset MASC-Arabic: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Dataset Egyptian-Arabic-Lectures: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
