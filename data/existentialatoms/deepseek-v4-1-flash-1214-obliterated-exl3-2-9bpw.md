# ExistentialAtoms/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-2.9bpw es una cuantizacion EXL3 (ExLlamaV3) de un modelo base derivado de DeepSeek-V4.1-Flash-1214, publicado por el usuario ExistentialAtoms. Se trata de un checkpoint cuantizado a 2,9 bits por peso (bpw) en formato EXL3, pensado para ejecutarse con la libreria ExLlamaV3 y reducir drasticamente los requisitos de memoria frente al modelo original. El modelo base sobre el que se construye es OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, una variante del DeepSeek-V4.1-Flash-1214 de DeepSeek.

El checkpoint declara 105.247.867.090 parametros en los metadatos del Hub y un tamano de repositorio de 210,6 GB. La cuantizacion usa los anchos de bits por tensor del pack Mia-AiLab 1017 EAQ v1 y se convirtio con ExLlamaV3 1.7.4 en modo TensorFold TP2, con escalas de salida siempre activas. El autor no reclama equivalencia de calidad con el modelo original ni validacion de inferencia.

Su relevancia es practica: permite desplegar un modelo de la familia DeepSeek V4.1 en hardware con menos VRAM gracias a la cuantizacion EXL3 a 2,9 bpw, aunque con las advertencias habituales de una cuantizacion agresiva y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia DeepSeek V4.1; detalles no especificados en la informacion) |
| Parametros totales | 105.247.867.090 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,9 bpw (anchos de bits por tensor del pack Mia-AiLab 1017 EAQ v1) |
| Idiomas soportados | no disponibles |
| Licencia | lysios-community-model-license-v1.0 (license: other) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos indican que pertenece a la familia DeepSeek V4.1 (tag `deepseek_v41`) y que el checkpoint es una cuantizacion del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, que a su vez deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214.

La cuantizacion se realizo con ExLlamaV3 1.7.4 en formato TensorFold TP2, con escalas de salida siempre activas y anchos de bits por tensor tomados del pack Mia-AiLab 1017 EAQ v1. Los shards Engram 47 y 48 del modelo base son byte-identicos a los de deepseek-ai/DeepSeek-V4.1-Flash-1214 y deben servirse con esos. La capa superpuesta "1017 Keys" queda excluida. El autor no reclama equivalencia de calidad con el modelo original ni validacion de inferencia. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base DeepSeek V4.1, aunque no se detallan en la informacion disponible.
- Codigo y matematicas: no confirmado en la documentacion proporcionada.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia acelerada mediante ExLlamaV3: si, el checkpoint esta especificamente empaquetado para esta libreria.

## Casos de uso

- Despliegue en GPU con VRAM limitada: la cuantizacion a 2,9 bpw reduce el peso del modelo a aproximadamente 210,6 GB de repositorio, permitiendo ejecutar un modelo de ~105.000 millones de parametros en configuraciones multi-GPU o en GPUs de gama alta con menos memoria que el modelo en precision completa.
- Inferencia local con ExLlamaV3: el checkpoint esta empaquetado especificamente para ExLlamaV3 (TensorFold TP2), por lo que es adecuado para pipelines de inferencia que ya usan esta libreria y buscan un modelo grande con cuantizacion agresiva.
- Experimentacion e investigacion: util para investigadores que quieran evaluar el comportamiento de un modelo DeepSeek V4.1 cuantizado a 2,9 bpw y comparar la degradacion frente al modelo original.
- Servicio de generacion de texto en entornos con restricciones de memoria: al reducir el espacio de pesos, permite servir un modelo de gran tamano en infraestructura donde el checkpoint completo no cabria.
- Pruebas de calidad de cuantizacion: el checkpoint sirve como punto de partida para medir el impacto de la cuantizacion EXL3 a 2,9 bpw sobre las capacidades del modelo base, dado que el autor no publica validacion.
- Integracion en entornos de desarrollo con ExLlamaV3: para equipos que ya tienen experiencia con la libreria y quieren incorporar un modelo de la familia DeepSeek V4.1 sin cambiar su stack de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama equivalencia de calidad con el modelo original ni validacion de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 210,6 GB, por lo que se requiere un entorno multi-GPU o GPUs con memoria agregada suficiente para cargar los pesos EXL3 a 2,9 bpw; no se dispone de estimaciones de VRAM adicional para el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, se requiere infraestructura multi-GPU de gama alta (no se especifican modelos concretos).
- Cabe en consumer GPU: no disponible; el tamano del repositorio (210,6 GB) supera la VRAM de una unica GPU de consumo.
- Opciones de despliegue: ExLlamaV3 (libreria declarada en el checkpoint); no se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-2.9bpw | 105.247.867.090 | no disponible | EXL3 2,9 bpw | lysios-community-model-license-v1.0 | Hugging Face (0 descargas) |
| OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo original) |

No se dispone de datos suficientes para comparar parametros, contexto y rendimiento con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,9 bpw: el autor no reclama equivalencia de calidad con el modelo original ni validacion de inferencia, por lo que la degradacion de rendimiento es posible y no esta cuantificada.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan evaluar el impacto de la cuantizacion.
- Licencia: lysios-community-model-license-v1.0 (license: other); es necesario revisar los terminos de la licencia antes de cualquier uso comercial, ya que no se detallan en la informacion disponible.
- Dependencia de shards externos: los shards Engram 47 y 48 deben servirse desde deepseek-ai/DeepSeek-V4.1-Flash-1214, lo que anade una dependencia de descarga y verificacion.
- Capa "1017 Keys" excluida: el checkpoint no incluye esta capa superpuesta, lo que puede afectar al comportamiento respecto al modelo base.
- Dependencia de ExLlamaV3: el formato EXL3 solo es utilizable con esta libreria; no es portable a otros motores de inferencia sin conversion.
- Idiomas y contexto no documentados: no se dispone de informacion sobre cobertura linguistica ni longitud de contexto.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ExistentialAtoms/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-2.9bpw
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio ExLlamaV3: no disponible en la informacion proporcionada
