# iblislin/whisper-turbo-zhtw-preview-adapter

## Resumen

Los adaptadores `whisper-turbo-zhtw-blockcausal1` son dos ficheros LoRA de unos 47 MB cada uno que se acoplan al encoder de la familia `whisper-turbo-zhtw` (rondas r7.1 y r6) para habilitar la transcripción en tiempo real durante la grabación. No son modelos independientes: el cargador comprueba la huella del modelo base y rechaza el adaptador si se aplica a cualquier otro. Cubren la demanda de dictado en mandarín de Taiwán (zh-TW) con edición incremental del texto mientras se habla, un caso de uso que Whisper estándar no resuelve sin un mecanismo de atención causal por bloques.

La innovación clave es de tipo *block-causal*: permiten que el decoder de Whisper consuma bloques de audio todavía incompletos, generando una previsualización que se reescribe según avanza la grabación. Cuando el usuario deja de grabar, el adaptador se desactiva y el modelo base rehace la transcripción completa, de modo que el texto final es idéntico al del modelo sin adaptador (verificado en 300 segmentos de Common Voice y 50 clips de dictado). Están pensados para la versión 0.4.0 de WhisperNib y requieren un fork parcheado de whisper.cpp; no funcionan en whisper.cpp oficial, faster-whisper ni transformers.

