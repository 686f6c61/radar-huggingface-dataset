# aangelakis/stoma-fastspeech2-M2

## Resumen

STOMA voice M2 es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por el autor de Hugging Face `aangelakis` en el marco del corpus STOMA. Se trata de una voz masculina construida con una arquitectura acustica FastSpeech2 y un vocoder HiFi-GAN, entrenada sobre grabaciones de estudio del corpus STOMA. El modelo es un ajuste fino (finetune) de la voz base `aangelakis/stoma-fastspeech2-M`, partiendo de 1.301 clips y 1 hora, 26 minutos y 43 segundos de habla leida.

El modelo resuelve la sintesis de voz en griego moderno, un idioma con relativamente pocos recursos TTS abiertos en comparacion con el ingles u otras lenguas mayoritarias. Su relevancia radica en que forma parte de un conjunto coordinado de seis voces (tres femeninas y tres masculinas) liberadas bajo licencia CC BY 4.0, lo que facilita su uso tanto en investigacion como en productos comerciales con atribucion.

La entrada del modelo son fonemas griegos de espeak-ng con marcas de acento, y la salida es audio mono a 22.050 Hz. El repositorio ocupa 0,2 GB y la libreria de referencia es ESPnet. No es un modelo de lenguaje: es un sistema TTS puramente acustico, por lo que no dispone de parametros en el sentido de un LLM ni de ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio ESPnet, 0,2 GB) |
| Frecuencia de muestreo de salida | 22.050 Hz mono |
| Entrada | fonemas griegos de espeak-ng con marcas de acento |
| Datos de entrenamiento | 1.301 clips, 1:26:43 de habla leida |
| Modelo base | aangelakis/stoma-fastspeech2-M (finetune) |
| F0 medio de la voz | 109,33 Hz |

## Arquitectura y entrenamiento

El modelo combina un sintetizador acustico FastSpeech2 con un vocoder HiFi-GAN. FastSpeech2 es una arquitectura no autorregresiva que predice duraciones, tono y energia a partir de la secuencia de fonemas, lo que permite una sintesis rapida y estable. En este caso, las duraciones se obtienen de un modelo profesor Tacotron2, y el modelo se ha ajustado finamente a partir de la voz masculina base M, que a su vez fue entrenada desde cero con 4.674 clips y 8 horas y 53 minutos de audio.

El ajuste fino de M2 se realizo sobre 1.301 clips (1:26:43) del hablante masculino secundario, con un F0 medio de 109,33 Hz, mas grave que la voz M base (118,73 Hz). El vocoder HiFi-GAN se entreno sobre el hablante principal masculino. No se dispone de informacion sobre el numero exacto de tokens, composicion del dataset mas alla del corpus STOMA, ni sobre el uso de RLHF o DPO, que no aplican a un modelo TTS de este tipo. La innovacion tecnica destacable es el uso de duraciones destiladas de un profesor Tacotron2 dentro de un pipeline FastSpeech2 no autorregresivo.

## Capacidades

- Sintesis de voz a partir de texto en griego moderno, con salida mono a 22.050 Hz.
- Conversion de texto a fonemas mediante espeak-ng con marcas de acento para el griego.
- Generacion de habla leida con prosodia derivada de duraciones, tono y energia predichos.
- Voz masculina con F0 medio de 109,33 Hz, diferenciada de las otras cinco voces del conjunto STOMA.
- Integracion con la libreria ESPnet mediante `Text2Speech.from_pretrained`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al griego moderno; palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse mal.

## Casos de uso

- Audiolibros y contenido editorial en griego: el modelo puede narrar texto leido con una voz masculina consistente, adecuada para prosa y articulos gracias a su entrenamiento sobre habla leida.
- Accesibilidad web y lectura de pantalla: integrado en un pipeline que convierta texto de una pagina a fonemas espeak-ng y luego a audio, permite ofrecer lectura en voz alta en griego para usuarios con discapacidad visual.
- Asistentes de voz y contestadores automaticos en griego: la voz M2 puede generar mensajes de bienvenida y respuestas pregrabadas dinamicas, aunque su registro leido limita la expresividad conversacional.
- Locuciones para videos y presentaciones: generacion de narracion para tutoriales, cursos online o material divulgativo en griego sin necesidad de grabar a un hablante.
- Prototipado de productos de voz: al ser un modelo ligero (0,2 GB) y con licencia CC BY 4.0, sirve para validar interfaces de voz en griego antes de invertir en voces comerciales.
- Investigacion en TTS y evaluacion de corpus: util como linea base reproducible para comparar tecnicas de sintesis en griego dentro del ecosistema ESPnet, junto con las otras cinco voces STOMA.
- Generacion de material de aprendizaje de griego: sintesis de frases y vocabulario con pronunciacion controlada por fonemas, util en aplicaciones educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,2 GB, por lo que el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (0,2 GB); no se detallan modelos concretos.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`) con `parallel_wavegan`, `phonemizer` y espeak-ng. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Datos de entrenamiento | F0 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| STOMA M2 (este) | FastSpeech2 + HiFi-GAN | Griego | 1.301 clips, 1:26:43 | 109,33 Hz | CC BY 4.0 | Hugging Face |
| STOMA M | FastSpeech2 + HiFi-GAN | Griego | 4.674 clips, 8:53:37 | 118,73 Hz | CC BY 4.0 | Hugging Face |
| STOMA M1 | FastSpeech2 + HiFi-GAN | Griego | 1.301 clips, 1:47:06 | 128,30 Hz | CC BY 4.0 | Hugging Face |
| STOMA F2 | FastSpeech2 + HiFi-GAN | Griego | 1.301 clips, 1:27:38 | 187,29 Hz | CC BY 4.0 | Hugging Face |

Las alternativas comparables mas directas son las otras voces del conjunto STOMA, que comparten arquitectura, licencia y pipeline de inferencia. No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo frente a otros sistemas TTS en griego.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse de forma incorrecta.
- Entrenado sobre habla leida, por lo que no es adecuado para un registro conversacional ni para una expresividad emocional alta.
- La voz pertenece a un hablante real; no debe usarse para suplantar a nadie ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: al ser un modelo TTS, puede generar pronunciaciones erroneas o prosodia poco natural en entradas fuera de dominio, aunque no produce contenido factual inventado como un LLM.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un unico hablante, la diversidad de acentos y estilos es limitada.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar el corpus STOMA segun el BibTeX de la model card.
- Caveat para produccion: la inferencia requiere espeak-ng instalado y, en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`; ademas, el codigo de ejemplo parchea `scipy.signal.kaiser` por compatibilidad con `parallel_wavegan`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Modelo base M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Referencia del corpus: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicacion)
