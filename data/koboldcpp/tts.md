# koboldcpp/tts

## Resumen

`koboldcpp/tts` es un repositorio de Hugging Face mantenido por el proyecto KoboldCpp que agrupa modelos de texto a voz (TTS) en formato GGUF destinados a su uso dentro de la aplicacion KoboldCpp. No se trata de un unico modelo, sino de una coleccion de pesos y tokenizadores de audio de distintos autores (OuteTTS, Kokoro, Parler, Dia, Qwen3 TTS y modelos compatibles con Audio.cpp) empaquetados para cargarse directamente en el motor TTS de KoboldCpp.

El repositorio resuelve un problema practico: el despliegue local de sintesis de voz en un runtime GGUF unificado, sin necesidad de instalar cadenas de dependencias de Python. Su relevancia actual radica en que KoboldCpp es una de las aplicaciones de inferencia local mas extendidas (un unico ejecutable para Windows, Linux y macOS) y este repositorio concentra los pesos TTS que la aplicacion espera encontrar.

El dato de metadatos del Hub indica 1.665.408.353 parametros, aunque ese valor corresponde a un unico tensor o modelo del repo y no representa el total, ya que el repositorio ocupa 68,4 GB y contiene varios modelos y tokenizadores. La model card no especifica arquitectura, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos TTS: OuteTTS, Kokoro, Parler, Dia, Qwen3 TTS y modelos Audio.cpp) |
| Parametros totales | no disponible (los metadatos del Hub indican 1.665.408.353 para un tensor del repo; el total es mayor al contener varios modelos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio se etiqueta como `gguf`; no se detallan niveles concretos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF; modelos Audio.cpp en fichero unico dentro del directorio `audiocpp` |
| Tamano del repositorio | 68,4 GB |
| Descargas | 40.962 |
| Likes | 71 |
| Fecha de creacion | 2025-01-13 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento ni proceso de ajuste en la model card. El repositorio es un contenedor de artefactos de terceros: los modelos TTS propiamente dichos pertenecen a familias distintas (OuteTTS, Kokoro, Parler, Dia, Qwen3 TTS y modelos compatibles con Audio.cpp), cada una con su propia arquitectura de sintesis de voz, y KoboldCpp los expone a traves de su interfaz TTS.

La unica informacion tecnica operativa de la model card es el esquema de carga: OuteTTS requiere dos ficheros (modelo OuteTTS y WavTokenizer); Qwen3 TTS en su variante legacy tambien requiere dos ficheros (modelo Qwen3TTS y Qwen3TTSTokenizer); Kokoro, Parler y Dia se cargan con un unico fichero y no necesitan WavTokenizer; los modelos Audio.cpp se descargan como fichero unico desde el subdirectorio `audiocpp`.

## Capacidades

- Sintesis de voz (texto a audio) en local mediante KoboldCpp.
- Soporte de multiples familias TTS: OuteTTS, Kokoro, Parler, Dia, Qwen3 TTS y modelos Audio.cpp.
- Carga mediante ficheros GGUF, con tokenizadores de audio separados cuando la familia lo exige (WavTokenizer para OuteTTS, Qwen3TTSTokenizer para Qwen3 TTS legacy).
- Integracion directa con el motor TTS de KoboldCpp, sin instalacion adicional de dependencias.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: el repositorio esta orientado exclusivamente a audio.
- No se documenta soporte multilingue ni modos especiales (thinking, audio de entrada, etc.).

## Casos de uso

- Narracion de texto en aplicaciones de escritorio: cargar un modelo Kokoro, Parler o Dia en el motor TTS de KoboldCpp para leer en voz alta respuestas de un chatbot local, aprovechando que estos modelos no requieren WavTokenizer.
- Clonacion o sintesis expresiva con OuteTTS: desplegar el par OuteTTS + WavTokenizer dentro de KoboldCpp para generar voz a partir de texto en un flujo completamente offline.
- Asistentes de voz locales: combinar un LLM GGUF y un modelo TTS de este repositorio en la misma instancia de KoboldCpp para construir un asistente conversacional sin conexion a servicios en la nube.
- Accesibilidad: convertir a audio documentos o respuestas largas para usuarios con discapacidad visual, ejecutando el modelo en el mismo equipo que genera el texto.
- Prototipado de interfaces conversacionales: integrar el endpoint TTS de KoboldCpp en una aplicacion web o de escritorio para validar experiencias de voz antes de invertir en infraestructura de servidor.
- Generacion de audio para contenido: producir locuciones para videos, podcast o audiolibros en local, eligiendo la familia TTS (Kokoro, Dia, Parler) segun el estilo de voz deseado.
- Evaluacion comparativa de motores TTS: al reunir varias familias en un mismo repositorio, permite probar OuteTTS, Kokoro, Parler, Dia y Qwen3 TTS con el mismo runtime y comparar calidad y latencia.
- Despliegue ligero con modelos Audio.cpp: usar los ficheros unicos del directorio `audiocpp` en entornos donde se prefiera minimizar el numero de artefactos a gestionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 68,4 GB en disco; conviene descargar solo los ficheros de la familia TTS que se vaya a utilizar, no el repositorio entero.
- VRAM estimada para inferencia: no disponible. Depende del modelo concreto cargado (Kokoro, Parler, Dia, OuteTTS, Qwen3 TTS o Audio.cpp) y de su cuantizacion GGUF, datos que la model card no detalla.
- GPU recomendadas: no disponible. KoboldCpp distribuye builds con soporte NVIDIA CUDA y funciona tambien en CPU y en macOS; la eleccion de GPU depende del modelo TTS seleccionado.
- Compatibilidad con GPU de consumo: no confirmada para cada familia; KoboldCpp esta disenado para ejecutarse en equipos de escritorio, pero no hay cifras de VRAM publicadas para estos modelos TTS.
- Opciones de despliegue: KoboldCpp (Windows, Linux y macOS, ejecutable unico sin instalador); los ficheros GGUF podrian cargarse en otros runtimes compatibles con GGUF, aunque la model card solo documenta KoboldCpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koboldcpp/tts | Coleccion de modelos TTS en GGUF para KoboldCpp | no disponible (varios modelos; 68,4 GB en total) | no disponible | no disponible | Hugging Face, 40.962 descargas |
| Kokoro (incluido en este repo) | TTS | no disponible | no disponible | no disponible | via koboldcpp/tts |
| OuteTTS (incluido en este repo) | TTS | no disponible | no disponible | no disponible | via koboldcpp/tts |
| Parler-TTS (incluido en este repo) | TTS | no disponible | no disponible | no disponible | via koboldcpp/tts |
| Dia (incluido en este repo) | TTS | no disponible | no disponible | no disponible | via koboldcpp/tts |

No se dispone de datos de rendimiento ni de licencias de las familias incluidas, por lo que no es posible una comparativa cuantitativa fiable. La diferencia principal frente a usar cada modelo por separado es la integracion en un unico runtime GGUF (KoboldCpp) y la disponibilidad de pesos ya empaquetados.

## Limitaciones y advertencias

- Licencia no disponible: antes de usar estos pesos en produccion o en productos comerciales hay que verificar la licencia de cada familia TTS incluida (OuteTTS, Kokoro, Parler, Dia, Qwen3 TTS, Audio.cpp), ya que el repositorio no la declara.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin consultar la documentacion de cada modelo concreto.
- El repositorio es una coleccion, no un modelo unico: mezclar ficheros de familias distintas o cargar un modelo sin su tokenizador requerido (WavTokenizer en OuteTTS, Qwen3TTSTokenizer en Qwen3 TTS legacy) provocara fallos de carga.
- Tamano del repo (68,4 GB): la descarga completa es costosa en disco y ancho de banda; se recomienda descargar solo los ficheros necesarios.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de sintesis, latencia ni robustez frente a texto fuera de dominio.
- Sin informacion sobre sesgos, alucinacion o artefactos de audio: no se documentan sesgos de voz, acentos ni limitaciones de pronunciacion.
- Dependencia de KoboldCpp: el flujo de carga descrito esta pensado para el motor TTS de KoboldCpp; otros runtimes pueden requerir conversiones o no ser compatibles.
- Los metadatos del Hub (1.665.408.353 parametros) no reflejan el total del repositorio y no deben usarse para estimar requisitos de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/koboldcpp/tts
- Directorio de modelos Audio.cpp: https://huggingface.co/koboldcpp/tts/tree/main/audiocpp
- Web oficial de KoboldCpp: https://koboldcpp.net/
- Repositorio GitHub de KoboldCpp: https://github.com/LostRuins/koboldcpp
- Releases de KoboldCpp: https://github.com/LostRuins/koboldcpp/releases
- Pagina de descargas de KoboldCpp: https://koboldcpp.net/download/
- Sitio alternativo de KoboldCpp: https://koboldcpp.com/
