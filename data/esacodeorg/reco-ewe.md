# esacodeorg/reco-ewe

## Resumen

reco-ewe es un modelo de reconocimiento automatico del habla (ASR) especializado en ewe (eʋegbe), una lengua tonal hablada en Togo, Ghana y Benin. Lo desarrolla esacode, organizacion centrada en IA para lenguas africanas, y se publica en Hugging Face con licencia CC-BY 4.0. El modelo parte de facebook/w2v-bert-2.0 (unos 600 millones de parametros, licencia MIT) y anade una cabeza CTC afinada sobre la parte ewe del corpus Google WAXAL.

Su relevancia esta en que transcribe tonos y letras propias del ewe (ɖ, ɛ, ɔ, ƒ, ŋ, ʋ), algo que la mayoria de sistemas multilingues genericos no conserva. En la evaluacion del autor sobre 601 frases (3,4 h) de 23 hablantes nunca vistos en entrenamiento, obtiene un WER del 29,2 % y un CER del 8,9 % con decodificacion greedy, frente al 50,3 % de Meta omniASR LLM 1B en el banco de pruebas propio de esacode de 150 frases.

El modelo esta pensado para escenarios de bajos recursos, con una ventana de entrada limitada a locuciones de 0,8 a 30 segundos y salida en texto normalizado (minusculas, sin puntuacion, Unicode NFD). El repositorio ocupa 4,9 GB e incluye tanto los pesos como un modelo de lenguaje KenLM de referencia y los informes de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (w2v-BERT 2.0 con cabeza CTC) |
| Parametros totales | 600 M (modelo base w2v-BERT 2.0); cifra exacta del checkpoint afinado no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como tokens; admite locuciones de 0,8 a 30 s a 16 kHz |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | Ewe (codigo ISO ee) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | Safetensors (library transformers 5.x, torch, soundfile) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura w2v-BERT 2.0 de Facebook como encoder autosupervisado, con 24 capas transformer y unos 600 millones de parametros. Sobre esa base se anade una cabeza de clasificacion CTC y se afinan las 24 capas completas. La entrada debe ser audio mono a 16 kHz; la salida se decodifica de forma greedy sin modelo de lenguaje, que es la configuracion recomendada.

Los datos provienen de la parte ewe de Google WAXAL (licencia CC-BY 4.0). Dado que WAXAL comparte hablantes entre sus particiones, esacode volvio a dividir el corpus por hablante, obteniendo 17.605 frases de entrenamiento (92,8 h), 602 de validacion y 601 de test. El texto se normaliza a minusculas, sin puntuacion, conservando tonos y letras ewe en Unicode NFD. El entrenamiento principal (`complet`) se hizo durante 10 epocas en bf16 con AdamW y tasa de aprendizaje 5e-5. Una segunda etapa (`complet_pseudo`) anadio 15.209 frases sin transcribir (80,9 h) etiquetadas de forma pseudoautomatica por el primer modelo, entrenando 6 epocas mas sobre 173,8 h totales, sin mejora apreciable para ewe.

## Capacidades

- Transcripcion de voz a texto en ewe para locuciones de 0,8 a 30 segundos.
- Preservacion de tonos y caracteres ortograficos especificos del ewe (ɖ, ɛ, ɔ, ƒ, ŋ, ʋ).
- Salida normalizada: minusculas, sin puntuacion, Unicode NFD.
- Decodificacion CTC greedy; se incluye un modelo KenLM de 3-gramos de referencia, aunque el autor indica que no mejora resultados con ewe.
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers 5.x y endpoints compatibles.
- No dispone de tool calling, function calling, capacidades de vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion de audios de supervision o formacion en ewe: el modelo convierte grabaciones cortas (hasta 30 s) en texto con tonos, util para documentar material oral de ONG o escuelas en Togo y Ghana.
- Subtitulacion de videos cortos en ewe: al mantener las letras especiales y tonos, evita la perdida ortografica que ocurre al usar modelos multilingues genericos, aunque habra que segmentar en fragmentos de hasta 30 s.
- Archivado linguistico: transcripcion de encuestas o grabaciones de campo de lectura en ewe para construir corpus etiquetados que alimenten futuros modelos ASR o TTS.
- Busqueda de texto en grabaciones: indexar entrevistas y programas de radio en ewe generando transcripciones que luego se pueden buscar por palabras clave.
- Generacion de datos para traduccion automatica: como front-end de voz para entrenar o alimentar modelos de traduccion entre ewe y frances o ingles.
- Atencion ciudadana por voz en ewe: transcripcion de llamadas o mensajes para posterior clasificacion y respuesta, siempre que la calidad de audio sea buena y el habla no sea espontanea ruidosa.
- Accesibilidad: dictado de notas habladas en ewe para personas con dificultades de escritura, con el modelo ejecutandose localmente si se dispone de hardware suficiente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre WAXAL Ewe, particion de test por hablante disjunta de esacode (601 frases, 3,4 h, 23 hablantes nunca vistos en entrenamiento):

