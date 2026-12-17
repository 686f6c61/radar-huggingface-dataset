# Gurbani-AI-sevadaar/sttm-asr-conformer-v5

## Resumen

sttm-asr-conformer-v5 es un modelo de reconocimiento automático del habla (ASR) especializado en Gurbani en escritura gurmukhi, desarrollado por Gurbani-AI-sevadaar. Se trata de un fine-tune de sttm-asr-conformer-v4 sobre aproximadamente 940 horas adicionales de kirtan limpio, orientado a transcribir kirtan, sehaj path y nitnem banis, tres géneros de recitación religiosa sij con características acústicas y léxicas muy específicas.

El modelo emplea una arquitectura IndicConformer de 120 millones de parámetros con dos cabezas de salida: CTC y RNNT. Se distribuye en formato NeMo nativo (`.nemo`) y en exportaciones ONNX (fp32 e int8) para la cabeza CTC, con un vocabulario de 256 tokens punyabíes más el token blank. Su relevancia radica en que cubre un nicho escasamente atendido por los modelos ASR generalistas: la transcripción de recitación religiosa en punyabí con vocabulario gurmukhi, donde los modelos multilingües como Whisper presentan errores muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndicConformer (encoder Conformer + cabezas CTC y RNNT) |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no streaming; ventanas de audio de duración variable) |
| Tipos de cuantizacion | fp32, int8 (solo capas MatMul en la version publicada) |
| Idiomas soportados | punyabí (pa) |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (.nemo), ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura IndicConformer de AI4Bharat: un encoder Conformer (convolución + self-attention) compartido entre dos cabezas de decodificación, una CTC y otra RNNT. El vocabulario consta de 256 tokens punyabíes más el token blank, idéntico al de las versiones v3 y v4, lo que permite sustituir directamente las exportaciones ONNX anteriores. No es un modelo streaming: fue entrenado con líneas completas de audio, lo que condiciona su comportamiento en decodificación por ventanas (véase la sección de limitaciones).

El entrenamiento parte del checkpoint v4 y añade aproximadamente 940 horas de kirtan limpio procedente de varios datasets del propio autor (gurbani-kirtan-v4-sgpc, gurbani-kirtan-v4-mixed, gurbani-kirtan-v3, gurbani-kirtan-v2, gurbani-sehaj-path-v3-pangati, gurbani-sehajpath-v2 y gurbani-nitnem-bani-v4). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Transcripción de audio a texto en gurmukhi para kirtan (canto religioso), sehaj path (lectura pausada de escrituras) y nitnem banis (oraciones diarias).
- Dos modos de decodificación: CTC (una pasada, greedy argmax sobre un único fichero ONNX) y RNNT (decodificación token a token con encoder, decoder y joint).
- Salida con vocabulario cerrado de 256 tokens punyabíes más blank.
- Exportación ONNX para despliegue en CPU sin dependencia de PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada al punyabí; no cubre otros idiomas.

## Casos de uso

- Transcripción de kirtan en directo o en grabaciones: el modelo está entrenado específicamente sobre horas de kirtan y obtiene un WER del 34,0 % con la cabeza RNNT en el conjunto de test, frente al 51,4 % de Whisper-small v3. Se usaría con ventanas de 2,5 s y 2 s de look-ahead para mantener la latencia por debajo de 4,5 s.
- Digitalización de sehaj path: con 453 clips de test y un WER del 20,2 % (RNNT), es adecuado para transcribir lecturas pausadas de escrituras y generar subtítulos o índices buscables.
- Reconocimiento de nitnem banis: el modelo alcanza un WER del 0,4 % (RNNT) y un CER del 0,3 % en el conjunto de nitnem, lo que lo hace apto para aplicaciones devocionales que necesitan transcripción casi exacta de oraciones diarias.
- Subtitulado en aplicaciones móviles o web: la exportación ONNX int8 de 177 MB con la cabeza CTC corre a 71x tiempo real en CPU con 4 hilos, lo que permite desplegar subtitulado en servidores modestos o incluso en dispositivos con CPU.
- Archivado y búsqueda de grabaciones históricas: al procesar audio a 47x tiempo real (fp32) o 71x (int8) en CPU, se pueden transcribir grandes volúmenes de grabaciones de kirtan para construir índices de texto consultables.
- Integración en pipelines de análisis lingüístico o educativo: la salida en gurmukhi con vocabulario fijo de 256 tokens facilita el post-procesado y la alineación con textos canónicos.
- Evaluación comparativa de modelos ASR en punyabí religioso: el modelo sirve como referencia para medir la calidad de otros sistemas en este dominio específico.

