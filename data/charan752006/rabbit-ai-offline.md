# charan752006/Rabbit-AI-offline

## Resumen

Rabbit AI Offline es una aplicacion Android (APK) de codigo abierto que empaqueta un conjunto de modelos de IA para funcionar completamente en el dispositivo, sin conexion a internet. El repositorio de Hugging Face, publicado por el usuario charan752006, actua como punto de distribucion del binario `RabbitAI-v1.5.1-arm64.apk` (1,80 GiB) y de sus recursos asociados, no como un modelo unico. La aplicacion combina generacion de texto, generacion de imagenes, reconocimiento de voz y sintesis de voz en una sola interfaz.

El componente de chat es Qwen2.5 1.5B Instruct en cuantizacion Q4_K_M (1,1 GB), ejecutado mediante llama.cpp. La generacion de imagenes usa SDXS-512 DreamShaper en q4_0 (576 MB), el reconocimiento de voz emplea Whisper Tiny en int8 (103 MB), la sintesis de voz utiliza Piper en_US lessac medium (63 MB) y la memoria de conversaciones largas se apoya en all-MiniLM-L6-v2 (21 MB). La aplicacion permite descargar modelos adicionales (Qwen2.5 0.5B, Llama 3.2 1B y 3B, Qwen2.5 Coder 1.5B, DeepSeek R1 Distill 1.5B, Gemma 3 4B, DreamShaper 8 LCM y Whisper Base).

