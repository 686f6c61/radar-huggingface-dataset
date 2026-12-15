# milliwattlabs/leokani-nalu-expressive-tts-8M

## Resumen

Leokani Nalu es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por Milliwatt Labs, con 8,41 millones de parametros y distribuido exclusivamente en formato ONNX. Su rasgo diferencial es que planifica la entonacion, el ritmo y el volumen de cada frase antes de sintetizarla, de modo que las preguntas y las afirmaciones reciben contornos melodicos distintos, algo poco habitual en modelos de este tamano.

El modelo esta disenado para ejecutarse en CPU convencional sin GPU ni conexion de red, con un grafo ONNX unico que recibe identificadores de fonemas, velocidad, una entrada de ruido de estilo de 32 valores y las tres entradas de la regla de exclamacion, y devuelve audio mono a 24 kHz. La voz incluida de serie es Claire, femenina, con acento britanico. El texto se convierte a fonemas mediante Leokani G2P 1.3, el fonemizador propio de Milliwatt Labs, incluido en el repositorio.

Su relevancia radica en la combinacion de tamano minimo (9,6 MB en int8), ejecucion local en CPU y control explicito de la prosodia, lo que lo hace apto para lectura de texto en dispositivos sin aceleracion grafica y para servicios de radio o asistentes con requisitos de latencia por frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz con planificacion de prosodia por frase; grafo ONNX unico (detalles internos no disponibles) |
| Parametros totales | 8.409.031 (8,41 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa el texto frase a frase |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16, computo fp32), int8 (int8 dinamico de onnxruntime con reduce_range) |
| Idiomas soportados | Ingles (en) |
| Licencia | milliwatt-labs-model-license (licencia propia, categoria "other") |
| Formato de pesos | ONNX (no hay pesos PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de capas, mecanismo de atencion o estructura del planificador de prosodia). Lo que si se especifica es la interfaz del grafo: entrada de identificadores de fonemas, parametro de velocidad, ruido de estilo de 32 valores controlado por semilla y tres entradas para la regla de exclamacion; salida de audio mono a 24 kHz. El modelo planifica por separado el timing, el tono y la sonoridad de cada frase antes de sintetizarla, lo que explica la diferenciacion entre preguntas y afirmaciones.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye un conjunto de pruebas de 240 frases fuera de los conjuntos de entrenamiento (60 preguntas si/no, 30 preguntas declarativas, 20 tag questions, 60 wh-questions, 10 preguntas alternativas y 60 afirmaciones), lo que sugiere una evaluacion centrada en la prosodia interrogativa. Tampoco hay informacion sobre el proceso de cuantizacion mas alla de que el fichero int8 paso una regla de precision previa (WER no mas de 0,3 puntos por encima de fp32, al menos 92 % de preguntas si/no terminando en tono alto y como maximo 12 % de afirmaciones terminando en tono alto).

## Capacidades

- Sintesis de voz en ingles a 24 kHz mono con prosodia planificada por frase.
- Diferenciacion melodica entre preguntas (si/no, declarativas, tag, wh-, alternativas) y afirmaciones.
- Control de velocidad entre 0,75 y 1,5 veces la velocidad normal.
- Variacion de estilo mediante ruido de 32 valores seleccionado por semilla (reproducible: misma semilla, mismo texto y misma velocidad producen el mismo audio).
- Conversion de texto a fonemas mediante Leokani G2P 1.3, incluido en el repositorio.
- Regla de exclamacion con tres entradas dedicadas.
- Ejecucion en CPU sin GPU ni red; tambien en WebAssembly mediante ONNX Runtime (con la salvedad de usar fp16 en navegador).
- Paquete JavaScript `leokani` para carga de los mismos ficheros (`load({ model: 'nalu' })`).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y boletines en emisoras: el modelo sintetiza frase a frase y el primer audio de cada frase esta disponible en cuanto se renderiza, lo que permite emitir texto largo en streaming sobre un servidor CPU. Epoch Modulation, grupo de radio por internet, ya lo usa para parte de su programacion hablada.
- Asistentes y aplicaciones con respuestas habladas: al diferenciar preguntas de afirmaciones, las respuestas del asistente suenan naturales sin postprocesado de entonacion, y el modelo cabe en dispositivos sin GPU.
- Anuncios y avisos automatizados: la velocidad ajustable (0,75 a 1,5) y la reproducibilidad por semilla permiten generar avisos consistentes y auditables.
- Lectura de textos largos en local: el modelo procesa frase a frase, de modo que la memoria necesaria no crece con la longitud del documento; con 9,6 MB en int8 es viable en hardware embebido.
- Sintesis en navegador: el fichero fp16 (17,3 MB) reproduce en WebAssembly con una diferencia de log-mel L1 de 8e-6 frente a fp16 nativo, adecuado para aplicaciones web sin backend de voz.
- Generacion de audiolibros o contenido accesible en servidores sin aceleracion: el rendimiento medido de 3,05 palabras por segundo en textos de noticias con WER de 0,33 % en fp32 indica calidad suficiente para lectura larga.
- Pruebas de portabilidad y verificación de implementaciones: `goldens.json` incluye, para 26 frases, los identificadores de fonemas, ajustes de la regla de exclamacion, numero de muestras y RMS de salida, util para validar ports a otros runtimes.