## Benchmarks y rendimiento

Resultados en el conjunto de test held-out (gurbani-asr-v4-eval), clips completos, decodificación greedy sin modelo de lenguaje. WER / CER en %.

| Test set | Cabeza | v3 | v4 | v5 |
|---|---|---|---|---|
| Kirtan (255 clips) | CTC | 62,0 / 27,0 | 51,8 / 22,5 | 44,5 / 19,6 |
| Kirtan | RNNT | 57,2 / 32,6 | 43,7 / 27,6 | 34,0 / 20,8 |
| Sehaj path (453 clips) | CTC | 33,1 / 11,8 | 27,1 / 8,9 | 23,5 / 7,8 |
| Sehaj path | RNNT | 28,1 / 12,6 | 22,7 / 8,0 | 20,2 / 7,3 |
| Nitnem (1.975 clips) | CTC | 69,1 / 35,6 | 5,6 / 1,8 | 0,7 / 0,4 |
| Nitnem | RNNT | 60,3 / 44,7 | 1,6 / 0,8 | 0,4 / 0,3 |

Comparación con Whisper-small v3 (242 M parámetros), clips de hasta 30 s, decodificación por defecto, puntuación eliminada en ambos lados:

| Test set | Whisper-small v3 | v5 CTC | v5 RNNT |
|---|---|---|---|
| Kirtan | 51,4 / 27,7 | 44,5 / 19,6 | 34,0 / 20,8 |
| Sehaj path | 20,6 / 9,3 | 23,5 / 7,8 | 20,2 / 7,3 |
| Nitnem | 48,1 / 30,1 | 0,7 / 0,4 | 0,4 / 0,3 |

Nota del autor: Whisper no fue entrenado con el conjunto de nitnem, por lo que esa fila no es una comparación homogénea.

Rendimiento de las exportaciones ONNX (cabeza CTC, mismo test, nitnem sobre los primeros 500 clips, CPU con 4 hilos):

| Versión | Tamano | Kirtan | Sehaj path | Nitnem | Velocidad |
|---|---|---|---|---|---|
| fp32 | 460 MB | 44,3 / 19,6 | 23,5 / 7,7 | 0,7 / 0,5 | 47x tiempo real |
| int8 (solo MatMul, publicada) | 177 MB | 45,7 / 20,2 | 23,7 / 7,8 | 0,9 / 0,6 | 71x tiempo real |
| int8 (todas las capas, no publicada) | 131 MB | 60,1 / 29,8 | 30,5 / 9,7 | 6,9 / 2,0 | 32x tiempo real |

El autor advierte que cuantizar todas las capas (receta usada en v4) cuesta 16 puntos de WER en kirtan y no debe emplearse.

Comparación CTC frente a RNNT en kirtan:

