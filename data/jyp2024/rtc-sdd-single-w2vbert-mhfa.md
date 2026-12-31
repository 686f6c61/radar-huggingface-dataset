# JYP2024/rtc-sdd-single-w2vbert-mhfa

## Resumen

`rtc-sdd-single-w2vbert-mhfa` es un modelo de deteccion de voz sintetica (anti-spoofing) publicado por el usuario JYP2024 en Hugging Face. Combina un codificador de voz preentrenado w2v-BERT 2.0 con un back-end MHFA (multi-head factorised attentive pooling) y una cabeza de clasificacion binaria, que devuelve para cada fichero de audio una puntuacion P(spoof): probabilidad de que la grabacion sea falsa o generada sinteticamente. Es un paquete de inferencia autocontenido que incluye el checkpoint `model.pt` en formato PyTorch `state_dict` (2.3 GB, fp32, 790 tensores) junto con el codigo de la receta de inferencia y las configuraciones del codificador.

El modelo responde a una necesidad creciente en seguridad de audio: detectar discursos deepfake en escenarios como autenticacion biometrica, fraude telefonico o verificacion de grabaciones. La relevancia practica reside en que el repositorio no solo distribuye pesos, sino una receta cerrada (deteccion y eliminacion de eco, ventanas de 4 s, promediado para audios cortos y largos) pensada para reproducir decisiones de forma determinista.

