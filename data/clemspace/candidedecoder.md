# Clemspace/CandideDecoder

## Resumen

CandideDecoder es un modelo de lenguaje generativo de 224,3 millones de parámetros entrenado desde cero sobre impresos franceses fechados en 1800 o antes, procedentes de las colecciones del proyecto ERC ModERN. Lo desarrolla Clemspace como parte del proyecto Candide, orientado a humanidades digitales, y se publica como modelo base: continúa texto, pero no está ajustado para seguir instrucciones ni para conversar.

El modelo resuelve un problema concreto de investigación filológica: modelar la distribución estadística del francés impreso anterior a 1800 tal como lo conservan y digitalizan esos archivos, no el "francés del siglo XVIII" en abstracto. Su utilidad principal es la puntuación y comparación de textos de época, la detección de lecturas erróneas, neologismos y anacronismos, y servir de base para ajuste fino en tareas históricas.

Arquitectura transformer de 29 capas y anchura 768, con contexto de 1.024 tokens, tokenizador byte-level de 32.132 entradas y entrenamiento de 47 horas en una única NVIDIA A40 sobre un corpus cerrado de 2,89 mil millones de tokens únicos. Se distribuye con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 29 capas, anchura 768, QK-norm |
| Parametros totales | 224.283.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | frances (corpus restringido a frances anterior a 1800) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), sin estado de optimizador ni codigo serializado |

## Arquitectura y entrenamiento

Transformer decoder-only de 29 capas con anchura 768 y normalizacion QK-norm. El tokenizador es byte-level con 32.132 entradas y round trip exacto, de modo que conserva la s larga y las grafias de epoca. El checkpoint publicado corresponde a la rama de 48k pasos (decision 4.11 del registro de decisiones del proyecto).

El corpus de entrenamiento contiene 2,89 mil millones de tokens unicos, deduplicados a nivel de documento, fechados en 1800 o antes (los archivos sin fecha se mantienen) y solo en frances. El corpus es cerrado y no se distribuye. La composicion esta dominada por periodicos del siglo XVIII, en buena parte con OCR, junto con literatura canonica, diccionarios, panfletos, correspondencia y la Encyclopedie; los siglos XVI y XVII estan poco representados y la poesia lo esta de forma insuficiente. El entrenamiento completo llevo 47 horas en una NVIDIA A40. No se menciona RLHF ni DPO: es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin modo instrucciones ni chat).
- Puntuacion de textos de epoca: estimacion de lo esperable que resulta un pasaje, una lectura o una grafia bajo el frances impreso anterior a 1800.
- Deteccion de palabras inesperadas: lecturas erroneas de OCR, neologismos y anacronismos.
- Modelado de convenciones de imprenta y OCR de la coleccion (cifras donde habia llamadas a notas, "i" por "1", espacios antes de puntuacion).
- Capacidad multilingue: no disponible; el modelo esta entrenado solo en frances.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (no es un modelo ajustado para ello).
- Capacidad especial: tokenizador byte-level con round trip exacto que preserva grafias historicas.

## Casos de uso

- Puntuacion y comparacion de textos de epoca: calcular bits por byte o probabilidad de pasajes candidatos para decidir entre lecturas alternativas de un mismo fragmento, aprovechando que el modelo modela la distribucion real del archivo y no una nocion idealizada del periodo.
- Deteccion de errores de OCR en corpus historicos: localizar palabras o grafias con probabilidad anomala bajo el modelo para priorizar revision manual de digitalizaciones, dado que buena parte del corpus de entrenamiento proviene de OCR.
- Investigacion de neologismos y anacronismos: identificar terminos que el modelo considera improbables en un texto fechado antes de 1800, como apoyo a estudios de historia del lexico.
- Ajuste fino para tareas de humanidades digitales: usar el checkpoint como base para clasificacion, etiquetado o normalizacion de grafias en corpus del periodo, aprovechando su tokenizador byte-level que conserva la s larga y las grafias originales.
- Analisis de estilo y atribucion de autor: comparar la verosimilitud de pasajes bajo el modelo para apoyar estudios de autoria o de genero editorial en impresos anteriores a 1800.
- Ilustracion de continuaciones de texto: generar continuaciones a baja temperatura como ejemplo cualitativo del comportamiento del modelo sobre el archivo, siempre con caracter ilustrativo y no como "voz de la epoca".
- Analisis de la composicion del archivo: estudiar que textos repite el modelo (aparato editorial, avisos de suscripcion, numeracion de paginas) para caracterizar sesgos de la digitalizacion.

