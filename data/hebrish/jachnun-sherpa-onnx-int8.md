# Hebrish/Jachnun-sherpa-onnx-int8

## Resumen

Jachnun-sherpa-onnx-int8 es una version cuantizada a int8 del modelo de reconocimiento automatico del habla Hebrish/Jachnun, empaquetada en formato ONNX y optimizada para su despliegue con la libreria sherpa-onnx. El modelo realiza transcripcion de audio a texto en hebreo e ingles, incluyendo cambios de codigo (code-switching) entre ambos idiomas dentro de una misma emision, un escenario frecuente en comunidades bilingues.

La arquitectura subyacente es un transducer TDT (Token-and-Duration Transducer) de la familia Parakeet, un diseno que combina un encoder y un predictor con un decodificador conjunto que predice tanto tokens como duraciones, lo que reduce el coste computacional frente a los transducers clasicos. La cuantizacion int8 y el formato ONNX buscan facilitar la inferencia en CPU y en dispositivos sin GPU dedicada.

El modelo es relevante para quienes necesitan ASR bilingue hebreo-ingles desplegable en entornos ligeros (aplicaciones de escritorio, movil, edge) mediante sherpa-onnx, sin depender de frameworks de deep learning pesados. El acceso esta restringido y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer), familia Parakeet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | ingles (en), hebreo (he), con code-switching |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo deriva de Hebrish/Jachnun y emplea una arquitectura transducer TDT, en la que el decodificador conjunto predice simultaneamente el token de salida y su duracion. Este diseno, popularizado por la familia Parakeet, reduce el numero de pasos de decodificacion en comparacion con los transducers convencionales y mejora la eficiencia en inferencia. El modelo esta especializado en reconocimiento de habla bilingue hebreo-ingles con soporte explicito de cambios de codigo.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de alineamiento forzado, destilacion o ajuste fino con RLHF. La version aqui descrita es una conversion a ONNX con cuantizacion int8 del modelo base, orientada a reducir el tamano y acelerar la inferencia en CPU mediante sherpa-onnx.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hebreo e ingles.
- Manejo de code-switching: transcribe emisiones que alternan hebreo e ingles dentro de una misma frase.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones.
- Inferencia optimizada mediante sherpa-onnx en formato ONNX int8.
- Ejecucion en CPU y en dispositivos de recursos limitados.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de transcripcion.
- Capacidades de vision o audio generativo: no disponibles.

## Casos de uso

- Transcripcion de reuniones bilingues: equipos en Israel que alternan hebreo e ingles pueden generar actas automaticas con un unico modelo, sin segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual: generacion de subtitulos para videos donde los hablantes mezclan ambos idiomas, aprovechando el soporte nativo de code-switching.
- Atencion al cliente telefonica: transcripcion de llamadas en centros de soporte israelies para analitica y control de calidad, desplegable en servidores sin GPU mediante sherpa-onnx.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo real en aplicaciones de escritorio o movil, gracias al runtime ligero y la cuantizacion int8.
- Investigacion linguistica: analisis de corpus orales bilingues, con transcripcion automatizada de grabaciones que mezclan hebreo e ingles.
- Sistemas embebidos y edge: despliegue en dispositivos con recursos limitados donde no es viable ejecutar un modelo de gran tamano en GPU.
- Documentacion clinica o legal: dictado de notas en entornos profesionales bilingues, con procesamiento local para preservar la privacidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en su configuracion principal, ya que el modelo esta pensado para ejecucion en CPU mediante ONNX int8.
- GPU recomendadas: no especificadas; el formato sherpa-onnx prioriza CPU. Cualquier GPU compatible con ONNX Runtime podria usarse, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: si, en principio cualquier GPU con soporte ONNX Runtime, aunque el objetivo del empaquetado es la inferencia en CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 3,3 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jachnun-sherpa-onnx-int8 | Transducer TDT (Parakeet) | he, en (code-switching) | ONNX int8 | cc-by-4.0 | Acceso restringido (gated) |
| Hebrish/Jachnun | Transducer TDT (Parakeet) | he, en | no disponible | no disponible | no disponible |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingue (incluye he, en) | safetensors, GGUF, ONNX | MIT | Publico |
| NVIDIA Parakeet | Transducer TDT | principalmente ingles | NeMo, ONNX | no disponible | Publico |

La comparativa con Whisper es la mas directa para uso practico: Whisper cubre mas idiomas y tiene licencia MIT, pero no esta especializado en code-switching hebreo-ingles ni ofrece un empaquetado int8 especifico para sherpa-onnx. Parakeet comparte familia arquitectonica pero su cobertura linguistica se centra en ingles.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Cobertura linguistica limitada a hebreo e ingles; no debe usarse para otros idiomas.
- La cuantizacion int8 puede introducir una perdida de precision respecto al modelo base, especialmente en audio ruidoso o con acentos marcados.
- Riesgo de errores en nombres propios, terminos tecnicos y numeros, comun en modelos ASR.
- No se han publicado metricas de WER ni benchmarks que permitan validar su calidad frente a alternativas.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones adicionales del acceso gated y del modelo base.
- No dispone de funcionalidades de diarizacion de hablantes ni puntuacion automatica documentadas.
- Para produccion, es recomendable evaluar el WER en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Jachnun-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Hebrish/Jachnun
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- DOI asociado: https://doi.org/10.57967/hf/11114
