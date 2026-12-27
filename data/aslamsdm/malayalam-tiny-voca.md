# Aslamsdm/malayalam-tiny-voca

## Resumen

Malayalam Tiny Voca es un modelo de sintesis de voz (text-to-speech) en malayalam desarrollado por Aslamsdm, disenado para funcionar sin conexion y en CPU. Con 4,54 millones de parametros y un unico archivo de pesos de 18 MB, genera audio a 24 kHz con una sola voz sintetica a partir de texto en escritura malayalam y digitos.

El modelo resuelve el problema de disponer de TTS ligero para un idioma de bajos recursos como el malayalam, sin necesidad de GPU ni de servicios en la nube. Su diseno deriva de Tiny Voca: predice la duracion, el tono y la energia de cada sonido y un sintetizador fuente-filtro construye el audio. Las palabras fuera de su lexico de 43.497 entradas se resuelven con eSpeak NG.

Es relevante ahora porque demuestra que un TTS util para un idioma regional puede entrenarse desde cero con un dataset de 18,33 horas en hardware de consumo (GPU de un Apple M4 Pro) y ejecutarse en tiempo real muy por encima de la velocidad de reproduccion, lo que habilita agentes de voz locales y aplicaciones en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de duracion, tono y energia por sonido + sintetizador fuente-filtro (diseno Tiny Voca) |
| Parametros totales | 4,54 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS por enunciado) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, 18 MB) |
| Idiomas soportados | malayalam (ml) |
| Licencia | CC BY-SA 4.0 (pesos y muestras); codigo en GitHub Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Tiny Voca: una red pequena que predice la duracion, el tono y la energia de cada sonido a partir del texto, y un sintetizador fuente-filtro que genera la forma de onda a 24 kHz. La pronunciacion se obtiene de un lexico de 43.497 palabras en malayalam; las palabras ausentes se delegan en eSpeak NG. No se ha publicado informacion sobre el tipo exacto de red (transformer, convolucional, etc.) ni sobre la longitud de contexto.

El entrenamiento se realizo desde cero durante 40.000 pasos en la GPU de un Apple M4 Pro con PyTorch MPS, usando 9.448 clips (18,33 horas) del dataset `Hansda/malayalam-maya2-jahnavi-20h`, que contiene voz sintetica de la voz Jahnavi de Maya 2 Native (Maya Research). El error mel en clips de validacion fue de 0,601 en el paso 25.000 y de 0,591 en el paso 40.000, lo que indica que mas pasos sobre los mismos datos aportan poca mejora. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en malayalam a 24 kHz con una unica voz sintetica.
- Lectura de escritura malayalam y de digitos.
- Resolucion de palabras fuera del lexico (43.497 entradas) mediante eSpeak NG.
- Inferencia sin conexion en CPU, sin necesidad de GPU.
- Ejecucion desde linea de comandos (`speak.sh`) y desde Python (`tiny_voca.infer`).
- Agente de voz experimental para Mac con Apple Silicon que usa esta voz para leer respuestas de un modelo local.
- No soporta lectura de palabras en ingles con caracteres latinos: requiere transcribirlas a escritura malayalam.
- No dispone de control de emocion ni de acentos regionales.

## Casos de uso

- Agente de voz local en Mac con Apple Silicon: el agente de voz experimental del repositorio usa el modelo para leer las respuestas de un modelo de lenguaje local; la latencia de 10 a 42 ms por frase nueva permite conversacion fluida sin nube.
- Lectura de textos en malayalam en dispositivos de bajos recursos: al ocupar 190 MB en memoria tras la carga y funcionar en CPU, es adecuado para Raspberry Pi o moviles con asistencia de voz en malayalam.
- Accesibilidad para personas con discapacidad visual: lectura de parrafos largos (20,8 s de audio en 109 ms) en aplicaciones de lectura de pantalla para hablantes de malayalam.
- Anuncios y avisos automatizados en comercios o transporte: generacion en tiempo real de mensajes con numeros (precios, numeros de linea, horas) gracias al soporte de digitos.
- Generacion de locuciones para contenido educativo o noticiero: sintesis por lotes de guiones en malayalam desde un servidor sin GPU.
- Pruebas de calidad de sistemas ASR para malayalam: el propio autor uso el reconocedor Bodhan sobre el audio generado para comprobar la inteligibilidad, lo que permite pruebas de bucle cerrado sin grabaciones humanas.
- Prototipado de interfaces conversacionales en malayalam en entornos sin conectividad: al no requerir red ni GPU, se puede embarcar en dispositivos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, etc.) en la informacion disponible. El autor indica que no hizo una prueba de escucha formal (MOS). Se aportan estas medidas internas:

