# crxssrazr93/omniASR-CTC-3B-v2-GGUF

## Resumen

omniASR-CTC-3B-v2-GGUF es una conversión a formato GGUF del modelo de reconocimiento automático del habla Omnilingual ASR CTC 3B v2, desarrollado originalmente por Meta. El autor de esta conversión, crxssrazr93, ha cuantizado los pesos a Q4_K para que el modelo pueda ejecutarse en hardware de consumo mediante CrispASR, un motor de inferencia derivado de whisper.cpp. El modelo resuelve el problema de la transcripción multilingüe con un único modelo de 3.081 millones de parámetros, cubriendo decenas de idiomas con especial atención a lenguas de bajos recursos.

La relevancia de esta ficha radica en que no existía ninguna compilación GGUF pública del modelo de 3B, por lo que esta conversión abre el acceso a la transcripción multilingüe en GPUs de gama media. El modelo emplea una arquitectura wav2vec2 con cabecera CTC, lo que permite decodificación no autorregresiva y tiempos por palabra derivados directamente de los logits CTC (un frame equivale a 20 ms con stride de 320 muestras a 16 kHz).

El repositorio incluye además un parche opcional para el servidor de CrispASR que reduce el tamaño de la respuesta de logits de 55,4 MB a 0,47 MB mediante codificación top-k en base64, lo que hace viable la extracción de marcas temporales y confianzas por palabra en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC (Wav2Vec2ForCTC) |
| Parametros totales | 3.081.400.880 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos de audio; chunks de referencia de 12 s) |
| Tipos de cuantizacion | Q4_K (publicada); Q8_0 y F16 mencionadas en las pruebas |
| Idiomas soportados | multilingue (incluye tamil, cingalés, arabe, ingles y otras lenguas de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K); F16 intermedio en el proceso de conversion |
| Tamano del repo | 2,1 GB |
| Tamano del archivo principal | 2,08 GB (omniasr-ctc-3b-v2-q4_k.gguf) |
| SHA256 del modelo | f115a1317bca516a6add39421cf305ec5f7953190c60cab48e437655c199ab33 |
| Stride de frame | 320 muestras a 16 kHz (20 ms por frame) |

## Arquitectura y entrenamiento

El modelo base es un wav2vec2 de Meta con cabecera de clasificacion CTC, orientado a reconocimiento automatico del habla multilingue. La arquitectura procesa audio en bruto y emite una distribucion de probabilidad sobre el vocabulario por cada frame de 20 ms, sin decodificador autorregresivo, lo que simplifica el despliegue y reduce la latencia frente a modelos encoder-decoder. El vocabulario emplea SentencePiece y marca los limites de palabra tanto con el simbolo de SentencePiece como con un token de espacio simple, detalle relevante para segmentar palabras correctamente.

Los detalles concretos del entrenamiento del modelo original (numero de tokens de audio, composicion del corpus, uso de RLHF o fine-tuning) no estan disponibles en la informacion proporcionada. La conversion a GGUF se realizo descargando los pesos originales (12,3 GB), convirtiendolos a F16 con el script `convert-omniasr-ctc-to-gguf.py` de CrispASR (con un parche para calcular la norma del peso de convolucion posicional directamente, con pico de RAM de unos 16 GB) y cuantizando posteriormente a Q4_K con `crispasr-quantize`. La innovacion destacable del repositorio es el parche opcional que expone los logits CTC en formato top-k compacto, codificado en base64 con cabecera binaria de 24 bytes, permitiendo recuperar tiempos y confianzas por palabra con un coste de red y de parseo muy inferior al volcado completo de logits.

## Capacidades

