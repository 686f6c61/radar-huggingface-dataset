# inspiredlabs/Cohere-Transcribe-2-Nano-532MB-Comparison

## Resumen
Cohere Transcribe 2 Nano · 532.06 MB Research Comparison es un checkpoint derivado del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicado por inspiredlabs. Se trata de un modelo de transcripcion de voz en ingles, cuantizado a INT8 y con una correccion de rango ocho (semilla 4198), pensado exclusivamente para comparaciones offline de transcripcion de habla en ingles.

El modelo reduce el almacenamiento de pesos de 912.147.414 a 532.061.870 bytes (un 41,67% menos), con una descarga total de unos 535,5 MB incluyendo tokenizador y configuracion. Es un derivado independiente del Nano de Cohere Labs y se distribuye bajo licencia Apache 2.0.

Su relevancia estriba en que documenta una tecnica de destilacion recursiva aplicada a un modelo ASR con resultados medidos y publicados, aunque sus mejoras sobre el modelo base son marginales y no se transfieren a todos los idiomas evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0 Nano, cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | ingles (etiquetado); evaluado tambien en 14 idiomas de FLEURS |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere cargador propio por el empaquetado personalizado) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint CohereLabs/cohere-transcribe-2.0-nano y aplica una destilacion recursiva descrita en el documento "Recursive Distillation Lowers Perplexity". Concretamente, incorpora pesos INT8 y una correccion de rango ocho con semilla 4198, y los pesos se expanden a FP32 en CPU en tiempo de inferencia mediante un cargador incluido.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion publicada incluye 72 clips en ingles de LibriSpeech de 12 hablantes nuevos, donde el checkpoint obtuvo una perplejidad de 1,6406 frente a 1,6479 del control "teacher-only" emparejado, con 12 ediciones de palabra en 849 palabras en ambos casos. En 9.911 grabaciones FLEURS de 14 idiomas, los transcritos coincidieron exactamente en 9.815 grabaciones.

## Capacidades
- Reconocimiento automatico del habla y transcripcion de audio en ingles (modo verbatim en ingles con decodificacion greedy).
- Conversion de entrada de audio desde WAV o FLAC a 16 kHz mono por parte del cargador incluido.
- Inferencia offline en CPU con expansion de pesos a FP32.
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles, aunque fue evaluado en 14 idiomas de FLEURS con resultados similares al modelo base.
- Uso como punto de comparacion frente al modelo Nano original con el mismo audio y configuracion de decodificacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso
- Comparacion de destilacion en investigacion ASR: usar este checkpoint junto con el Nano original sobre el mismo audio en ingles y decodificacion greedy para medir diferencias de perplejidad, errores de palabra y huella de memoria.
- Auditoria de transcripciones en ingles offline: ejecutar transcribe.py sobre grabaciones WAV o FLAC para obtener transcripciones sin conexion en entornos con recursos limitados, dado su tamano de ~535,5 MB.
- Evaluacion de cuantizacion INT8 en ASR: comparar el rendimiento del checkpoint frente al modelo en FP para validar si la compresion del 41,67% de almacenamiento penaliza la precision.
- Reproducibilidad de experimentos: verificar los hashes con SHA256SUMS y reproducir las cifras publicadas sobre LibriSpeech y FLEURS con el protocolo documentado.
- Prototipado de pipelines de transcripcion en CPU: integrar el cargador incluido en un entorno Python 3.12 sin autenticacion para experimentar con transcripcion en ingles.
- Estudio de transferencia entre idiomas: usar los resultados de FLEURS (9.911 grabaciones, 14 idiomas) para investigar por que la mejora en LibriSpeech no se generaliza al corpus multilingue.

## Benchmarks y rendimiento

