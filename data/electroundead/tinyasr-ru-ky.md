# ElectroUndead/TinyASR-ru-ky

## Resumen

TinyASR-ru-ky es un modelo de reconocimiento automático del habla (ASR) en línea y de tamano reducido, desarrollado por el usuario de Hugging Face ElectroUndead, especializado en ruso (`ru`) y kirguis (`ky`). Deriva por destilacion del modelo TelegramMessenger/TinyASR, que actua como inicializacion de pesos, y utiliza como profesor a ai-sage/GigaAM-Multilingual-v2 (776 M de parametros, rama `e2e`) mediante pseudo-etiquetado con filtro de acuerdo CER. Su peso final es de aproximadamente 36 MB en formato comprimido (40,29 MB en TZF7 descomprimido).

El modelo resuelve la transcripcion de voz completamente offline en dispositivos con recursos limitados: se ejecuta en CPU a 11,8-12,8 veces tiempo real y esta pensado para teclados de Android como Gboard-ASR y SwiftKey-GigaAM-Offline-Voice, asi como para la biblioteca de Python `tinyasr`. Su rasgo diferencial es que incorpora puntuacion viva (puntos, comas, signos de interrogacion), mayusculas y conversion de numeros a digitos en ambos idiomas, algo poco habitual en modelos de este tamano orientados a dispositivos moviles.