- Reconocimiento automatico del habla multilingue con un unico modelo de 3B.
- Decodificacion CTC no autorregresiva, con latencia baja por fragmento.
- Extraccion de marcas temporales por palabra a partir de los logits CTC (resolucion de 20 ms).
- Extraccion de confianzas por palabra mediante decodificacion de logits (con el parche top-k, precision practicamente identica a la del volcado completo).
- Soporte de puntuacion mediante modelo externo (`--punc-model pcs` en CrispASR); se advierte de que el modelo de puntuacion por defecto deteriora el tamil y otras escrituras no latinas.
- Cobertura de lenguas de bajos recursos, con especial mencion a tamil, cingales y arabe.
- Integracion con el servidor de CrispASR mediante rutas `/inference` y `/v1/audio/transcriptions`.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion multilingue en local: desplegar el modelo en una RTX 3060 de 12 GB con CrispASR y transcribir audio en tamil, arabe o ingles sin depender de servicios en la nube, con un consumo de VRAM de 2,6 a 3,0 GB.
- Subtitulado con marcas temporales por palabra: solicitar los logits CTC con `return_logits=true` y decodificarlos para generar subtitulos sincronizados a resolucion de 20 ms, adecuado para videos en lenguas del sur de Asia.
- Investigacion en lenguas de bajos recursos: usar el modelo como linea base ASR para tamil o cingales, comparando CER entre cuantizaciones Q4_K y Q8_0 y entre variantes de 3B y 7B.
- Servicio de transcripcion por lotes en servidor: aprovechar el factor de tiempo real de 0,033 (un clip corto en unos 0,3 s) para procesar grandes volumenes de audio con un solo servidor CrispASR.
- Pipeline de anotacion con confianzas: emplear el parche top-k para obtener confianzas por palabra (dentro de 0,00002 de las del volcado completo) y filtrar segmentos de baja confianza antes de la revision humana.
- Transcripcion en tiempo casi real en hardware de consumo: con 4,5 s de carga en frio y 0,3 s por clip corto, el modelo es viable para aplicaciones de dictado o asistencia en directo en GPUs de gama media.
- Normalizacion de escrituras Indic: dado el comportamiento conocido de deriva entre escrituras relacionadas, usar el modelo junto con una capa posterior que remapee letras por desplazamiento de bloque Unicode.

## Benchmarks y rendimiento

Resultados de CER (%) sobre 195 clips publicos de FLEURS y OpenSLR, a nivel de chunk, modelo solo:

| Modelo | Tamil | Cingales | Arabe | Ingles | Global | VRAM |
|---|---|---|---|---|---|---|
| 3B v2 Q4_K (este repo) | 8,5 | 60,9 | 5,5 | 4,4 | 9,8 | 3,0 GB |
| 3B v2 Q8_0 | 8,4 | 57,4 | 5,5 | 4,4 | 9,6 | 4,4 GB |
| 7B v2 Q4_K | 6,8 | 49,1 | 5,5 | 4,8 | 8,6 | 5,1 GB |
| 7B v2 Q8_0 | 7,0 | 46,1 | 5,5 | 4,6 | 8,4 | 8,0 GB |

Comprobacion anterior sobre conjuntos estilo FLEURS de 25 clips por idioma: WER en ingles de aproximadamente 2,8 %, CER en tamil de 13,6 % y CER en cingales de 26,0 % para el archivo Q4_K. Los dos conjuntos de evaluacion difieren, por lo que solo deben compararse filas dentro de una misma tabla. Q8_0 mejora ligeramente en cingales (57,4 frente a 60,9) y es igual en el resto, por lo que solo se publica Q4_K. El modelo de 7B es claramente mejor en cingales y algo mejor en tamil, con aproximadamente 1,7 veces mas VRAM.

Rendimiento del parche top-k sobre un chunk tamil de 12 s:

| Metrica | Volcado completo | Parche top-k (k=64) |
|---|---|---|
| Tamano de respuesta | 55,4 MB | 0,47 MB |
| Tiempo de recepcion | 3,87 s | 0,51 s |
| Tiempo de parseo en cliente | 781 ms | 10 ms |
| Texto, tokens y tiempos por palabra | identicos (0 ms de diferencia) | identicos |
| Confianzas por palabra | referencia | dentro de 0,00002 |

## Requisitos de hardware

