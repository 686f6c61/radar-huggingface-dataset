# balisujohn/tortoise-ggml

## Resumen

Tortoise GGML es un conjunto de pesos en formato GGML que permite ejecutar el sistema de síntesis de voz Tortoise TTS mediante `tortoise.cpp`, una implementación en C++ desarrollada por el mismo autor, balisujohn. Los pesos originales proceden del proyecto tortoise-tts de James Betker y han sido convertidos y redistribuidos bajo licencia Apache 2.0.

El paquete no contiene un modelo de lenguaje al uso, sino tres ficheros de pesos (`ggml-model.bin`, `ggml-diffusion-model.bin` y `ggml-vocoder-model.bin`) que conforman una canalización de texto a voz de alta calidad con clonación de voz. La relevancia de esta publicación radica en que permite ejecutar inferencia de audio en entornos locales sin depender de Python ni de frameworks pesados, y en que incorpora mecanismos de trazabilidad mediante metadatos de procedencia y manifiestos C2PA en los ficheros WAV generados.

La model card no proporciona datos sobre arquitectura, número de parámetros, contexto ni idiomas. El tamaño del repositorio es de 6,3 GB, lo que da una idea del volumen de los tres ficheros de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos GGML de un sistema TTS con módulos de generación, difusión y vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros GGML, cuantización no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (ficheros `.bin`), divididos en `ggml-model.bin`, `ggml-diffusion-model.bin` y `ggml-vocoder-model.bin` |

## Arquitectura y entrenamiento

Los pesos publicados corresponden a una conversión del sistema tortoise-tts de James Betker a formato GGML, pensada para ejecutarse con `tortoise.cpp`. La estructura de los tres ficheros sugiere una canalización en la que un módulo principal denominado `ggml-model.bin` se combina con un módulo de difusión (`ggml-diffusion-model.bin`) y un vocoder (`ggml-vocoder-model.bin`), patrón coherente con el diseño original de Tortoise TTS, que utiliza atención autorregresiva y difusión para generar audio.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco describe innovaciones técnicas concretas del proceso de conversión. Lo que sí se documenta es el requisito de usar la versión de `tortoise.cpp` en el commit `da3dcd9` o posterior, ya que esa versión incorpora la incrustación de metadatos de procedencia y un manifiesto C2PA firmado en cada WAV generado.

## Capacidades

- Generación de audio de voz a partir de texto (text-to-speech) mediante una canalización de tres módulos: modelo principal, modelo de difusión y vocoder.
- Clonación de voz, función heredada del sistema tortoise-tts original, aunque la model card no la describe explícitamente.
- Ejecución local en C++ sin dependencias de Python, a través de la herramienta `tortoise.cpp`.
- Incrustación automática de metadatos de procedencia en cada WAV cuando se usa la versión de `tortoise.cpp` igual o posterior al commit `da3dcd9`: proveedor, nombre y versión del sistema, marca temporal de creación, identificador único y si el audio fue creado o alterado.
- Adición de un manifiesto C2PA firmado a los ficheros de audio generados.
- Herramienta de verificación de ficheros proporcionada en el repositorio `tortoise.cpp/tools/verify`.

## Casos de uso

- Síntesis de voz local sin servicios en la nube: el modelo permite generar audio en estaciones de trabajo sin enviar texto o datos a servidores externos, algo útil en entornos con requisitos de privacidad o sin conexión.
- Narración de contenidos para accesibilidad: se puede integrar en herramientas que convierten documentos o artículos en audio para usuarios con discapacidad visual.
- Generación de voces para prototipado de videojuegos o aplicaciones interactivas: los tres ficheros GGML permiten compilar una aplicación C++ autocontenida que genera diálogos hablados sin dependencias de Python.
- Investigación en detección de audio sintético: al incorporar metadatos de procedencia y firmas C2PA, estos pesos sirven como caso de estudio para evaluar sistemas de trazabilidad y verificación de audio generado.
- Automatización de contenido educativo: generación de audiolibros o materiales de formación a partir de texto, ejecutándose en hardware modesto al no requerir un stack de Python.
- Verificación forense de audio: la herramienta `tools/verify` permite comprobar la presencia y validez de los metadatos de procedencia y del manifiesto C2PA en ficheros WAV producidos por `tortoise.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, por lo que cabe esperar un requisito de memoria en ese orden para cargar los tres ficheros en RAM o VRAM, pero la model card no cuantifica el consumo de inferencia.
- GPU recomendadas: no disponible.
- Adaptación a GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente `tortoise.cpp` (C++), en la versión correspondiente al commit `da3dcd9` o posterior. La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tortoise GGML | TTS con clonación de voz | no disponible | Apache 2.0 | GGML | Hugging Face, integrado en `tortoise.cpp` |
| tortoise-tts (original) | TTS con clonación de voz | no disponible | Apache 2.0 | PyTorch | GitHub (neonbjb/tortoise-tts) |
| Alternativas de TTS en GGML | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo menciona el proyecto original `tortoise-tts` como fuente de los pesos. No se dispone de datos de rendimiento comparado con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que los metadatos de procedencia y el manifiesto C2PA pueden eliminarse o falsificarse; ni su presencia ni su ausencia demuestran la procedencia real de un fichero de audio.
- El uso de estos pesos en otro software o su redistribución exige responsabilidades adicionales por parte del usuario, que pueden incluir requisitos de divulgación de procedencia y verificación recogidos en el California Business and Professions Code §§ 22757.2–22757.3.
- Los ficheros son únicamente pesos: no generan ni marcan audio por sí mismos, sino que lo hace el software que los ejecuta.
- La publicación no documenta número de parámetros, idiomas soportados, sesgos ni requisitos de hardware, lo que dificulta la evaluación previa a producción.
- El número de descargas registradas es 0 en el momento de consulta, y no consta información sobre validaciones externas de los pesos convertidos.
- No se especifica el régimen de cuantización de los ficheros GGML, por lo que se desconoce la pérdida de calidad derivada de la conversión respecto al modelo original.
- Al tratarse de pesos para un sistema de síntesis de voz con posible clonación de voz, su uso debe valorarse frente a normativas de protección de identidad vocal y derechos de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/balisujohn/tortoise-ggml
- Repositorio tortoise.cpp: https://github.com/balisujohn/tortoise.cpp
- Commit mínimo recomendado: https://github.com/balisujohn/tortoise.cpp/commit/da3dcd93a45138d90dccb7ec0ca1e0326beffb37
- Herramienta de verificación: https://github.com/balisujohn/tortoise.cpp/tree/master/tools/verify
- Formulario de feedback sobre el verificador: https://github.com/balisujohn/tortoise.cpp/issues/new?template=verifier-feedback.md
- Proyecto original tortoise-tts: https://github.com/neonbjb/tortoise-tts