No obstante, el autor declara explicitamente que el repositorio no realiza ninguna afirmacion de rendimiento y la licencia del checkpoint no esta establecida, lo que lo hace aun no apto para produccion sin revision legal y evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador w2v-BERT 2.0 + back-end MHFA (multi-head factorised attentive pooling) + cabeza de clasificacion binaria (2 clases) |
| Parametros totales | No disponible (checkpoint de 2,327,583,187 bytes, 790 tensores en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en audio; ventana de inferencia de 4,0 a 12,0 s, con segmentacion en ventanas de 4,0 s y salto de 1,0 s para audios largos |
| Tipos de cuantizacion | No disponible (se distribuye solo en fp32) |
| Idiomas soportados | No disponible (el autor no declara idiomas) |
| Licencia | No establecida para el checkpoint y el codigo propio; `rtcsdd_infer/model.py` contiene fragmentos bajo Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` sin empaquetar (`model.pt`) |

## Arquitectura y entrenamiento

El modelo encadena tres bloques. Primero, un codificador w2v-BERT 2.0 (configuraciones copiadas sin modificar de `facebook/w2v-bert-2.0`, incluidas en `w2v_bert_2.0/config.json` y `w2v_bert_2.0/preprocessor_config.json`) que extrae representaciones de la senal de voz. Segundo, el back-end MHFA, que realiza un pooling atencional factorizado multi-cabeza sobre las representaciones del codificador. Tercero, una cabeza de dos clases que produce un logit que se interpreta como P(spoof).

La receta de inferencia incluida en `infer.py` aplica un paso previo de eliminacion de eco cuando un detector basado en senal detecta un eco unico en uno de cuatro retardos posibles. Despues, los ficheros de 4,0 a 12,0 s se puntuan con una unica pasada; los menores de 4,0 s promedian dos vistas (el archivo completo y el archivo repetido hasta 4,0 s); y los mayores de 12,0 s promedian ventanas de 4,0 s con salto de 1,0 s, alineando la ultima con el final del fichero. El umbral de decision es 0,5.

Segun el autor, los resultados del articulo RTC-SDD se obtuvieron con inferencia de ventana unica, sin agregacion multi-ventana y sin eliminacion de eco, es decir, con un camino numerico distinto al del script distribuido. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Se indica que una version anterior del codigo, con el mismo camino numerico, reprodujo 24.224 puntuaciones de referencia almacenadas dentro de 1e-05, aunque esas puntuaciones de referencia no forman parte del repositorio.

## Capacidades

- Clasificacion binaria de audio en las etiquetas bona fide y spoof, con salida P(spoof) a 10 decimales.
- Deteccion de voz deepfake y ataques de suplantacion de hablante (anti-spoofing).
- Eliminacion de eco previa a la clasificacion mediante un detector basado en senal con cuatro retardos configurables.
- Gestion de audios de duracion variable: menos de 4 s (vistas duplicadas), 4-12 s (una pasada) y mas de 12 s (ventanas con solape y salto de 1 s).
- Entrada restringida a WAV PCM de 16 bits, 16 kHz, mono; solo se validan frecuencia de muestreo y numero de canales.
- Soporte de ejecucion en GPU si PyTorch la detecta, con caida a CPU en caso contrario.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Verificacion de autenticidad de grabaciones en procesos de atencion al cliente: el modelo puntua WAV telefonicos de 16 kHz y mono, y la receta de ventanas de 4 s permite procesar llamadas largas sin recortes manuales, marcando como spoof las puntuaciones superiores a 0,5.
- Antifraude en banca telefonica: como paso previo a la autenticacion por voz, se ejecuta `infer.py` sobre el audio de la llamada y se bloquea la transaccion cuando P(spoof) supera el umbral acordado.
- Peritaje forense de audio: la reproduccion determinista de puntuaciones (documentada con tolerancia de 1e-05 en 24.224 referencias) permite auditar resultados y adjuntar la puntuacion exacta a un informe tecnico.
- Filtrado de datasets de voz para entrenamiento: antes de usar un corpus de hablantes, se puntua cada fichero y se descartan los que el modelo marque como sinteticos, reduciendo la contaminacion del conjunto.
- Monitoreo de plataformas de contenido: integracion del script en un pipeline por lotes que recorre directorios de WAV ordenados por nombre y genera un fichero de puntuaciones para revision humana o bloqueo automatico.
- Evaluacion de sistemas TTS o de clonacion de voz: generacion de audios con el sistema a probar y clasificacion posterior para medir la tasa de deteccion frente a habla real.
- Procesado de audio con eco: en escenarios de telefonia con ecos de retardo conocido, el paso de eliminacion de eco incluido en `rtcsdd_infer/echo.py` evita que el artefacto degrade la clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que el repositorio no realiza afirmaciones de rendimiento, y unicamente documenta la reproduccion de 24.224 puntuaciones de referencia dentro de 1e-05 con una version anterior del codigo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con un checkpoint fp32 de 2.327.583.187 bytes (unos 2,17 GiB solo de pesos), una inferencia en fp32 requiere en torno a 3-4 GiB de VRAM contando activaciones; estas cifras son estimaciones a partir del tamano del fichero y no estan publicadas por el autor.
- GPU recomendadas: no disponibles; el script usa GPU automaticamente si PyTorch la detecta y, si no, CPU. Por tamano de modelo, caben en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, asi como en A100, H100, L4 o A10G para despliegue en servidor.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama o TGI. El unico camino soportado es `infer.py` sobre PyTorch con las versiones fijadas en `requirements.txt`, Python 3.9 o 3.10 y `huggingface-hub==0.35.0`.
- Latencia y throughput: no disponibles.
- Almacenamiento: 2,3 GB para el repositorio completo descargado con `huggingface-cli`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros sistemas de anti-spoofing ni resultados comparativos con modelos como AASIST o RawNet2, por lo que no es posible construir una comparativa con cifras verificables.

## Limitaciones y advertencias

- Licencia sin definir: el autor indica que la licencia del checkpoint y del codigo propio aun no esta establecida, por lo que no esta permitido asumir uso comercial. Solo `rtcsdd_infer/model.py` lleva cabecera Apache-2.0 por fragmentos procedentes de WeDefense.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgo ni tasas de falsos positivos o falsos negativos. El autor no hace ninguna afirmacion de rendimiento.
- Restriccion estricta de entrada: solo se aceptan WAV de 16 kHz, mono y PCM de 16 bits. Los ficheros WAV en coma flotante se leen como silencio y reciben una puntuacion sin sentido sin aviso, segun la propia documentacion del repositorio.
- Discrepancia entre receta y resultados del articulo: los resultados de RTC-SDD se obtuvieron con ventana unica y sin eliminacion de eco, mientras que el script distribuido agrega varias ventanas y aplica de-echo, por lo que las puntuaciones producidas no equivalen a las del articulo.
- Dependencias de version fijadas: `huggingface-hub==0.35.0` y Python 3.9/3.10 para evitar problemas de compatibilidad.
- Idiomas y dominio no declarados: no se indica sobre que idiomas o corpus fue entrenado, ni su robustez frente a codecs, ruido o re-muestreo.
- Madurez del repositorio: 12 descargas y 2 likes en el momento de la consulta, sin publicacion asociada verificable y con actualizacion el 31 de diciembre de 2026.
- El checkpoint es un `state_dict` plano sin empaquetado estandar; la carga depende por completo del codigo del repositorio y de las configuraciones copiadas de `facebook/w2v-bert-2.0`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JYP2024/rtc-sdd-single-w2vbert-mhfa
- Codificador base de referencia: https://huggingface.co/facebook/w2v-bert-2.0
- Documentacion del modelo en el repositorio: `docs/RECIPE.md`
- Avisos de terceros y licencias: `THIRD_PARTY_NOTICES.md`, `LICENSES/Apache-2.0.txt`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
