# Ami1ne/ElChedli

## Resumen

ElChedli es un modelo de texto a voz (text-to-speech) en inglés con acento tunecino, desarrollado desde cero por el usuario Ami1ne. La cadena completa —encoder de texto y predicción de duraciones, decoder de flow matching y vocoder— suma 47 millones de parámetros y produce audio a 24 kHz. Su rasgo más destacable es la eficiencia: funciona más rápido que en tiempo real sobre cuatro núcleos de un procesador de escritorio, sin necesidad de tarjeta gráfica.

La arquitectura sigue el diseño de Matcha-TTS para el pipeline acústico (búsqueda de alineamiento y flow matching) y de Vocos para el vocoder. El modelo parte de un entrenamiento base en inglés con 303 horas de habla leída de 11 locutores (LJSpeech y Hi-Fi TTS) y posteriormente se adapta a 80 minutos de grabaciones de un único hablante con acento tunecino.

Es relevante para desarrolladores que necesitan TTS ligero, ejecutable en CPU y con un acento poco representado en los sistemas comerciales, publicado bajo licencia CC BY 4.0 y con un tamaño de repositorio de 0,2 GB. El contrapunto es su alcance limitado: una sola voz, solo inglés y sin control de emoción ni énfasis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con pipeline Matcha-TTS (encoder de texto + predicion de duraciones, decoder de flow matching) y vocoder Vocos |
| Parametros totales | 47M (cadena completa: 12,8M encoder/duraciones + 20,7M decoder + 13,5M vocoder) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS; no gestiona contexto textual extenso) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes cuantizadas; el modelo esta pensado para ejecucion en CPU en precision nativa) |
| Idiomas soportados | Ingles (con acento tunecino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (el repositorio se distribuye con `requirements.txt` y scripts `say.py` / `tts_model.py`; no se detalla el formato de los ficheros de pesos) |

## Arquitectura y entrenamiento

El pipeline se divide en cuatro bloques. El primero son reglas de texto que convierten números y abreviaturas en palabras y palabras en fonemas mediante CMUdict, NLTK y g2p_en; para palabras fuera de diccionario, g2p_en estima la pronunciación con una pequeña red neuronal. El segundo es un encoder de texto con predicción de duraciones (12,8M parámetros) que decide cuánto dura cada fonema. El tercero es un decoder de flow matching (20,7M) que genera el espectrograma Mel partiendo de ruido. El cuarto es un vocoder Vocos (13,5M) que convierte el espectrograma en audio a 24 kHz.

Los tres componentes entrenables partieron de pesos aleatorios. En una primera fase, encoder, duraciones y decoder aprendieron inglés con 303 horas de habla leída de 11 locutores (LJSpeech y Hi-Fi TTS) durante 325.000 pasos sobre una RTX A4000. En una segunda fase se entrenaron 15.000 pasos adicionales con 80 minutos de grabaciones de un hablante con acento tunecino (dataset `Ami1ne/English-Tunisian-accent`). El vocoder se entrenó de forma separada durante 100.000 pasos con LJSpeech y las mismas grabaciones. No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio a 24 kHz.
- Acento tunecino aprendido mediante ajuste fino sobre grabaciones de un hablante concreto.
- Conversión de números y abreviaturas a palabras antes de la síntesis.
- Conversión grafema-fonema para palabras fuera de diccionario mediante g2p_en.
- Control de calidad y velocidad mediante parámetros de inferencia: `steps` (por defecto 10; menos es más rápido, más es algo más limpio), `pace` (por ejemplo 1,1 equivale a un 10 % más lento) y `seed` (genera una toma distinta).
- Ejecución en CPU sin GPU, más rápida que tiempo real sobre cuatro núcleos de escritorio.
- Diccionario de pronunciación editable (`tts_lexicon.txt`) para corregir nombres poco habituales.
- No dispone de soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Locución de contenido divulgativo en inglés con acento tunecino: el modelo genera audio a 24 kHz en CPU, lo que permite producir narraciones en equipos sin GPU y con un acento poco cubierto por los TTS comerciales.
- Generación de audiolibros o artículos largos por lotes: al funcionar más rápido que en tiempo real con cuatro núcleos, la síntesis puede escalarse en paralelo por CPU en servidores modestos.
- Sistemas de accesibilidad en aplicaciones de escritorio: la inferencia no requiere tarjeta gráfica, de modo que lectores de pantalla o asistentes locales pueden integrarlo sin dependencias de hardware acelerado.
- Avisos y anuncios automáticos en inglés: la conversión de números y abreviaturas a palabras permite leer precios, fechas y cifras directamente desde plantillas de texto.
- Prototipado de interfaces conversacionales con un acento específico: útil para evaluar cómo perciben los usuarios un acento tunecino en inglés antes de invertir en un modelo de mayor tamaño.
- Investigación en TTS de bajo coste: la arquitectura Matcha-TTS + Vocos y las cifras de entrenamiento (325.000 pasos en una RTX A4000) sirven como referencia reproducible para experimentos de ajuste fino a acentos.
- Personalización mediante `tts_lexicon.txt`: permite corregir la pronunciación de nombres propios o marcas añadiendo entradas al diccionario sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje. La model card sí incluye una evaluación de inteligibilidad con Whisper (small.en), midiendo palabras mal reconocidas sobre 26 frases reservadas y 10 frases deliberadamente difíciles (precios, fechas, nombres, un trabalenguas):

| Modelo | Reservadas | Dificiles |
|---|---|---|
| ElChedli | 2,9 % | 0,6 % |
| El hablante real | 9,9 % | no registrado |

El propio autor advierte que Whisper encuentra más difícil el acento real que el del modelo, por lo que el dato solo demuestra claridad en las palabras y no que el modelo hable mejor que una persona.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse más rápido que en tiempo real sobre cuatro núcleos de un procesador de escritorio, sin GPU.
- VRAM estimada: no disponible como requisito obligatorio, ya que la ejecución de referencia es en CPU; el repositorio ocupa 0,2 GB.
- GPU recomendadas: no se documentan requisitos de GPU para inferencia; en entrenamiento el autor empleó una RTX A4000.
- Cabe en GPU de consumo: sí, por el tamaño reducido (47M de parámetros), aunque no se publican cifras concretas de VRAM.
- Opciones de despliegue: scripts propios (`say.py` y módulo `tts_model.TTS` con `tts_audio.write_wav`), instalación vía `pip install -r requirements.txt` y descarga con `hf download Ami1ne/ElChedli`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el pipeline es de TTS y no de generación de texto.
- Latencia y throughput: más rápido que tiempo real sobre cuatro núcleos de CPU; no se publican mediciones de RTF ni de latencia exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ElChedli | 47M | no aplica | Ingles (acento tunecino) | CC BY 4.0 | TTS en CPU, una voz, flow matching + Vocos |
| Matcha-TTS | no disponible en esta informacion | no aplica | Ingles | no disponible | Referencia arquitectonica declarada por el autor |
| Vocos | no disponible en esta informacion | no aplica | no aplica (vocoder) | no disponible | Vocoder usado por ElChedli |
| g2p_en / CMUdict | no disponible | no aplica | Ingles | no disponible | Componentes de grafema-fonema empleados |

No se han identificado en la informacion proporcionada otros modelos TTS comparables con acento tunecino en inglés para una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Una sola voz y solo inglés: no permite cambiar de locutor ni sintetizar otros idiomas.
- Puede apreciarse una textura robótica o áspera en algunas palabras.
- Habla plana: carece de control sobre emoción, énfasis o entonación expresiva.
- Los nombres poco habituales pueden pronunciarse mal; se mitigación añadiéndolos a `tts_lexicon.txt`.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero la conversión grafema-fonema puede producir pronunciaciones incorrectas en palabras fuera de diccionario.
- La voz pertenece a una persona real que dio su consentimiento: no debe usarse para suplantarla y debe indicarse que el audio es sintético al publicarlo.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige acreditar autoría y enlazar la licencia.
- No se documenta formato de pesos, cuantizaciones ni requisitos de VRAM, lo que dificulta su integración en infraestructuras de despliegue estandarizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Ami1ne/ElChedli
- Dataset de acento tunecino: https://huggingface.co/datasets/Ami1ne/English-Tunisian-accent
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- LJSpeech: https://keithito.com/LJ-Speech-Dataset/
- Hi-Fi TTS (OpenSLR 109): https://www.openslr.org/109/