## Benchmarks y rendimiento

Bits por byte sobre 515 archivos reservados de frances de epoca (menor es mejor):

| Modelo | bits per byte |
|---|---|
| xz (compresor) | 2,70 |
| GPT-fr small (124M) | 2,183 |
| CroissantLLM Base (1,3B) | 1,507 |
| CandideDecoder | 1,171 |

Prueba de memorizacion: con 64 tokens de contexto, el modelo no reproduce palabra por palabra ninguno de 600 pasajes muestreados vistos menos de diez veces en entrenamiento. Si reproduce texto repetido con mucha frecuencia en el corpus, que es aparato y no literatura: 35 de los 36 pasajes vistos 100 o mas veces son el aviso en ingles que Google Books coloca al principio de sus escaneos; otros son secuencias de numeros de pagina y avisos de suscripcion y privilegio.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,9 GB en float32 (224,3M parametros); menos aun si se convierte a cuantizaciones de 16 o 8 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cabe con holgura en cualquier GPU de consumo moderna; el entrenamiento se realizo en una NVIDIA A40.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 1-2 GB de VRAM libre.
- Opciones de despliegue: el modelo se carga mediante `load_decoder` del repositorio Candide (release `v1.0.0-dh2027`) y el tokenizador con la libreria `tokenizers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits per byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CandideDecoder | 224,3M | 1.024 | 1,171 | MIT | Hugging Face + repo Candide |
| GPT-fr small | 124M | no disponible | 2,183 | no disponible | Hugging Face |
| CroissantLLM Base | 1,3B | no disponible | 1,507 | no disponible | Hugging Face |

La comparativa se limita a la metrica publicada por el autor (bits per byte sobre frances de epoca). CandideDecoder obtiene el mejor valor de los tres pese a tener menos parametros que CroissantLLM Base, aunque la comparacion no es homogenea: los otros dos modelos no estan entrenados especificamente sobre frances anterior a 1800.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; su uso previsto es puntuar y comparar textos o servir de base para ajuste fino.
- Coherencia limitada: genera texto coherente a baja temperatura y resulta incoherente por encima de aproximadamente 0,5.
- Sesgos del archivo: el modelo refleja la coleccion ModERN tal como esta digitalizada, con predominio de periodicos del siglo XVIII, siglos XVI y XVII escasos y poesia infrarrepresentada; su salida debe leerse como evidencia sobre ese archivo, no como la voz de una epoca.
- Artefactos de OCR en el texto generado: cifras donde habia llamadas a notas, "i" por "1" y espacios antes de puntuacion.
- Contaminacion moderna: el corpus, acotado a 1800, contiene un aviso en ingles de Google Books que el modelo reproduce cuando aparece texto muy repetido.
- Riesgo de memorizacion de aparato editorial (avisos de suscripcion, numeracion de paginas) en contextos muy repetidos del corpus.
- Contexto corto: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Idioma: solo frances; no hay capacidades multilingues.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento es cerrado y no se distribuye, lo que limita la reproducibilidad completa del entrenamiento.
- En produccion: no hay cuantizaciones oficiales ni soporte documentado para servidores de inferencia estandar (vLLM, TGI, llama.cpp); la carga requiere el codigo del repositorio Candide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clemspace/CandideDecoder
- Repositorio de codigo y registro de decisiones: https://github.com/Clemspace/Candide (release `v1.0.0-dh2027`)
- Articulo: Castellon, de Jurquet, Roe. *Cultivating Our Corpus: Candide, a Language Model of French Bounded at 1800* (enviado a DH2027)
- Articulo complementario: *The Best of All Possible Corpora? What a Language Model of French Learns from Its Archive* (enviado a DH2027)
