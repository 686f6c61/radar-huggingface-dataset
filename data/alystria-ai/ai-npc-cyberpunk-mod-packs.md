# alystria-ai/ai-npc-cyberpunk-mod-packs

## Resumen
El repositorio `alystria-ai/ai-npc-cyberpunk-mod-packs` no contiene un modelo entrenado por sus mantenedores, sino los artefactos de despliegue del mod AI NPC Cyberpunk Mod para Cyberpunk 2077: servidores empaquetados para ejecutar la parte de generacion de texto y de voz en un segundo PC de la red local, y clips de voz complementarios que el propio mod descarga bajo demanda. Lo publica el usuario alystria-ai y su relevancia practica esta en la distribucion: permite descargar el complemento de inferencia sin depender de los ficheros de Nexus Mods, que es donde reside el mod principal (version 0.96, para el juego 2.5).

La arquitectura efectiva es la de los modelos que envuelven los servidores: Bonsai 2 4B en el pack Local AI, Gemma 4 E4B en Local AI Ultra y Mature Ultra, y Qwen3.5 4B en Mature, con OmniVoice como sintetizador de voz. No se documenta en la model card ni la arquitectura interna de esos modelos, ni站 su longitud de contexto, ni los idiomas soportados. El repositorio ocupa 160,8 GB, cifra que corresponde sobre todo a los clips de voz y a los binarios empaquetados, no a los pesos en un unico formato abierto.

El interes para desarrolladores e investigadores es limitado pero concreto: ilustra un patron de despliegue "offload" de inferencia LLM y TTS a un segundo equipo para no penalizar los FPS del juego, con servidores autoarrancables, requisitos de memoria grafica explicitados por pack y compatibilidad declarada con GPU NVIDIA, AMD e Intel Arc en los servidores de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos envueltos: Bonsai 2 4B, Gemma 4 E4B y Qwen3.5 4B para texto; OmniVoice para voz) |
| Parametros totales | No disponible. Los packs referencian modelos de 4B (Bonsai 2 4B, Qwen3.5 4B) y Gemma 4 E4B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los packs distribuidos tienen tamanos de 1,6 GB a 6,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | "other / mixed" (etiquetas de licencia: other; fichero LICENSE en el repositorio) |
| Formato de pesos | No disponible. El repo distribuye zips ejecutables en `server/` y clips de audio en `voice-clips/`; el tamano total del repositorio es de 160,8 GB |

## Arquitectura y entrenamiento
No hay informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. La model card describe unicamente el producto empaquetado: cuatro servidores de texto y uno de voz, cada uno con su modelo asociado en el interior.

La unica innovacion tecnica documentada es de despliegue, no de modelado: el offload completo del calculo a un segundo PC Windows en la misma red domestica, sin instalar el juego ni el mod en ese equipo, mediante un servidor que arranca con doble clic y publica una direccion que se pega en el juego (F4, "Second PC"). La card detalla consumo de memoria grafica por combinacion de servidores y da la compatibilidad por fabricante: texto sobre NVIDIA, AMD e Intel Arc; OmniVoice requiere NVIDIA.

## Capacidades
- Generacion de texto conversacional para NPC con respuesta en voz o por escrito.
- Sintesis de voz (TTS) con OmniVoice; las respuestas se pronuncian con la voz del personaje.
- Lip sync, emociones y gestos del personaje en el juego.
- Companeros controlables por voz (acompanan, se sientan, viajan y combaten con el jugador).
- Transcripcion de voz a texto mediante los packs Speech to Text, con variantes para ingles, lenguas europeas y lenguas asiaticas.
- Uso en modo "Mature", con packs dedicados (Mature-Server y Mature-Ultra-Server).
- Despliegue remoto: el servidor se ejecuta en un segundo PC y atiende al cliente del mod en la red local.