| Modelo | WER | WER ignorando tonos | CER |
|---|---|---|---|
| reco-ewe `complet`, greedy (recomendado) | 29,2 % | 27,6 % | 8,9 % |
| reco-ewe `complet_pseudo`, greedy | 29,3 % | 27,8 % | 9,0 % |
| reco-ewe `complet` + LM 3-gramos | 31,7 % | 30,5 % | 10,1 % |

Adicionalmente, el autor reporta en su propio banco de 150 frases no vistas:

| Modelo | WER |
|---|---|
| esacode reco-ewe | 31,3 % |
| Meta omniASR LLM 1B | 50,3 % |
| Meta omniASR CTC 1B | 63,4 % |

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 600 M de parametros; en fp32 ocupa unos 2,4 GB y en bf16 unos 1,2 GB, mas memoria de activaciones y del encoder de audio (potencialmente varios GB adicionales segun la duracion del audio).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16 en inferencia de audio corto; GPU profesionales (A100, H100) solo tienen sentido para procesamiento por lotes a gran escala.
- Cabe en tarjetas de consumo como RTX 3060, RTX 4060 o superiores; en CPU puede ejecutarse con latencias mas altas, especialmente `transformers` en FP32.
- Opciones de despliegue: `transformers` 5.x como via recomendada en la model card; tambien es viable un endpoint compatible (tags `endpoints_compatible`) o un servicio propio con `torch` y `soundfile`. No se publican pesos GGUF ni soporte oficial de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | WER (banco esacode de 150 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reco-ewe (esacode) | 600 M (base) | ASR CTC para ewe | 31,3 % | CC-BY 4.0 | Hugging Face |
| Meta omniASR LLM 1B | 1 000 M aprox. | ASR multilingue basado en LLM | 50,3 % | No disponible en la informacion proporcionada | Hugging Face / Meta |
| Meta omniASR CTC 1B | 1 000 M aprox. | ASR CTC multilingue | 63,4 % | No disponible en la informacion proporcionada | Hugging Face / Meta |
| reco-fon (esacode) | No disponible | ASR para fon | No disponible | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El modelo esta entrenado sobre habla leida y descripciones orales de imagenes de WAXAL; el habla espontanea o con ruido se transcribira con mayor tasa de error.
- El test solo cubre 23 hablantes, por lo que se deben esperar varios puntos porcentuales de variacion en otras voces.
- La salida esta normalizada (minusculas, sin puntuacion, Unicode NFD); si se necesita puntuacion o mayusculas habra que posprocesar.
- El modelo de lenguaje de 3-gramos incluido no mejora los resultados en ewe; usarlo empeora el WER (31,7 % frente a 29,2 %).
- La licencia CC-BY 4.0 exige atribucion a esacode y a Google WAXAL como origen de los datos; no hay restriccion de uso comercial mas alla de la atribucion, pero conviene revisar los terminos de WAXAL.
- Requiere `transformers` 5.x; versiones anteriores pueden no cargar el subdirectorio `complet/modele`.
- Unico idioma soportado: ewe (ee). No cubre otras lenguas africanas del mismo entorno.
- Los resultados son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esacodeorg/reco-ewe
- Web de esacode: https://esacode.org
- Demo en navegador (sin cuenta): https://lab.esacode.org/essai/
- Perfil de LinkedIn: https://www.linkedin.com/company/esacodeorg
- Perfil de TikTok: https://www.tiktok.com/@esacodeorg
- GitHub: https://github.com/esacodeorg
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset Google WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Otros modelos de esacode: https://huggingface.co/esacodeorg/reco-fon, https://huggingface.co/esacodeorg/reco-peul, https://huggingface.co/esacodeorg/trad-fon
- Contacto: contact@esacode.org
