# EYEDOL/Hausa-ASRNEW-ggml-quantized

## Resumen

Hausa-ASRNEW-ggml-quantized es un conjunto de variantes cuantizadas en formato GGML del modelo de reconocimiento automático de voz EYEDOL/Hausa-ASRNEW, que a su vez es un ajuste fino de openai/whisper-small sobre hausa. El autor, EYEDOL, publica el checkpoint convertido a whisper.cpp en precisión F16 y en cinco niveles de cuantización (q8_0, q5_1, q5_0, q4_1, q4_0), pensados para inferencia en CPU sin GPU.

El modelo resuelve la transcripción de audio en hausa, un idioma de bajos recursos con marcado tonal y diacríticos, y su interés práctico está en que permite desplegar ASR en hardware modesto: la variante q4_0 ocupa 145,5 MB frente a los 487,6 MB del F16, con un coste de precisión medido en WER. La licencia Apache 2.0 facilita su integración comercial.

La información disponible es escasa en cuanto a arquitectura y datos de entrenamiento: la model card solo documenta la conversión a GGML, la evaluación comparativa entre cuantizaciones y las instrucciones de uso con whisper-cli. No se detallan parámetros totales, contexto de audio ni composición del dataset de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) ajustado desde openai/whisper-small; formato GGML para whisper.cpp |
| Parametros totales | no disponible (whisper-small tiene aproximadamente 244 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, dato no confirmado en la informacion) |
| Tipos de cuantizacion | F16, q8_0, q5_1, q5_0, q4_1, q4_0 |
| Idiomas soportados | hausa (ha); el resto de idiomas de Whisper no se documenta en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo base EYEDOL/Hausa-ASRNEW es un ajuste fino de openai/whisper-small, un transformer encoder-decoder para reconocimiento de voz. Esta publicación no reentrena el modelo: convierte los pesos originales a GGML y aplica cuantización para whisper.cpp, generando seis artefactos (F16 y cinco cuantizaciones). La model card no aporta datos sobre el número de tokens de audio, la composición del dataset de ajuste fino ni si hubo técnicas de alineación o refuerzo.

La innovación relevante de esta release es operativa: ofrece una matriz de compromiso entre tamaño y precisión medida sobre el mismo conjunto de evaluación. La evaluación se realizó con google/fleurs (ha_ng, test), primeros 100 clips (32,3 min), whisper.cpp en CPU con 4 hilos y la bandera de idioma `-l ha`. El texto se normaliza a minúsculas y sin puntuación, pero WER y CER conservan diacríticos (marcas tonales y letras con punto inferior), de modo que un tono incorrecto cuenta como palabra errónea; se reporta además WER sin diacríticos. Los valores de RTF provienen de una sesión compartida en CPU y deben tomarse como indicativos.

## Capacidades

- Reconocimiento automático de voz en hausa a partir de audio.
- Transcripción con sensibilidad a diacríticos y marcas tonales en la evaluación.
- Inferencia en CPU mediante whisper.cpp, sin necesidad de GPU.
- Seis variantes de precisión/tamaño para ajustar el compromiso entre exactitud y recursos.
- Requiere indicar el idioma explícitamente con `-l ha`; el checkpoint no fuerza el idioma.
- No se documentan tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de entrevistas y encuestas en hausa: el modelo convierte grabaciones de campo en texto para análisis cualitativo, con la variante q8_0 como equilibrio entre precisión (WER 33,56 %) y tamaño (264,5 MB).
- Subtitulado de contenido audiovisual en hausa: se puede ejecutar whisper-cli sobre los archivos de audio y generar subtítulos, desplegando en servidores sin GPU.
- Archivado y búsqueda de audio histórico: la variante q4_0 (145,5 MB) permite procesar grandes volúmenes en CPU con un coste de WER de 36,03 %, aceptable si se prioriza cobertura sobre exactitud tonal.
- Asistentes de voz en entornos con hardware limitado: al caber en menos de 500 MB en F16 y 145,5 MB en q4_0, se integra en dispositivos edge o contenedores pequeños.
- Investigación en ASR de bajos recursos: sirve como línea base cuantizada para comparar con otros ajustes finos de Whisper en hausa usando FLEURS ha_ng.
- Preprocesado de pipelines de datos: transcripción masiva de audio en hausa antes de tareas de NLP posteriores, ejecutando en paralelo varias instancias de whisper.cpp en CPU.
- Prototipado rápido: la conversión GGML permite probar el modelo con `whisper-cli` sin infraestructura de GPU ni frameworks pesados.

## Benchmarks y rendimiento

Evaluación sobre google/fleurs (ha_ng, test), primeros 100 clips (32,3 min), whisper.cpp en CPU con 4 hilos, `-l ha`.

| Variante | WER % | CER % | WER sin diacriticos % | Tamano MB | RTF (menor = mas rapido) | dWER vs f16 | Tamano ahorrado % |
|---|---|---|---|---|---|---|---|
| f16 | 34,1 | 13,82 | 34,1 | 487,6 | 0,56 | 0 | 0 |
| q8_0 | 33,56 | 13,56 | 33,56 | 264,5 | 0,577 | -0,54 | 46 |
| q5_1 | 33,83 | 13,3 | 33,83 | 190,1 | 0,749 | -0,27 | 61 |
| q5_0 | 34,49 | 14,17 | 34,49 | 175,2 | 0,728 | 0,39 | 64 |
| q4_1 | 36,42 | 15,38 | 36,42 | 160,3 | 0,654 | 2,32 | 67 |
| q4_0 | 36,03 | 13,71 | 36,03 | 145,5 | 0,398 | 1,93 | 70 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia documentada es en CPU con whisper.cpp.
- Memoria RAM estimada: en torno al tamaño del archivo más el overhead del runtime; aproximadamente 150 MB (q4_0) a 490 MB (F16) de pesos.
- GPU recomendadas: no aplica para el flujo documentado; no se detallan requisitos de GPU.
- Cabe en cualquier equipo consumer: los seis artefactos van de 145,5 MB a 487,6 MB.
- Despliegue: whisper.cpp (binario `whisper-cli`), con la bandera `-l ha`.
- Latencia y throughput: RTF medido de 0,398 (q4_0) a 0,749 (q5_1) en CPU de 4 hilos; valores indicativos según el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER hausa (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EYEDOL/Hausa-ASRNEW-ggml-quantized (q8_0) | no disponible (base whisper-small) | no disponible | 33,56 % | Apache 2.0 | Hugging Face, GGML |
| EYEDOL/Hausa-ASRNEW (original) | no disponible (base whisper-small) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| openai/whisper-small | aproximadamente 244 M | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El WER es elevado (33,56 % en la mejor variante, q8_0), lo que limita su uso en producción donde se exija alta exactitud.
- La evaluación se hizo sobre solo 100 clips (32,3 min) de FLEURS ha_ng, por lo que las métricas tienen alta incertidumbre.
- Los diacríticos y marcas tonales del hausa penalizan el WER; la exactitud tonal no está garantizada.
- El idioma no está forzado en el checkpoint: es obligatorio pasar `-l ha`, y omitirlo puede degradar la transcripción.
- Los RTF provienen de una sesión compartida en CPU y no son una medida fiable de rendimiento.
- No se documentan sesgos, datos de entrenamiento ni riesgos de alucinación específicos; como todo ASR, puede producir transcripciones plausibles pero incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de ajuste fino.
- El repositorio registra 0 descargas y 0 likes, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/EYEDOL/Hausa-ASRNEW-ggml-quantized
- Modelo base: https://huggingface.co/EYEDOL/Hausa-ASRNEW
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
