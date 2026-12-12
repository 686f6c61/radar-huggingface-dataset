# kodjoko/myaiagent-engines

## Resumen

MyAIAgent engines no es un modelo de IA en el sentido habitual, sino un repositorio de binarios precompilados para Linux x86-64 de los motores de inferencia local que utiliza la aplicacion MyAIAgent. El autor, kodjoko, publica aqui artefactos de ejecucion de `stable-diffusion-cpp`, `whisper-cpp` y `ffmpeg`, compilados a partir de commits fijados de sus respectivos codigos fuente, en tres variantes: `cpu`, `cuda-12.8` y `cuda-13.4`. Ademas, incluye un binario residente para Windows x86-64 denominado `sheerka-resident`.

El repositorio no contiene pesos de ningun modelo ni una arquitectura neuronal propia: su funcion es servir como canal de distribucion reproducible de binarios que MyAIAgent descarga en una revision fijada y verifica mediante SHA-256 antes de ejecutarlos. Por tanto, no procede evaluarlo como un LLM, un modelo de difusion o un sistema ASR, sino como infraestructura de despliegue de motores de inferencia.

Su relevancia es operativa: garantiza que los motores de generacion de imagen, transcripcion de audio y procesamiento multimedia se obtengan en versiones deterministas y verificables, lo que reduce el riesgo de cadena de suministro en despliegues locales. El tamano del repositorio (6,4 GB) corresponde a los binarios y sus dependencias empaquetadas, no a parametros de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de binarios de motores: stable-diffusion-cpp, whisper-cpp, ffmpeg) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que cargue cada motor) |
| Tipos de cuantizacion | no disponible (los binarios soportan los formatos de cada motor, pero no se detallan) |
| Idiomas soportados | no disponibles |
| Licencia | mixta MIT y LGPL (`mixed-mit-lgpl`), con fichero `LICENSE` en el repositorio |
| Formato de pesos | no aplica; se distribuyen archivos comprimidos con `SHA256SUMS` y `manifest.json` por motor y variante |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal en este repositorio. La estructura es un arbol de directorios con el patron `<engine>/<tag>/`, donde cada carpeta contiene un archivo comprimido por variante de compilacion (`cpu`, `cuda-12.8`, `cuda-13.4`), un fichero `SHA256SUMS` y un `manifest.json` que registra el repositorio de origen, la etiqueta, el commit y los digests de cada artefacto. Las compilaciones se realizan a partir de codigo fuente fijado por commit, lo que aporta reproducibilidad.

La carpeta `sheerka-resident/<primeros 12 hex de su SHA-256>/` contiene un ejecutable para Windows x86-64 (`sheerka-resident.exe`) y su `manifest.json`, tambien construido de forma reproducible desde un commit fijado. MyAIAgent lo envia a la maquina del usuario y lo valida contra el SHA-256 fijado. La innovacion tecnica destacable es, por tanto, el modelo de distribucion: versionado por commit, verificacion criptografica y separacion por variante de aceleracion (CPU frente a CUDA 12.8 y CUDA 13.4).

## Capacidades

- Distribucion de binarios de `stable-diffusion-cpp` para generacion de imagenes en local, en variantes CPU y CUDA.
- Distribucion de binarios de `whisper-cpp` para transcripcion de audio en local.
- Distribucion de binarios de `ffmpeg` para procesamiento y conversion multimedia.
- Publicacion de un ejecutable residente para Windows x86-64 (`sheerka-resident.exe`).
- Verificacion de integridad mediante SHA-256 y manifiestos con commit, etiqueta y digests.
- Soporte de aceleracion por GPU NVIDIA en dos ramas CUDA (12.8 y 13.4) ademas de la variante solo CPU.
- No ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente por si mismo; estas dependen de la aplicacion que consuma los motores.

## Casos de uso

