# Gurbani-AI-sevadaar/sttm-asr-zipformer-v1

## Resumen

sttm-asr-zipformer-v1 es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por Gurbani-AI-sevadaar, orientado a la transcripcion de recitacion sikh en gurmukhi y punjabi: kirtan, sehaj path y nitnem. Se distribuye como grafo ONNX para sherpa-onnx, una libreria de inferencia en C++, con lo que puede ejecutarse en CPU y dispositivos de borde sin un stack de Python pesado.

El modelo emplea una arquitectura Zipformer, una variante efficiente del transducer RNNT, asi que la libreria oficial (sherpa-onnx) cubre el bucle de decodificacion. El repositorio ocupa 0,9 GB y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face. La ventana de contexto y el recuento exacto de parametros no se detallan en la model card.

Su interes ahora es doble: por un lado, el dominio es muy especifico (literatura religiosa en gurmukhi, un vocabulario practicamente ausente en los ASR generalistas); por otro, el formato sherpa-onnx permite ejecutar captions en directo en dispositivos modestos. Los datos de entrenamiento provienen de varios datasets propios de kirtan, sehaj path y nitnem, y la evaluacion publicada cubre conjuntos de test con un WER tan bajo como 0,89% en int8 ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer RNNT, con soporte de decodificacion CTC y streaming) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ASR en streaming, ventana definida por el decodificador) |
| Tipos de cuantizacion | int8 ONNX y PyTorch (fp32) segun model-index |
| Idiomas soportados | Punjabi (pa), gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx) y PyTorch |

## Arquitectura y entrenamiento

Zipformer es una arquitectura de tipo transducer (RNNT) que combina un encoder con bloques de atencion multi-escala, capas de convolucion y normalizacion con atención linealizada; a diferencia de un transformer clasico, su coste de atencion escala mejor con la longitud de la entrada, lo que la hace adecuada para captions en directo. El modelo tambien expone decodificacion CTC ademas de RNNT, lo que permite elegir entre precision y latencia.

La model card indica que el entrenamiento se realizo sobre datasets propios del proyecto, los cuales aparecen en los tags: gurbani-kirtan-v4-sgpc, gurbani-kirtan-v4-mixed, gurbani-kirtan-v3, gurbani-kirtan-v2, gurbani-sehaj-path-v3-pangati, gurbani-sehajpath-v2, gurbani-nitnem-bani-v4 y baniguru/speech_data_recordings. No se detalla el numero de horas, la composicion exacta del dataset, ni si hubo etapas de refinamiento como RLHF o DPO. Los tags indican que el modelo se entreno con icefall y k2, el framework de referencia para modelos Zipformer en Sherpa/icefall.

No se reporta en la informacion disponible innovacion tecnica adicional (decodificacion especulativa, attention linear concreta, etc.) mas alla de las propias del encoder Zipformer.

## Capacidades

- Generacion de texto ASR en gurmukhi y punjabi, con foco en recitacion religiosa (kirtan, sehaj path, nitnem).
- Inferencia en streaming y tiempo real para captions en directo.
- Decodificacion RNNT y CTC (la model card menciona ambas etiquetas).
- Ejecucion en CPU mediante ONNX con cuantizacion int8.
- Empaquetado nativo para sherpa-onnx, con envoltorios en C++, Python, etc.
- No se describe soporte de tool calling, agentes, vision ni audio clasico (segmentacion) fuera del propio ASR.

## Casos de uso

- Captions en directo en retransmisiones de kirtan: el formato sherpa-onnx con RNNT en streaming permite alimentar sustras de audio continuos y emitir texto gurmukhi con baja latencia, ideal para eventos en gurdwara o streaming web.
- Transcripcion offline de sehaj path y nitnem: el modelo puede procesar grabaciones de sesiones completas y generar transcripciones alineadas con la bani, aprovechando el vocabulario domain-specific que los ASR generalistas suelen fallar.
- Accesibilidad y subtitulado para personas con discapacidad auditiva: la combinacion de inferencia en CPU y decodificacion en streaming permite subtitular en tiempo real en movil o Raspberry Pi.
- Archivado digital de recitaciones: transcripcion masiva de horas de audio para indexar busquedas por pangati o fragmento, usando int8 ONNX para reducir coste de computo.
- Aplicaciones moviles de estudio de bani: el modelo ONNX cabe en aplicaciones moviles o de borde; puede usarse como asistente de pronunciacion o para verificar si la recitacion coincide con la esperada.
- Deteccion de errores de recitacion (kirtan/nitnem): la transcripcion por fragmento permite comparar con el texto canonico y destacar desviaciones en tiempo real, como apoyo a cursos y entrenamiento.
- Investigacion linguistica sobre corpus audiovisuales: la transcripcion permite construir corpus alineados para estudio fonetico y lexical del punjabi religioso.

## Benchmarks y rendimiento

Los datos siguientes estan declarados por el autor en el model-index y no han sido verificados (verified: false). Las filas con "int8 ONNX" usan el grafo ONNX cuantizado; las filas con "PyTorch" usan el modelo en precision completa. Todas las metricas corresponden a streaming con beam de 4.