| Metrica | CTC | RNNT |
|---|---|---|
| WER kirtan | 44,5 | 34,0 |
| Velocidad (PyTorch, CPU, 4 hilos, 40 clips) | 31,6x tiempo real | 29,7x tiempo real |
| Despliegue | un fichero ONNX, argmax greedy | dos ficheros ONNX y bucle de decodificación token a token |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 120 M parámetros; en fp32 ocupa aproximadamente 460 MB de pesos y en int8 unos 177 MB. La inferencia completa en PyTorch con GPU requiere previsiblemente menos de 2 GB de VRAM, aunque no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor no especifica modelos concretos. El modelo está pensado para ejecutarse también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), dado su reducido tamaño.
- Opciones de despliegue: NVIDIA NeMo (fichero `.nemo` con ambas cabezas), ONNX Runtime (exportaciones CTC fp32 e int8, y RNNT exportada aunque no evaluada por esa vía).
- Latencia y throughput: en CPU con 4 hilos, la exportación ONNX fp32 procesa a 47x tiempo real y la int8 a 71x tiempo real. En PyTorch sobre CPU con 4 hilos, CTC alcanza 31,6x tiempo real y RNNT 29,7x tiempo real. En GPU no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | WER kirtan | WER sehaj path | WER nitnem | Licencia |
|---|---|---|---|---|---|---|
| sttm-asr-conformer-v5 | 120 M | audio no streaming | 34,0 (RNNT) / 44,5 (CTC) | 20,2 (RNNT) / 23,5 (CTC) | 0,4 (RNNT) / 0,7 (CTC) | Apache 2.0 |
| sttm-asr-conformer-v4 | 120 M | audio no streaming | 43,7 (RNNT) / 51,8 (CTC) | 22,7 (RNNT) / 27,1 (CTC) | 1,6 (RNNT) / 5,6 (CTC) | Apache 2.0 |
| sttm-asr-whisper-small-v3 | 242 M | audio hasta 30 s | 51,4 | 20,6 | 48,1 (no comparable) | no disponible en la informacion |

El modelo v5 mejora a v4 en todos los conjuntos y supera a Whisper-small v3 en kirtan y nitnem, aunque en sehaj path Whisper obtiene un WER ligeramente mejor (20,6 frente a 20,2 RNNT, prácticamente empatados) con un CER peor (9,3 frente a 7,3). La ventaja de v5 es más clara en kirtan y nitnem, donde el modelo específico domina.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con grabaciones de kirtan, sehaj path y nitnem; su comportamiento fuera de esos géneros (habla cotidiana, otros acentos, ruido ambiental) no está documentado y previsiblemente será peor.
- Riesgo de alucinación: en RNNT el CER en kirtan (20,8) es ligeramente superior al de CTC (19,6), aunque el WER es mucho menor; cuando falla tiende a omitir o añadir secuencias de palabras.
- Limitaciones de contexto: el modelo no es streaming y fue entrenado con líneas completas. En decodificación por ventanas cortas sin look-ahead el WER empeora entre 10 y 20 puntos. El look-ahead importa mucho más que el historial: 1 s de audio futuro recupera la mayor parte de la pérdida y 2 s casi toda.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se han documentado restricciones adicionales.
- Caveats para producción: no usar cuantización int8 en todas las capas (pierde 16 puntos de WER en kirtan); no existe fichero fp16 porque la conversión generó un archivo que ONNX Runtime no podía cargar; la exportación RNNT a ONNX está disponible pero no fue evaluada por esa vía; el modelo solo cubre punyabí y un vocabulario de 256 tokens, insuficiente para otros dominios lingüísticos.
- En uso en directo, la configuración recomendada por el autor para baja latencia es decodificar cada segundo sobre los últimos 12-13 segundos de audio, lo que introduce un retardo de entre 2 y 4,5 s según el look-ahead elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo base v4: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Modelo Whisper comparado: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3
- Dataset de evaluación: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Datasets de entrenamiento: Gurbani-AI-sevadaar/gurbani-kirtan-v4-sgpc, Gurbani-AI-sevadaar/gurbani-kirtan-v4-mixed, Gurbani-AI-sevadaar/gurbani-kirtan-v3, Gurbani-AI-sevadaar/gurbani-kirtan-v2, Gurbani-AI-sevadaar/gurbani-sehaj-path-v3-pangati, Gurbani-AI-sevadaar/gurbani-sehajpath-v2, Gurbani-AI-sevadaar/gurbani-nitnem-bani-v4 (todos en https://huggingface.co/datasets/).