Es relevante porque demuestra que un modelo de 36 MB puede competir e incluso superar a los checkpoints oficiales de TinyASR en WER normalizado para ruso y kirguis, manteniendo un requisito de memoria minimo y latencia muy baja, lo que habilita dictado continuo sin conexion en telefonos de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (INT4, formato TZF7) |
| Parametros totales | no disponible (574/574 tensores heredados de TinyASR; recuento exacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR basado en audio; ventana de audio no detallada) |
| Tipos de cuantizacion | INT4 (QAT, exportado a TZF7 en INT4); checkpoint base en float32 |
| Idiomas soportados | ruso (`ru`) y kirguis (`ky`), con vocabulario cirilico unico de 3072 tokens |
| Licencia | MIT |
| Formato de pesos | TZF7 comprimido en gzip (`models/ru-ky.tzf.gz`, 37 759 096 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zapformer en precision INT4, exportada al formato propio TZF7 (40,29 MB descomprimido). Los 574 tensores del checkpoint float32 de TelegramMessenger/TinyASR (variante `kk-ky`) se transfieren integramente como inicializacion. El profesor es GigaAM-Multilingual-v2 en su revision `rnnt` con cabeza `e2e`, que se usa para generar pseudo-etiquetas sobre audio filtrado con un umbral de acuerdo CER <= 0,25.

El conjunto de entrenamiento contiene 39 251 clips filtrados en una mezcla 50/50 por idioma. Para ruso se usan 19 260 clips (cer de acuerdo medio 1,73%), compuestos por 7 500 clips de `bond005/sberdevices_golos_10h_crowd` y 12 500 de `bond005/rulibrispeech`. Para kirguis se usan 19 991 clips (CER de acuerdo medio 1,06%), con 2 800 de `shunyalabs/kyrgyz-speech-dataset` y 17 200 de `kstunlp/kyrgyz-asr-verified-v1` filtrados con `cer <= 0,15`. El proceso consta de 3 200 pasos en float32, un model soup de 4 checkpoints, 600 pasos adicionales de QAT en INT4 y la exportacion final a TZF7. El vocabulario cirilico unico de 3072 tokens cubre letras rusas (`А-Я`, `Ёё`), letras kirguises (`ҢӨҮңөү`), digitos y signos de puntuacion, lo que permite formatar la salida con mayusculas, puntuacion y cifras sin postprocesado externo.

## Capacidades

- Reconocimiento de voz offline en ruso y kirguis, con un unico fichero de modelo.
- Puntuacion automatica en ambos idiomas: puntos, comas y signos de interrogacion.
- Restauracion de mayusculas y de abreviaturas en la salida.
- Conversion de numeros hablados a cifras (`2020`, etc.) heredada de GigaAM `e2e`.
- Ejecucion en CPU a 11,8-12,8 veces tiempo real sin GPU.
- Soporte para dictado continuo en teclados Android mediante Gboard-ASR y SwiftKey-GigaAM-Offline-Voice.
- Integracion con la biblioteca de Python `tinyasr`.
- No se declara soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento explicito.

## Casos de uso

- Dictado offline en teclados Android: integrar el modelo en Gboard-ASR o SwiftKey-GigaAM-Offline-Voice para transcribir voz a texto en ruso y kirguis sin conexion, aprovechando los 36 MB de peso para no penalizar el espacio de la aplicacion.
- Aplicaciones de notas por voz para zonas con conectividad intermitente: el modelo funciona a 11,8-12,8 veces tiempo real en CPU, por lo que un telefono de gama media puede transcribir notas largas y mantener la puntuacion y las mayusculas sin servidor.
- Atencion al cliente en centros de llamadas de Kirguistan o comunidades kirguiparlantes en Rusia: transcribir llamadas en cualquiera de los dos idiomas con un unico modelo de 36 MB, lo que reduce el coste de infraestructura frente a modelos de mayor tamano.
- Investigacion en ASR de bajos recursos: usar el checkpoint como linea base reproducible (notebook de destilacion incluido) para experimentar con destilacion teacher-student en lenguas con pocos datos como el kirguis.
- Transcripcion de archivos historicos y entrevistas en kirguis: la salida formateada con puntuacion y cifras reduce el trabajo de revision manual posterior en periodismo y archivos orales.
- Subtitulado local en aplicaciones de video o reuniones: la baja latencia en CPU permite generar subtitulos en tiempo real en portatiles sin GPU dedicada, con el limite de que la calidad depende de la claridad de la grabacion.
- Prototipado rapido en Python con `tinyasr`: evaluar sobre conjuntos propios (Golos Crowd, Kyrgyz Speech) sin desplegar infraestructura GPU, usando la interfaz de la biblioteca.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 50 clips de validacion por idioma, con metrica normalizada (`NORM` elimina puntuacion y mayusculas; `RAW` usa la referencia original).

| Modelo | RU NORM WER | RU NORM CER | RU RAW WER | KY NORM WER | KY NORM CER | KY RAW WER | Velocidad (CPU) |
|---|---|---|---|---|---|---|---|
| TinyASR-ru-ky (destilado) | 25,96 % | 13,50 % | 29,79 % | 16,75 % | 5,68 % | 22,60 % | 11,8-12,8x RT |
| TinyASR oficial (`en-ru-uk` / `kk-ky`) | 26,81 % | 15,88 % | 35,32 % | 16,87 % | 11,11 % | 23,34 % | 12,3-24,3x RT |

Conjuntos de evaluacion: `bond005/sberdevices_golos_10h_crowd` (validacion, ruso, sin puntuacion y con numeros escritos en palabras) y `shunyalabs/kyrgyz-speech-dataset` (validacion, kirguis, sin puntuacion). El autor advierte de que la conversion de numeros a digitos y las abreviaturas (`2020`, `АСД`) inflan el WER formal frente a referencias con numeros en palabras, aunque mejoran la utilidad practica del dictado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en escenario principal; el modelo esta disenado para ejecucion en CPU. El fichero ocupa 36,01 MB en gzip y 40,29 MB descomprimido en TZF7, por lo que cabe integramente en cache de CPU.
- GPU recomendadas: no disponible. No se especifican GPU minimas ni modelos recomendados, al tratarse de un modelo orientado a CPU y dispositivos moviles. En servidor, cualquier GPU con >= 1 GB de memoria deberia ser suficiente para cargar el peso INT4, aunque no hay cifras oficiales.
- Cabe en cualquier dispositivo: portatil basico, telefono Android de gama media o Raspberry Pi; no requiere GPU dedicada.
- Opciones de despliegue: biblioteca `tinyasr` en Python, Gboard-ASR y SwiftKey-GigaAM-Offline-Voice en Android. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto estandar.
- Latencia y throughput: 11,8-12,8 veces tiempo real en CPU segun el autor, es decir, alrededor de 0,08 segundos de computo por segundo de audio. No hay mas datos de throughput o latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Idiomas | Rendimiento (RU/KY WER norm.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyASR-ru-ky | no disponible (36 MB en INT4) | ASR TZF7 | ru, ky | 25,96 % / 16,75 % | MIT | Hugging Face |
| TinyASR oficial (`en-ru-uk` / `kk-ky`) | no disponible | ASR TZF7 | en, ru, uk / kk, ky | 26,81 % / 16,87 % | no disponible en esta ficha | Hugging Face (TelegramMessenger) |
| ai-sage/GigaAM-Multilingual-v2 | 776 M | ASR (teacher) | multilingue | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos citados en la model card. Frente a TinyASR oficial, la variante ru-ky mejora ligeramente el WER normalizado en ambos idiomas y reduce el CER de forma notable en kirguis (5,68 % frente a 11,11 %) y en ruso (13,50 % frente a 15,88 %), a costa de una velocidad maxima inferior (12,8x frente a hasta 24,3x tiempo real). Frente a GigaAM-Multilingual-v2, el modelo es aproximadamente dos ordenes de magnitud menor en numero de parametros, aunque no se dispone de metricas directas del profesor en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; se basan en solo 50 clips por idioma, por lo que la varianza estadistica puede ser alta.
- La normalizacion `NORM` elimina puntuacion y mayusculas antes de calcular WER/CER, de modo que las cifras no reflejan la calidad del formateador de puntuacion.
- El WER "raw" en ruso (29,79 %) es notablemente peor que el normalizado porque la referencia escribe numeros con palabras y el modelo los genera como digitos; en produccion que requiere salida canonica, habria que postprocesar.
- No hay informacion sobre sesgos demograficos, acentos, ruido de fondo o voces infantiles. La calidad puede degradarse fuera de la distribucion de los datasets de entrenamiento (muy dominados por rulibrispeech y kyrgyz-asr-verified-v1).
- Riesgo de alucinacion en audio ambiguo o silencioso, comun en modelos ASR destilados; el filtro CER <= 0,25 puede propagar errores del profesor GigaAM.
- Cobertura limitada a dos idiomas y a un vocabulario cirilico de 3072 tokens: no hay soporte de alfabetos latin o de cambios de codigo dentro de una misma frase.
- La licencia MIT permite uso comercial, pero hereda las condiciones del modelo base TelegramMessenger/TinyASR, cuya licencia deberia revisarse antes de produccion (no consta en esta ficha).
- El formato de pesos TZF7 es propietario del ecosistema TinyASR; no es compatible con runtimes estandar como ONNX Runtime, vLLM o llama.cpp, lo que restringe el despliegue fuera de `tinyasr` y las apps Android asociadas.
- El modelo esta disenado para dictado interactivo de frases cortas; el comportamiento en grabaciones de duracion larga o streaming continuo no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ElectroUndead/TinyASR-ru-ky
- Fichero de pesos: https://huggingface.co/ElectroUndead/TinyASR-ru-ky/resolve/main/models/ru-ky.tzf.gz
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Modelo profesor: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- App Android Gboard-ASR: https://github.com/ElectroUndead/Gboard-ASR
- App Android SwiftKey-GigaAM-Offline-Voice: https://github.com/ElectroUndead/SwiftKey-GigaAM-Offline-Voice
- Notebook de destilacion: https://github.com/ElectroUndead/Gboard-ASR/blob/dev/tools/TinyASR_ru_ky_GigaAM_Distillation.ipynb
- Dataset Golos Crowd: https://huggingface.co/datasets/bond005/sberdevices_golos_10h_crowd
- Dataset rulibrispeech: https://huggingface.co/datasets/bond005/rulibrispeech
- Dataset Kyrgyz Speech: https://huggingface.co/datasets/shunyalabs/kyrgyz-speech-dataset
- Dataset Kyrgyz ASR Verified: https://huggingface.co/datasets/kstunlp/kyrgyz-asr-verified-v1