| Dataset (test) | Backend | WER | CER |
|---|---|---|---|
| gurbani-asr-v4-eval (Kirtan) | int8 ONNX, streaming, beam 4 | 22,3% | 14,7% |
| gurbani-asr-v4-eval (Kirtan) | PyTorch, streaming, beam 4 | 21,3% | 13,7% |
| Dataset no especificado (conjunto 2) | int8 ONNX, streaming, beam 4 | 13,6% | 7,7% |
| Dataset no especificado (conjunto 2) | PyTorch, streaming, beam 4 | 12,8% | 7,0% |
| Dataset no especificado (conjunto 3) | int8 ONNX, streaming, beam 4 | 0,89% | 0,59% |
| Dataset no especificado (conjunto 3) | PyTorch, streaming, beam 4 | 0,96% | 0,60% |

Observaciones: el model-index enumera tres conjuntos de evaluacion pero solo etiqueta el primero (gurbani-asr-v4-eval, split test); los dos restantes no aparecen identificados. La diferencia entre ONNX int8 y PyTorch es pequeña (por debajo de 1,5 puntos de WER en todos los pares), lo que sugiere que la cuantizacion degrada poco el rendimiento. No se han publicado resultados de benchmarks sobre MMLU, HumanEval o GSM8K, porque el modelo es de ASR, no de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio contiene 0,9 GB, de modo que una cuantizacion int8 del grafo deberia caber en < 1 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre (por ejemplo, RTX 2060, RTX 3050 o superiores); tambien funciona en Intel/Apple Silicon via ONNX.
- Consumidor: si, cabe con holgura en GPUs de gama media y baja, y tambien en CPU (dado el formato sherpa-onnx).
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS, etc.), ONNXRuntime y PyTorch para el checkpoint nativo. No se documenta vLLM ni Ollama, porque no es un modelo de texto generativo.
- Latencia y throughput: no disponibles; el model-index solo reporta WER/CER en streaming con beam 4.

## Comparativa con modelos similares

No hay en la informacion disponible una comparativa directa publicada frente a otros ASR en gurmukhi/punjabi. En el espacio general, Zipformer esta pensado como alternativa mas rapida y ligera que Whisper, y sherpa-onnx lo despliega en CPU sin GPU, mientras que Whisper tiende a necesitar mas VRAM y no esta entrenado con la misma densidad de vocabulario religioso. No se aportan cifras comparativas verificadas.

| Criterio | sttm-asr-zipformer-v1 | Whisper (multilingue general) | ASR Zipformer generico (icefall) |
|---|---|---|---|
| Arquitectura | Zipformer RNNT/CTC | Transformer encoder-decoder | Zipformer RNNT |
| Parametros | No disponible | Segun variante (no aplica aqui) | No disponible |
| Dominio | Gurmukhi religioso (kirtan, sehaj path, nitnem) | Multilingue general, sin foco en gurmukhi | Voz general |
| Formato | ONNX, PyTorch | GGUF/Transformers | ONNX, PyTorch |
| Streaming | Si | No nativo | Si |
| Licencia | Apache 2.0 | Apache 2.0 / MIT (segun variante) | Apache 2.0 |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica el uso en entornos automatizados de CI/CD.
- Dataset de evaluacion parcialmente no identificado: dos de los tres conjuntos del model-index no estan etiquetados, lo que dificulta interpretar los WER publicados.
- Resultados no verificados: todos los valores del model-index tienen verified: false y los publica el propio autor.
- Dominio muy reducido: punjabi/gurmukhi de recitacion religiosa; el rendimiento en habla conversacional o en punjabi fuera de ese registro es desconocido.
- No hay datos de sesgo, alucinacion ni robustez frente a ruido: los WER en kirtan (22,3%) sugieren que el audio musical y de congregacion sigue siendo dificil; debe validarse en el caso de uso concreto.
- Contexto no disponible: al ser un ASR en streaming, la duracion maxima de segmento depende del decodificador y del stack de sherpa-onnx, no del modelo.
- Sin parametros ni horas de audio documentadas: no se puede estimar coste de entrenamiento ni reproducibilidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los terminos de los datasets fuente citados (gurbani-kirtan-v* etc.) por si tienen condiciones adicionales.
- No es un modelo generativo ni de chat: no responde a preguntas ni ejecuta tool calling; solo transcribe audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
- Libreria de inferencia: sherpa-onnx (https://github.com/k2-fsa/sherpa-onnx)
- Framework de entrenamiento reference: icefall / k2 (https://github.com/k2-fsa/icefall)
- Datasets citados en los tags:
  - Gurbani-AI-sevadaar/gurbani-kirtan-v4-sgpc
  - Gurbani-AI-sevadaar/gurbani-kirtan-v4-mixed
  - Gurbani-AI-sevadaar/gurbani-kirtan-v3
  - Gurbani-AI-sevadaar/gurbani-kirtan-v2
  - Gurbani-AI-sevadaar/gurbani-sehaj-path-v3-pangati
  - Gurbani-AI-sevadaar/gurbani-sehajpath-v2
  - Gurbani-AI-sevadaar/gurbani-nitnem-bani-v4
  - baniguru/speech_data_recordings
- Conjunto de evaluacion citado: Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- No se han encontrado en la busqueda web papers, demos ni blogs adicionales sobre este modelo.
