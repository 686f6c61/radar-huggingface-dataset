# dp997/cohere-transcribe-2.0-nano-numerals-gguf

## Resumen

Cohere Transcribe 2.0 Nano: numerals (GGUF) es una compilación en formato GGUF de un ajuste fino del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs. El ajuste fino, obra del usuario dp997, modifica el comportamiento del decodificador para que los números se transcriban como dígitos en lugar de palabras, algo especialmente útil en polaco (por ejemplo, "o godzinie 23.35" en vez de "o godzinie dwudziestej trzeciej trzydzieści pięć"). El modelo base Nano cuenta con 456 millones de parámetros, una cifra contenida que lo sitúa en la gama de modelos ASR ligeros desplegables en CPU.

Este repositorio distribuye únicamente los pesos cuantizados para transcribe.cpp, una implementación de inferencia centrada en eficiencia. El ajuste fino está fusionado en los pesos, por lo que no requiere adaptadores adicionales y los ficheros son intercambiables con los GGUF del modelo Nano base. Las modificaciones afectan solo a 28 tensores del decodificador, mientras que el codificador y las cabeceras de timestamps permanecen intactos.

Su relevancia radica en la mejora de la transcripción de cifras en contextos como horas, importes o fechas en polaco, con un WER de 5,82 en FLEURS frente al 6,27 del modelo base, y un 95,5 % de tokens numéricos en formato dígito. El modelo solo está entrenado para polaco e inglés y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para reconocimiento automatico del habla (hereda la del modelo base Cohere Transcribe 2.0 Nano) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Q5_K_M (incluidos en el repo) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Cohere Transcribe 2.0 Nano, un sistema ASR de tipo encoder-decoder con 456 millones de parametros. La intervencion del autor se limita al decodificador: solo 28 tensores difieren del modelo base, lo que indica que el ajuste se centro en la generacion de tokens numericos sin alterar la representacion acustica ni la deteccion temporal. El codificador y las cabeceras de timestamps no se modificaron, por lo que los timestamps a nivel de palabra se mantienen identicos a los del modelo base.

Los datos de entrenamiento especificos (numero de horas de audio, composicion del corpus, uso de RLHF o DPO) no se detallan en la informacion disponible; la model card remite a la ficha del modelo principal para los detalles de entrenamiento. La conversion a GGUF se realizo con el conversor de transcribe.cpp en el commit `fcdf11c`, y la cuantizacion con su cuantizador. El checkpoint publicado fue seleccionado tras observar las puntuaciones en el conjunto de test de FLEURS, lo que el propio autor advierte que puede inflar los resultados.

## Capacidades

- Transcripcion de voz a texto en polaco e ingles.
- Escritura de numeros como digitos en lugar de palabras, con especial enfasis en polaco (horas, importes, fechas).
- Generacion de timestamps a nivel de palabra, heredados sin cambios del modelo base.
- Inferencia en CPU mediante transcribe.cpp, sin necesidad de GPU.
- Compatibilidad directa con los GGUF del modelo Nano base (intercambiables sin cambios de metadatos).
- No dispone de soporte documentado de tool calling, agentes, vision ni audio adicional mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en polaco: el modelo convierte cifras habladas en digitos, lo que facilita el postprocesado automatico de horas y cantidades sin necesidad de normalizacion posterior.
- Subtitulado de contenido audiovisual: los timestamps a nivel de palabra permiten alinear subtitulos con precision, y la salida en digitos simplifica la revision de cifras en guiones.
- Actas de reuniones con referencias horarias: frases como "a las 23.35" se transcriben directamente en formato numerico, reduciendo errores en la generacion de resumenes.
- Dictado de informes financieros o administrativos: la transcripcion de importes y fechas como digitos agiliza la extraccion de entidades en pipelines de datos.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU con transcribe.cpp y ocupar 386 MB en Q5_K_M, es adecuado para entornos con recursos limitados o integracion en aplicaciones de escritorio.
- Procesamiento por lotes de audio en ingles y polaco: el modelo cubre ambos idiomas con WER de 3,78 en ingles y 5,82 en polaco (FLEURS), lo que permite un pipeline unico bilingue.
- Sistemas de atencion al cliente con transcripcion en tiempo real: la ligereza del modelo permite transcripciones continuas en servidores modestos, aunque la latencia y el throughput concretos no estan documentados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de FLEURS con cuantizacion Q5_K_M y transcribe.cpp en CPU (commit `fcdf11c`):

| Modelo | pl WER | pl numeral-clip WER | pl digit tokens | pl spam | en WER | de | es | fr |
|---|---|---|---|---|---|---|---|---|
| base Nano Q5_K_M | 6,27 | 9,52 | 77 % | 2 | 4,03 | 4,44 | 3,04 | 5,29 |
| numerals Q5_K_M | 5,82 | 7,42 | 95,5 % | 12 | 3,78 | 3,78 | 2,56 | 5,32 |

El autor advierte que el checkpoint se eligio despues de ver las puntuaciones de test, por lo que los resultados deben considerarse optimistas. Las columnas de aleman, espanol y frances corresponden a evaluaciones del modelo base no entrenadas especificamente en este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, ya que transcribe.cpp ejecuta en CPU; el fichero Q5_K_M ocupa 386 MB y el BF16 942 MB.
- GPU recomendadas: no se documentan; el modelo esta pensado para CPU. Cualquier GPU con al menos 1 GB de memoria libre podria alojar los pesos, pero no hay soporte oficial descrito.
- Cabe en GPU consumer: si, por tamano (inferior a 1 GB en Q5_K_M), aunque la ruta soportada es CPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano: numerals (GGUF) | 456 M | no disponible | pl, en | Apache-2.0 | GGUF |
| Cohere Transcribe 2.0 Nano (base) | 456 M | no disponible | pl, en (y otros segun el base) | Apache-2.0 | safetensors, GGUF |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingue | MIT | safetensors, GGUF |

La comparacion con Whisper large-v3 se incluye como referencia de categoria ASR, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada. El modelo base Nano es la alternativa directa mas cercana y comparte arquitectura, tamano y licencia.

## Limitaciones y advertencias

- Solo se entreno para polaco e ingles; el rendimiento en otros idiomas no esta garantizado y las columnas de aleman, espanol y frances proceden del modelo base.
- El modelo genera mas digitos espurios que el base (metrica de spam: 2 frente a 12), lo que puede introducir cifras incorrectas en la transcripcion.
- Los resultados de FLEURS son optimistas porque el checkpoint se selecciono tras observar las puntuaciones de test.
- Los timestamps a nivel de palabra no mejoran respecto al base, ya que el codificador y las cabeceras de timestamps no se modificaron.
- Riesgo de alucinacion inherente a los modelos ASR, especialmente en audio con ruido o acentos no cubiertos por el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor aclara que es un ajuste independiente no afiliado ni respaldado por Cohere.
- No hay datos publicados sobre latencia, throughput ni comportamiento con contextos de audio largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals-gguf
- Modelo base del ajuste: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals
- Modelo original de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GGUF del modelo base: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Repositorio de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
