# eliehabib/cohere-transcribe-2.0-localscribe-pro-v5

## Resumen

Local Scribe Pro (v5) es un paquete de reconocimiento automatico del habla (ASR) empaquetado para Apple Silicon y Metal, derivado del modelo `CohereLabs/cohere-transcribe-2.0` (Apache 2.0) y publicado por eliehabib para la aplicacion Local Scribe. El modelo resuelve un problema especifico de transcripcion local en Mac: el sesgo de escritura arabe en emisiones cortas en modo automatico (`<|unklang|>`), mediante una pasada de calibracion LoRA solo en el decodificador.

La version v5 parte de los pesos de Pro v4, mantiene intactos el codificador "trellised" de 48 capas y las cabezas CTC de alineamiento a nivel de palabra (`align/`), y anade una epoca de LoRA con anclaje KL (r=32) sobre el decodificador, ademas de calibracion del embedding del prompt `<|unklang|>` con clips cortos equilibrados en los 14 idiomas soportados. El bundle ocupa 870 MB (`weights.bin`, `index.json`, `vocab.json` y `align/`), practicamente el mismo tamano que Pro v4.

Es relevante porque demuestra un flujo de ajuste muy acotado (solo decodificador) que reduce de forma drastica un fallo de modo deidioma sin degradar las metricas principales: los 72 controles de calidad oficiales sobre FLEURS 14 idiomas y el conjunto de liberacion de arabe siguen pasando (72/72) y el WER en egipcio bilingual marca 14,90% (frente a 15,89% en v4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador "trellised" de 48 capas con cabezas CTC de alineamiento a nivel de palabra y decodificador (base: Cohere Transcribe 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (bundle propio para Metal de 870 MB) |
| Idiomas soportados | 14: ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` + carpeta `align/` (formato de bundle propio para Local Scribe / Metal, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo conserva el codificador de 48 capas en formato "trellised" y las cabezas CTC de alineamiento temporal a nivel de palabra de la base Cohere Transcribe 2.0, que se mantienen bit a bit identicas respecto a Pro v4. Sobre esa base se ejecuta una epoca de LoRA (`r=32`) solo en el decodificador, con regularizacion por anclaje KL para no alejarse de la distribucion original, junto con calibracion del embedding del prompt de modo automatico `<|unklang|>`. El objetivo es corregir la tendencia a emitir texto en alfabeto arabe en turnos conversacionales cortos de otros idiomas.

Los datos de calibracion son `google/fleurs` (14 idiomas, clips cortos y completos equilibrados, CC-BY-4.0), AMI Meeting Corpus (solo reuniones de entrenamiento, todas las de test excluidas, CC-BY-4.0), `marioraafat10/arzen-clean` (split de entrenamiento, CC-BY-SA-4.0) y, heredados de Pro v4, `espnet/yodas`, `facebook/omnilingual-asr-corpus` e `ismaeeelxd/Egyptian-Arabic-Lectures`. No se detalla el volumen total de horas ni el numero de tokens procesados durante el ajuste.

## Capacidades

- Transcripcion automatica de voz en 14 idiomas (ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko) sobre Apple Silicon con Metal.
- Marca de tiempos a nivel de palabra mediante las cabezas CTC de alineamiento (`align/`).
- Reconocimiento de code-switching (cambio de idioma dentro de la misma emision), con foco en pares arabe-ingles.
- Modo automatico de deteccion de idioma (`<|unklang|>`) calibrado para emisiones cortas.
- Seleccion explicita de idioma como alternativa al modo automatico.
- Ejecucion local sin conexion dentro del ecosistema Local Scribe, con sesion bilingue y guarda de sesion.

## Casos de uso

- Transcribe local de reuniones multi-hablante en Mac: procesar audio de reuniones AMI o similares con marcas de tiempo por palabra para generar actas alineadas con el audio, sin salir del equipo.
- Notas de trabajo en entornos Apple: integrar el bundle en una app de toma de notas que detecte automaticamente el idioma y evite el fallo de alfabeto arabe en respuestas cortas ("Yeah", "Mm-hmm").
- Flujos bilingues arabe-ingles: transcribir grabaciones con cambio de idioma en una misma frase usando el modo automatico, con WER de 14,90% en el conjunto held-out egipcio bilingue.
- Postproduccion de video y subtitulado: obtener timestamps por palabra (`align/`) para generar subtitulos SRT/VTT con sincronizacion precisa en 14 idiomas.
- Entrevistas y grabaciones academicas: transcripcion de actas con segmentos cortos conversacionales donde v4 fallaba, reduciendo el texto erroneo en alfabeto arabe del 34,4% al 1,3% en turnos cortos de AMI.
- Prototipado de ASR en local para desarrolladores: benchmark rapido en Apple Silicon con GPU Metal, sin necesidad de cluster GPU, partiendo de un bundle de 870 MB.
- Integracion en aplicaciones privadas de dictado: entorno de escritorio con recurso Apache 2.0, sin llamadas a API de terceros ni datos que salgan del dispositivo.

## Benchmarks y rendimiento

Datos comparativos aportados por la model card (v4 frente a v5):

| Metrica (modo Auto salvo indicacion) | Pro v4 | Pro v5 |
|---|---:|---:|
| Arabe espurio en turnos cortos de ingles no vistos (AMI TS3007, 514 clips) | 159/514 (30,93%) | 6/514 (1,17%) |
| Arabe espurio en otros turnos cortos de ingles (AMI, 686 clips) | 236/686 (34,40%) | 9/686 (1,31%) |
| Arabe espurio en turnos cortos no arabes (12 idiomas, 720 clips) | 85/720 (11,81%) | 42/720 (5,83%) |
| Arabe conversacional corto mantenido en alfabeto arabe (Casablanca, 354 clips) | 351/354 (99,2%) | 351/354 (99,2%) |
| WER en Casablanca Egypt held-out bilingue (Auto) | 15,89% | 14,90% |
| WER en Casablanca Egypt (arabe) | 30,13% | 29,37% |
| WER mixto arabe-ingles (Auto) | 20,66% | 20,19% |
| Controles oficiales FLEURS 14 idiomas + release arabe | 72/72 | 72/72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; al tratarse de un modelo ASR, estas tareas no aplican.

## Requisitos de hardware

- VRAM/unified memory: el bundle pesa 870 MB; se recomienda reservar al menos 1-2 GB de memoria unificada para inferencia y buffer de audio.
- Plataforma objetivo: Apple Silicon con Metal (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA ni CUDA.
- No cabe en GPU consumer de NVIDIA en este formato: el paquete es un bundle propio para Metal, no un unico fichero GGUF o safetensors estandar.
- Opciones de despliegue: Local Scribe (app de escritorio) y el propio bundle `weights.bin` + `index.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Pro v5 (este modelo) | Bundle 870 MB | no disponible | 14 | Apache 2.0 | HF + Local Scribe |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Local Scribe Pro v4 (version anterior) | Bundle 870 MB | no disponible | 14 | Apache 2.0 | Hugging Face / Local Scribe |
| Whisper (referencia de ASR local) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la familia base y a la version previa; no se dispone de datos concretos de terceros para tabular.

## Limitaciones y advertencias

- Persiste aproximadamente un 1,2% de arabe espurio en vocalizaciones cortas ambiguas de ingles (<0,6 s) en modo automatico; se elimina seleccionando un idioma explicito o con la guarda de sesion bilingue de Local Scribe.
- El WER en arabe egipcio (29,37%) y en mixto arabe-ingles (20,19%) es notablemente alto: el modelo no es idoneo para transcripcion precisa de arabe dialectal sin revision humana.
- Solo se ha evaluado el bundle en Apple Silicon/Metal; no hay evidencia de rendimiento en otras plataformas.
- La calibracion se hizo con datos de FLEURS, AMI, arzen-clean y corpora heredados; puede haber sesgo de dominio hacia conversaciones y reuniones en ingles y arabe.
- Riesgo de alucinacion en audio con ruido o voz ininteligible: no se documenta una metrica especifica de inserciones.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar avisos y declaraciones de licencia; los datos de entrenamiento incluyen conjuntos CC-BY-SA-4.0 (arzen-clean), lo que conviene revisar si se redistribuye el modelo derivado.
- El repo no tiene descargas ni likes registrados; el mantenimiento depende de un unico autor externo y de la disponibilidad continua de la app Local Scribe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v5
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicacion Local Scribe: https://localscribe.app
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset arzen-clean: https://huggingface.co/datasets/marioraafat10/arzen-clean