## Benchmarks y rendimiento

Evaluacion sobre 240 frases fuera de entrenamiento, dos semillas por frase (480 clips por fichero). Transcripciones con Whisper large-v3; UTMOSv2 solo calculado para fp32.

| Medida | fp32 | fp16 | int8 (Arm) |
|---|---:|---:|---:|
| WER | 0,33 % | 0,33 % | 0,26 % |
| CER | 0,10 % | 0,10 % | 0,15 % |
| Palabras por segundo | 3,89 | 3,89 | 3,88 |
| Preguntas si/no terminando en tono alto | 96,7 % | 96,7 % | 95,8 % |
| Afirmaciones terminando en tono alto | 4,2 % | 3,3 % | 2,5 % |
| Wh-questions terminando en tono alto | 15,0 % | 15,0 % | 15,8 % |
| Tono mediano | 184,9 Hz | 184,9 Hz | 184,9 Hz |
| UTMOSv2 | 3,38 | no disponible | no disponible |
| Log-mel L1 frente a fp32 | — | 0,007 | 0,455 |

En 20 frases largas de noticias fuera del conjunto de test, el fichero fp32 obtuvo un WER de 0,33 % a 3,05 palabras por segundo. La velocidad se midio el 14 de diciembre de 2026 en un nucleo Arm Cortex-A725 de un NVIDIA DGX Spark (GB10) con ONNX Runtime 1.32.0 y un hilo; la cifra de velocidad queda truncada en la model card. No se calcularon intervalos de confianza; con 120 clips por categoria, un clip equivale a 0,83 puntos porcentuales.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. El fichero fp32 ocupa 34,1 MB en disco, fp16 17,3 MB e int8 9,6 MB; el repositorio completo mide 0,1 GB.
- GPU recomendadas: ninguna necesaria. El modelo esta pensado para CPU; se ha medido en un nucleo Arm Cortex-A725.
- GPU de consumo: irrelevante; el modelo cabe en cualquier dispositivo con CPU moderna, incluidos moviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (nativo y WebAssembly), script de referencia `leokani_nalu_onnx.py` con dependencias `numpy` y `onnxruntime`, y el paquete JavaScript `leokani` (`load({ model: 'nalu' })`). No hay pesos PyTorch, por lo que no aplican vLLM, TGI ni llama.cpp.
- Latencia y throughput: 3,89 palabras por segundo en la configuracion medida (Arm Cortex-A725, un hilo, ONNX Runtime 1.32.0); el primer audio de cada frase esta disponible en cuanto se renderiza la frase.
- Advertencia de despliegue en navegador: el fichero int8 no reproduce fielmente la salida int8 nativa en WebAssembly (log-mel L1 de 0,20 en la mediana y 0,43 en el peor caso de 20 frases); en navegador debe usarse fp16.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, los modelos TTS ligeros orientados a CPU suelen situarse en el rango de decenas de millones de parametros y formatos ONNX, pero no se dispone de cifras verificadas para establecer una comparativa con Leokani Nalu.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Una unica voz disponible (Claire, femenina, acento britanico); la model card anuncia mas voces futuras.
- Licencia propia (milliwatt-labs-model-license): es necesario revisar los terminos antes de cualquier uso comercial; no es una licencia open source estandar.
- El fichero int8 no es fiable en WebAssembly; usar fp16 en navegador.
- No existen pesos PyTorch, lo que limita el reentrenamiento o ajuste fino con herramientas habituales.
- UTMOSv2 de 3,38 sobre 5 en fp32: calidad subjetiva moderada, no comparable con sistemas TTS grandes.
- No se publicaron intervalos de confianza para las metricas; las tasas de entonacion se basan en 120 clips por categoria.
- El 15 % de wh-questions termina en tono alto, lo que puede percibirse como entonacion interrogativa incorrecta en ese tipo de frase.
- Riesgo de alucinacion o errores de pronunciacion en palabras fuera del dominio del fonemizador Leokani G2P 1.3; no se documentan sesgos especificos.
- La model card no detalla la arquitectura interna ni los datos de entrenamiento, lo que dificulta auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/milliwattlabs/leokani-nalu-expressive-tts-8M
- Licencia: https://huggingface.co/milliwattlabs/leokani-nalu-expressive-tts-8M/blob/main/LICENSE-MILLIWATT-LABS.md
- Milliwatt Labs: https://milliwattlabs.com
- Epoch Modulation (caso de uso): https://epochmodulation.com/
