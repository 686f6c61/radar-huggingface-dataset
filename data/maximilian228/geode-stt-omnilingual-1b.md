# Maximilian228/Geode-STT-omnilingual-1b

## Resumen

Geode-STT-omnilingual-1b es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx, derivado del modelo facebook/omnilingual-asr de Meta (variante de 1B parametros con cabeza CTC). Lo publica el desarrollador Maximilian228 como componente de la aplicacion Android Geode, que lo utiliza para transcripcion en el dispositivo y sin conexion. El paquete no anade entrenamiento propio: es la exportacion int8 oficial de sherpa-onnx, sin modificaciones, empaquetada junto con el fichero de tokens.

El modelo resuelve el problema de la transcripcion multilingue offline en movil para diez idiomas de cobertura limitada en la mayoria de motores comerciales: suajili, hausa, javanes, tagalo, turco, persa, arabe, indonesio, vietnamita y tailandes. Al ejecutarse sobre sherpa-onnx con cuantizacion int8, el paquete ocupa 1,0 GB y funciona en CPU sin GPU, lo que lo hace adecuado para telefonos de gama media.

Su relevancia actual radica en que ofrece una via practica de ASR on-device para idiomas infrarrepresentados, con errores medidos publicamente sobre FLEURS (entre 8,9 % y 20,87 % de WER, y 19,64 % de CER en tailandes). Es, segun el autor, la mejor opcion rapida medida para estos idiomas, aunque la mayoria supera el 10 % de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (tipo sherpa-onnx `omnilingual_asr_ctc`), derivado de facebook/omnilingual-asr |
| Parametros totales | 1B (segun nombre del modelo y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico fichero publicado: `model.int8.onnx`) |
| Idiomas soportados | suajili (sw), hausa (ha), javanes (jv), tagalo (tl), turco (tr), persa (fa), arabe (ar), indonesio (id), vietnamita (vi), tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX int8 + `tokens.txt` (formato sherpa-onnx) |

## Arquitectura y entrenamiento

El paquete es una exportacion ONNX cuantizada a int8 del modelo facebook/omnilingual-asr de Meta, en su variante de 1B parametros con decodificacion CTC. La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados; esa informacion corresponde al modelo base de Meta y no se reproduce en este repositorio. No se documentan fases de RLHF ni DPO, algo coherente con un modelo puramente ASR.

La innovacion practica del paquete no esta en el entrenamiento sino en el empaquetado: la conversion a int8 de sherpa-onnx permite ejecutar un modelo de 1B parametros en CPU de movil con un consumo de memoria contenido. El modelo no requiere entrada de identificacion de idioma: detecta el idioma que escucha y transcribe en consecuencia. El repositorio incluye unicamente `model.int8.onnx` y `tokens.txt`.

## Capacidades

- Transcripcion de voz a texto en diez idiomas: suajili, hausa, javanes, tagalo, turco, persa, arabe, indonesio, vietnamita y tailandes.
- Deteccion implicita de idioma: no necesita que se le indique el idioma de entrada.
- Ejecucion offline y on-device: no requiere conexion a red ni servidores externos.
- Inferencia en CPU mediante sherpa-onnx, sin GPU.
- Decodificacion CTC con salida de texto plano.
- Integracion en aplicaciones Android a traves de la app Geode (entrada de voz en el chat, conversacion manos libres y lectura de respuestas en voz alta).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion offline en aplicaciones Android: integrar el paquete con sherpa-onnx para dictado de voz sin conexion en telefonos de gama media, aprovechando que el modelo int8 corre en CPU con un pico de memoria de unos 1,2 GB.
- Asistentes conversacionales manos libres: la app Geode lo emplea para entrada de voz en el chat y conversacion manos libres; cualquier asistente movil con requisito de privacidad puede replicar el patron, ya que el audio no sale del dispositivo.
- Subtitulado y notas de voz en idiomas infrarrepresentados: util para usuarios de suajili, hausa, javanes o tagalo que carecen de motores ASR comerciales fiables, con errores medidos entre el 15 % y el 21 % de WER.
- Accesibilidad para personas con movilidad reducida: dictado por voz en turco, persa, arabe, indonesio, vietnamita o tailandes en entornos sin conectividad.
- Investigacion en ASR multilingue de bajo recurso: punto de partida reproducible (int8, CPU) para comparar con otras variantes del modelo base de Meta sobre FLEURS.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX int8, puede desplegarse en CPU para transcribir audios en los diez idiomas soportados cuando no hay acelerador disponible.