- Despliegue de inferencia local en estaciones Linux x86-64: la aplicacion descarga el binario de `whisper-cpp` o `stable-diffusion-cpp` en la revision fijada y lo ejecuta sin compilar, lo que simplifica la instalacion en equipos de usuario final.
- Integracion en pipelines de CI/CD con verificacion de cadena de suministro: cada artefacto se valida contra `SHA256SUMS` y `manifest.json`, de modo que un pipeline puede comprobar que el binario corresponde al commit esperado antes de empaquetarlo.
- Distribucion controlada de motores a equipos con GPU NVIDIA: las variantes `cuda-12.8` y `cuda-13.4` permiten elegir la rama compatible con el driver instalado, mientras que la variante `cpu` cubre equipos sin GPU.
- Transcripcion de audio por lotes: usando el binario de `whisper-cpp` junto con `ffmpeg` para la conversion previa de formatos, se puede montar un flujo de transcripcion local sin dependencias de servicios en la nube.
- Generacion de imagenes en escritorio: el binario de `stable-diffusion-cpp` permite ejecutar modelos de difusion en local dentro de la aplicacion, con la variante CUDA para acelerar la inferencia.
- Provision de un componente residente en Windows: `sheerka-resident.exe` se envia y valida en la maquina del usuario, lo que facilita tareas de ejecucion persistente en entornos Windows x86-64.
- Replicacion de entornos de desarrollo: al fijar commits y digests, un equipo puede reconstruir exactamente el mismo conjunto de motores en distintas maquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo concreto que cargue `stable-diffusion-cpp` o `whisper-cpp`, no del repositorio de binarios.
- GPU recomendadas: no disponibles; las variantes compiladas apuntan a CUDA 12.8 y CUDA 13.4, por lo que requieren GPU NVIDIA con driver compatible con esas versiones.
- Cabe en GPU de consumo: la variante `cpu` no requiere GPU; las variantes CUDA pueden ejecutarse en GPU de consumo si el modelo cargado cabe en su VRAM, pero no se especifica ningun requisito concreto.
- Opciones de despliegue: los binarios estan pensados para ser descargados y ejecutados por MyAIAgent; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Variantes | Verificacion | Licencia |
|---|---|---|---|---|
| kodjoko/myaiagent-engines | Binarios de stable-diffusion-cpp, whisper-cpp, ffmpeg y residente Windows | cpu, cuda-12.8, cuda-13.4 | SHA-256 y manifest.json | mixta MIT/LGPL |
| Compilaciones oficiales de whisper.cpp | Codigo fuente y releases del proyecto | multiples | segun release del proyecto | MIT |
| Compilaciones oficiales de stable-diffusion.cpp | Codigo fuente y releases del proyecto | multiples | segun release del proyecto | MIT |

La comparativa se limita a otros canales de distribucion de binarios, ya que no existen modelos comparables en el sentido de parametros o contexto. No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuracion de inferencia; no puede evaluarse con MMLU, HumanEval, GSM8K ni metricas similares.
- Solo se publican binarios para Linux x86-64 y un ejecutable para Windows x86-64; no se mencionan compilaciones para macOS ni ARM.
- Las variantes CUDA dependen de drivers NVIDIA compatibles con CUDA 12.8 o 13.4; un driver desactualizado impedira su uso.
- La licencia es mixta (MIT y LGPL) y remite al fichero `LICENSE`; es responsabilidad del integrador revisar las obligaciones de cada componente, en particular las derivadas de LGPL.
- El autor indica explicitamente que nada del repositorio esta pensado para instalarse a mano; su uso previsto es a traves de MyAIAgent con verificacion de SHA-256.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso ni de validacion por terceros.
- No se detallan los idiomas soportados por los motores subyacentes; dependen de los modelos que se carguen en `whisper-cpp` o `stable-diffusion-cpp`.
- Al tratarse de ejecutables, existe riesgo de cadena de suministro si no se verifica el SHA-256 antes de ejecutarlos; la verificacion es obligatoria en el flujo previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kodjoko/myaiagent-engines
- Proyecto stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Proyecto FFmpeg: https://ffmpeg.org/
- Documentacion de CUDA: https://developer.nvidia.com/cuda-toolkit
