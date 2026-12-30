# abishek-aiml/ada-translate-en-ta-200m

## Resumen

ADA-Translate Paalam (direccion ingles a tamil) es un modelo de traduccion automatica neuronal de 200 millones de parametros desarrollado por abishek-aiml, afinado a partir de IndicTrans2-en-indic-dist-200M de AI4Bharat. Resuelve la traduccion ingles-tamil en entornos sin GPU, con especial enfasis en texto procedente de sistemas de reconocimiento de voz: sin puntuacion, con numeros escritos en palabras y con errores de transcripcion. Forma pareja con el modelo inverso tamil-ingles (ada-translate-ta-en-200m) y con un sistema de voz a texto (ADA-STT Tamil) para construir un pipeline completo de voz a texto traducido.

Su relevancia radica en que alcanza o supera en chrF++ y COMET a modelos mucho mayores como NLLB-200 (600M y 1.3B), MADLAD-400 3B y SeamlessM4T v2 2.3B en las seis pruebas publicadas, y supera a su propio modelo base en 5 de 6 pruebas (nunca peor), todo con 221 MB en int8 y 0,128 segundos por frase en CPU de portatil con 4 hilos. Se distribuye en formato CTranslate2 int8, lo que permite inferencia local sin PyTorch ni transformers, y bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2 dist-200M), exportado a CTranslate2 |
| Parametros totales | 200M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (traduccion por frases; se procesa frase a frase) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | Tamil (ta) y ingles (en); solo direccion en a ta |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), tokenizador sentencepiece (`model.SRC`), vocabularios en JSON |
| Tamano del repositorio | 0,2 GB (221 MB en int8) |
| Libreria | ctranslate2 |
| Pipeline | translation |
| Modelo base | ai4bharat/indictrans2-en-indic-dist-200M |
| Datasets de entrenamiento | ai4bharat/BPCC, abishek-aiml/ada-tamil-translate-bench (evaluacion) |
| Metricas publicadas | chrF++, COMET (Unbabel/wmt22-comet-da) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo seq2seq derivado de IndicTrans2-en-indic-dist-200M (variante destilada de 200M de AI4Bharat), exportado a CTranslate2 en precision int8 para inferencia en CPU. Mantiene el tokenizador sentencepiece del modelo base.

El ajuste fino empleo 233.844 pares de frases tamil-ingles traducidos por humanos, procedentes de la porcion humana del dataset BPCC de AI4Bharat (la model card se interrumpe en ese punto). No se describe en la informacion disponible el uso de RLHF ni DPO. El objetivo del ajuste es mejorar el rendimiento sobre texto con caracteristicas de salida de reconocimiento de voz (falta de puntuacion, numeros representados como palabras, palabras mal transcritas) sin degradar el texto escrito limpio. La evaluacion se ha publicado en el dataset abishek-aiml/ada-tamil-translate-bench, que incluye las frases de prueba y las salidas de cada modelo comparado.

## Capacidades

- Traduccion automatica de ingles a tamil, tanto en texto escrito limpio como en texto con formato de transcripcion de voz.
- Robustez especifica ante caracteristicas de salida de ASR: ausencia de puntuacion, numeros escritos como palabras y errores de transcripcion.
- Integracion con el paquete `ada-translate`, que detecta el alfabeto de entrada (tamil o latino) y enruta cada frase al modelo de direccion correspondiente.
- Encadenamiento con ADA-STT Tamil (abishek-aiml/ada-stt-tamil-244m) para voz a texto traducido.
- Inferencia en CPU sin GPU y sin conexion tras la primera descarga.
- Ejecucion sin PyTorch ni la libreria transformers (`pip install -U ada-translate`).
- No dispone de tool calling, modo razonamiento, vision ni generacion de codigo; es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Traduccion de contenido web o aplicaciones en tiempo real: servir traducciones ingles-tamil en entornos donde no hay GPU, con 0,128 s por frase en CPU de portatil y 221 MB de disco, lo que permite desplegarlo en servidores modestos o incluso en cliente.
- Subtitulado y transcripcion traducida de audio: encadenar ADA-STT Tamil con este modelo para convertir audio hablado en ingles o tamil en subtitulos en tamil, aprovechando el ajuste especifico sobre texto con caracteristicas de ASR (un 52,33 chrF++ frente a 51,47 del modelo base sobre 647 clips reales de FLEURS).
- Atencion al cliente o mensajeria en modo sin conexion: aplicaciones moviles o de campo que traducen mensajes entre ingles y tamil sin enviar datos a la nube, gracias al paquete `ada-translate` y la distribucion en CTranslate2 int8.
- Traduccion de documentacion tecnica y administrativa: procesar lotes de frases en un i7 de portatil (percentil 90 de 0,224 s por frase) para traducir manuales, formularios o comunicaciones oficiales sin infraestructura GPU.
- Integracion en pipelines de accesibilidad: generar traducciones en tiempo real de transcripciones de reuniones o clases impartidas en ingles, tolerando la falta de puntuacion que producen los sistemas ASR.
- Traduccion de comentarios y reseñas de usuarios en apps para el mercado tamil: el modelo iguala o supera a NLLB-200 1.3B y MADLAD-400 3B en chrF++ sobre IN22-Gen e IN22-Conv, con un coste computacional aproximadamente 6,5 y 15 veces menor en parametros.
- Evaluacion comparativa de traductores: el dataset de benchmark publicado permite reproducir las comparativas con intervalos de confianza bootstrap.

## Benchmarks y rendimiento

chrF++ (mayor es mejor) en texto limpio y en copia con estilo de voz, con intervalos de confianza del 95 % por bootstrap pareado (1000 remuestreos):