| Prueba | Este checkpoint | Control teacher-only | Nano original | Teacher completo |
|---|---|---|---|---|
| Perplejidad en LibriSpeech (72 clips, 12 hablantes) | 1,6406 | 1,6479 | no disponible | no disponible |
| Ediciones de palabra en LibriSpeech (de 849 palabras) | 12 | 12 | no disponible | no disponible |
| Perplejidad agrupada en FLEURS (499.149 tokens) | 1,27852 | 1,27843 | no disponible | no disponible |
| CER medio en FLEURS (14 idiomas) | 2,995% | no disponible | 2,998% | 2,168% |
| Instancias con transcripcion identica a control en FLEURS (de 9.911) | 9.815 | — | — | — |

En FLEURS, este checkpoint realizo 21 ediciones de caracter menos que el Nano original, con un intervalo de confianza al 95% para el cambio en CER agrupado que abarca cero (−0,01483 a +0,00958 puntos porcentuales). Solo japones y polaco mejoraron.

## Requisitos de hardware
- Almacenamiento: repositorio de 0,5 GB (unos 535,5 MB de descarga completa con tokenizador y configuracion).
- Memoria: los pesos INT8 se expanden a FP32 en CPU durante la inferencia, por lo que el consumo de RAM es mayor que el tamano del archivo.
- GPU: no se documenta uso de GPU; el entorno de referencia es CPU.
- GPU de consumo: no disponible (no se indica soporte GPU ni requisitos).
- Despliegue: cargador propio incluido (transcribe.py) con Python 3.12 y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card recomienda medir RAM y latencia por separado.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Idiomas | Licencia | Resultado principal |
|---|---|---|---|---|
| Este checkpoint (532.06 MB) | 532.061.870 bytes | en (etiquetado) | Apache 2.0 | Perplejidad 1,6406 en LibriSpeech; CER 2,995% en FLEURS |
| CohereLabs/cohere-transcribe-2.0-nano | 912.147.414 bytes (según la card) | no disponible | Apache 2.0 (base) | CER 2,998% en FLEURS |
| Teacher completo | no disponible | 14 idiomas evaluados | no disponible | CER 2,168% en FLEURS |
| Control teacher-only (semilla 4198) | no disponible | en y FLEURS | no disponible | Perplejidad 1,6479 en LibriSpeech; 1,27843 en FLEURS |

## Limitaciones y advertencias
- Los resultados en ingles de LibriSpeech no se transfirieron a FLEURS; la mejora es marginal y los intervalos de confianza abarcan cero.
- La evaluacion se limita a grabaciones cortas de habla leida; no se cubren dominios como conversacion espontanea, ruido o acentos no representados.
- El modelo esta etiquetado solo para ingles y la interfaz de linea de comandos selecciona ingles por defecto.
- El empaquetado de pesos es personalizado: no es compatible con cargadores estandar sin el script incluido, y exige mantener juntos ambos archivos.
- La expansion de pesos a FP32 en CPU implica un mayor consumo de memoria y posibles latencias mas altas.
- Es un checkpoint de investigacion "inference-only"; no se debe asumir una reduccion de errores de transcripcion en produccion.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en audio largo; conviene validar con datos propios antes de uso productivo.
- Aunque la licencia es Apache 2.0, se recomienda revisar el archivo NOTICE para las obligaciones de atribucion derivadas de la modificacion.

## Enlaces
- Hugging Face: https://huggingface.co/inspiredlabs/Cohere-Transcribe-2-Nano-532MB-Comparison
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Documento de destilacion recursiva: https://github.com/inspiredlabs/recursive-distillation/blob/main/recursive-distillation.md
- Comparativa y limitaciones (COHERE_GATED): https://github.com/inspiredlabs/recursive-distillation/blob/main/docs/COHERE_GATED.md
- Evidencia agregada FLEURS: https://github.com/inspiredlabs/recursive-distillation/blob/954c0fe5e28578db68330d35d44d674654c88dd0/evidence/cohere-fleurs.json
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia (archivo LICENSE) y avisos (NOTICE) en el repositorio del modelo.
