# kkamranxyz/tawqit-letters

## Resumen

tawqit-letters es un modelo de reconocimiento automatico del habla (ASR) especializado en recitacion del Coran, desarrollado por el usuario kkamranxyz como componente del motor abierto tawqit. Su funcion es transcribir audio de recitacion a letras arabes, emitiendo una prediccion cada 40 ms sobre un alfabeto de 30 letras mas un token blank, lo que permite alinear temporalmente cada sonido dentro de una grabacion. Se distribuye como un unico fichero ONNX cuantizado a int8 de 36 MB, lo que lo hace extremadamente ligero para despliegue en produccion.

El modelo parte de Abdou/quran-asr-small, un Conformer-CTC ya entrenado para transcripcion de recitacion, y lo afina para que resista audio cortado en cualquier punto. El modelo original fue entrenado con ayahs completas y tiende a omitir o retener letras en los bordes de un corte; tawqit-letters corrige ese comportamiento y ademas mejora la robustez frente a grabaciones telefonicas y ruido de sala. Esto lo hace adecuado para el alineamiento forzado de recitaciones completas, donde el motor necesita saber que se recita y cuando, sin ninguna pista previa.

La relevancia actual del modelo es practica: cubre un nicho muy concreto (alineamiento temporal de recitacion coranica en arabe) con un coste computacional minimo y una licencia MIT permisiva. No es un modelo de proposito general ni compite en benchmarks de razonamiento o generacion; su valor esta en la precision temporal y en la ligereza del artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio procesada por frame de 40 ms) |
| Tipos de cuantizacion | int8 (unico fichero publicado: `model.int8.onnx`) |
| Idiomas soportados | arabe (solo riwayah Hafs) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un Conformer-CTC: combina bloques convolucionales con atencion tipo transformer y una cabeza CTC para alineamiento secuencial. Procesa audio a 16 kHz y emite una prediccion cada 40 ms sobre un vocabulario de 30 letras arabes mas un token blank. El fichero `delays.json` incluido en el repositorio recoge el retardo con el que el modelo marca cada sonido respecto al inicio real del mismo, en segundos, y el motor tawqit lo utiliza para corregir esa latencia.

El entrenamiento parte de Abdou/quran-asr-small y lo afina con tres fuentes: recitaciones de EveryAyah (16 recitadores, la misma lista de entrenamiento que el modelo base), recitaciones telefonicas de tarteel-ai/tlog (CC BY 4.0) y respuestas de sala de OpenSLR 28 (Apache-2.0) para simular audio en entornos reales. El objetivo del afinamiento es doble: mantener la precision en audio cortado en cualquier punto y mejorar la robustez ante ruido y canales telefonicos. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; al ser un modelo CTC de reconocimiento, esas tecnicas no son de aplicacion habitual.

## Capacidades

- Reconocimiento de voz en arabe para recitacion coranica, con salida de letras arabes.
- Alineamiento forzado temporal: emite predicciones cada 40 ms, lo que permite localizar cada letra y palabra en la grabacion.
- Robustez ante audio cortado en cualquier punto, incluidos bordes de ayah y pausas.
- Tolerancia a grabaciones telefonicas y a ruido de sala.
- Funcionamiento sin pista previa: no necesita saber que fragmento del Coran se recita para transcribirlo.
- Soporte exclusivo de la riwayah Hafs; no cubre otras lecturas.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido.
- No es multilingue: solo arabe.
- No procesa vision ni audio mas alla del reconocimiento de recitacion.

## Casos de uso

