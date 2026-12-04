# archivartaunik/SmallBE_TTS

## Resumen

SmallBE TTS (identificador interno `tiny-voca-be-multi7`) es un modelo de síntesis de voz (text-to-speech) en bielorruso desarrollado por el usuario de Hugging Face archivartaunik. Se trata de un modelo deliberadamente minúsculo, con solo 4,54 millones de parámetros, construido sobre la arquitectura `tiny-voca` y acoplado a un conversor fonético externo (BelG2P) que transforma texto bielorruso en transcripción IPA antes de la síntesis. Genera audio a 24 kHz y soporta siete voces distintas en un único checkpoint multi-hablante.

Su relevancia radica en la combinación de tamano extremadamente reducido (un fichero ONNX de ~21,4 MB) con velocidad de inferencia en CPU de entre 20 y 80 veces el tiempo real mediante `onnxruntime`, lo que lo hace apto para despliegue en dispositivos de bajos recursos como Raspberry Pi, navegadores o moviles. Cubre una lengua con muy poca cobertura en el ecosistema TTS open source, el bielorruso, y se distribuye con licencia MIT.

No es un modelo de lenguaje: no razona, no genera texto ni soporta tool calling. Es exclusivamente un sintetizador acústico que consume fonemas IPA y produce forma de onda. Esta ficha lo evalua, por tanto, en los terminos propios de un sistema TTS y no de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (sintesis acustica TTS sobre fonemas IPA) |
| Parametros totales | 4,54 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; `max_tokens = 512` (fonemas/simbolos de entrada) y `max_frames = 3000` (frames de audio de salida) |
| Tipos de cuantizacion | no disponible (exportacion ONNX estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | bielorruso (be) |
| Licencia | MIT |
| Formato de pesos | ONNX (`tiny-voca-be-multi7.onnx`, ~21,4 MB) y checkpoint PyTorch (`inference.pt`, ~18,2 MB) |

Otros datos tecnicos: frecuencia de muestreo de 24 000 Hz con `hop = 256`, vocabulario de 106 simbolos IPA y de puntuacion, siete voces (indices 0 a 6) y 45 000 pasos de entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `tiny-voca`, un diseno TTS compacto que opera sobre una secuencia de fonemas en IPA y genera directamente frames acusticos a 24 kHz. La cadena de inferencia real consta de dos etapas: primero un conversor grafema-a-fonema especifico para bielorruso (BelG2P, publicado como Space `archivartaunik/belg2p-demo`) transforma el texto en transcripcion IPA, y despues el modelo ONNX sintetiza el audio a partir de esos fonemas. El repositorio incluye el mapeo `be_ipa_map.py` entre el inventario fonetico de BelG2P y el vocabulario interno de tiny-voca, ademas de una cache de transcripciones (`belg2p_cache.jsonl`).

El entrenamiento se realizo durante 45 000 pasos sobre la union de varios datasets de audio bielorruso publicados por el mismo autor (corpus Zyhamont, Melez Tryvozhnae Schasce, by-bel-korpus-audio-set-1, los conjuntos output3/4/5 y dataset-knihi), lo que explica la presencia de siete voces: cada una corresponde aproximadamente a una fuente del corpus. La model card no detalla el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de alineamiento forzado o post-procesado. No se documenta RLHF ni DPO, algo esperable en un sistema TTS. La innovacion principal es la compresion extrema del modelo (4,54 M de parametros) manteniendo 24 kHz y siete hablantes, con exportacion ONNX que elimina la dependencia de PyTorch en produccion.

## Capacidades

- Sintesis de voz en bielorruso a partir de texto plano, con conversion automatica a IPA via BelG2P.
- Entrada directa de transcripcion IPA (modo `--ipa`), lo que permite inferencia 100 % offline sin Java ni llamadas al Space de BelG2P.
- Siete voces predefinidas seleccionables por indice o nombre: ZYHAMONT, MELEZ, BELKORPUS, VOICE4, VOICE3, VOICE5 y KNIHI.
- Generacion de audio a 24 kHz en formato WAV.
- Inferencia en CPU mediante `onnxruntime` a 20-80x tiempo real.
- Interfaz CLI (`speak_local.py`) e interfaz web local con Gradio (`ui_local.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un sintetizador.
- Capacidad multilingue limitada al bielorruso; no se documenta soporte de otras lenguas.

## Casos de uso

- Lectura de contenido web en bielorruso: integrado en un pipeline que tome articulos o documentos y los convierta a audio con `speak_local.py`, aprovechando la velocidad en CPU para servir audiolibros o versiones habladas de sitios sin infraestructura GPU.
- Accesibilidad para personas con discapacidad visual en entornos bielorrusoparlantes: el modelo puede ejecutarse localmente en un portatil o Raspberry Pi y leer en voz alta texto seleccionado, sin depender de servicios en la nube ni de conexion a internet.
- Asistentes de voz embebidos de bajos recursos: con 21,4 MB de ONNX y ejecucion en CPU, cabe en dispositivos tipo Raspberry Pi o moviles para dar respuestas habladas en aplicaciones de domotica o kioscos.
- Preservacion y divulgacion del bielorruso: generacion de material audio para aprendizaje del idioma, con siete voces distintas que permiten variar el hablante en ejercicios de escucha.
- Prototipado rapido de productos TTS: al ser MIT y de tamano minimo, sirve como base para experimentar con voces, prosodia o integracion en demos antes de migrar a sistemas mayores.
- Generacion de audios para videojuegos o contenido multimedia independiente: sintesis de dialogos de personajes no jugadores en bielorruso con distintas voces, ejecutable en el propio dispositivo del jugador sin coste por peticion.
- Investigacion en TTS de bajos recursos: referencia reproducible para estudiar el equilibrio entre tamano, calidad y velocidad en lenguas con corpus limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una metrica de velocidad: entre 20 y 80 veces el tiempo real en CPU con `onnxruntime`, sin GPU. No se aportan valores de MOS, similitud de hablante, WER de transcripcion ni comparaciones objetivas con otros sistemas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU. El fichero ONNX ocupa ~21,4 MB y el checkpoint PyTorch ~18,2 MB, por lo que la huella de memoria es de decenas de MB.
- GPU recomendadas: innecesarias. Cualquier GPU moderna podria ejecutarlo, pero el diseno apunta a CPU.
- CPU: funciona en procesadores convencionales; la model card cita explicitamente Raspberry Pi y moviles como objetivos.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en hardware integrado, aunque no se aproveche la GPU.
- Opciones de despliegue: `onnxruntime` (via `speak_local.py`), interfaz Gradio local (`ui_local.py`), Space de Hugging Face, y potencialmente exportacion a entornos web/on-device segun `LOCAL_GUIDE.md`.
- Latencia y throughput: 20-80x tiempo real en CPU segun la model card; no se desglosa por hardware concreto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia cualitativa de categoria, se puede situar frente a otros TTS open source, aunque sin cifras verificadas:

| Modelo | Parametros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| SmallBE TTS | 4,54 M | bielorruso | MIT | TTS compacto ONNX, CPU-first |
| Piper (rhasspy) | variable por voz (del orden de millones) | multiples | MIT | TTS ligero on-device |
| Coqui TTS (modelos base) | decenas de millones | multiples | MPL-2.0 / otras | TTS de proposito general |
| VITS multilingue | variable | multiples | MIT en variantes | TTS end-to-end |

La comparacion cuantitativa de calidad (MOS, inteligibilidad) no esta disponible para SmallBE TTS, por lo que cualquier confrontacion numerica con estos sistemas seria especulativa.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (bielorruso); no sintetiza otras lenguas.
- Dependencia de un conversor externo (BelG2P) para texto plano; sin el, hay que aportar IPA manualmente. La ruta offline requiere configurar Java y `jpype1` segun `LOCAL_GUIDE.md`.
- Calidad acustica no documentada: no hay MOS ni evaluaciones subjetivas publicadas, por lo que la naturalidad y prosodia son inciertas.
- Corpus de entrenamiento pequeno y heterogeneo (varios datasets del mismo autor), con riesgo de artefactos, ruido o inconsistencia entre voces.
- Posibles sesgos derivados de las fuentes de audio (hablantes, calidad de grabacion, dominio de los textos); no se documentan analisis de sesgo.
- No es un modelo de lenguaje: no puede razonar, responder preguntas ni ejecutar herramientas; usarlo fuera de la sintesis de voz no tiene sentido.
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia y licencia de los datasets de audio subyacentes antes de explotarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente nulo, sin evidencia de uso en produccion por terceros.
- No se documentan variantes cuantizadas ni soporte en frameworks como vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS de este tipo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/archivartaunik/SmallBE_TTS
- Demo (Space): https://huggingface.co/spaces/archivartaunik/Small_BE_TTS
- Conversor fonetico BelG2P (Space): https://huggingface.co/spaces/archivartaunik/belg2p-demo
- Repositorio de la arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Apoyo al proyecto (Buy Me a Coffee): https://buymeacoffee.com/tuteishygpt
- Datasets citados: https://huggingface.co/datasets/archivartaunik/Jevanhielle_Zyhamont_outChecked, https://huggingface.co/datasets/archivartaunik/Melez_Tryvozhnae_Schasce_testpartChecked, https://huggingface.co/datasets/archivartaunik/by-bel-korpus-audio-set-1Checked, https://huggingface.co/datasets/archivartaunik/output4Checked, https://huggingface.co/datasets/archivartaunik/output3Checked, https://huggingface.co/datasets/archivartaunik/output5Checked, https://huggingface.co/datasets/archivartaunik/dataset-knihiChecked