## Benchmarks y rendimiento

Errores medidos sobre el conjunto de test FLEURS (texto normalizado, sin mayusculas ni puntuacion), con sherpa-onnx int8 en CPU y 30 enunciados por idioma:

| Idioma | Metrica | Error % |
|---|---|---|
| indonesio (id) | WER | 8,90 |
| arabe (ar) | WER | 10,21 |
| persa (fa) | WER | 12,16 |
| tagalo (tl) | WER | 12,88 |
| turco (tr) | WER | 13,15 |
| suajili (sw) | WER | 15,07 |
| vietnamita (vi) | WER | 18,39 |
| javanes (jv) | WER | 18,40 |
| tailandes (th) | CER | 19,64 |
| hausa (ha) | WER | 20,87 |

Rendimiento en dispositivo, medido en un Redmi Note 9 Pro (Snapdragon 720G) con sherpa-onnx v2.0.1 CLI y 4 hilos:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 5,8 s |
| RTF (clip de 10 s) | 0,99 |
| Pico de memoria RSS (VmHWM) | 1206 MB |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El pico de memoria del proceso medido es de 1206 MB (VmHWM) en un Snapdragon 720G.
- GPU recomendadas: no disponibles; el paquete esta pensado para CPU. No se documenta soporte de aceleracion por GPU.
- Cabe en GPU de consumo: no aplica en su formato actual (ONNX int8 para sherpa-onnx).
- Moviles validados: Redmi Note 9 Pro (Snapdragon 720G) con 4 hilos, RTF 0,99 sobre clips de 10 segundos.
- Opciones de despliegue: sherpa-onnx (CLI y libreria, v2.0.1 probada); al ser ONNX estandar, podria ejecutarse con runtimes ONNX, aunque solo se ha validado el camino de sherpa-onnx.
- Latencia y throughput: RTF cercano a 1,0 en el dispositivo de referencia, es decir, aproximadamente tiempo real; el tiempo de carga inicial es de 5,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Geode-STT-omnilingual-1b | 1B | 10 (sw, ha, jv, tl, tr, fa, ar, id, vi, th) | ONNX int8 (sherpa-onnx) | Apache-2.0 | Errores FLEURS medidos entre 8,9 % y 20,87 % |
| facebook/omnilingual-asr (base) | no disponible | 1600 segun el autor | pesos originales de Meta | Apache-2.0 | Modelo de origen; este paquete es su exportacion int8 |
| Whisper (variantes de OpenAI) | 39M a 1,55B | ~99 | safetensors, GGUF, ONNX | MIT | Cobertura multilingue amplia, pero sin datos comparativos publicados en este repositorio para los diez idiomas |

No se dispone de resultados de benchmarks comparativos con alternativas en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Precision limitada: solo el indonesio baja del 10 % de WER; hausa supera el 20 % y varios idiomas se situan entre el 15 % y el 19 %, lo que puede ser insuficiente para dictado de produccion sin revision humana.
- Muestra de evaluacion pequena: 30 enunciados por idioma en FLEURS, por lo que los errores tienen margen de variacion estadistica.
- Cobertura linguistica restringida a diez idiomas; no cubre el castellano ni la mayoria de lenguas europeas.
- Sin datos publicados sobre sesgos demograficos, acentos o calidad en audio con ruido; el rendimiento fuera de FLEURS puede degradarse.
- Riesgo de alucinacion y de transcripciones erroneas en audio de baja calidad, propio de los modelos CTC.
- Consumo de memoria alto para movil: 1206 MB de pico, que cuenta contra el limite de memoria de la aplicacion anfitriona.
- Tiempo de carga de 5,8 s en el dispositivo de referencia; poco adecuado para usos efimeros de una sola frase.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de atribucion a Meta Platforms y a sherpa-onnx.
- Solo se ha validado el camino sherpa-onnx; otros runtimes ONNX no estan probados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-omnilingual-1b
- Modelo base (Meta): https://github.com/facebookresearch/omnilingual-asr
- Exportador ONNX: https://github.com/k2-fsa/sherpa-onnx
- Aplicacion Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
