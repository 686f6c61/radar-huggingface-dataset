# iluksic/t-one-hr

## Resumen
t-one-hr es un modelo de reconocimiento automático del habla (ASR) en croata, desarrollado por el usuario iluksic a partir del modelo base t-tech/T-one. Se trata de un Conformer-CTC de 71,7 millones de parámetros optimizado para streaming, que consume audio mono a 8 kHz en fragmentos de 300 ms y está pensado para ejecutarse en CPU convencional. Su problemática principal es ofrecer transcripción en tiempo real de croata formal (parlamento, discursos públicos, texto leído) con una huella computacional mínima.

El modelo deriva de T-one, un Conformer-CTC de 71 millones de parámetros originalmente orientado a voz telefónica en ruso, y se ha ajustado con aproximadamente 3.260 horas de habla en croata. Incluye un modelo de lenguaje KenLM de 4-gramas con 666.125 palabras y búsqueda por haz de anchura 200. Está publicado en formato ONNX y safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 2,3 GB.

Su relevancia radica en cubrir el croata con un modelo ligero y ejecutable en CPU, un idioma con menos recursos que las lenguas mayoritarias. Emite un borrador cada 300 ms mientras se habla y devuelve el texto final al terminar la frase, con salida en minúsculas, sin puntuación y con los números escritos con palabras.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conformer en streaming con salida CTC (16 capas, anchura 384, 8 cabezas) |
| Parametros totales | 71,7 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica en sentido textual; procesa fragmentos de 300 ms (2.400 muestras) con estado recurrente, cierra frase tras 0,6 s de silencio o como máximo 60 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Conformer en streaming con salida CTC, compuesta por 16 capas, anchura de 384 y 8 cabezas de atención. El vocabulario de salida consta de 34 símbolos: 27 letras individuales del croata, las letras `q w x y`, apóstrofo, guion y espacio, más el símbolo blank del CTC. El modelo lee audio mono a 8.000 Hz en fragmentos de 300 ms (2.400 muestras), con un marco de salida de 30 ms, y cierra cada frase tras 0,6 s sin habla o como máximo a los 60 s.

El ajuste se realizó sobre aproximadamente 3.260 horas de habla en croata. Los conjuntos de datos referenciados en la model card incluyen classla/ParlaSpeech-HR, nvidia/Granary-HiFi, facebook/voxpopuli, google/fleurs, TalTechNLP/voxlingua107_wds, espnet/yodas2 y HuggingFaceFW/fineweb-2 (este último presumiblemente para el modelo de lenguaje). Se integra un modelo de lenguaje KenLM de 4-gramas con 666.125 palabras y búsqueda por haz de anchura 200, con pesos alpha 0,6 y beta 0,75 elegidos sobre conjuntos de desarrollo separados. No se especifica información sobre RLHF, DPO ni otras técnicas de alineación.

## Capacidades
- Reconocimiento automático del habla en croata en modo streaming, con fragmentos de 300 ms.
- Emisión de texto provisional cada 300 ms y texto final al terminar la frase, corregido al cerrar el segmento.
- Entrada de audio en directo o desde ficheros, incluido audio telefónico a 8 kHz (simulado en las pruebas).
- Salida en minúsculas sin puntuación, con los números escritos con palabras.
- Ejecución en CPU mediante ONNX Runtime; un hilo procesa en tiempo real entre 8 y 14 veces más rápido.
- Integración con el código original de T-one para la inferencia en streaming.
- No soporta tool calling, generación de código, matemáticas ni capacidades multimodales de otro tipo.

## Casos de uso
- Transcripción de sesiones parlamentarias: el modelo se ha evaluado sobre ParlaSpeech-HR (discurso parlamentario croata) con un WER del 7,71 % en streaming, por lo que es adecuado para actas y archivos de sesiones formales con habla clara.
- Subtitulado en directo de discursos y conferencias: procesa audio en fragmentos de 300 ms con borradores y texto final al cerrar la frase, con baja latencia y ejecución en CPU, lo que facilita puestos de trabajo sin GPU.
- Reconocimiento de voz para atención telefónica: acepta audio a 8 kHz y funciona en CPU, por lo que puede desplegarse en centros de llamadas con habla formal, si bien el canal telefónico solo se probó de forma simulada.
- Archivado y búsqueda de contenido audiovisual: transcribe vídeos educativos y narrativos (evaluado en YouTube con WER del 15,01 %) para generar índices de texto y búsquedas sobre el contenido.
- Integración en aplicaciones de escritorio o servidores modestos: al ejecutarse en ONNX Runtime sobre CPU con un solo hilo a 8-14× tiempo real, permite transcripción en portátiles y servidores sin acelerador gráfico.
- Evaluación de modelos ASR para croata: al venir con una evaluación detallada sobre ParlaSpeech-HR, FLEURS-hr, VoxPopuli-hr y YouTube, sirve como línea base reproducible con el pipeline de streaming real.
- Transcripción de material leído y audiolibros: el autor indica buen rendimiento en texto leído y habla formal, útil para digitalizar audiolibros y documentos narrados.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (evaluación con el pipeline de streaming real, fragmentos de 300 ms, con modelo de lenguaje; texto en minúsculas, sin puntuación y números como palabras):

