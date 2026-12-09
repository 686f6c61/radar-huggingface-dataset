# coder543/phonon-2-coreai-experimental

## Resumen

Phonon-2 Core AI Experimental es una conversión del modelo de reconocimiento automático del habla Phonon-2 de Fermion Research, empaquetada por el usuario independiente coder543 para su ejecución sobre Apple Silicon mediante las APIs de Core AI en macOS e iOS 27. Phonon-2 es un modelo de arquitectura FastConformer con decodificador TDT, derivado de NVIDIA Parakeet V3, con un encoder de gran tamaño relativo frente al decodificador. Esta conversión no entrena ni modifica los pesos: reempaqueta los pesos del encoder en paletas de cuantización de 6 y 4 bits (LUT6 y LUT4) y conserva los valores INT6 originales del decodificador, con activaciones en FP16.

El interés de esta ficha es doble. Por un lado, documenta un caso práctico de despliegue de un modelo ASR en el Neural Engine de Apple, con trazas que muestran 493 predicciones en la ANE y cero intervalos de GPU en el proceso objetivo. Por otro, ofrece datos medidos de rendimiento y precisión sobre un corpus de referencia concreto (el discurso "We choose to go to the Moon" de JFK), lo que permite evaluar el compromiso entre tamaño de descarga, memoria de trabajo y latencia.

