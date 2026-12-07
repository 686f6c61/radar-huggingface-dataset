# BH-Language-AI/bh-speech-1-2b

## Resumen

BH-Speech-1-2B v0 es un modelo de reconocimiento automatico del habla (ASR) especializado en bosnio, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Se trata de un ajuste fino completo de `openai/whisper-large-v3` sobre el split `bs_ba` del corpus FLEURS, orientado a la transcripcion de voz en bosnio en escritura latina y variante ijekavica. Es el primer modelo publicado de la serie BH-Speech, cuyo objetivo declarado es cubrir transcripcion de reuniones, subtitulado, agentes de voz y accesibilidad.

El modelo parte de la arquitectura encoder-decoder de Whisper (transformer con atencion completa) y conserva el tokenizer y la configuracion de generacion del modelo base, con `language: bs` y `task: transcribe` ya fijados en `generation_config.json`. Aunque la ficha de Hugging Face reporta 1.543.490.560 parametros en safetensors (de ahi el sufijo "2B" del nombre), el modelo base whisper-large-v3 tiene 1.550 millones de parametros, por lo que el identificador comercial no coincide exactamente con el recuento real de pesos.

Su relevancia actual es doble: por un lado, cubre un idioma con muy poca cobertura ASR de calidad (bosnio), y por otro, establece una linea base reproducible con evaluacion congelada sobre FLEURS. El autor reconoce explicitamente que no es estado del arte: queda por debajo de la referencia externa BuzzASR/bosnian (WER 13,46 % frente a 14,83 %). La licencia Apache 2.0 y el formato estandar de `transformers` facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 (safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3 |
| Tarea | automatic-speech-recognition (transcribe) |
| Tamano del repo | 3,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de `openai/whisper-large-v3`, un transformer encoder-decoder con atencion completa disenado para ASR multitarea. No se empleo LoRA: la model card indica que `peft` 0.21.2 entra en conflicto con `transformers` 5.19 en Whisper, por lo que se opto por actualizar todos los pesos en bf16. El tokenizer se actualizo el 2026-12-05, segun la propia model card.

El entrenamiento se realizo sobre el split `bs_ba` de FLEURS en formato raw (tsv + wav): 3.091 clips de entrenamiento, 400 de desarrollo y 925 de test, con licencia CC-BY-4.0 y atribucion obligatoria. Se entrenaron 3 epocas con LR 1e-5, 200 pasos de warmup, batch efectivo de 8x4 y una perdida final de 1,754. El computo se ejecuto en LUMI dev-g (MI250X GCD, ROCm, job 24048537). No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre transcripciones. El test se toco una sola vez tras el entrenamiento, pero las hipotesis por clip y el log de evaluacion no estan publicados en el repositorio.

## Capacidades

- Transcripcion de voz a texto en bosnio (escritura latina, variante ijekavica).
- Reconocimiento automatico del habla con el pipeline estandar `automatic-speech-recognition` de `transformers`.
- Configuracion de generacion preajustada (`language: bs`, `task: transcribe`), por lo que funciona sin pasar `generate_kwargs`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No incluye diarizacion ni TTS: la model card indica que esas direcciones estan planificadas para la serie, pero no estan en este repositorio.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones: el modelo convierte audio de reuniones en bosnio a texto para actas y resumenes posteriores; su ajuste especifico al idioma mejora la precision frente al whisper-large-v3 sin ajustar (WER 14,83 % frente a 18,14 % en dev/100).
- Subtitulado automatico: genera transcripciones con marcas de tiempo mediante el pipeline de `transformers` para producir subtitulos en bosnio en plataformas de video.
- Agentes de voz: sirve como capa ASR en un pipeline de asistente conversacional en bosnio, alimentando el texto a un LLM o a un sistema de comandos.
- Accesibilidad: transcripcion en tiempo casi real de contenido hablado para personas con discapacidad auditiva en entornos de habla bosnia.
- Archivado y busqueda de audio: indexacion de grabaciones (podcasts, entrevistas, llamadas) para permitir busqueda por texto sobre el contenido hablado.
- Investigacion linguistica y NLP de bajos recursos: linea base reproducible y con licencia permisiva para experimentos sobre ASR en bosnio y lenguas eslavas del sur.
- Integracion en pipelines de produccion con `transformers` y despliegue en endpoints de Hugging Face, dado el formato estandar y la licencia Apache 2.0.

## Benchmarks y rendimiento

Evaluacion congelada sobre FLEURS `bs_ba` test (925 clips, nunca vistos en entrenamiento). Normalizacion con `BasicTextNormalizer` (minusculas).

| Modelo | WER ↓ | CER ↓ | Estado |
|---|---|---|---|
| whisper-large-v3 zero-shot (dev/100) | 18,14 | 6,96 | linea base del autor |
| BH-Speech-1-2B v0 (test) | 14,83 | 5,31 | publicado |
| BuzzASR/bosnian (referencia externa, test) | 13,46 | 3,59 | MIT |

Resultados en dev: WER 14,92 % / CER 5,52 %. La model card advierte que las hipotesis por clip y el log de evaluacion del resultado de test no estan publicados en el repositorio, por lo que la cifra no es reproducible a partir de los ficheros disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos mas memoria de activaciones y cache; en la practica, unos 4-6 GB para audio de 30 s.
- GPU recomendadas: A100, H100 o L40S para despliegue de alta concurrencia; MI250X (empleada en el entrenamiento) tambien es valida.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090). Con cuantizacion a 8 bits o 4 bits el requisito baja a unos 2-3 GB.
- Opciones de despliegue: `transformers` (pipeline oficial), TGI, vLLM (soporte ASR segun version), y conversion a otros formatos para inferencia optimizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER bosnio (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Speech-1-2B v0 | 1,54 B | ventanas de 30 s | 14,83 % | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 (zero-shot) | 1,55 B | ventanas de 30 s | 18,14 % (dev/100) | MIT | Hugging Face |
| BuzzASR/bosnian | no disponible | no disponible | 13,46 % | MIT | Hugging Face |

El modelo mejora claramente al whisper-large-v3 sin ajustar en bosnio, pero queda por debajo de BuzzASR/bosnian en WER y CER. La ventaja de BH-Speech-1-2B es su licencia Apache 2.0, su integracion directa con `transformers` y la documentacion de su receta de entrenamiento.

## Limitaciones y advertencias

- No es estado del arte: queda por debajo de la referencia externa BuzzASR/bosnian (13,46 % WER frente a 14,83 %).
- Solo soporta bosnio; no se documenta cobertura multilingue.
- El resultado de test no es reproducible con los ficheros del repositorio (no se publican hipotesis por clip ni log de evaluacion).
- El nombre "2B" no coincide con el recuento real de parametros (1,54 B en safetensors; 1,55 B en el modelo base).
- El corpus Common Voice bs no se utilizo por estar solo disponible a traves de Mozilla Data Collective; esto limita la diversidad de datos.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados en FLEURS; no se documentan analisis de sesgos.
- No incluye diarizacion ni TTS; el repositorio antiguo `bh-speech-asr` esta deprecado.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (FLEURS) exigen atribucion CC-BY-4.0.
- Los mirrors en GitCode, AtomGit y CSDN pueden no estar actualizados (por ejemplo, el tokenizer del 2026-12-05); la unica version oficial es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-speech-1-2b
- Coleccion BH-Speech: https://huggingface.co/collections/BH-Language-AI/bh-speech
- Repositorio archivado (deprecado): https://huggingface.co/BH-Language-AI/bh-speech-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