| Conjunto de datos | WER | CER | WER sin LM | CER sin LM |
|---|---|---|---|---|
| ParlaSpeech-HR (1.000 clips, hablantes no vistos) | 7,71 % | 2,65 % | 10,39 % | 3,02 % |
| FLEURS-hr (test, sin dígitos) | 11,69 % | 3,35 % | 18,83 % | 4,52 % |
| VoxPopuli-hr (test, sin dígitos) | 18,23 % | 6,66 % | No disponible | No disponible |
| YouTube (YODAS2, 52 vídeos no vistos) | 15,01 % | 5,91 % | 23,09 % | 7,23 % |
| YouTube, 22 vídeos con menos del 2 % de texto compartido con entrenamiento | 21,57 % | 8,85 % | No disponible | No disponible |

Detalles de la evaluación declarados por el autor:
- ParlaSpeech-HR: 1.000 clips, 23.871 palabras, 3,05 horas; parlamento croata con hablantes no usados en entrenamiento.
- FLEURS-hr: 763 clips, 14.452 palabras, 2,07 horas; frases enciclopédicas leídas con muchos nombres extranjeros.
- VoxPopuli-hr: 654 clips, 17.143 palabras, 2,09 horas; Parlamento Europeo, con texto de referencia defectuoso.
- YouTube: 523 clips, 11.118 palabras, 1,28 horas; 52 vídeos con subtítulos humanos no usados en entrenamiento.
- Los pesos del LM (alpha 0,6; beta 0,75) se eligieron sobre conjuntos de desarrollo separados.
- Los clips con dígitos en la transcripción se excluyeron porque la forma hablada del número es desconocida.
- Cada clip se normalizó a la misma sonoridad antes de evaluar.

No se han publicado resultados de benchmarks adicionales (comparativas con otros modelos o tareas distintas a ASR) en la información disponible.

## Requisitos de hardware
- Inferencia en CPU: el modelo está pensado para ejecutarse en ONNX Runtime sobre CPU; un solo hilo procesa audio en tiempo real entre 8 y 14 veces más rápido.
- VRAM: no disponible (no se proporcionan cifras de memoria para ejecución en GPU).
- GPU recomendadas: no disponible en la documentación; el tamaño de modelo (71,7 M de parámetros) permite teóricamente ejecutarlo en GPU de consumo, pero el autor no publica recomendaciones.
- Opciones de despliegue: ONNX Runtime sobre CPU mediante el código original de T-one; el repositorio incluye pesos en ONNX y safetensors; no se mencionan soporte específico de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput: fragmentos de 300 ms, marco de salida de 30 ms, cierre de frase tras 0,6 s de silencio; throughput de 8-14× tiempo real por hilo en CPU.

## Comparativa con modelos similares
No se han publicado comparativas con modelos ASR alternativos para croata en la información disponible. El único punto de referencia del propio repositorio es el modelo base t-tech/T-one, orientado originalmente a voz telefónica en ruso, del que hereda arquitectura y tamaño (71 millones de parámetros).

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t-one-hr | 71,7 M | Streaming en fragmentos de 300 ms | WER 7,71 % en ParlaSpeech-HR | Apache 2.0 | ONNX y safetensors en Hugging Face |
| t-tech/T-one | 71 M (según model card) | Conformer-CTC para voz telefónica en ruso | No disponible | No disponible | Hugging Face |
| Alternativas ASR para croata | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Riesgo de errores con significado: el autor advierte de que no debe usarse para textos donde una palabra perdida como "ne" o "nije" cambie el sentido y nadie revise el resultado.
- Subtítulos que no deben cambiar: el borrador emitido cada 300 ms se corrige al cerrar la frase, por lo que no es adecuado para subtítulos en directo que no puedan modificarse.
- Dominios no probados: dictado médico, dialectos marcados, conversación informal y habla infantil no fueron evaluados.
- Formato de salida limitado: no genera puntuación, mayúsculas ni dígitos; los números se escriben como palabras.
- Calidad de evaluación: la referencia de VoxPopuli-hr presenta errores reconocidos; el subconjunto YouTube con bajo solapamiento muestra un WER del 21,57 %, indicando menor robustez en contenido menos parecido al entrenamiento.
- Audio telefónico: el canal de 8 kHz solo se probó de forma simulada, no con tráfico telefónico real.
- Sesgos e idioma: el modelo es solo para croata y no se documentan sesgos demográficos ni análisis por acento.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial; el modelo base t-tech/T-one no indica licencia en la información disponible.
- En producción: no se han verificado los benchmarks de forma independiente (el campo `verified` es falso en el model-index).

## Enlaces
- Hugging Face: https://huggingface.co/iluksic/t-one-hr
- Modelo base t-tech/T-one: https://huggingface.co/t-tech/T-one
- Código original T-one: https://github.com/voicekit-team/T-one
- Conjunto de datos classla/ParlaSpeech-HR: https://huggingface.co/datasets/classla/ParlaSpeech-HR
- Conjunto de datos google/fleurs: https://huggingface.co/datasets/google/fleurs
- Conjunto de datos facebook/voxpopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Conjunto de datos espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
