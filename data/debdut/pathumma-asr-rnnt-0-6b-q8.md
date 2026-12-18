# debdut/pathumma-asr-rnnt-0.6b-q8

## Resumen

Pathumma ASR RNNT 0.6B (MLX Q8) es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático del habla `nectec/Pathumma-asr-rnnt-0.6b`, publicado por el usuario `debdut` en Hugging Face. El modelo original pertenece a NECTEC (National Electronics and Computer Technology Center, Tailandia) y está diseñado para transcripción de voz en tailandés e inglés, incluyendo cambio de código (code-switching) entre ambos idiomas.

Se trata de un modelo FastConformer-RNNT de aproximadamente 0,6 mil millones de parámetros (230.846.465 parámetros reportados en los metadatos del Hub), pensado para decodificación greedy RNN-T con soporte de marcas de tiempo. La versión publicada aquí está orientada al ecosistema MLX de Apple (Apple Silicon), con un tamaño de repositorio de 0,7 GB y un peso en disco de 731,2 MB.

Su relevancia es acotada: se trata de una conversión comunitaria con 0 descargas y 0 likes, sin licencia declarada en el Hub, y con métricas muy desiguales entre idiomas (WER del 4,49 % en inglés frente al 66,67 % en tailandés), lo que sugiere que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer + decoder RNNT) |
| Parametros totales | 230.846.465 (0,6B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (8 bits, formato MLX) |
| Idiomas soportados | Tailandes (`th`) e ingles (`en`, con code-switching) |
| Licencia | no disponible |
| Formato de pesos | MLX (Q8); el repositorio declara `safetensors` como tag pero la model card indica formato MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer-RNNT: un encoder FastConformer (variante de Conformer con subsampling agresivo para reducir la longitud de la secuencia) combinado con un decoder RNN-T (Transducer) que permite decodificacion conjunta de emisiones y estados. El modelo decodifica en modo greedy y soporta la generacion de marcas de tiempo por token, lo que facilita la alineacion temporal de la transcripcion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo base es `nectec/Pathumma-asr-rnnt-0.6b`; la contribucion de esta publicacion es la conversion a MLX con cuantizacion Q8 para ejecucion en Apple Silicon. Los datos de la model card indican un tiempo de carga de 0,01 s, un pico de memoria de 991,8 MB y un RTFx de 60,6, lo que indica una inferencia notablemente rapida en hardware compatible.

## Capacidades

- Reconocimiento automatico del habla (ASR) para tailandes e ingles.
- Soporte de code-switching entre tailandes e ingles en una misma locucion.
- Generacion de marcas de tiempo por token mediante la opcion `--timestamps`.
- Decodificacion greedy RNN-T.
- Ejecucion optimizada en Apple Silicon mediante el framework MLX.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni deteccion de emociones.

## Casos de uso

- Transcripcion de audio en tailandes para aplicaciones de actas y notas de reunion: el modelo procesa audio con marcas de tiempo, lo que permite alinear la transcripcion con el audio original en herramientas de revision.
- Subtitulado y generacion de transcripciones con marcas temporales en contenido audiovisual bilingue tailandes-ingles: el soporte de code-switching cubre locuciones mixtas frecuentes en medios tailandeses.
- Prototipado local en equipos Apple Silicon: la cuantizacion Q8 en MLX permite ejecutar el modelo con menos de 1 GB de memoria pico, adecuado para desarrollo en portatiles Mac sin GPU dedicada.
- Pipelines de voz a texto en tiempo casi real: el RTFx de 60,6 indica que el modelo puede transcribir audio muchas veces mas rapido que el tiempo real en hardware compatible, util para procesamiento por lotes.
- Integracion en asistentes de voz para el mercado tailandes: el modelo puede servir como capa ASR en un pipeline de reconocimiento de intenciones, aunque el WER en tailandes (66,67 %) limita su fiabilidad en produccion.
- Evaluacion comparativa de conversiones cuantizadas: util como referencia para medir el impacto de la cuantizacion Q8 en MLX frente al modelo original en precision completa.
- Investigacion en ASR de bajo recurso: el modelo puede servir de punto de partida para fine-tuning en variantes dialectales del tailandes, siempre que se resuelva la licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 731,2 MB |
| Memoria pico | 991,8 MB |
| Tiempo de carga | 0,01 s |
| RTFx | 60,6 |
| WER global | 13,66 % |
| CER global | 4,05 % |
| WER ingles (`en`) | 4,49 % |
| CER ingles (`en`) | 2,62 % |
| WER tailandes (`th`) | 66,67 % |
| CER tailandes (`th`) | 5,41 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. La discrepancia entre el WER y el CER en tailandes (66,67 % frente a 5,41 %) sugiere que los errores se concentran en la segmentacion de palabras, algo habitual en idiomas sin espacios entre palabras como el tailandes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 991,8 MB en pico segun la model card, para la version Q8.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con al menos 2 GB de memoria unificada disponible; tambien en iPhone/iPad con MLX si se adapta el entorno.
- Opciones de despliegue: scripts propios de MLX (el ejemplo de la model card usa `scripts/nemo_rnnt_mlx_infer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 60,6 (mas de 60 veces tiempo real) en el hardware de referencia del autor; no se especifica el chip exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B (MLX Q8) | 230,8 M | `th`, `en` | MLX Q8 | no disponible | Conversion comunitaria, 0 descargas |
| `nectec/Pathumma-asr-rnnt-0.6b` (upstream) | ~0,6B | `th`, `en` | no disponible | no disponible | Modelo original de NECTEC |
| Whisper large-v3 (OpenAI) | 1,55B | multilingue (incluye `th`) | safetensors, GGUF | MIT | Referencia generalista, mayor tamano |
| Whisper small (OpenAI) | 244 M | multilingue | safetensors, GGUF | MIT | Tamano comparable, sin marcas de tiempo nativas por token |

La comparativa con Whisper es orientativa: no se dispone de resultados de benchmarks de este modelo frente a Whisper en la informacion proporcionada, por lo que no puede afirmarse superioridad en ningun eje.

## Limitaciones y advertencias

- El WER en tailandes es muy alto (66,67 %), aunque el CER es bajo (5,41 %); la utilidad real en tailandes depende de si la aplicacion tolera errores de segmentacion de palabras.
- Licencia no declarada en el Hub: no puede asumirse uso comercial sin consultar al autor del modelo original (`nectec`) y al autor de la conversion.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Solo soporta tailandes e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Dependencia del ecosistema MLX: no es portable directamente a CUDA, vLLM o llama.cpp sin conversion adicional.
- La cuantizacion Q8 puede introducir degradacion adicional respecto al modelo original en precision completa; no se aportan metricas comparativas entre ambas versiones.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o cambios de idioma no cubiertos por el entrenamiento.
- No se documenta el preprocesado de audio requerido (frecuencia de muestreo, normalizacion), lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/pathumma-asr-rnnt-0.6b-q8
- Modelo upstream: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Repositorio MLX: https://github.com/ml-explore/mlx