Su relevancia radica en que demuestra un pipeline multimodal completo y offline sobre hardware movil ARM64, con un modelo por defecto online y modelos integrados como respaldo automatico cuando no hay conectividad. El proyecto se declara en fase de pre-lanzamiento y, segun la propia model card, no ha sido probado todavia en un telefono fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion Android (Flutter) que orquesta varios modelos: transformer decoder-only para chat (Qwen2.5), UNet/diffusion destilada para imagen (SDXS-512), encoder-decoder para ASR (Whisper Tiny), VITS para TTS (Piper) y sentence-transformer para embeddings (all-MiniLM-L6-v2) |
| Parametros totales | No disponible como cifra unica; por componente: Qwen2.5 1.5B (1,5B), Whisper Tiny (~39M), all-MiniLM-L6-v2 (~22M), Piper lessac medium (no disponible), SDXS-512 (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (chat Qwen2.5), q4_0 (SDXS-512), int8 (Whisper Tiny) |
| Idiomas soportados | No disponibles de forma explicita; la voz integrada es en_US (Piper lessac medium) y el chat depende del modelo Qwen2.5 seleccionado |
| Licencia | Mixta ("mixed-see-below"): Qwen2.5 Apache-2.0; Llama 3.2 Llama Community License; Gemma Gemma Terms; SDXS/DreamShaper CreativeML OpenRAIL; Whisper MIT; Piper MIT (datos de voz Lessac Blizzard 2013); espeak-ng GPL-3.0; MiniLM Apache-2.0 |
| Formato de pesos | Pesos cuantizados empaquetados dentro del APK y en descargas gestionadas por la app (GGUF para llama.cpp, formatos nativos de Piper/Whisper/SDXS); el repositorio pesa 3,8 GB |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino un paquete de inferencia on-device. El nucleo de chat es Qwen2.5 1.5B Instruct, un transformer decoder-only con atencion por ventanas y RoPE, cuantizado a Q4_K_M para ejecucion con llama.cpp sobre CPU ARM64. La generacion de imagenes usa SDXS-512 DreamShaper, una variante de difusion destilada de SDXL/SD que reduce el numero de pasos de muestreo y se cuantiza a q4_0; la app ofrece ademas DreamShaper 8 LCM con 4 pasos para mayor calidad. El ASR se resuelve con Whisper Tiny en int8 y el TTS con Piper (arquitectura VITS) usando la voz en_US lessac medium. La memoria de conversaciones largas se gestiona con embeddings de all-MiniLM-L6-v2.

No se dispone de datos de entrenamiento propios del autor: los modelos subyacentes fueron entrenados por sus respectivos desarrolladores (Alibaba para Qwen2.5, Meta para Llama 3.2, Google para Gemma 3, OpenAI para Whisper, etc.) y la model card no documenta tokens, composicion de dataset ni fases de RLHF/DPO. La innovacion tecnica del proyecto es de integracion: un unico APK con enrutado automatico entre modelos online (servidor Rabbit AI) y modelos locales como respaldo, descargas reanudables con verificacion SHA-256, lectura de documentos (PDF, Word, PowerPoint, Excel, EPUB, RTF, notebooks, ZIP, HTML, CSV, codigo e imagenes) y un conjunto de herramientas para el asistente (busqueda web DuckDuckGo, lectura de enlaces, clima, fecha/hora y calculadora).

## Capacidades

- Generacion de texto conversacional en modo chat multi-turno con Qwen2.5 1.5B Instruct (y modelos alternativos descargables: Qwen2.5 0.5B, Llama 3.2 1B/3B, Qwen2.5 Coder 1.5B, DeepSeek R1 Distill 1.5B, Gemma 3 4B).
- Generacion de texto a imagen mediante SDXS-512 DreamShaper (576 MB) y DreamShaper 8 LCM (4 pasos) a traves de comandos como "draw ..." o "create an image of ...".
- Reconocimiento de voz (speech-to-text) con Whisper Tiny int8 y opcion de Whisper Base para mayor precision.
- Sintesis de voz (text-to-speech) con Piper en_US lessac medium para leer respuestas en voz alta.
- Modo de conversacion por voz manos libres combinando Whisper + Piper.
- Memoria de conversaciones largas mediante embeddings de all-MiniLM-L6-v2.
- Herramientas del asistente: busqueda web DuckDuckGo, lectura de enlaces pegados, clima en vivo, fecha y hora actuales y calculadora.
- Lectura de archivos: PDF, Word, PowerPoint (con notas del orador), Excel, OpenDocument, EPUB, RTF, notebooks, ZIP (incluidos archivos Office internos), HTML, CSV, texto, codigo e imagenes con modelos de vision.
- Agentes: agente predefinido Rabbit Assistant y documentacion para desarrolladores con claves de API compatibles con OpenAI (ejemplos en curl, JavaScript y Python).
- Bloques de codigo con boton de copia.
- Funcionamiento offline completo en modo avion; los modelos online son el valor por defecto y los integrados actuan como respaldo automatico.

## Casos de uso

- Asistente personal sin conexion: en modo avion o en zonas sin cobertura, el APK conmuta automaticamente a Qwen2.5 1.5B Q4_K_M y mantiene conversaciones multi-turno con memoria basada en embeddings de all-MiniLM-L6-v2, sin depender de servidores externos.
- Dictado y transcripcion de voz: Whisper Tiny int8 (103 MB) permite transcribir notas de voz o reuniones en el propio telefono; con Whisper Base descargable se gana precision para audios mas exigentes.
- Lectura de respuestas en voz alta: Piper en_US lessac medium sintetiza las respuestas del asistente, util en conduccion o accesibilidad para personas con discapacidad visual.
- Generacion de imagenes creativas en movil: SDXS-512 DreamShaper (576 MB, q4_0) o DreamShaper 8 LCM (4 pasos) permiten crear ilustraciones a partir de prompts de texto sin enviar datos a la nube; requiere 4 GB+ de RAM y CPU ARMv8.2.
- Resumen y consulta de documentos locales: la app lee PDF, Word, PowerPoint con notas, Excel, EPUB, RTF, notebooks, ZIP, HTML, CSV y codigo, lo que permite resumir contratos, apuntes o informes directamente en el dispositivo.
- Agente de desarrollo con API compatible OpenAI: los desarrolladores pueden crear claves de API y conectar el agente Rabbit Assistant a scripts en curl, JavaScript o Python para automatizar busquedas web, lectura de enlaces, calculos o consultas de clima.
- Atencion en entornos con conectividad intermitente: el enrutado online-first con respaldo local garantiza continuidad de servicio en transporte, zonas rurales o instalaciones industriales sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de calidad de generacion de imagen o ASR; solo se mencionan pruebas de software (66 tests de Flutter, 134 tests de servidor y comprobaciones de motor y lectura de archivos con el modelo real).

## Requisitos de hardware

- Dispositivo: telefono Android 8+ con CPU ARM64 (64 bits).
- RAM: 4 GB+ para generacion de imagenes (requiere ademas CPU ARMv8.2, la mayoria de telefonos desde 2018); 6 GB+ recomendado para chat.
- Almacenamiento: 1,80 GiB para el APK mas aproximadamente 2 GB libres adicionales para descomprimir los modelos integrados en el almacenamiento de la app.
- VRAM: no aplica (inferencia en CPU movil); no se proporcionan estimaciones de memoria por modelo.
- GPU recomendadas: no disponible; el proyecto esta orientado a CPU ARM64 en telefono.
- Opciones de despliegue: APK Android con llama.cpp, Piper, Whisper y SDXS embebidos; no se documenta despliegue en vLLM, TGI, Ollama ni llama.cpp de escritorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelos incluidos | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| Rabbit AI Offline (este) | Suite multimodal offline en APK | Qwen2.5 1.5B, SDXS-512, Whisper Tiny, Piper, MiniLM | Android ARM64 | Mixta (Apache-2.0, Llama, Gemma, OpenRAIL, MIT, GPL-3.0) | Pre-lanzamiento, no probado en telefono fisico |
| llama.cpp | Motor de inferencia LLM en CPU/GPU | Cualquier GGUF | Multiplataforma (escritorio, movil) | MIT | Maduro |
| Ollama | Gestor y servidor local de LLMs | Familia amplia de GGUF | Escritorio y servidor | MIT | Maduro |
| Whisper.cpp | ASR offline | Whisper en GGML | Multiplataforma | MIT | Maduro |

No se dispone de datos de rendimiento comparativos entre Rabbit AI Offline y estos proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado pre-lanzamiento: segun la model card, la aplicacion se ha construido y probado en escritorio (66 tests de Flutter, 134 tests de servidor, comprobaciones de motor y lectura de archivos con el modelo real), pero no se ha probado en un telefono fisico.
- Funciones online dependientes del servidor: la busqueda web, la lectura de enlaces, el clima y la lectura de archivos con modelos online requieren el servidor Rabbit AI y conexion a internet; solo los modelos integrados funcionan en modo avion.
- Licencia mixta: el conjunto agrega componentes con licencias distintas (Apache-2.0, Llama Community License, Gemma Terms, CreativeML OpenRAIL, MIT, GPL-3.0). El uso comercial debe revisarse componente a componente; espeak-ng es GPL-3.0 y puede imponer obligaciones de distribucion.
- Idiomas: la model card no declara idiomas soportados; la voz integrada es en_US y el multilingue depende del modelo de chat seleccionado.
- Riesgo de alucinacion: Qwen2.5 1.5B es un modelo pequeno y cuantizado a 4 bits; en tareas de razonamiento, matematicas o codigo complejo su fiabilidad es limitada.
- Contexto: la longitud de contexto no esta documentada; la memoria de conversaciones largas se delega en embeddings de all-MiniLM-L6-v2, no en una ventana de contexto extendida.
- Hardware: la generacion de imagenes exige 4 GB+ de RAM y CPU ARMv8.2; el chat rinde mejor con 6 GB+; el APK solo es para ARM64.
- Almacenamiento: se necesitan aproximadamente 2 GB libres adicionales al APK para descomprimir los modelos integrados.
- Datos de voz: la voz Piper lessac medium usa datos bajo licencia Lessac Blizzard 2013, con posibles restricciones de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/charan752006/Rabbit-AI-offline
- Codigo fuente en GitHub: https://github.com/charanbalaji2005/Rabbit-AI (rama `feature/offline-model`)
- Documentacion offline citada en la model card: `docs/OFFLINE_AI.md` (dentro del repositorio)
- Licencias de modelos integrados: `assets/models/*LICENSES.txt` (dentro del repositorio)
