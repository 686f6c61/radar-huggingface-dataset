# alystria-ai/ai-npc-cyberpunk-mod-packs

## Resumen

AI NPC Cyberpunk Mod Packs es un repositorio de artefactos asociado al mod homonimo para Cyberpunk 2077, desarrollado por alystria-ai. No se trata de un modelo de lenguaje al uso, sino de un paquete de distribucion que contiene dos cosas: el servidor OmniVoice (un servidor de sintesis de voz remoto) y los clips de voz que el mod descarga bajo demanda. El objetivo del mod es permitir conversaciones por voz o texto con los personajes del juego, con sincronizacion labial, emociones y gestos, ademas de companeros controlados por IA que acompanan al jugador.

El componente tecnico relevante es OmniVoice, un sistema de texto a voz de k2-fsa que combina un tokenizador de audio y un modelo de lenguaje de audio. El repositorio incluye ese modelo con los pesos redondeados de float32 a float16, la precision con la que el motor de voz lo carga. El pipeline declarado en Hugging Face es text-to-speech, y el tamano total del repositorio es de 122,1 GB, aunque la mayor parte corresponde a clips de voz del juego.

Es relevante ahora porque ejemplifica el patron de distribucion de mods con IA generativa en videojuegos comerciales: separacion entre el mod (alojado en Nexus Mods) y los artefactos pesados (alojados en Hugging Face), con licencias mixtas y restricciones claras de uso no comercial para los pesos del modelo de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (tokenizador de audio mas modelo de lenguaje de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (pesos redondeados desde float32); no se documentan otras |
| Idiomas soportados | no disponible (el mod distribuye paquetes de voz en ingles, lenguas europeas y lenguas asiaticas) |
| Licencia | mixta: codigo Apache-2.0, pesos CC-BY-NC, tokenizador Boson Higgs Audio 2 Community License, adaptador AGPL-3.0-only, codigo del mod propietario |
| Formato de pesos | no disponible (empaquetado en `OmniVoice-Server.zip`, 5,1 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de OmniVoice. Lo que si se describe es la composicion del artefacto: el servidor OmniVoice contiene el tokenizador de audio sin modificar y un modelo de lenguaje de OmniVoice cuyos pesos se han redondeado de float32 a float16. El aviso del servidor indica este cambio y los dos hashes correspondientes. El servidor esta pensado para ejecutarse en un segundo PC o en una segunda GPU (Windows con tarjeta NVIDIA, sin necesidad de tener el juego instalado), de modo que el PC del juego no cargue OmniVoice.

El mod en si construye los clips de voz de los personajes en el PC del jugador a partir de los archivos del propio juego. Solo cuando el juego no dispone de archivos de voz en ingles, o le falta una linea concreta, el mod descarga el clip del personaje desde la carpeta `voice-clips/`, de uno en uno. El adaptador VoiceStudio (debpalash/VoiceStudio) figura entre los componentes de terceros. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) para personajes del juego, con voces propias de cada personaje.
- Conversacion por voz o por texto con NPC de Cyberpunk 2077.
- Sincronizacion labial, emociones y gestos asociados a la respuesta generada.
- Compañeros controlados por IA que caminan, se sientan, viajan y combaten junto al jugador.
- Paquetes de voz en ingles, lenguas europeas y lenguas asiaticas (segun los packs listados en Nexus Mods).
- Ejecucion local en el PC del juego o remota mediante el servidor OmniVoice en otro equipo o GPU.
- Descarga bajo demanda de clips de voz cuando faltan en los archivos locales del juego.

## Casos de uso

- Modding conversacional de Cyberpunk 2077: el jugador habla o escribe a un NPC y recibe respuesta en la voz del personaje con lip sync, usando los pesos de OmniVoice incluidos en el servidor.
- Despliegue en segundo PC o segunda GPU: el servidor OmniVoice se ejecuta en una maquina Windows con NVIDIA distinta del PC del juego, de forma que el equipo principal no cargue el modelo de voz. Es el escenario para el que existe `server/OmniVoice-Server.zip`.
- Localizacion de voces: con el servidor 0.5.1 o superior, el juego envia al servidor los clips de voz doblados automaticamente, lo que permite usar OmniVoice en otro idioma sin generar los clips en el equipo del jugador.
- Complemento de lineas faltantes: cuando el juego no tiene archivos de voz en ingles o le falta una linea, el mod descarga el clip correspondiente desde `voice-clips/` y mantiene la conversacion sin interrupciones.
- Investigacion sobre TTS en videojuegos: el repositorio sirve como referencia de integracion de un modelo de voz open source (OmniVoice) en un mod comercial, con separacion de artefactos y licencias.
- Pruebas de rendimiento de TTS en hardware de consumo: al estar los pesos en float16 y empaquetados en un zip de 5,1 GB, permite medir latencia y calidad de OmniVoice en GPUs NVIDIA domesticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos estan en float16 y el paquete del servidor ocupa 5,1 GB, lo que da una referencia del orden de magnitud, pero no se documenta el consumo real.
- GPU recomendadas: NVIDIA en Windows para el servidor OmniVoice (requisito explicito de la model card). No se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. El unico requisito declarado es una tarjeta NVIDIA en Windows.
- Opciones de despliegue: servidor OmniVoice propio incluido en `server/OmniVoice-Server.zip`; el mod se instala desde Nexus Mods (archivo principal para el juego 2.5 o archivo opcional para el juego 2.31). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de TTS ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia de los pesos de OmniVoice: CC-BY-NC, es decir, uso no comercial. Cualquier uso comercial de los pesos requiere una licencia aparte.
- El tokenizador de audio esta bajo la Boson Higgs Audio 2 Community License, con sus propias condiciones.
- El adaptador VoiceStudio es AGPL-3.0-only, lo que impone obligaciones de copyleft sobre ese componente.
- El codigo propio del mod esta bajo la AI NPC Cyberpunk Mod License 2.0, todos los derechos reservados, con copia o reutilizacion solo mediante permiso escrito.
- Los clips de voz generados a partir de los archivos del juego pertenecen a CD PROJEKT RED.
- El mod no esta hecho ni afiliado a CD Projekt Red; Cyberpunk 2077 es una marca de CD Projekt S.A.
- El texto de las conversaciones y las voces son generados por modelos de IA, con el riesgo de alucinacion y de respuestas incoherentes con el contexto del juego que ello implica.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados por el modelo de voz.
- El repositorio no es un modelo para descargar y usar de forma generica: su proposito es servir de soporte al mod, y la mayor parte del contenido son clips de voz gestionados automaticamente por el mod.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs
- Pagina del mod en Nexus Mods: https://www.nexusmods.com/cyberpunk2077/mods/35436
- Archivos del mod en Nexus Mods: https://www.nexusmods.com/cyberpunk2077/mods/35436?tab=files
- Carpeta del servidor OmniVoice: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs/tree/main/server
- Carpeta de clips de voz: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs/tree/main/voice-clips
- Modelo OmniVoice de origen: https://huggingface.co/k2-fsa/OmniVoice
- Adaptador VoiceStudio: https://huggingface.co/debpalash/VoiceStudio