| Medida | Resultado |
|---|---|
| Error mel en validacion (paso 25.000) | 0,601 |
| Error mel en validacion (paso 40.000) | 0,591 |
| Velocidad (Apple M4 Pro, 1 nucleo CPU, texto repetido) | 0,8 s en 5 ms; 3,3 s en 18 ms; 20,8 s en 109 ms (140-190 veces tiempo real) |
| Latencia por frase nueva en el agente de voz | 10-42 ms; primera frase aproximadamente 0,2 s |
| Prueba informal con reconocedor Bodhan (parrafo de 59 palabras no visto) | 1 palabra errónea, 0,2 % de errores de letra |
| Memoria del proceso | 190 MB tras carga; 380 MB tras uso (155 MB son PyTorch y librerias) |

## Requisitos de hardware

- Inferencia por CPU: el modelo esta disenado para ejecutarse sin GPU; en un Apple M4 Pro con un nucleo de CPU alcanza 140-190 veces el tiempo real.
- VRAM: no aplica fisicamente si se ejecuta en CPU; no se ha publicado requisito de VRAM para GPU.
- GPU recomendadas: no disponible; el entrenamiento se hizo en MPS de un Apple M4 Pro, pero no se especifica hardware minimo ni optimo para inferencia en GPU.
- Memoria RAM: aproximadamente 190 MB tras la carga y 380 MB tras uso, de los cuales 155 MB corresponden a PyTorch y librerias.
- Opciones de despliegue: scripts `setup.sh` y `speak.sh` del repositorio, biblioteca `tiny_voca.infer` en Python y agente de voz experimental para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Sistemas soportados: macOS (instala eSpeak NG con Homebrew); Linux no probado por el autor (requiere `sudo apt install espeak-ng`); Windows no soportado.
- Latencia estimada: primera frase aproximadamente 0,2 s; frases nuevas 10-42 ms; audio de 20,8 s en 109 ms con cache de pronunciacion.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia que aparece es Tiny Voca (diseno del que deriva), del que no se indican parametros, contexto ni licencia.

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| Malayalam Tiny Voca | 4,54 M | TTS malayalam, 24 kHz, 1 voz | CC BY-SA 4.0 (pesos) | Hugging Face + GitHub |
| Tiny Voca (base) | no disponible | no disponible | no disponible | GitHub |
| tiny-voca-nl | no disponible | no disponible | no disponible | GitHub |
| Modelos TTS en malayalam de otros autores | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola voz (Jahnavi, sintetica) y sin control de emocion ni de acentos regionales.
- No lee palabras en ingles con caracteres latinos: detiene la ejecucion con error; hay que transcribirlas a escritura malayalam.
- Puede pronunciar incorrectamente nombres propios y palabras raras.
- El volumen de salida es bajo.
- La evaluacion de calidad es informal (un oyente y una prueba con un ASR sobre un parrafo); no hay MOS ni benchmarks publicos.
- Licencia CC BY-SA 4.0 en pesos y muestras, heredada del dataset de entrenamiento: impone atribucion y compartir igual, lo que condiciona el uso comercial y la redistribucion.
- Componentes externos con licencias propias (eSpeak NG, Bodhan, Gemma) pueden anadir restricciones; revisar el archivo NOTICE antes de uso comercial.
- La voz es sintetica: debe informarse a los oyentes y no usarse para suplantar personas ni enganar.
- Soporte de plataformas limitado: scripts solo para macOS; Linux no probado; Windows no soportado.
- No se indica tipo de red ni datos adicionales de composicion del dataset; el entrenamiento se hizo con datos sinteticos.

## Enlaces

- Hugging Face: https://huggingface.co/Aslamsdm/malayalam-tiny-voca
- Repositorio en GitHub: https://github.com/AslamSDM/malayalam-tiny-voca
- Instrucciones de instalacion: https://github.com/AslamSDM/malayalam-tiny-voca#setup
- Archivo NOTICE (licencias): https://github.com/AslamSDM/malayalam-tiny-voca/blob/main/NOTICE
- Dataset de entrenamiento: https://huggingface.co/datasets/Hansda/malayalam-maya2-jahnavi-20h
- Tiny Voca (base): https://github.com/n4ze3m/tiny-voca
- tiny-voca-nl: https://github.com/tetsuo/tiny-voca-nl
- multilingual-browser-tts: https://github.com/DarvinX/multilingual-browser-tts
- Muesli: https://github.com/Muesli-HQ/muesli
- Muestras de audio: https://huggingface.co/Aslamsdm/malayalam-tiny-voca/resolve/main/samples/plain.wav, https://huggingface.co/Aslamsdm/malayalam-tiny-voca/resolve/main/samples/numbers.wav, https://huggingface.co/Aslamsdm/malayalam-tiny-voca/resolve/main/samples/english_loanwords.wav, https://huggingface.co/Aslamsdm/malayalam-tiny-voca/resolve/main/samples/hard_sounds.wav, https://huggingface.co/Aslamsdm/malayalam-tiny-voca/resolve/main/samples/long_paragraph.wav