- Alineamiento temporal de recitaciones completas: el motor tawqit recibe una grabacion sin metadatos y usa el modelo para marcar el inicio y el fin de cada palabra y letra, lo que permite sincronizar subtitulos o resaltado de texto en aplicaciones de escucha.
- Generacion de subtitulos sincronizados para contenido coranico: la resolucion de 40 ms y la precision de 87 a 95 % en bordes de ayah y pausas permiten producir subtitulos que siguen la recitacion con desfase minimo.
- Verificacion de recitacion en aplicaciones educativas: el modelo transcribe lo recitado y el sistema puede compararlo con el texto esperado para detectar omisiones o errores, gracias a la alta tasa de palabras encontradas (10.955 de 10.959 en la evaluacion del autor).
- Procesamiento de grabaciones telefonicas de recitacion: el afinamiento con tarteel-ai/tlog y OpenSLR 28 hace que el modelo mantenga la alineacion en audio de baja calidad, util para plataformas de verificacion por telefono.
- Indexacion y busqueda de archivos de audio: al transcribir a letras arabes y aportar marcas temporales, se puede indexar una biblioteca de recitaciones y buscar fragmentos por texto o por posicion.
- Despliegue en dispositivos con recursos limitados: el fichero int8 de 36 MB y el runtime ONNX permiten ejecutar el modelo en entornos sin GPU, como servicios de bajo coste o aplicaciones locales.
- Segmentacion automatica de recitaciones largas: las marcas de tiempo permiten dividir una grabacion en ayahs o unidades menores para su posterior procesamiento o publicacion.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card, sobre 238 pasajes de 8 recitadores no vistos en entrenamiento y sin pista previa de la posicion en el Coran:

| Metrica | quran-asr-small | tawqit-letters |
|---|---|---|
| Palabras encontradas (de 10.959) | 10.936 | 10.955 |
| Palabras correctas con baja confianza | 2,2 % | 0,2 % |
| Con ruido de fondo: final de ayah dentro de 20 ms | 75 % | 81 % |

Ademas, el autor indica que las marcas temporales quedan dentro de 20 ms del inicio o fin real del sonido, en bordes de ayah y pausas, en un 87 a 95 % de los casos con audio limpio. Cada cifra es reproducible mediante un script incluido en el directorio `experiments/` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo int8 de 36 MB cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) ejecutara el modelo con latencia muy baja, pero no es necesario para el caso de uso previsto.
- Cabe en GPU consumer: si, en cualquier modelo actual, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime como runtime principal; el flujo documentado es clonar el repositorio tawqit, sincronizar dependencias con `uv` y colocar los ficheros en `data/vendor/tawqit-small/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tawqit-letters | no disponible (36 MB int8) | no disponible | 10.955/10.959 palabras; 81 % en bordes con ruido | MIT | Hugging Face, ONNX |
| Abdou/quran-asr-small | no disponible | no disponible | 10.936/10.959 palabras; 75 % en bordes con ruido | no disponible en la informacion | Hugging Face |
| Otros modelos ASR arabes de proposito general | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparacion directa solo es posible con el modelo base, ya que no se dispone de datos de benchmarks de alternativas especializadas en recitacion coranica en la informacion proporcionada. Frente a modelos ASR generalistas en arabe, tawqit-letters ofrece alineamiento temporal especifico y robustez en bordes de audio, a costa de limitarse a la riwayah Hafs.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo solo ha sido entrenado con la riwayah Hafs; otras lecturas del Coran no estan cubiertas y probablemente produzcan transcripciones incorrectas.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir letras espurias en silencios o ruido extremo; la evaluacion del autor muestra un 0,2 % de palabras correctas con baja confianza, pero no se detalla el comportamiento en audio fuera de dominio.
- Limitaciones de contexto o idioma: no es multilingue; solo arabe y solo recitacion coranica. No se especifica la longitud maxima de audio procesable de una vez.
- Restricciones de licencia: el modelo se distribuye con licencia MIT, pero los datos de entrenamiento de EveryAyah no declaran licencia, lo que puede afectar a la redistribucion o al uso comercial de derivados.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa; el unico artefacto publicado es int8, sin versiones fp16 o fp32; y el flujo de uso depende del motor tawqit y de su estructura de directorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkamranxyz/tawqit-letters
- Repositorio del motor tawqit: https://github.com/spa5k/tawqit
- Modelo base: https://huggingface.co/Abdou/quran-asr-small
- Dataset de recitaciones telefonicas: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de respuestas de sala OpenSLR 28: https://www.openslr.org/28/
- Recitaciones de EveryAyah: https://everyayah.com
