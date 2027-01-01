# kimitonatsu/ciada

## Resumen

Ciada es un modelo de alineamiento forzado (forced alignment) de voz y texto desarrollado por el usuario kimitonatsu y publicado bajo licencia Apache 2.0. Su funcion no es transcribir, sino recibir un audio junto con su transcripcion y determinar con precision en que instante empieza y termina cada palabra y cada sonido. El paquete completo ocupa unos 15 MB, se distribuye en formato ONNX y se ejecuta sin conexion incluso sobre CPU.

El modelo cubre mas de 1000 idiomas, de los cuales 102 estan integrados de serie, lo que lo convierte en una alternativa ligera y multilingue a alineadores clasicos como Montreal Forced Aligner o el alineador de Meta MMS. Segun la propia model card, Ciada situa el 82,2% de los bordes de palabra dentro de una ventana de 25 ms en condiciones limpias, frente al 71,8% de Montreal Forced Aligner y el 41,1% de Meta MMS en el mismo banco de pruebas.

Su relevancia actual radica en que combina un tamano de repositorio de 0,0 GB (los pesos residen dentro del paquete Python), ejecucion local sin dependencias externas y un rendimiento de alineamiento superior a las herramientas de referencia en condiciones de ruido, lo que lo hace apto para pipelines de subtitulado, fonetica computacional y analisis acustico en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de modelos ONNX especializados: reconocimiento de fonemas, deteccion de bordes y lectura de ortografia inglesa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato ONNX) |
| Idiomas soportados | 102 integrados de serie; cobertura declarada superior a 1000 idiomas (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, no, ne, nl, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, yue, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (speech.onnx, listen.onnx, pairs.onnx, letters.onnx) |

## Arquitectura y entrenamiento

Ciada no es un modelo unico monolitico, sino un conjunto de cuatro archivos ONNX con responsabilidades diferenciadas. `speech.onnx` se encarga de identificar que sonidos estan presentes en la grabacion y procede de un recorte de ZIPA small (licencia CC BY 4.0). `listen.onnx` y `pairs.onnx` colocan el borde temporal entre dos sonidos consecutivos, y `letters.onnx` interpreta la ortografia inglesa y fue entrenado con el CMU Pronouncing Dictionary.

El entrenamiento incluyo datos con dos tipos de ruido (conversacion de fondo y siseo) a una relacion senal-ruido de 10 dB por debajo del hablante, lo que explica su mejor comportamiento en condiciones degradadas frente a alineadores usados tal como se publicaron. No se han detallado en la informacion disponible el numero de tokens, la composicion completa del dataset ni la fase de optimizacion (RLHF, DPO u otras).

## Capacidades

- Alineamiento forzado de audio y transcripcion con marcas temporales a nivel de palabra y de sonido (fonema).
- Deteccion de bordes de palabra con precision dentro de 25 ms.
- Cobertura multilingue de 102 idiomas integrados y mas de 1000 declarados.
- Ejecucion completamente offline sobre CPU, sin requerir GPU ni conexion a internet.
- Distribucion como paquete Python con interfaz de linea de comandos (`ciada clip.wav "texto" en`).
- Capacidad de procesar audio con ruido de fondo (conversacion y siseo) segun la evaluacion publicada.
- No realiza transcripcion automatica del habla; requiere la transcripcion como entrada.
- Soporte de ortografia inglesa mediante el componente `letters.onnx` entrenado con el CMU Pronouncing Dictionary.

## Casos de uso

- Subtitulado y sincronizacion de texto: dado un audio y su transcripcion, Ciada genera los tiempos exactos de inicio y fin de cada palabra, utiles para subtitulos SRT/VTT alineados con la locucion.
- Analisis fonetico y linguistica computacional: el alineamiento a nivel de sonido permite extraer duraciones de fonemas y estudiar variacion acustica en corpus de investigacion.
- Aplicaciones de aprendizaje de idiomas: marcar que palabra o sonido se esta pronunciando en cada momento permite resaltar texto sincronizado en herramientas de lectura asistida.
- Transcripcion asistida en entornos con ruido: al estar entrenado con ruido de fondo, es adecuado para alinear grabaciones de campo, entrevistas o llamadas donde otros alineadores degradan su precision.
- Despliegue en dispositivos con recursos limitados: con 15 MB y ejecucion en CPU, puede integrarse en aplicaciones de escritorio, moviles o sistemas embebidos sin GPU y sin conectividad.
- Pipelines de accesibilidad: sincronizacion de transcripciones con audio para lectores de pantalla y herramientas de accesibilidad, con marcas temporales precisas que permiten resaltar el texto mientras se reproduce.
- Procesamiento por lotes multilingue: al cubrir 102 idiomas de serie, puede utilizarse en un mismo flujo para alinear corpus de distintos idiomas sin modelos separados.

## Benchmarks y rendimiento

Resultados de bordes de palabra dentro de 25 ms, promedio de diez idiomas, segun la model card:

| Alineador | Limpio | Gente hablando | Siseo |
|---|---:|---:|---:|
| Ciada | 82,2% | 77,8% | 79,4% |
| Montreal Forced Aligner | 71,8% | 57,4% | 55,4% |
| Meta MMS aligner | 41,1% | 40,0% | 40,4% |

La evaluacion se realizo sobre 570 grabaciones con el ruido 10 dB por debajo del hablante; Ciada fue entrenada con esos dos tipos de ruido, mientras que los otros alineadores se usaron tal como se publicaron. No se han publicado en la informacion disponible resultados de benchmarks de otros tipos (MMLU, HumanEval, GSM8K u otros), dado que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (los pesos se distribuyen en ONNX y suman unos 15 MB; la ejecucion es sobre CPU sin necesidad de GPU).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en GPU consumer: si, y tambien funciona en CPU sin GPU dedicada.
- Opciones de despliegue: paquete Python `ciada` (`pip install ciada`), con interfaz de linea de comandos; el runtime es ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Precision (bordes de palabra, limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciada | ~15 MB (paquete) | 102 integrados, 1000+ declarados | 82,2% | Apache 2.0 | Paquete Python, ONNX |
| Montreal Forced Aligner | no disponible | no disponible | 71,8% | no disponible en la informacion | Herramienta de referencia |
| Meta MMS aligner | no disponible | no disponible | 41,1% | no disponible en la informacion | Modelo de Meta |

Los datos comparativos provienen de la propia model card y se limitan al banco de pruebas de 570 grabaciones descrito en la seccion anterior.

## Limitaciones y advertencias

- Ciada no transcribe: necesita la transcripcion del audio como entrada, por lo que no sustituye a un ASR.
- La mayoria de sus idiomas no han sido comparados con bordes de palabra anotados o corregidos por personas; solo un subconjunto dispone de esa validacion (segun la pagina de idiomas del proyecto).
- La cobertura de 1000+ idiomas se declara, pero solo 102 estan integrados de serie.
- La ortografia inglesa se maneja con `letters.onnx` entrenado sobre el CMU Pronouncing Dictionary; para otros idiomas este componente no aplica de la misma forma.
- Riesgo de degradacion en condiciones de audio muy distintas a las de entrenamiento (limpio, conversacion y siseo a 10 dB SNR).
- La precision de alineamiento se expresa a nivel de ventana de 25 ms; no se han publicado metricas de error maximo ni de casos extremos en la informacion disponible.
- No se han detallado sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion con las condiciones habituales de atribucion y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/ciada
- Codigo fuente: https://github.com/moglearn/ciada
- Demo: https://ciada.dev/demo/
- Documentacion: https://ciada.dev/docs/
- Metodologia de benchmarks: https://ciada.dev/benchmarks/
- Idiomas validados: https://ciada.dev/languages/
