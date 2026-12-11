# dp997/cohere-transcribe-2.0-nano-numerals-gguf

## Resumen

Cohere Transcribe 2.0 Nano: numerals (GGUF) es una compilacion en formato GGUF de un ajuste fino del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs. El ajuste fino, obra del usuario dp997, modifica el comportamiento del decodificador para que los numeros se transcriban como digitos en lugar de palabras, con especial atencion al polaco (por ejemplo, "o godzinie 23.35" en vez de la forma escrita con letras). El modelo resuelve un problema concreto y frecuente en transcripcion: la inconsistencia entre cifras y palabras, que complica el postprocesado y la extraccion de entidades numericas.

Tecnicamente se trata de un modelo de transcripcion de aproximadamente 456 millones de parametros, empaquetado en tres cuantizaciones GGUF (Q5_K_M, Q8_0 y BF16) para su uso con el runtime transcribe.cpp. El ajuste fino esta fusionado en los pesos, de modo que los ficheros son sustitutos directos de los GGUF base de Nano: la metadata es identica y solo difieren 28 tensores del decodificador. La longitud de contexto, la arquitectura interna detallada y los datos de entrenamiento no se especifican en la informacion disponible.

Es relevante ahora porque ofrece una alternativa ligera (386 MB en Q5_K_M) y de licencia Apache-2.0 para transcripcion en polaco e ingles con salida numerica consistente, desplegable en CPU mediante transcribe.cpp. El modelo esta pensado para integrarse en pipelines existentes sin necesidad de adaptadores ni cambios de infraestructura, aunque con las cautelas que el propio autor documenta sobre el sesgo optimista de sus metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; ajuste fino sobre CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (386 MB), Q8_0 (528 MB), BF16 (942 MB) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano (tipo de encoder/decoder, atencion, etc.). Se sabe que es un modelo de reconocimiento automatico del habla con un encoder y cabezas de timestamps (marcas temporales a nivel de palabra) que no fueron modificados en este ajuste fino, y un decodificador en el que se alteraron 28 tensores para forzar la salida de numeros como digitos. El ajuste fino esta fusionado en los pesos, por lo que no requiere adaptador.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; el autor remite a la model card del modelo principal para los detalles de entrenamiento. La conversion a GGUF se realizo con el conversor de transcribe.cpp en el commit `fcdf11c`, y la cuantizacion con su cuantizador. El checkpoint publicado fue seleccionado despues de observar las puntuaciones en el conjunto de test de FLEURS, lo que el propio autor senala como un sesgo optimista en las metricas.

## Capacidades

- Transcripcion de voz a texto (ASR) en polaco e ingles.
- Salida de numeros como digitos (por ejemplo, horas, cantidades), principal motivo del ajuste fino.
- Generacion de marcas temporales a nivel de palabra, heredadas del modelo base sin cambios.
- Ejecucion en CPU mediante transcribe.cpp, sin necesidad de GPU.
- Uso como sustituto directo de los GGUF base de Nano (misma metadata e interfaz).
- No se documentan capacidades de vision, audio mas alla de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz en polaco: el modelo convierte el audio en texto con cifras ya en formato numerico, lo que evita un postprocesado posterior para normalizar horas y cantidades.
- Subtitulado y actas con marcas temporales: las marcas a nivel de palabra permiten alinear subtitulos o generar actas sincronizadas, aprovechando las cabezas de timestamps sin modificar.
- Extraccion de entidades numericas: en dominios como logistica, finanzas o sanidad, la salida en digitos facilita el parseo automatico de importes, fechas y codigos.
- Integracion en pipelines existentes de transcribe.cpp: al ser sustituto directo de los GGUF base, se puede desplegar sin cambios en la infraestructura ni adaptadores.
- Despliegue en entornos con recursos limitados: el fichero Q5_K_M de 386 MB permite ejecutar ASR en CPU en portatiles o servidores modestos.
- Procesado por lotes de audio en ingles y polaco: la licencia Apache-2.0 y el tamano reducido facilitan el uso en produccion interna o en servicios de terceros.
- Prototipado rapido de aplicaciones de voz: la variante BF16 (942 MB) sirve como referencia de precision para validar la calidad antes de pasar a cuantizaciones menores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de FLEURS, ejecutados en CPU con transcribe.cpp `fcdf11c`. Las columnas de polaco con numeros cubren los 132 clips de test que contienen un digito; las de aleman, espanol y frances usan los primeros 100 clips de test de cada idioma como comprobacion de regresion.

| Modelo | pl WER | pl WER con numeros | pl tokens con digito | pl spam | en WER | de | es | fr |
|---|---|---|---|---|---|---|---|---|
| base Nano Q5_K_M | 6,27 | 9,52 | 77 % | 2 | 4,03 | 4,44 | 3,04 | 5,29 |
| numerals Q5_K_M | 5,82 | 7,42 | 95,5 % | 12 | 3,78 | 3,78 | 2,56 | 5,32 |
| numerals Q8_0 | 5,77 | 7,32 | 95,5 % | 11 | 3,78 | 4,05 | 2,60 | 5,25 |

El autor advierte que el checkpoint se eligio tras observar las puntuaciones de test de FLEURS, por lo que las cifras deben considerarse optimistas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta disenado para inferencia en CPU y los ficheros ocupan entre 386 MB (Q5_K_M) y 942 MB (BF16).
- GPU recomendadas: no disponibles; el runtime de referencia es transcribe.cpp en CPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano (456 M de parametros), pero no se documenta soporte GPU en la informacion disponible.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| numerals GGUF (este) | 456 M | no disponible | pl, en | Apache-2.0 | GGUF |
| base Nano Q5_K_M (handy-computer) | 456 M | no disponible | no disponible | Apache-2.0 | GGUF |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa se limita al modelo base y a su empaquetado original, ya que la informacion disponible no incluye otros modelos ASR comparables con sus especificaciones. Las diferencias medibles frente al base Nano Q5_K_M se recogen en la tabla de benchmarks: mejor WER en polaco (5,82 frente a 6,27) y mayor proporcion de digitos (95,5 % frente a 77 %), a costa de mas digitos espurios (spam 12 frente a 2).

## Limitaciones y advertencias

- Solo se entreno en polaco e ingles; el rendimiento en otros idiomas no esta garantizado, aunque se incluyen comprobaciones de regresion en aleman, espanol y frances.
- El modelo genera mas digitos espurios que el base (spam 2 a 12), lo que puede introducir errores en transcripciones sin numeros reales.
- Las metricas son optimistas: el checkpoint se selecciono despues de ver las puntuaciones de test de FLEURS, por lo que no constituyen una evaluacion ciega.
- Riesgo de alucinacion y errores de reconocimiento inherentes a los modelos ASR, no cuantificados en la informacion disponible.
- Las marcas temporales no cambian respecto al base, ya que encoder y cabezas de timestamps no se modificaron.
- No esta afiliado ni respaldado por Cohere; es un ajuste fino independiente. La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base.
- La longitud de contexto y los detalles de arquitectura no estan disponibles, lo que limita la planificacion de despliegues con audio de larga duracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals-gguf
- Modelo base del ajuste fino: https://huggingface.co/dp997/cohere-transcribe-2.0-nano-numerals
- Modelo original de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- GGUF base de referencia: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
