# monokern/wolfgang-cohere-transcribe-2-nano

## Resumen
`monokern/wolfgang-cohere-transcribe-2-nano` es un espejo de los ficheros Core ML del modelo de reconocimiento de voz Cohere Transcribe 2.0 Nano, desarrollado por Cohere Labs y convertido y comprimido por Fluid Inference para su uso en Apple Silicon. El repositorio lo publica monokern con el objetivo de que la aplicacion de transcripcion local Wolfgang (macOS) descargue siempre la version exacta del modelo con la que fue validada, garantizando reproducibilidad en produccion.

No se trata de un modelo nuevo ni de un reentrenamiento: el autor declara explicitamente que los ficheros son copias sin modificar del repositorio `FluidInference/cohere-transcribe-2.0-nano-coreml` en el commit `e7abe35295a4d6e7cea3d8c81655f7223f10b31f`, derivado a su vez de `CohereLabs/cohere-transcribe-2.0-nano`. La relevancia de este repositorio es operativa: permite ejecutar transcripcion de audio en local en Macs (Apple Silicon) sin depender de la nube, con la licencia Apache 2.0 y con el formato nativo de Core ML.

El tamano del repositorio es de 0,5 GB, coherente con una variante "nano" cuantizada para Apple Silicon. Los datos de descargas y likes son 0 en el momento de la consulta, y el pipeline no esta declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla de la familia Cohere Transcribe 2.0 Nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio distribuido en formato Core ML comprimido por Fluid Inference; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (repo de 0,5 GB) |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna del modelo, los datos de entrenamiento, el numero de tokens ni si hubo fases de ajuste con RLHF o DPO. Toda esa informacion depende del modelo original `CohereLabs/cohere-transcribe-2.0-nano`, que no se ha proporcionado en la informacion disponible.

Lo unico verificable en esta ficha es el proceso de distribucion: el modelo original de Cohere Labs ha sido convertido a Core ML y comprimido por Fluid Inference, y monokern publica una copia identica de esa conversion en la revision `e7abe35295a4d6e7cea3d8c81655f7223f10b31f`. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades
- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, segun las etiquetas del repositorio (`speech-recognition`).
- Ejecucion local en Apple Silicon mediante Core ML, sin necesidad de conexion a servicios en la nube.
- Integracion como dependencia de una aplicacion de escritorio macOS (Wolfgang) que gestiona la descarga y el uso del modelo.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a transcripcion).
- Capacidades multilingues: no disponible; el repositorio no lista idiomas.
- Capacidades especiales adicionales (modo de pensamiento, vision, audio adicional): no disponibles.

## Casos de uso
- Transcripcion local en macOS: la aplicacion Wolfgang descarga este repositorio para convertir audio en texto en el propio ordenador, lo que evita enviar grabaciones a servicios externos y reduce el riesgo de filtrado de datos sensibles.
- Reproducibilidad de versiones en produccion: al fijar el commit exacto de la conversion Core ML, el equipo de Wolfgang asegura que cualquier instalacion nueva use los mismos pesos que los validados en pruebas, minimizando regresiones por cambios en el upstream.
- Audios confidenciales en entornos regulados: entrevistas, reuniones medicas o notas legales pueden transcribirse en local en Apple Silicon sin salida de datos a la red.
- Flujos de trabajo offline: periodistas o investigadores que trabajan sin conectividad pueden transcribir grabaciones en un Mac portatil con este modelo y la aplicacion correspondiente.
- Preprocesado de actas y notas de reunion: integrar la salida del modelo en un pipeline posterior (resumen, extraccion de acciones) ejecutado localmente o en un servidor propio, ya que la licencia Apache 2.0 permite uso comercial y redistribucion.
- Prototipado de aplicaciones de voz en Apple Silicon: desarrolladores que necesitan un modelo ASR "nano" y en formato Core ML para experimentar con reconocimiento de voz dentro de apps nativas de macOS o iOS.
- Evaluacion comparativa de conversiones Core ML: equipos interesados en medir el rendimiento de la conversion de Fluid Inference pueden reproducir exactamente esta version y compararla con el modelo original de Cohere Labs.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; al ser un modelo Core ML para Apple Silicon, no se aplica el concepto de VRAM discreta. El repositorio ocupa 0,5 GB en disco, por lo que su huella en memoria unificada deberia ser del mismo orden, aunque no se documenta.
- GPU recomendadas: no disponible; la unica indicacion es que el modelo esta orientado a Apple Silicon (etiqueta `apple-silicon`). No se mencionan A100, H100 ni RTX 4090 en la documentacion.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon (Mac con chip M). No hay datos sobre otros fabricantes.
- Opciones de despliegue: Core ML, a traves de la aplicacion Wolfgang o de un runtime compatible con Core ML. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monokern/wolfgang-cohere-transcribe-2-nano | Copia Core ML de ASR | 0,5 GB | no disponible | Apache 2.0 | Hugging Face |
| FluidInference/cohere-transcribe-2.0-nano-coreml | Conversion Core ML original | no disponible | no disponible | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | Modelo base de ASR | no disponible | no disponible | Apache 2.0 (segun este repo) | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos ASR de referencia en la informacion proporcionada, por lo que la comparativa se limita a la relacion de linaje y disponibilidad.

## Limitaciones y advertencias
- Es un repositorio espejo, no el proyecto principal: las actualizaciones, correcciones y notas de version deben consultarse en `CohereLabs/cohere-transcribe-2.0-nano` y en `FluidInference/cohere-transcribe-2.0-nano-coreml`.
- No hay informacion sobre sesgos, idiomas soportados ni calidad por acento o dominio; estos extremos deberian validarse antes de un despliegue en produccion.
- Riesgo de alucinacion en transcripcion: no hay datos especificos, pero todo modelo ASR puede producir inserciones o errores en audio con ruido, solapamiento de hablantes o baja calidad; conviene evaluar WER en el dominio concreto.
- Compatibilidad restringida a Core ML y Apple Silicon; no se garantiza su uso en Linux, Windows o GPUs NVIDIA.
- La licencia es Apache 2.0, que permite uso comercial y redistribucion con atribucion y aviso de licencia; sin embargo, el modelo base podria tener condiciones adicionales no reflejadas en este repositorio (no verificables con la informacion disponible).
- El repositorio registra 0 descargas y 0 likes: no hay evidencia publica de adopcion ni de pruebas por terceros.
- No hay declaracion de pipeline, lo que puede dificultar el uso automatizado con herramientas estandar de Hugging Face.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/monokern/wolfgang-cohere-transcribe-2-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion Core ML de Fluid Inference: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Aplicacion Wolfgang: https://monokern.app/wolfgang-transcription
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
