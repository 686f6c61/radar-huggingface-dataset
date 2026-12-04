# GhaythMahadin/VoiceTut-TTS-GGUF

## Resumen

VoiceTut-TTS-GGUF es un paquete de pesos en formato GGUF del modelo de sintesis de voz VoiceTut-TTS, un ajuste fino de OmniVoice entrenado sobre aproximadamente 380 horas de habla de podcast en arabe egipcio. Lo desarrolla GhaythMahadin a partir del modelo base de mohammedaly22, y su proposito es ofrecer inferencia de TTS sin Python mediante el runtime audio.cpp, manteniendo las capacidades de clonacion de voz zero-shot y de cambio de idioma a mitad de frase entre arabe y ingles.

El modelo resuelve un problema concreto: ejecutar un TTS especializado en arabe egipcio con code-switching en entornos donde no se quiere desplegar la pila de PyTorch. Al conservar exactamente la misma arquitectura que OmniVoice, aprovecha todas las rutas ya implementadas en audio.cpp para esa familia (clonacion, diseno de voz, streaming, troceado de texto largo y servidor). El paquete incluye el generador, el tokenizador de audio de OmniVoice, los ficheros de tokenizacion y configuracion, y la especificacion de modelo de audio.cpp en un unico fichero autocontenido.

La relevancia actual esta en el rendimiento: segun la model card, en una GTX 1660 Ti Laptop de 6 GB la variante Q8_0 con compilacion MMQ alcanza un RTF de 1,32, lo que supone 6,6 veces mas rapido que el paquete PyTorch por defecto y 1,5 veces mas rapido que el mejor ajuste de PyTorch (fp32), con un consumo de VRAM de unos 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (familia `omnivoice` en audio.cpp); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | arabe (ar), arabe egipcio (arz), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros autocontenidos con generador, tokenizador de audio, tokenizador de texto, config y spec de audio.cpp) |

## Arquitectura y entrenamiento

VoiceTut-TTS es un ajuste fino de OmniVoice entrenado sobre aproximadamente 380 horas de habla de podcast en arabe egipcio. Mantiene exactamente la misma arquitectura que el modelo base OmniVoice, lo que permite que audio.cpp lo ejecute a traves de la familia `omnivoice` sin modificaciones en el runtime. El paquete GGUF conserva el tokenizador de audio de OmniVoice sin cambios respecto al modelo base.

El proceso de generacion es de tipo difusion: la interfaz expone `--num-inference-steps` (32 por defecto) y `--guidance-scale` (2,0 por defecto), parametros que intercambian velocidad por calidad. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de las horas de podcast, ni si se aplicaron etapas de RLHF o DPO. La innovacion tecnica destacable es la portabilidad del modelo a un runtime C++ sin Python, con soporte de clonacion de voz zero-shot, diseno de voz, streaming y troceado de texto largo.

## Capacidades

- Sintesis de voz en arabe egipcio natural, con identificador de idioma `arz` obligatorio para obtener el comportamiento entrenado.
- Code-switching intra-frase entre arabe e ingles (por ejemplo, insertar terminos como "meeting" dentro de una frase en arabe).
- Clonacion de voz zero-shot a partir de una referencia de audio y su transcripcion (`--voice-ref` y `--reference-text`).
- Diseno de voz y rutas de voz predefinidas de la familia OmniVoice.
- Streaming de audio con eventos por trozo (`--mode streaming --out-dir`).
- Troceado de texto largo mediante `--text-chunk-size` (por ejemplo, 160) para sintetizar parrafos extensos.
- Servidor compatible con peticiones HTTP al endpoint `/v1/audio/speech`, con seleccion de voz por nombre.
- 17 voces de referencia integradas: Abdelrahman, Abdullah, Ahmed, Aly, Asmaa, Esraa, Essam, Hanan, Hossam, Kamal, Mohamed, Omar, Omnia, Sarah, Sayed, Yasmin y Zaki.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Atencion al cliente en arabe egipcio: el modelo genera respuestas habladas naturales en dialecto egipcio y puede alternar al ingles cuando el cliente introduce terminos tecnicos, gracias al code-switching entrenado.
- Audiolibros y narracion de contenido largo: el troceado de texto (`--text-chunk-size 160`) y el modo streaming permiten procesar parrafos extensos por partes, manteniendo la coherencia de la voz clonada.
- Clonacion de voz para locuciones corporativas: con una muestra de audio y su transcripcion se obtiene una voz consistente para generar anuncios o avisos sin reentrenamiento.
- Integracion en pipelines sin Python: al ejecutarse sobre audio.cpp, encaja en servicios C++ o contenedores minimos donde desplegar PyTorch resulta costoso en imagen y dependencias.
- Servicio TTS en produccion con API HTTP: el servidor de audio.cpp expone `/v1/audio/speech` con seleccion de voz por nombre, lo que facilita conectarlo a un frontend o a un sistema de telefonia.
- Generacion de voces para prototipos de asistentes bilingues arabe-ingles: las 17 voces integradas permiten probar distintos perfiles sin grabar nuevos locutores.
- Preproduccion de doblaje o podcast: la velocidad superior a tiempo real en GPUs modestas (RTF 1,32 en GTX 1660 Ti con Q8_0 y build MMQ) permite iterar rapidamente sobre guiones.