El modelo está marcado explícitamente como experimental, solo cualifica el inglés y su licencia es CC BY 4.0. Se distribuye en tres variantes con perfiles distintos: LUT6 (recomendada por velocidad), LUT4 (equilibrio) y una variante orientada a tamaño que solo cualifica en Mac. El repositorio ocupa 1,8 GB e incluye archivos `.aimodel`, metadatos de runtime, vocabulario, constantes del frontend y datos compactos del decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con decodificador TDT; derivado de NVIDIA Parakeet V3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; segmentación por pausas de 25–35 s, objetivo 30 s |
| Tipos de cuantizacion | Encoder en paletas LUT6 (6 bits) o LUT4 (4 bits), o registros empaquetados expandidos a FP16; decodificador en INT6; activaciones FP16 |
| Idiomas soportados | inglés (idioma cualificado) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.aimodel` (Core AI), con `metadata.json`, `runtime.json`, vocabulario y datos de decodificador; archivos LZRAVEN como archivo portable |
| Variantes | `lut6/` (583,4 MB desempaquetado, 283,2 MB archivo), `lut4/` (438,6 MB, 235,0 MB), `size/` (217,2 MB, 178,6 MB) |
| Plataformas cualificadas | M3 Mac (macOS 27.0.1) e iPhone 15 Pro Max (A17 Pro, iOS 27.0.1); variante `size/` solo en Mac |
| Modelo base | FermionResearch/Phonon-2 |
| Relación con el base | quantized |

## Arquitectura y entrenamiento

Phonon-2 es un modelo ASR de tipo encoder-heavy: el encoder FastConformer concentra la mayor parte del cómputo y el decodificador TDT (Token-and-Duration Transducer) es comparativamente compacto. La conversión preserva los pesos entrenados del encoder en cinco valores y los valores INT6 originales del decodificador, usando activaciones FP16. No se ha realizado ningún reentrenamiento ni ajuste fino en esta conversión; se trata exclusivamente de un reempaquetado de pesos y de la configuración de runtime para Core AI.

La innovación técnica de esta ficha no está en el entrenamiento sino en el despliegue. Las paletas LUT6 comparten seis bits entre ocho filas y las LUT4 comparten cuatro bits entre dos filas, lo que reduce el tamaño de almacenamiento a costa de una preparación inicial más lenta en el dispositivo: Core AI especializa los assets `.aimodel` en la primera ejecución (104,2 s en M3 para LUT6, 72,6 s en iPhone), tras lo cual la preparación cacheada baja a 0,18–0,66 s. La variante `size/` expande aproximadamente 1,21 GB de tensores FP16 del encoder en la carga, lo que explica su mayor memoria de trabajo y su tiempo de preparación cacheada. El pipeline aplica una política de chunking basada en pausas (25–35 s, objetivo 30 s) que preserva todo el audio. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de entrada, con salida de texto y marcas de tiempo a nivel de palabra.
- Segmentación automática por pausas con ventana objetivo de 30 s, que permite procesar grabaciones largas sin truncar audio.
- Ejecución íntegra en el Neural Engine de Apple: las trazas muestran 493 predicciones en ANE (259 en subsampling/encoding y 234 en decodificación por lotes) y cero intervalos de GPU en el proceso objetivo.
- Tres perfiles de despliegue con compensaciones explícitas entre tamaño de descarga, memoria de trabajo y velocidad.
- Salida determinista entre variantes: las tres conversiones producen los mismos token IDs y el mismo texto en los dos clips de referencia, y las variantes cualificadas en iPhone coinciden con las de Mac.
- Marcas de tiempo nativas de palabra, finitas y ordenadas dentro de cada chunk; su precisión frente a límites humanos no se ha medido de forma independiente.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en Mac: el modelo procesa grabaciones largas mediante chunking por pausas y devuelve texto con marcas de tiempo por palabra, lo que facilita la alineación con notas o la generación de actas. La variante LUT6 completa un audio de 18 minutos en 2,461 s en un M3.
- Subtitulado y búsqueda en archivos audiovisuales: las marcas de tiempo nativas por palabra permiten construir índices de búsqueda o ficheros de subtítulos sin un paso de alineación forzada adicional.
- Dictado y notas de voz en iPhone: la variante LUT6 cualificada en iPhone 15 Pro Max procesa el discurso completo de 18 minutos en 3,075 s con 1,03 GB de memoria muestreada, lo que la hace viable en un dispositivo móvil de gama alta.
- Transcripción en local con requisitos de privacidad: al ejecutarse en el Neural Engine sin dependencia de servicios en la nube, el audio no sale del dispositivo, lo que encaja en entornos con restricciones de confidencialidad.
- Procesamiento por lotes de audio en estaciones de trabajo Apple Silicon: el rendimiento de 445× RTFx en LUT6 sobre M3 permite transcribir grandes volúmenes de grabaciones en minutos, siempre que el flujo sea en inglés.
- Prototipado de pipelines ASR sobre Core AI: los archivos `metadata.json`, `runtime.json` y las constantes del frontend incluidos en cada directorio sirven como referencia para integrar el modelo en aplicaciones macOS/iOS 27 propias.
- Evaluación comparativa de cuantización en hardware Apple: las tres variantes permiten medir en el mismo dispositivo el impacto de LUT6, LUT4 y la expansión FP16 sobre latencia y memoria, con datos publicados de referencia.

## Benchmarks y rendimiento

Datos medidos el 30 de septiembre de 2026 sobre el discurso "We choose to go to the Moon" de JFK (extracto de 20 s y grabación completa de 18 min 15 s). RTFx mayor significa más rápido; los valores de Core AI son medianas de tres ejecuciones tras preparación y calentamiento.

M3 MacBook Air, 16 GB, macOS 27.0.1 (incluye frontend, encoder y decodificación; excluye carga, lectura de fichero y planificación de chunks):

| Variante | Extracto 20 s | Discurso completo | RTFx completo | Memoria muestreada |
|---|---:|---:|---:|---:|
| LUT6 | 0,251 s | 2,461 s | 445,0× | 1,05–1,20 GB |
| LUT4 | 0,330 s | 4,470 s | 245,0× | 0,90 GB |
| Size-focused | 0,365 s | 5,335 s | 205,3× | 2,18 GB |
| Defaults MLX del publicador (`fermion`) | 0,231 s | 12,668 s | 86,5× | 11,34 GB |

iPhone 15 Pro Max, A17 Pro, iOS 27.0.1, build Release (incluye lectura WAV acotada, planificación de chunks, frontend, encoder y decodificación):

| Variante | Extracto 20 s | Discurso completo | RTFx completo | Memoria muestreada |
|---|---:|---:|---:|---:|
| LUT6 | 0,321 s | 3,075 s | 356,2× | 1,03 GB |
| LUT4 | 0,370 s | 5,349 s | 204,8× | 0,90 GB |
| Size-focused | no medido | no medido | no medido | no medido |

Precisión: WER del 2,93 % en el discurso completo con el normalizador inglés de Whisper (65 errores sobre 2.220 palabras de referencia), igual a la secuencia normalizada de una reconstrucción FP32 independiente; los defaults MLX del publicador obtienen 3,02 %. Es una sola grabación, no una clasificación general de precisión. Dos chunks del discurso completo difieren en tokenización respecto a FP32 sin alterar las palabras normalizadas. La variante `size/` desplaza ocho intervalos de palabra del discurso completo respecto a las variantes de paleta, como máximo 160 ms.

## Requisitos de hardware

- Memoria de trabajo muestreada en inferencia: 1,05–1,20 GB (LUT6), 0,90 GB (LUT4), 2,18 GB (size-focused) en M3; 1,03 GB (LUT6) y 0,90 GB (LUT4) en iPhone 15 Pro Max. Las cifras combinan huella del proceso y memoria atribuida al acelerador sin huella; excluyen memoria de driver/compilador no atribuida.
- Hardware cualificado: M3 Mac (macOS 27.0.1) e iPhone 15 Pro Max con A17 Pro (iOS 27.0.1). La variante `size/` solo está cualificada en Mac.
- Cabe en hardware de consumo Apple Silicon: el modelo está diseñado específicamente para el Neural Engine de estos SoC, no para GPU de consumo convencionales.
- Despliegue mediante las APIs de Core AI (assets `.aimodel`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Preparación inicial en dispositivo: 104,2 s (LUT6) y 179,1 s (LUT4) en M3; 72,6 s (LUT6) y 243,1 s (LUT4) en iPhone. Preparación cacheada: 0,35 s (LUT6) y 0,18–0,66 s (LUT4) en M3; 3,56–3,59 s para size-focused.
- Throughput: 445,0× RTFx (LUT6), 245,0× (LUT4) y 205,3× (size-focused) en M3; 356,2× (LUT6) y 204,8× (LUT4) en iPhone. La planificación del fichero completo añade unos 0,06 s en M3.
- El runtime del publicador alcanzó 12,09 GB en su CLI sin modificar; limpiar la caché de asignación tras completar redujo la huella a 2,30 GB sin cambiar los tensores activos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / chunking | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phonon-2 Core AI LUT6 (esta ficha) | FastConformer + TDT, Core AI | no disponible | Chunking por pausas 25–35 s | 2,93 % (JFK, normalizador Whisper) | CC BY 4.0 | Hugging Face, Apple Silicon |
| Phonon-2 MLX del publicador | FastConformer + TDT, MLX | no disponible | Chunking por pausas | 3,02 % (misma referencia) | según modelo base | Hugging Face |
| Reconstrucción FP32 de referencia | FastConformer + TDT | no disponible | Chunking por pausas | Igual secuencia normalizada que LUT6 | no disponible | Referencia interna del autor |
| NVIDIA Parakeet V3 | FastConformer (origen de Phonon-2) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no debe asumirse estabilidad de API ni de formato entre versiones.
- Solo el inglés está cualificado; no se documenta soporte multilingüe.
- La precisión se ha medido sobre una única grabación (el discurso de JFK); el 2,93 % de WER no constituye una clasificación general de precisión.
- Las marcas de tiempo por palabra no se han validado frente a límites humanos independientes; la variante `size/` desplaza ocho intervalos hasta 160 ms respecto a las variantes de paleta.
- Dependencia estricta de plataforma: requiere macOS/iOS 27 y Neural Engine de Apple Silicon; la variante `size/` no está cualificada en iPhone.
- La primera preparación en dispositivo es lenta (hasta 243,1 s en iPhone con LUT4) y consume almacenamiento y memoria adicionales; los archivos LZRAVEN son assets fuente portables, no cachés de dispositivo.
- Las cifras de memoria excluyen memoria de driver/compilador no atribuida, por lo que la huella real del sistema puede ser superior.
- Licencia CC BY 4.0: permite uso comercial con atribución; deben conservarse los avisos de licencia y atribución incluidos en cada directorio, y respetarse las condiciones del modelo base FermionResearch/Phonon-2.
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente para inglés puede degradarse con acentos no representados en sus datos de entrenamiento.
- Riesgo de alucinación en pasajes de audio con ruido o silencio; no se han publicado métricas de robustez en esas condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/phonon-2-coreai-experimental
- Modelo base Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
- Repositorio del runtime del publicador (`fermion-research` 0.2.4): no disponible como enlace directo en la información proporcionada
- Paper o blog técnico de Phonon-2: no disponible
- Demo: no disponible
