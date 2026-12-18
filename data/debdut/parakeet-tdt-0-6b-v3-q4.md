# debdut/parakeet-tdt-0.6b-v3-q4

## Resumen

Parakeet-TDT-0.6B-v3 en cuantizacion q4 es una conversion a formato MLX Safetensors del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario `debdut`. El modelo original emplea la arquitectura FastConformer-TDT (Token-and-Duration Transducer) de NVIDIA, disenada para transcripcion de audio en tiempo real con prediccion conjunta de tokens y duraciones. Esta version q4 reduce el peso en disco a unos 370,8 MB con un promedio de 4,73 bits por parametro, lo que permite ejecutarlo en equipos con memoria unificada de Apple (formato MLX) con un consumo pico de 823,3 MB.

La relevancia de esta ficha radica en que ofrece una alternativa compacta y multilingue (25 idiomas europeos) para transcripcion con marcas de tiempo, puntuacion y capitalizacion preservadas, con un RTFx de 70,0 y un WER global del 5,43 % segun los datos de la model card. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no dispone de licencia, pipeline ni idiomas declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 108.511.198 (metadatos del Hub; el nombre del modelo indica 0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (promedio 4,73 bits por parametro) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | MLX Safetensors (q4) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, basado en FastConformer combinado con un decodificador TDT (Token-and-Duration Transducer). La variante TDT predice de forma conjunta el token emitido y su duracion, lo que permite saltar frames de audio y acelerar la decodificacion frente a un CTC o un transducer clasico. En esta conversion se conservan las duraciones `[0,1,2,3,4]`, la puntuacion, la capitalizacion y la generacion de marcas de tiempo mediante la opcion `--timestamps`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni si hubo etapas de ajuste fino o RLHF.

La conversion a MLX se ha realizado con cuantizacion de 4 bits, obteniendo un promedio de 4,73 bits por parametro. La model card reporta un tiempo de carga de 0,02 s y un pico de memoria de 823,3 MB, lo que sugiere un diseno orientado a inferencia local en Apple Silicon. No se documentan innovaciones adicionales mas alla de las propias de FastConformer-TDT.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos, incluido el espanol.
- Transcripcion con puntuacion y capitalizacion preservadas.
- Generacion de marcas de tiempo por token o segmento mediante `--timestamps`.
- Evaluacion por lotes y mediante manifiestos (`--manifest`).
- Decodificacion TDT con duraciones `[0,1,2,3,4]`.
- No se documentan capacidades de traduccion, diarizacion, vision, audio-a-texto con hablantes ni tool calling.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio en espanol o en cualquiera de los 25 idiomas soportados con marcas de tiempo, lo que permite alinear la transcripcion con notas o actas por minuto.
- Subtitulado automatico: combinando `--timestamps` con la puntuacion preservada se pueden generar subtitulos SRT/VTT con segmentos temporales precisos en equipos Apple Silicon sin GPU dedicada.
- Dictado por voz en aplicaciones de escritorio: con 370,8 MB en disco y 823,3 MB de pico de memoria, cabe en portatiles con memoria unificada y se puede integrar en herramientas de productividad locales.
- Procesado por lotes de archivos de audio: la opcion `--manifest` permite transcribir carpetas completas de grabaciones (entrevistas, podcasts, llamadas) con un throughput de 70x tiempo real.
- Atencion al cliente con transcripcion de llamadas: el modelo puede transcribir grabaciones de call center en varios idiomas europeos para alimentar sistemas de analitica y control de calidad.
- Investigacion en ASR multilingue: al ser una cuantizacion q4 reproducible sobre un modelo de NVIDIA, sirve para comparar el impacto de la cuantizacion en WER/CER por idioma en un entorno MLX.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en aplicaciones locales sin enviar audio a la nube.

## Benchmarks y rendimiento

Datos reportados en la model card para la version q4:

| Metrica | Valor |
|---|---:|
| Avg Bits | 4,73 |
| Disk (MB) | 370,8 |
| Peak Mem (MB) | 823,3 |
| Load (s) | 0,02 |
| RTFx | 70,0 |
| Overall WER % | 5,43 |
| Overall CER % | 1,83 |

WER / CER por idioma:

| Idioma | WER % | CER % |
|---|---:|---:|
| de | 5,4 | 1,2 |
| en | 3,2 | 1,1 |
| es | 5,1 | 2,4 |
| fr | 9,7 | 2,4 |
| it | 0,0 | 0,0 |
| pt | 9,8 | 4,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es de ASR y no de generacion de texto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 823,3 MB de pico segun la model card, con 370,8 MB en disco.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; en GPU NVIDIA no es directamente ejecutable por el formato MLX.
- Opciones de despliegue: el script `scripts/parakeet_tdt_mlx_infer.py` del propio repositorio, con soporte de `--audio`, `--timestamps` y `--manifest`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 70,0 y tiempo de carga de 0,02 s segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3 q4 (MLX) | 108,5 M (metadatos Hub) | no disponible | WER global 5,43 %; RTFx 70,0 | no disponible | Hugging Face (debdut) |
| nvidia/parakeet-tdt-0.6b-v3 (base) | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face (NVIDIA) |
| Whisper (variantes) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa detallada con alternativas fuera de la informacion proporcionada.

## Limitaciones y advertencias

- El repo no declara licencia en los metadatos; antes de uso comercial hay que verificar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3`.
- La cuantizacion q4 introduce una perdida de precision frente al modelo original; los WER por idioma reportados (por ejemplo, 9,7 % en frances o 9,8 % en portugues) indican un rendimiento desigual entre lenguas.
- El valor 0,0 % de WER/CER en italiano resulta sospechoso y probablemente se deba a un conjunto de evaluacion muy pequeno; no debe tomarse como referencia.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es portable directamente a CUDA.
- No se documenta el dataset de entrenamiento ni el sesgo por dominio, por lo que no se puede garantizar comportamiento en audio ruidoso, con acentos marcados o con hablantes multiples.
- No hay informacion sobre el maximo de audio por inferencia ni sobre la gestion de silencios o segmentos largos.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado en 2026-12-18; se trata de una conversion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-q4
- Modelo base: `nvidia/parakeet-tdt-0.6b-v3` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