Su relevancia es acotada pero concreta: es la pieza que hace utilizable en tiempo real un modelo Whisper ajustado al mandarín taiwanés, con latencia percibida baja y sin degradar la calidad final, a cambio de integrar un patch específico de whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptadores LoRA sobre el encoder; inferencia *block-causal* para streaming |
| Parametros totales | No disponible (adaptador LoRA de 23,6 M de parametros; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 30 s, segmentada en bloques para streaming |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF (según el nombre de fichero, variante blockcausal1); el modelo base admite ggml f16 y q8_0 |
| Idiomas soportados | Mandarín de Taiwán (zh-TW) y inglés (códigos zh, en); no se han evaluado otros |
| Licencia | Apache-2.0 (se conserva el aviso MIT del modelo base `openai/whisper-large-v3-turbo`) |
| Formato de pesos | GGUF (adaptador) y GGML/BIN (modelo base en whisper.cpp) |

## Arquitectura y entrenamiento

El adaptador añade LoRA únicamente al encoder (rank 32, alpha 64, módulos q, k, v, out, fc1 y fc2), congelando el decoder. Los 23,6 M de parámetros se guardan en fp16 y se empaquetan en un GGUF de ~47 MB. La operación *block-causal* reside en un conjunto de parches sobre `whisper.cpp` publicados en el repositorio de WhisperNib (`packaging/whisper.cpp/patches/`), que es el único entorno capaz de cargar estos ficheros. El mecanismo de inferencia consume bloques parciales de audio para emitir texto provisional y luego rehace la pasada final cuando el adaptador se desactiva.

El entrenamiento se hizo con un profesor que es el propio encoder sin LoRA viendo el audio completo; la pérdida combina entropía cruzada, destilación de conocimiento y una distancia sobre la salida del encoder. En cada lote se muestrea aleatoriamente el tamaño de bloque, con un 20 % de lotes a rango completo. Ambas rondas (r6 y r7.1) se entrenaron con receta, datos y límite temporal idénticos (1 GPU V100, ~2 horas; 1.210 pasos en r6 y 1.232 en r7.1), con una sola semilla y una sola ejecución. La única diferencia entre ambas es el punto de partida.

Los datos son 72.681 filas de voz real, sin síntesis ni ruido de fondo: Common Voice 17.0 zh-TW (CC0 1.0), Common Voice 25.0 zh-TW (etiquetas generadas por modelo; los términos de la fuente no se confirmaron) y NTUML2021 (`ky552/ML2021_ASR_ST`, licencia MIT declarada por el uploader sin verificación con los titulares). Se excluyeron las grabaciones del propio mantenedor. El mantenedor documenta expresamente las dudas de licencia en `docs/train-data-licences.md` y decidió seguir adelante tras hacerlo público en diciembre de 2026; el modelo base r6/r7.1 sí incluye grabaciones del mantenedor.

## Capacidades

- Transcripción de voz *en curso*: emite texto provisional mientras el audio se está capturando, gracias a la atención block-causal sobre bloques parciales.
- Reconocimiento de mandarín de Taiwán (zh-TW) con salida en escritura tradicional.
- Manejo de discurso mixto chino-inglés (code-switching) dentro de la misma frase.
- Pasada final sin pérdida: al soltar el botón de grabación, el adaptador se desactiva y el modelo base recalcula todo el segmento, con salida idéntica bit a bit a la del modelo base (verificado en 300 segmentos de Common Voice y 50 clips de dictado por ronda).
- Preprocesado y comparación con OpenCC `s2twp` para evaluar escritura tradicional y simplificada.
- Inferencia en un servidor whisper.cpp parcheado (`whisper-server -m ... --stream-adapter ...`).
- Rechazo de carga guiada por huella: el fichero rechaza aplicarse a un modelo distinto del esperado (r6 vs r7.1, o base incompatible).
- Compatibilidad con WhisperNib 0.4.0 y superiores para el modo de previsualización en vivo; no soporta 0.3.x.

## Casos de uso

- Dictado en vivo en mandarín de Taiwán en aplicaciones de escritorio o móvil que integren WhisperNib 0.4.x: el adaptador da feedback visual mientras el usuario habla y el modelo base corrige al final; adecuado porque mantiene la calidad final y reduce la latencia percibida.
- Transcripción en reuniones y llamadas Zoom/Teams con foco en zh-TW: permite subtítulos provisionales en el flujo de audio sin esperar a que termine el clip de 30 s; a cambio hay que desplegar el fork de whisper.cpp con los parches block-causal.
- Servicios de atención al cliente en línea (chat de voz en directo): el streaming permite mostrar el texto al operador antes de que la persona termine de hablar, con la pasada final fijando la transcripción definitiva para registro.
- Edición de notas y correo por voz en un entorno zh-TW: el usuario ve aparecer el texto mientras dicta y corrige en caliente, apoyándose en que la salida final coincide exactamente con la del modelo base.
- Despliegue embebido con presupuesto limitado de cómputo: el adaptador es 47 MB, y la GPU V100 usada en entrenamiento indica que la inferencia puede ejecutarse en hardware de gama media; útil en dispositivos con aceleración limitada.
- Evaluación y benchmarks internos de ASR en zh-TW: al no introducir una deriva medible en Common Voice ni en dictado, el adaptador permite construir un pipeline de streaming sin duplicar la evaluación del modelo.
- Sistemas de accesibilidad para usuarios con mandarín taiwanés: subtítulos en vivo en pantalla con inglés intercalado, gracias al soporte bilingüe declarado (zh, en) y al code-switching.
- Transcripción de clips cortos (resumen de voz) con previsualización instantánea en interfaces de producto; el flujo de edición en directo es el propósito principal del adaptador.

## Benchmarks y rendimiento

Los benchmarks publicados son de error mixto (MER, %; un carácter chino o una palabra inglesa cuentan como una unidad) sobre la *última* transcripción en streaming, comparada con la salida offline del modelo base. Cifras más bajas son mejores. La comparación aplica OpenCC `s2twp` antes de calcular el error y omite puntuación.

| Conjunto (nº de segmentos) | r7.1 offline | r7.1 preview | Δ r7.1 | r6 offline | r6 preview | Δ r6 |
|---|---|---|---|---|---|---|
| Dictado del mantenedor (50, privado) | 4,92 | 5,46 | +0,54 [−0,66; +2,00] | 4,88 | 5,01 | +0,13 [−1,30; +1,62] |
| Common Voice 17 zh-TW test (300) | 5,08 | 5,25 | +0,17 [−0,48; +0,79] | 5,33 | 5,33 | +0,00 [−0,59; +0,62] |
| formosaspeech (20 clips, ≤30 s) | 9,14 | 10,22 | **+1,08 [+0,21; +2,08]** | 8,40 | 10,69 | **+2,28 [+0,83; +3,92]** |
| Common Voice concatenado en entrada larga (43) | 6,95 | 5,88 | −1,06 [−2,25; +0,00] | 7,04 | 6,11 | −0,93 [−2,04; +0,18] |

Los intervalos son IC 95 % por bootstrap emparejado por segmento con 10.000 repeticiones. La comparación entre r6 y r7.1 no muestra diferencias significativas (todos los intervalos incluyen 0). En formosaspeech (solo 20 clips) ambos adaptadores empeoran el MER de la previsualización, especialmente r6 (+2,28 puntos). Una corrección fechada el 2026-12-25 sustituye una tabla previa expresada en CER; ambos tipos de cifra no son comparables. No hay cifras de latencia, throughput ni de rendimiento absoluto del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador ni el modelo base; el adaptador ocupa 47 MB en disco y el modelo base ggml f16/q8_0 se distribuye aparte.
- GPU recomendadas: no especificadas. La única GPU documentada es la V100 usada en entrenamiento (1 GPU, ~2 horas por ronda).
- ¿Cabe en GPU de consumo?: no hay datos. Con el modelo base en q8_0 y un adaptador de 47 MB es plausible en tarjetas con suficiente VRAM para q8_0, pero no se aporta estimación oficial.
- Opciones de despliegue: exclusivamente un `whisper.cpp` parcheado del repo WhisperNib (`packaging/whisper.cpp/patches/`), invocado como `whisper-server -m <ggml-whisper-turbo-zhtw-r7.1-q8_0.bin> --stream-adapter <adapter.gguf>`; o a través de WhisperNib 0.4.0+ (modo previsualización). No funciona en whisper.cpp oficial, faster-whisper, TGI ni transformers.
- Latencia y throughput estimados: no disponibles; la propuesta de valor es streaming, pero no se publican métricas de latencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los únicos puntos de referencia son las dos versiones del propio modelo (`whisper-turbo-zhtw` r6 y r7.1) cuyos MER figuran en la tabla de benchmarks, sin diferencias significativas entre ellas.

| Modelo | Parámetros | Contexto | Licencia | Streaming | Integración |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r7.1 + adapter blockcausal1 (este) | adaptador LoRA 23,6 M; base no especificado | 30 s (bloques para streaming) | Apache-2.0 | Sí (block-causal) | whisper.cpp parcheado / WhisperNib 0.4.0+ |
| whisper-turbo-zhtw r6 + adapter blockcausal1 | adaptador LoRA 23,6 M; base no especificado | 30 s | Apache-2.0 | Sí (block-causal) | whisper.cpp parcheado / WhisperNib 0.4.0+ |
| whisper-turbo-zhtw r6 / r7.1 (sin adaptador) | no disponible | 30 s | Apache-2.0 | No | whisper.cpp estándar |
| whisper-large-v3-turbo (OpenAI, base original) | no disponible en la información | 30 s | MIT | No nativo | whisper.cpp, transformers, faster-whisper |

## Limitaciones y advertencias

- No es un modelo independiente: solo funciona con `whisper-turbo-zhtw` r7.1 o r6 (ggml f16 o q8_0) y rechaza otros modelos por huella; no sirve con adaptadores cruzados entre rondas.
- Requiere el fork de `whisper.cpp` de WhisperNib con los parches block-causal; en whisper.cpp oficial, faster-whisper o transformers no carga.
- Cubre solo zh-TW (mandarín de Taiwán) e inglés; otros idiomas no se han evaluado.
- El texto mostrado durante la grabación es provisional y se reescribe; no debe tratarse como resultado definitivo. La salida final solo coincide con el modelo base cuando el adaptador se desactiva correctamente.
- En formosaspeech (20 clips ≤ 30 s) la previsualización empeora el MER: +1,08 puntos en r7.1 y +2,28 en r6 (IC 95 % no cruza 0). No hay más datos para validar esta degradación.
- El dictado del mantenedor (50 clips) corresponde a un único hablante y es un conjunto privado; el resto de datos son Common Voice y NTUML2021.
- Riesgo de datos de entrenamiento con licencia ambigua: Common Voice 25 zh-TW tiene etiquetas generadas por modelo y los términos de la fuente no se confirmaron; NTUML2021 tiene licencia MIT declarada por el uploader sin verificación con los titulares. La distribución se hace bajo Apache-2.0, con el aviso MIT del modelo base `openai/whisper-large-v3-turbo` conservado.
- El mantenedor permite solicitar la eliminación futura de datos personales mediante issues en `iblislin/whisper-nib`, pero aclara que los pesos ya entrenados no pueden depurarse por filas.
- La tabla de benchmarks se corrigió el 2026-12-25 (antes CER, ahora MER); no comparar cifras entre ambas versiones.
- No se publican datos de VRAM, latencia, throughput ni del modelo base más allá del tamaño del repositorio (0,1 GB).

## Enlaces

- Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-preview-adapter
- Modelo base (etiqueta de Hugging Face): https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Repositorio del proyecto WhisperNib: https://github.com/iblislin/whisper-nib
- Instrucciones de compilación del whisper.cpp parcheado: https://github.com/iblislin/whisper-nib/blob/main/packaging/whisper.cpp/README.md
- Nota de licencias de datos de entrenamiento: https://github.com/iblislin/whisper-nib/blob/main/docs/train-data-licences.md
- Issues para solicitudes de retirada de datos: https://github.com/iblislin/whisper-nib/issues
- Dataset NTUML2021 en Hugging Face: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
