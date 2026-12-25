# abishek-aiml/ada-translate-en-ta-200m

## Resumen

ADA-Translate Paalam (inglés a tamil) es un modelo de traducción automática neuronal de 200 millones de parámetros, desarrollado por abishek-aiml, que traduce texto en inglés a tamil. Está construido sobre IndicTrans2 EN-INDIC-dist-200M de AI4Bharat mediante ajuste fino, y su objetivo principal es procesar texto procedente de sistemas de reconocimiento automático del habla (ASR): sin puntuación, con números escritos en letras y errores de transcripción. El modelo se distribuye en formato CTranslate2 con cuantización int8, pensado para ejecutarse únicamente en CPU sin necesidad de GPU ni acceso a internet tras la descarga inicial.

Forma parte del conjunto "Paalam" (puente en tamil), que incluye dos modelos —uno por dirección de traducción— empaquetados tras la librería `ada-translate`. El modelo complementario ta-en está publicado en `abishek-aiml/ada-translate-ta-en-200m` y la pieza de reconocimiento de voz asociada es ADA-STT Tamil. Se publicó en diciembre de 2026 y cuenta con 37 descargas en Hugging Face.

Su relevancia radica en una comparativa publicada por el autor en la que el modelo, pese a sus 200M de parámetros, supera o iguala a modelos mucho mayores (NLLB-200 600M y 1.3B, MADLAD-400 3B, SeamlessM4T v2 2.3B) en seis pruebas de traducción, tanto sobre texto limpio como sobre imitaciones de salida de ASR, además de mejorar a su modelo base IndicTrans2 200M en cinco de las seis pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (basado en IndicTrans2 EN-INDIC-dist-200M, ajustado fino) |
| Parametros totales | 200M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | inglés (en) a tamil (ta) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`) con `config.json`, `source_vocabulary.json`, `target_vocabulary.json` y SentencePiece `model.SRC` |

## Arquitectura y entrenamiento

El modelo parte de IndicTrans2 EN-INDIC-dist-200M, un transformer encoder-decoder de 200 millones de parámetros destinado a traducción inglés-indic, y ha sido ajustado fino para la dirección inglés a tamil con foco en input procedente de ASR. El repositorio se entrega ya convertido al formato CTranslate2 y cuantizado a int8, lo que permite inferencia en CPU sin dependencia de PyTorch ni de la librería `transformers`. El tamaño total del repositorio es de aproximadamente 0,2 GB y el fichero `ada_release.json` incluye los hashes SHA-256 de cada fichero.

Para el entrenamiento se utilizaron 233.844 pares de frases tamil-inglés traducidas por traductores humanos, extraídos de la porción humana de AI4Bharat BPCC (subconjuntos Daily, MASSIVE, seed sets e ILCI), con tareas de limpieza que incluyen comprobación de proporción de longitud, verificación de escritura (script) y deduplicación, además de controles cruzados frente a los conjuntos de evaluación. La model card documenta la evaluación con chrF++ con intervalos de confianza al 95 % por bootstrap pareado (1000 remuestreos) y con la métrica COMET. No se documenta el uso de RLHF ni DPO.

La innovación destacable no es arquitectónica sino procedimental: el ajuste se orienta específicamente a las particularidades del texto transcrito por ASR (ausencia de puntuación, números en letras, palabras mal reconocidas). En pruebas con discurso real (clips de Google FLEURS transcritos por ADA-STT y traducidos), el modelo obtiene 52,33 chrF++ frente a 51,47 del IndicTrans2 200M base; cuando se usa la transcripción perfecta, ambos modelos están a la par (56,97 frente a 56,65), lo que confirma que la ganancia se concentra precisamente en la robustez frente a errores de ASR.

## Capacidades

- Traducción de texto inglés a tamil en un solo sentido (el sentido inverso corresponde a otro repositorio del mismo paquete).
- Procesamiento robusto de texto sin puntuación y con números escritos en palabras, típico de salida de sistemas ASR.
- Funcionamiento sobre texto escrito convencional, con calidad equivalente o superior al modelo base.
- Inferencia en CPU sin GPU, con un rendimiento de 0,128 s por frase en 4 hilos (cuantización int8, CTranslate2) y 221 MB de peso en memoria.
- Ejecución completamente offline tras la primera descarga.
- Integración con la librería `ada-translate`, que detecta automáticamente la dirección según la escritura de entrada (script tamil o latino).
- Combinación con ADA-STT Tamil para el flujo extremo a extremo voz a texto traducido.
- No dispone de generación general, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es un modelo especializado exclusivamente en traducción.

## Casos de uso

- Traducción de transcripciones de voz en la administración pública: el modelo traduce texto de ASR inglés a tamil sin requerir puntuación ni números en formato convencional, y puede ejecutarse localmente en un portátil estándar sin conexión.
- Subtitulado automático en vídeo: combinando ADA-STT Tamil con este modelo se obtiene un pipeline completo de voz en inglés a subtítulos en tamil, ejecutable en CPU.
- Atención al cliente en centros de contacto: transcripción de llamadas en inglés y traducción automática al tamil, con la robustez frente a errores de transcripción que necesita la producción real.
- Fines educativos y traducción de materiales en entornos con hardware limitado: el modelo funciona en un i7-13645HX (4 hilos) con 221 MB en memoria, lo que lo hace apto para aulas u oficinas sin GPU.
- Traducción de transcripciones médicas o de servicios públicos: la combinación con reconocimiento de voz permite trasladar dictados en inglés a tamil sin puntuación previa, escenario donde el ajuste específico ofrece ventaja medida.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido (0,2 GB) y la dependencia exclusivamente de CTranslate2 sin PyTorch permiten despliegues ligeros y offline.
- Evaluación comparativa en pipelines de investigación: el dataset de benchmarks (`abishek-aiml/ada-tamil-translate-bench`) y el modelo permiten reproducir la comparativa frente a NLLB, MADLAD y SeamlessM4T.

## Benchmarks y rendimiento

En la model card se publican resultados de chrF++ (mayor es mejor) con intervalos de confianza al 95 % por bootstrap pareado (1000 remuestreos) frente al modelo base IndicTrans2 200M:

| Prueba | Entrada | ADA | IndicTrans2 200M | Diferencia |
|---|---|---|---|---|
| FLORES-200 devtest | limpia | 56,69 | 56,65 | +0,04 [-0,22, +0,32] |
| FLORES-200 devtest | estilo ASR | 53,95 | 52,78 | +1,17 [+0,83, +1,47] |
| IN22-Gen | limpia | 49,93 | 48,88 | +1,05 [+0,75, +1,32] |
| IN22-Gen | estilo ASR | 47,25 | 44,62 | +2,63 [+2,30, +2,93] |
| IN22-Conv | limpia | 39,56 | 38,59 | +0,97 [+0,75, +1,21] |
| IN22-Conv | estilo ASR | 37,88 | 36,07 | +1,81 [+1,54, +2,11] |

Comparativa frente a modelos mayores, también en chrF++:

| Prueba | Entrada | ADA (200M) | NLLB-200 (1.3B) | NLLB-200 (600M) | MADLAD-400 (3B) | SeamlessM4T v2 (2.3B) |
|---|---|---|---|---|---|---|
| FLORES devtest | limpia | 56,69 | 53,13 | 51,35 | 46,83 | 52,54 |
| FLORES devtest | estilo ASR | 53,95 | 48,94 | 46,13 | 41,23 | 49,50 |
| IN22-Gen | limpia | 49,93 | 46,77 | 44,97 | 42,74 | 45,65 |
| IN22-Gen | estilo ASR | 47,25 | 42,45 | 39,24 | 37,86 | 41,73 |
| IN22-Conv | limpia | 39,56 | 37,01 | 36,20 | 34,44 | 36,85 |
| IN22-Conv | estilo ASR | 37,88 | 34,13 | 32,41 | 29,93 | 35,12 |

Según el autor, el bootstrap pareado (1000 remuestreos) indica superioridad sobre los cuatro modelos mayores en las seis pruebas. Con la métrica COMET (Unbabel/wmt22-comet-da), el modelo iguala o supera a IndicTrans2 200M y a los cuatro modelos mayores en las seis pruebas.

En discurso real (647 clips de Google FLEURS en inglés, transcritos por ADA-STT y traducidos), el resultado fue 52,33 chrF++ frente a 51,47 del IndicTrans2 200M (+0,86 [+0,47, +1,24]). En una comprobación ciega lado a lado de 50 clips en ambas direcciones, el modelo fue mejor en 23 casos, igual en 18 y peor en 9.

Los resultados de evaluación se obtuvieron en GPU; según el autor, el modelo int8 en CPU queda a menos de 0,5 chrF++ de esos números en todas las pruebas. No se han publicado resultados de benchmarks adicionales más allá de los recogidos aquí.

## Requisitos de hardware

- VRAM estimada: ninguna requerida; el modelo está pensado para CPU. En memoria ocupa aproximadamente 221 MB con cuantización int8.
- GPU recomendadas: no aplica; el autor indica que el modelo funciona en CPU sin GPU. No se documentan GPU recomedadas.
- Cabe en cualquier portátil consumer: latencia medida de 0,128 s por frase de media (percentil 90: 0,224 s; máxima: 0,318 s) en un Intel i7-13645HX con 4 hilos, una frase cada vez.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio) y la librería `ada-translate` (`pip install -U ada-translate`). No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Requisitos de instalación: no necesita PyTorch ni `transformers`; no necesita internet tras la primera descarga.
- Flujo de voz a traducción: requiere además `ada-speech` con el modelo ADA-STT Tamil (`abishek-aiml/ada-stt-tamil-244m`).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Resultado chrF++ FLORES (limpia / ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ADA-Translate Paalam EN-TA | 200M | en→ta | no disponible | 56,69 / 53,95 | MIT | Hugging Face, CTranslate2 |
| IndicTrans2 EN-INDIC-dist-200M | 200M | en→indic (incluye ta) | no disponible | 56,65 / 52,78 | no disponible en la información proporcionada | Hugging Face (modelo base) |
| NLLB-200 | 600M | multilingüe | no disponible | 51,35 / 46,13 | no disponible en la información proporcionada | Hugging Face |
| NLLB-200 | 1.3B | multilingüe | no disponible | 53,13 / 48,94 | no disponible en la información proporcionada | Hugging Face |
| MADLAD-400 | 3B | multilingüe | no disponible | 46,83 / 41,23 | no disponible en la información proporcionada | Hugging Face |
| SeamlessM4T v2 | 2.3B | multimodal (voz y texto) | no disponible | 52,54 / 49,50 | no disponible en la información proporcionada | Hugging Face |

Diferencias clave según los datos de la model card: el modelo de ADA supera en chrF++ a los cuatro modelos de mayor tamaño en las seis pruebas evaluadas y, en COMET, iguala o supera a todos ellos. En discurso real, ADA se sitúa en 52,33 frente a 51,47 de IndicTrans2 200M. Su licencia MIT permite uso comercial sin restricciones adicionales documentadas.

## Limitaciones y advertencias

- Solo soporta la dirección inglés a tamil; la dirección inversa requiere el modelo `abishek-aiml/ada-translate-ta-en-200m`.
- La longitud de contexto del modelo no está documentada en la información proporcionada.
- Los benchmarks publicados proceden del propio autor del modelo, con un conjunto de evaluación propio (`ada-tamil-translate-bench`) además de FLORES e IN22; conviene considerar la independencia limitada de esa evaluación.
- Riesgo habitual de alucinación en traducción neuronal: la model card cita el caso de MADLAD-400, cuyas salidas en tamil "a menudo conservan la forma de la frase pero cambian hechos" (día de la semana, país), riesgo que conviene tener presente también en cualquier modelo de traducción.
- En la prueba con transcripción perfecta, la diferencia frente a IndicTrans2 200M desaparece (56,97 frente a 56,65), por lo que la ventaja se concentra en entradas ruidosas de ASR.
- No se documentan sesgos específicos ni límites de longitud de entrada, pero el modelo no está diseñado para traducción bidireccional ni para tareas fuera de la traducción textual.
- Uso comercial permitido por la licencia MIT del repositorio del modelo; no obstante, la licencia y condiciones del modelo base IndicTrans2 deben verificarse de forma independiente, y no se recogen en la información proporcionada.
- El modelo es de cuantización int8 únicamente en el repositorio; no se documentan otras precisiones de despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- Modelo complementario tamil a inglés: https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo ADA-STT Tamil: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
- Dataset de entrenamiento: ai4bharat/BPCC (referenciado en la model card; sin URL explícita en la información proporcionada)
- Modelo base: ai4bharat/indictrans2-en-indic-dist-200M (referenciado en la model card; sin URL explícita en la información proporcionada)