- VRAM estimada: 2,6 a 3,0 GB con el modelo Q4_K cargado en el servidor CrispASR; 4,4 GB para Q8_0; 5,1 GB para el 7B Q4_K; 8,0 GB para el 7B Q8_0.
- GPU probada: RTX 3060 de 12 GB (arquitectura 86). Cualquier GPU con al menos 4 GB de VRAM libre deberia poder ejecutar la version Q4_K.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores; tambien en GPUs de gama media con 4 GB o mas.
- Opciones de despliegue: CrispASR v0.8.54 (servidor y CLI), con soporte CUDA mediante `GGML_CUDA=ON` y `CMAKE_CUDA_ARCHITECTURES` ajustado a la GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: carga en frio de aproximadamente 4,5 s; transcripcion de un clip corto en unos 0,3 s (factor de tiempo real de 0,033).
- Compilacion: el parche se probo contra CrispASR v0.8.54; la v0.8.55 carece de la opcion y el parche no se ha probado en ella. La compilacion tardo unos 45 minutos en 8 nucleos.
- Nota de toolchain: CUDA 13.2 rechaza gcc 16 (error de `char8_t` en cabeceras de libstdc++); debe indicarse un compilador anfitrion anterior con `CUDAHOSTCXX=/usr/bin/g++-15`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER global (195 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR CTC 3B v2 Q4_K (este repo) | 3,08 B | no disponible | 9,8 | Apache 2.0 | GGUF en HF |
| omniASR CTC 3B v2 Q8_0 | 3,08 B | no disponible | 9,6 | Apache 2.0 | mencionado en la model card, no publicado en este repo |
| omniASR CTC 7B v2 Q4_K | no disponible | no disponible | 8,6 | Apache 2.0 | mencionado en la model card |
| omniASR CTC 7B v2 Q8_0 | no disponible | no disponible | 8,4 | Apache 2.0 | mencionado en la model card |

No se dispone de datos en la informacion proporcionada sobre otros modelos ASR comparables (Whisper, Wav2Vec2 originales, etc.), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Deriva entre escrituras Indic relacionadas: el modelo a veces mezcla escrituras a mitad de frase (por ejemplo, tamil escrito con letras malayalam) y ocasionalmente inserta digitos dentro de palabras. Este comportamiento esta presente en todas las precisiones. El remapeo por desplazamiento de bloque Unicode tras la decodificacion funciona mejor que el enmascaramiento de escrituras, que convierte la letra erronea en un blank CTC y elimina el sonido.
- El modelo de puntuacion por defecto de CrispASR deteriora el tamil y otras escrituras no latinas; debe usarse `--punc-model pcs`.
- La respuesta estandar del servidor no incluye tiempos ni probabilidades por token utilizables; es necesario solicitar los logits y decodificarlos, con un coste alto en tamano y tiempo salvo que se aplique el parche top-k.
- El parche top-k solo cubre las rutas del servidor, no el archivo `.ctc-logits.json` de la CLI. Un token fuera del top 64 de un frame se lee como menos probable que el 64, lo que solo importa si se reescala contra escrituras que el modelo apenas considera.
- El vocabulario marca los limites de palabra tanto con el simbolo de SentencePiece como con un token de espacio simple; hay que segmentar por ambos.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como todo modelo CTC, puede producir salidas incoherentes en audio ruidoso o fuera de dominio.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, igual que los pesos originales; debe conservarse la atribucion a Meta como autor del modelo.
- El rendimiento en cingales es notablemente peor (CER de 60,9 % en Q4_K) que en tamil, arabe o ingles; para ese idioma conviene valorar el modelo de 7B.
- La cuantizacion Q4_K apenas penaliza frente a Q8_0 en la mayoria de idiomas, pero si en cingales (60,9 frente a 57,4).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/crxssrazr93/omniASR-CTC-3B-v2-GGUF
- Modelo base: https://huggingface.co/iljab/omniASR-CTC-3B-v2
- CrispASR (repositorio del motor): https://github.com/CrispStrobe/CrispASR
- Parche top-k incluido en el repo: `patches/0001-compact-topk-logits.patch`