## Benchmarks y rendimiento

La model card publica una comparativa de velocidad entre el paquete PyTorch `voicetut-tts` y audio.cpp, con el mismo modelo, la misma GPU (GTX 1660 Ti Laptop 6 GB, Turing sin tensor cores, WSL2), 16 frases en arabe egipcio (unos 75 s de audio), las mismas 4 voces integradas, 32 pasos de difusion y guidance 2,0.

| Runtime | Pesos | RTF global | Latencia media por frase | Parrafo de 22 s | vs PyTorch por defecto | VRAM pico |
|---|---|---:|---:|---:|---:|---:|
| PyTorch `voicetut-tts` | fp16 (por defecto) | 8,68 | 40,8 s | 107,0 s | 1,0x | ~2,6 GB |
| PyTorch `voicetut-tts` | fp32 | 1,99 | 9,3 s | 24,4 s | 4,4x | ~3,9 GB |
| audio.cpp | F16 GGUF | 8,19 | 38,5 s | 97,3 s | 1,1x | ~2,5 GB |
| audio.cpp | fp32 (safetensors original) | 2,16 | 10,2 s | 28,0 s | 4,0x | ~4,3 GB |
| audio.cpp | Q8_0 GGUF | 2,78 | 13,1 s | 37,2 s | 3,1x | ~2,5 GB |
| audio.cpp, build MMQ para GTX 16xx | Q8_0 GGUF | 1,32 | 6,2 s | 20,0 s | 6,6x | ~2,5 GB |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB con Q8_0 en audio.cpp; unos 4,3 GB con fp32 sobre safetensors originales; el paquete PyTorch por defecto consume unos 2,6 GB y fp32 unos 3,9 GB.
- GPU de referencia en las pruebas: GTX 1660 Ti Laptop de 6 GB (Turing, sin tensor cores), bajo WSL2.
- Cabe en GPUs de consumo: el Q8_0 necesita aproximadamente 2,5 GB de VRAM, por lo que es viable en tarjetas de 4 GB o mas.
- En tarjetas GTX 16xx conviene usar la compilacion MMQ de audio.cpp con Q8_0; F16 es lento en ambos runtimes por la ausencia de tensor cores.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli`, servidor `audiocpp_server` y gestor de modelos `audiocpp_model_manager`), con builds para Linux, Windows y macOS (Metal).
- Latencia y throughput medidos: con Q8_0 y build MMQ, 6,2 s de media por frase y 20,0 s para un parrafo de 22 s (RTF 1,32, mas rapido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| VoiceTut-TTS-GGUF (este) | no disponible | no disponible | ar, arz, en | Apache 2.0 | GGUF / audio.cpp | Especializado en arabe egipcio con code-switching; clonacion zero-shot |
| VoiceTut-TTS (base) | no disponible | no disponible | ar, arz, en | Apache 2.0 | safetensors / PyTorch (`voicetut-tts`) | Mismo modelo en su empaquetado original; RTF 8,68 en fp16 por defecto en la GPU de prueba |
| OmniVoice (k2-fsa) | no disponible | no disponible | no disponible | no disponible | familia `omnivoice` en audio.cpp | Modelo base del que deriva VoiceTut; arquitectura identica |
| QwenCleo-ASR-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF / audio.cpp | Modelo complementario de reconocimiento de voz, no comparable en la tarea TTS |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El identificador de idioma debe ser `arz`; usar otro identificador puede degradar la calidad porque el modelo se entreno con ese identificador para arabe egipcio.
- El alcance linguistico es limitado: arabe, arabe egipcio e ingles; no se documenta soporte para otras lenguas.
- El entrenamiento se basa en unas 380 horas de podcast, lo que puede introducir sesgos de dominio (registro conversacional) y de los locutores presentes en el corpus.
- Riesgo de alucinacion en la pronunciacion: el modelo puede generar lecturas incorrectas de numeros, nombres propios o terminos fuera del dominio de entrenamiento; no se publican metricas de WER ni de MOS.
- La clonacion de voz zero-shot exige una muestra de referencia y su transcripcion; la calidad depende de la limpieza de la referencia.
- El rendimiento medido corresponde a una unica GPU (GTX 1660 Ti Laptop) bajo WSL2; en otras GPU los tiempos pueden variar, y F16 resulta lento en tarjetas sin tensor cores.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OmniVoice y de los datos de entrenamiento antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/VoiceTut-TTS-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mohammedaly22/VoiceTut-TTS
- Paquete GGUF del autor del modelo base: https://huggingface.co/mohammedaly22/VoiceTut-TTS-GGUF
- OmniVoice (k2-fsa): https://huggingface.co/k2-fsa/OmniVoice
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Paquete PyTorch `voicetut-tts`: https://pypi.org/project/voicetut-tts/
- Demos de audio: https://mohammedaly22.github.io/VoiceTuT-TTS/
- ASR complementario QwenCleo-ASR-GGUF: https://huggingface.co/mohammedaly22/QwenCleo-ASR-GGUF
