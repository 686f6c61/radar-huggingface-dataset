# Morkon/liltts-19-voices-emotional-tts

## Resumen

liltts 19-voice emotional TTS es un modelo derivado de skypro1111/liltts, un generador neuronal de voz en ucraniano que combina la arquitectura SmallFlow con el vocoder Vocos (receta v2). Lo publica el usuario Morkon en Hugging Face bajo licencia MIT y esta entrenado en 19 voces con anotacion emocional real, lo que permita escoger entre perfiles de voz masculinos, femeninos e infantiles y modular la emocion del habla con 12 estilos.

El modelo resuelve un problema concreto: sintesis de voz emocional en ucraniano ejecutable en CPU, gracias a la exportacion ONNX incluida en el repositorio (tamano total de 0.2 GB). La distribucion incluye pesos PyTorch (inference.pt), ONNX (model.onnx), configuración y metadatos en formato JSON, asi como los pesos acusticos SmallFlow+Vocos. Es relevante para desarrolladores que necesitan TTS local en un idioma con poca oferta, con emociones y 19 voces, sin depender de infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmallFlow + vocoder Vocos (sistema de sintesis neuronal basado en flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX para CPU) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT (código liltts: Apache-2.0) |
| Formato de pesos | PyTorch (inference.pt, acoustic.pt), ONNX (model.onnx), JSON de configuración y metadatos |

## Arquitectura y entrenamiento

El modelo es una derivacion de skypro1111/liltts, que implementa un generador de voz SmallFlow junto a un vocoder Vocos y sigue la "receta v2". El checkpoint de pesos PyTorch corresponde al paso 35 000 de entrenamiento. Los archivos incluidos separan los pesos completos (inference.pt, model.onnx) de los pesos acusticos (acoustic.pt), que agrupan SmallFlow y Vocos.

El entrenamiento combina un conjunto de datos de voz emocional ucraniano (`ukrainian_emotional_dataset`, licencia CC BY 4.0) con 17 voces nuevas añadidas a partir de grabaciones del usuario (según la model card, la voz `bass_gravel` quedó excluida). La model card tambien cita OpenVoice V2 (MIT, myshell-ai/OpenVoice) como componente de terceros. No se detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz en ucraniano con 19 voces: Siren, Boyd, alt, mezzo_warm, mezzo_sharp, soprano_bright, bass_deep, tenor_drama, tenor_bright, girl, boy, child_young, child_older, female_young, female_mature, female_old, male_young, male_mature y male_old.
- Control emocional mediante mezcla ponderada de 12 emociones en el rango [-1, 1]: happy, excited, laughing, surprised, curious, thoughtful, sad, annoyed, angry, shouting, sarcastic y whispers.
- Modos de sintesis: una emoción unica (single_style) o mezcla de emociones con vectores de 12 pesos.
- Parametros de control de la generacion: strength, speed, focus_strength y seed.
- Inferencia por backend ONNX (orientado a CPU) o via pesos PyTorch.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento de multiples pasos; el campo de pipeline es text-to-speech.

## Casos de uso

- Audiolibros y narracion en ucraniano: el control de 19 voces y la mezcla de emociones permite asignar voces distintas a personajes y modular el tono por escena, con ejecución local sin GPU.
- Contenido de accesibilidad (lectura de noticias, articulos o correos): la exportacion ONNX mantiene la latencia baja en CPU y permite integrar la sintesis en aplicaciones de escritorio o servidores modestos.
- Locuciones para video y redes sociales: la mezcla de emociones (excited, laughing, whispers) y el parametro speed permiten generar varias tomas con la misma voz sin regrabar.
- Asistentes de voz y lectores para aplicaciones ucranianas: la licencia MIT y los formatos abiertos (PyTorch y ONNX) facilitan la integracion en productos propietarios.
- Prototipado de agentes conversacionales: el modelo sirve como capa TTS local en un pipeline mayor, combinable con un LLM que decida la emoción y la voz en funcion del turno.
- Demostraciones y Spaces de Gradio o WASM: la model card menciona el despliegue como Hugging Face Space (Gradio o Static WASM), lo que facilita una demo interactiva de 19 voces y 12 emociones.
- Datos de entrenamiento sinteticos en ucraniano: el diccionario de voces y emociones cubre ambos generos y rangos de edad, lo que permite generar corpus de audio etiquetado para tareas posteriores (ASR, clasificacion emocional).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0.2 GB, lo que sugiere un modelo lo bastante pequeño para ejecutarse en CPU y en GPUs de gama baja; el numero exacto de parametros no esta disponible.
- Inferencia en CPU mediante `model.onnx`; la model card indica expresamente que es la via mas rapida en CPU.
- No se especifican GPUs recomendadas, latencia ni throughput; el checkpoint `inference.pt` puede cargarse en GPU si hay PyTorch disponible.
- Opciones de despliegue documentadas: script `tts_engine.py` del propio repositorio (clase `TTSEngine`) o un Hugging Face Space con Gradio o Static WASM.
- No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; son servidores orientados a LLM y no aplican directamente a este modelo TTS.

## Comparativa con modelos similares

| Modelo | Constructor | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| liltts 19-voice emotional TTS | Morkon (derivado de skypro1111/liltts) | ucraniano | no disponible | no disponible | MIT | Hugging Face (0.2 GB) |
| liltts (modelo base) | skypro1111 | ucraniano | no disponible | no disponible | codigo Apache-2.0; no se detalla la licencia de los pesos del original | Hugging Face |
| OpenVoice V2 | myshell-ai | multilingue (clonacion de voz) | no disponible | no disponible | MIT | Hugging Face / GitHub |

No se dispone de datos de benchmarks ni de comparaciones directas de calidad para establecer un ranking frente a estos modelos.

## Limitaciones y advertencias

- Unico idioma soportado: ucraniano. El texto en otros idiomas no esta cubierto por la documentacion.
- No hay benchmarks publicados ni evaluacion subjetiva (MOS) en la informacion disponible, por lo que la calidad real de las 19 voces y de las mezclas emocionales no esta cuantificada.
- La anotacion emocional proviene de un dataset etiquetado y de grabaciones del propio usuario; puede introducir sesgos de estilo y de hablante.
- 17 de las voces se basan en grabaciones del usuario: conviene revisar los terminos de uso y consentimiento de esas voces antes de usarlas comercialmente, aunque la licencia del modelo sea MIT.
- Licencias de terceros con obligaciones de atribucion: el codigo liltts es Apache-2.0, OpenVoice V2 es MIT y el dataset ucraniano es CC BY 4.0; la model card remite a THIRD_PARTY_LICENSES.md.
- El modelo tan solo realiza text-to-speech: no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Como en cualquier TTS neuronal, no existe garantia de prosodia correcta en textos largos ni de pronunciacion adecuada de nombres propios, siglas o extranjerismos; conviene validar en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Morkon/liltts-19-voices-emotional-tts
- Modelo base: https://huggingface.co/skypro1111/liltts
- OpenVoice V2 (componente de terceros): https://huggingface.co/myshell-ai/OpenVoice
- Hugging Face Spaces: https://huggingface.co/spaces