## Casos de uso
- **Mod de Cyberpunk 2077 con IA generativa**: es el uso principal. El pack Local AI (1,6 GB, 2,3 GB de memoria de tarjeta; 5,3 GB si se suma OmniVoice) sirve para equipos modestos y prioriza velocidad de respuesta sobre calidad.
- **Mejor calidad conversacional en un segundo PC**: Local AI Ultra ejecuta Gemma 4 E4B (5,8 GB, 5,3 GB de tarjeta; 8,2 GB con OmniVoice) en una maquina secundaria de la red local, de modo que el PC de juego no pierde FPS.
- **Contenido Mature**: Mature-Server (Qwen3.5 4B, 3,5 GB, 4,1 GB de tarjeta; 7,0 GB con OmniVoice) y Mature-Ultra-Server (Gemma 4 E4B, 6,0 GB, 5,4 GB de tarjeta; 8,4 GB con OmniVoice) cubren la variante ampliada del mod.
- **Solo voz en un segundo equipo**: OmniVoice-Server.zip (5,0 GB, 2,9 GB de tarjeta, arranque independiente con doble clic) permite servir sintesis de voz sin desplegar un servidor de texto.
- **Clips de voz como respaldo**: el mod construye los clips desde los ficheros del propio juego y solo descarga de `voice-clips/` la linea concreta cuando no existe fichero de voz en ingles o falta una frase.
- **Estudio de patrones de despliegue**: el repositorio sirve como ejemplo reproducible de arquitectura cliente-servidor con descubrimiento manual de endpoint y requisitos de memoria documentados por componente, util para disenar integraciones similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos son de huella de recursos y no de calidad: memoria de tarjeta de 2,3 GB a 5,4 GB por servidor de texto y de 2,9 GB para OmniVoice, con combinaciones de hasta 8,4 GB en Mature-Ultra junto al sintetizador. No se indican latencia ni throughput.

## Requisitos de hardware
- Local AI (Bonsai 2 4B): 2,3 GB de memoria de tarjeta; 5,3 GB junto con OmniVoice.
- Local AI Ultra (Gemma 4 E4B): 5,3 GB; 8,2 GB junto con OmniVoice.
- Mature (Qwen3.5 4B): 4,1 GB; 7,0 GB junto con OmniVoice.
- Mature Ultra (Gemma 4 E4B): 5,4 GB; 8,4 GB junto con OmniVoice.
- OmniVoice (voz): 2,9 GB de memoria de tarjeta y GPU NVIDIA obligatoria.
- Servidores de texto: compatibles con NVIDIA, AMD e Intel Arc.
- Cabe en GPU de consumo en los packs de 2,3 a 5,4 GB de tarjeta (por ejemplo, gamas con 8 GB o mas), sin que la documentacion nombre modelos concretos de GPU.
- Despliegue: zips autoarrancables con doble clic, apertura en el cortafuegos del segundo PC, direccion expuesta en una ventana con estado READY y configuracion en el juego. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no describe alternativas equivalentes ni datos que permitan comparar calidad, contexto o rendimiento con otros modelos.

| Aspecto | Este repositorio | Alternativas |
|---|---|---|
| Categoria | Packs de servidores y clips para un mod de juego | No disponible |
| Parametros | Modelos envueltos de ~4B (Bonsai 2 4B, Qwen3.5 4B, Gemma 4 E4B) | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | other / mixed (fichero LICENSE) | No disponible |
| Distribucion | Hugging Face para servidores y clips; mod principal en Nexus Mods | No disponible |

## Limitaciones y advertencias
- La model card advierte de que el texto de las conversaciones y las voces son generados por modelos de IA; en un juego con audio original puede notarse la diferencia y es posible contenido inesperado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion documentado por el autor.
- La licencia se declara como "other" con nombre "mixed" y apunta a un fichero LICENSE; no se recogen de forma legible los terminos, por lo que el uso comercial exige revisar ese fichero y, probablemente, las licencias de los modelos de terceros subyacentes (Bonsai 2, Gemma 4, Qwen3.5 y OmniVoice).
- OmniVoice solo funciona en GPU NVIDIA, pese a que los servidores de texto admiten AMD e Intel Arc.
- El despliegue exige abrir el servidor en el cortafuegos del segundo PC y usar direcciones de la red local; no se documenta autenticacion ni cifrado.
- El repositorio no incluye el mod principal, que solo se distribuye en Nexus Mods, y la seccion `voice-clips/` no esta pensada para descarga manual.
- El tamano del repositorio (160,8 GB) hace inviable clonarlo completa si solo se necesita un pack: deben descargarse los zips concretos de `server/`.
- La version del mod mencionada es la 0.96 y la del juego base la 2.5; cambios posteriores de cualquiera de los dos pueden romper la compatibilidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs
- Carpeta de servidores: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs/tree/main/server
- Carpeta de clips de voz: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs/tree/main/voice-clips
- Mod en Nexus Mods (fichero principal y packs): https://www.nexusmods.com/cyberpunk2077/mods/35436
- Pestana de archivos en Nexus Mods: https://www.nexusmods.com/cyberpunk2077/mods/35436?tab=files
- Documentacion del mod (IA y voz en otro PC): https://ai-companions-cyberpunk-docs.pages.dev/setups/other-pc/
- Fichero de licencia: https://huggingface.co/alystria-ai/ai-npc-cyberpunk-mod-packs/blob/main/LICENSE
