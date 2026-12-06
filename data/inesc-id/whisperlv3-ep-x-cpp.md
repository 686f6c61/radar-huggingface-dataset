# inesc-id/WhisperLv3-EP-X-CPP

## Resumen

WhisperLv3-EP-X-CPP es un ajuste fino de `openai/whisper-large-v3` para reconocimiento automatico del habla (ASR) en portugues europeo, desarrollado por INESC-ID en el marco del proyecto CAMÕES. El modelo parte de los 1.550 millones de parametros de Whisper large-v3 y se reentrena sobre 425 horas de audio en portugues europeo (corpus EP-425) con transcripciones capitalizadas, puntuadas y convertidas a la ortografia posterior al Acordo Ortografico de 1990. El resultado se empaqueta en formato CTranslate2 (float16) para su uso directo con WhisperX o faster-whisper.

La particularidad frente a su predecesor WhisperLv3-EP-X es que este modelo no solo transcribe, sino que genera texto con mayusculas y puntuacion, algo que la mayoria de ajustes de Whisper para portugues no ofrecen. Segun la model card, obtiene un WER medio de 12,15 % en los conjuntos de prueba CAMÕES, inferior al 12,36 % del mejor modelo EP del paper original, manteniendo ademas el formateo.

La version 2 (noviembre de 2026) corrige un defecto de los datos de entrenamiento: los transcritos de Fala Bracarense habian perdido guiones y digitos, lo que provocaba que el modelo anterior uniera cliticos a los verbos. Esta revision restaura esos elementos y reduce el WER de 12,33 a 12,15. Es un modelo especializado y de nicho, relevante para quien necesite ASR de calidad en portugues europeo con salida lista para publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.550 millones (1,55B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 (CTranslate2); int8 en CPU segun la model card |
| Idiomas soportados | Portugues (pt), variante europea |
| Licencia | No disponible |
| Formato de pesos | CTranslate2 (repo de 6,2 GB); compatible con WhisperX y faster-whisper |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3, un transformer con atencion completa que procesa ventanas de audio de 30 segundos y genera tokens de texto de forma autorregresiva. Se ajustan los 1.550 millones de parametros completos (fine-tuning integral, no adaptadores) y se exporta a CTranslate2 en float16 para inferencia optimizada.

El entrenamiento usa el corpus EP-425 (425 horas de portugues europeo, los datos de entrenamiento del proyecto CAMÕES), con transcripciones capitalizadas, puntuadas y reescritas en ortografia post-Acordo. Se realizan 10 epocas con tamano de lote 256. En la version 2 se reconstruyeron los transcritos de Fala Bracarense (105.000 enunciados) a partir de las transcripciones originales, restaurando guiones, cliticos y digitos que se habian perdido en la preparacion del corpus (por ejemplo, "lembro-me" habia quedado como "lembrome"). No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en portugues europeo con salida capitalizada y puntuada.
- Generacion de texto con mayuscula inicial (100 % de las salidas segun la model card) y puntuacion final en el 84 % de los casos.
- Puntuacion interna en la frase en el 34 % de las salidas.
- Ortografia conforme al Acordo Ortografico de 1990: el 99 % de las palabras cuya grafia cambio con la reforma aparecen en forma post-Acordo (aspeto, projeto, acao).
- Escritura correcta de palabras con guion (nota-se, guarda-roupa, segunda-feira) tras la correccion de la version 2.
- Alineacion temporal y diarizacion disponibles a traves de WhisperX (el modelo en si es el componente ASR).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado y transcripcion de medios en portugues europeo: el modelo genera texto puntuado y capitalizado, lo que reduce el trabajo de post-edicion en flujos de subtitulado para television, radio o plataformas de video.
- Actas y minutas de reuniones: con WhisperX se obtienen segmentos con marcas temporales y, opcionalmente, diarizacion, utiles para generar actas con hablantes identificados en entornos corporativos portugueses.
- Archivado y busqueda de fondos audiovisuales: la transcripcion con puntuacion facilita la indexacion textual y la busqueda semantica sobre archivos de audio historicos o institucionales en portugues de Portugal.
- Atencion al cliente y call centers: integrado en faster-whisper con `vad_filter=True`, permite transcribir llamadas con deteccion de actividad de voz y alimentar sistemas de analitica o resumen posterior.
- Investigacion linguistica y corpus: la fidelidad a la ortografia post-Acordo y el tratamiento de cliticos con guion lo hacen util para construir corpus anotados y estudios de variacion del portugues europeo.
- Accesibilidad: generacion de transcripciones legibles para contenido audiovisual dirigido a personas con discapacidad auditiva, gracias a la puntuacion y capitalizacion integradas.
- Evaluacion comparativa de ASR: sirve como referencia para medir sistemas ASR en portugues europeo dentro del benchmark publico CAMÕES.

## Benchmarks y rendimiento

WER (%) en los conjuntos de prueba CAMÕES de portugues europeo, decodificados con WhisperX (float16, lote de 8) y normalizados antes de puntuar (minusculas, sin puntuacion):

| Modelo | RS | BN | T/L | CS | SI | EP Avg. |
|---|---|---|---|---|---|---|
| WhisperLv3-EP-X (paper, salida normalizada) | 7,41 | 4,66 | 10,92 | 10,91 | 27,90 | 12,36 |
| WhisperLv3-EP-X-CPP, version anterior (v1) | 8,24 | 5,61 | 10,38 | 10,91 | 26,52 | 12,33 |
| Este modelo (capitalizado + puntuado) | 7,99 | 5,58 | 10,54 | 10,75 | 25,91 | 12,15 |

Sin SpeechDat (no publico), el WER de este modelo es RS 8,32 y EP Avg. 12,22 (version anterior: RS 8,59, EP Avg. 12,40; WhisperLv3-EP-X: RS 7,8, EP Avg. 12,5). Con guiones conservados y grafias pre y post-Acordo equivalentes, el EP Avg. es 11,51 para este modelo, 11,76 para la version anterior y 13,13 para WhisperLv3-EP-X.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3-4 GB en float16 para el modelo exportado a CTranslate2; en int8 sobre CPU el consumo es menor.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para float16; RTX 3060, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas; en CPU funciona con `compute_type="int8"`.
- Opciones de despliegue: WhisperX (recomendado por el autor), faster-whisper con CTranslate2. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del lote (`batch_size=8` en los ejemplos) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER EP Avg. (CAMÕES) | Salida con formato | Licencia |
|---|---|---|---|---|---|
| WhisperLv3-EP-X-CPP (este) | 1,55B | 30 s por segmento | 12,15 | Si (mayusculas y puntuacion) | No disponible |
| WhisperLv3-EP-X | 1,55B | 30 s por segmento | 12,36 | No (texto normalizado) | No disponible |
| openai/whisper-large-v3 | 1,55B | 30 s por segmento | No evaluado en la model card | Parcial, depende del idioma | MIT (modelo base) |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en portugues europeo; el rendimiento en portugues de Brasil u otras variantes no esta documentado y probablemente sea inferior.
- La licencia no esta indicada en la informacion disponible, por lo que debe verificarse antes de cualquier uso comercial.
- Riesgo de alucinacion propio de Whisper en segmentos con silencio, ruido o audio musical; se recomienda usar deteccion de actividad de voz (`vad_filter=True`).
- El WER es notablemente alto en dominios espontaneos o informales (SI: 25,91 % de media, con PT Fundamental en 36,16 %), lo que limita su uso en conversacion coloquial sin revision.
- El normalizador del paper elimina la primera parte de las palabras con guion en las referencias, lo que penaliza a los modelos que escriben correctamente esas palabras; las cifras deben interpretarse con esa cautela.
- La puntuacion final solo aparece en el 84 % de las salidas y la puntuacion interna en el 34 %, por lo que el texto puede requerir post-procesado para publicacion.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inesc-id/WhisperLv3-EP-X-CPP
- Modelo predecesor: https://huggingface.co/inesc-id/WhisperLv3-EP-X
- Demo CAMÕES ASR: https://huggingface.co/spaces/inesc-id/CAMOES-ASR-DEMO
- Paper CAMÕES: https://arxiv.org/abs/2508.19721
- Benchmark CAMÕES: https://huggingface.co/datasets/inesc-id/camoes_asr
- Repositorio WhisperX: https://github.com/m-bain/whisperX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