| Test | Entrada | ADA (200M) | IndicTrans2 200M | NLLB-200 1.3B | NLLB-200 600M | MADLAD-400 3B | SeamlessM4T v2 2.3B |
|---|---|---|---|---|---|---|---|
| FLORES-200 devtest | limpia | 56,69 | 56,65 | 53,13 | 51,35 | 46,83 | 52,54 |
| FLORES-200 devtest | estilo voz | 53,95 | 52,78 | 48,94 | 46,13 | 41,23 | 49,50 |
| IN22-Gen | limpia | 49,93 | 48,88 | 46,77 | 44,97 | 42,74 | 45,65 |
| IN22-Gen | estilo voz | 47,25 | 44,62 | 42,45 | 39,24 | 37,86 | 41,73 |
| IN22-Conv | limpia | 39,56 | 38,59 | 37,01 | 36,20 | 34,44 | 36,85 |
| IN22-Conv | estilo voz | 37,88 | 36,07 | 34,13 | 32,41 | 29,93 | 35,12 |

Diferencias frente al modelo base: +0,04 [-0,22, +0,32] en FLORES limpio (equivalente), +1,17 [+0,83, +1,47] en FLORES estilo voz, +1,05 [+0,75, +1,32] en IN22-Gen limpio, +2,63 [+2,30, +2,93] en IN22-Gen estilo voz, +0,97 [+0,75, +1,21] en IN22-Conv limpio y +1,81 [+1,54, +2,11] en IN22-Conv estilo voz. Segun el autor, el bootstrap pareado indica mejoria sobre los cuatro modelos mayores en las seis pruebas.

COMET (Unbabel/wmt22-comet-da): segun la model card, mejor o igual que IndicTrans2 200M y los cuatro modelos mayores en las seis pruebas. No se incluyen valores numericos de COMET en la informacion disponible.

Voz real: 647 clips de prueba de Google FLEURS en ingles, transcritos con ADA-STT y traducidos; referencia tomada de las traducciones FLORES. Resultado: 52,33 chrF++ para ADA frente a 51,47 de IndicTrans2 200M (diferencia +0,86 [+0,47, +1,24]). Con transcripcion perfecta ambos quedan practicamente iguales (56,97 frente a 56,65). En una comparacion ciega de 50 clips, ADA resulto mejor en 23, igual en 18 y peor en 9.

Rendimiento en inferencia: int8 en CPU, 4 hilos, 200 frases una a una en un Intel i7-13645HX: media 0,128 s, percentil 90 0,224 s, maximo 0,318 s por frase.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 221 MB en int8 y se ejecuta en CPU.
- GPU recomendadas: no necesarias. No se han publicado datos de VRAM ni de rendimiento en GPU para esta variante.
- Cabe en cualquier GPU de consumo, incluso integrada, al no necesitar VRAM dedicada; tambien en portatiles de CPU.
- Opciones de despliegue: CTranslate2 (nativo), el paquete propio `ada-translate`, y el Space de demostracion en navegador `abishek-aiml/ada-playground`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 0,128 s por frase de media en CPU de portatil con 4 hilos (percentil 90: 0,224 s; maximo: 0,318 s). No se ha publicado throughput por lotes ni latencia en GPU.
- La precision int8 del modelo CPU se situa a menos de 0,5 chrF++ de los resultados en GPU en todas las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ FLORES (limpio / voz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-Translate en-ta 200M | 200M | No disponible | 56,69 / 53,95 | MIT | HF, CTranslate2 int8, offline |
| IndicTrans2-en-indic-dist-200M | 200M | No disponible | 56,65 / 52,78 | No disponible en esta informacion | HF (modelo base) |
| NLLB-200 | 600M | No disponible | 51,35 / 46,13 | No disponible en esta informacion | HF |
| NLLB-200 | 1.3B | No disponible | 53,13 / 48,94 | No disponible en esta informacion | HF |
| MADLAD-400 | 3B | No disponible | 46,83 / 41,23 | No disponible en esta informacion | HF |
| SeamlessM4T v2 | 2,3B | No disponible | 52,54 / 49,50 | No disponible en esta informacion | HF |

ADA-Translate gana en las seis pruebas a todos los comparadores pese a ser el mas pequeno, con la ventaja anadida de una licencia MIT explicita y un empaquetado orientado a CPU.

## Limitaciones y advertencias

- Solo traduce ingles a tamil; el sentido inverso requiere el modelo hermano abishek-aiml/ada-translate-ta-en-200m.
- No es un modelo de proposito general: no genera codigo, no soporta tool calling ni agentes y no procesa imagenes ni audio directamente (el audio requiere ADA-STT).
- Riesgo de alucinacion presente en modelos de traduccion neuronal; la model card senala que MADLAD-400 altera hechos en la salida tamil y que COMET lo detecta, sin cuantificar el riesgo concreto de ADA mas alla de las metricas chrF++ y COMET publicadas.
- No se detallan sesgos linguisticos ni evaluaciones por subdominio, estilo o variedad dialectal del tamil.
- No se especifica la longitud maxima de entrada ni si el modelo maneja documentos largos mas alla del procesamiento frase a frase del paquete.
- Las cifras de chrF++ y COMET provienen del propio autor; los valores numericos de COMET no se incluyen en la informacion disponible.
- Licencia MIT favorable para uso comercial, pero conviene verificar las condiciones del modelo base IndicTrans2 (no indicadas en esta informacion).
- La model card se muestra truncada en la seccion de datos de entrenamiento, por lo que la composicion completa del dataset de ajuste no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- Modelo inverso (tamil a ingles): https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo de voz a texto asociado: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Demo en navegador: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Dataset de evaluacion: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
- Dataset de entrenamiento (BPCC): https://huggingface.co/datasets/ai4bharat/BPCC
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
