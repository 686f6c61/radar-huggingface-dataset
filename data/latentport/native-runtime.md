# latentport/native-runtime

## Resumen

Este repositorio de Hugging Face, `latentport/native-runtime`, no contiene un modelo de lenguaje. Distribuye binarios nativos precompilados para la biblioteca Python LatentPort, una capa de inferencia que implementa operaciones de estado nativo, incluida la compactacion de KV-cache (state compaction). El autor es Simon P. Villani, a traves de la organizacion LatentPort.

El contenido es relevante para desarrolladores que ejecutan modelos GGUF sobre llama.cpp/ggml en hardware NVIDIA Blackwell (arquitectura SM120, ABI 2), en Windows x64 y Linux x64 con las versiones de CUDA 13.0 y 12.8 respectivamente. El repositorio pesa 0.4 GB y sus archivos se corresponden byte a byte con los builds nativos fijados por LatentPort 0.4.2, verificables mediante recibos SHA-256.

Al tratarse de un artefacto de runtime y no de un modelo, los campos de arquitectura, parametros, contexto y benchmarks no son aplicables. La ficha refleja esta naturaleza y detalla lo que si esta documentado: compatibilidad de plataformas, proceso de instalacion, procedencia de los artefactos y licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de lenguaje; es un runtime nativo de inferencia sobre llama.cpp/ggml) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene binarios, no pesos; los modelos base GGUF se distribuyen aparte) |
| Idiomas soportados | No disponible |
| Licencia | No disponible como campo de la model card. El codigo fuente LatentPort es Apache-2.0; los componentes parcheados de llama.cpp/ggml conservan licencia MIT |
| Formato de pesos | No disponible (artefactos binarios nativos; no hay safetensors ni GGUF en este repositorio) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de binarios nativos precompilados que implementan las operaciones de estado de inferencia de LatentPort, incluida la compactacion de KV-cache. Los binarios se construyen sobre componentes parcheados de llama.cpp y ggml, con ABI 2, y se dirigen de forma especifica a la arquitectura GPU NVIDIA Blackwell SM120.

La matriz de compatibilidad documentada contempla Windows x64 con CUDA 13.0 y Linux x64 con CUDA 12.8, ambos con ABI nativa 2. La trazabilidad se gestiona con `package-native.json` (plataforma, version de CUDA, ABI, tamano en bytes y valores SHA-256 de los archivos seleccionados) y `native-runtime.json` para los archivos antiguos; estos ultimos incluyen `SHA256SUMS.txt` y un `native-build.json` embebido que los archivos nuevos no contienen. Los recibos SHA-256 verifican identidad de los binarios, no la calidad de las respuestas del modelo.

## Capacidades

- Ejecucion de operaciones de estado nativo de inferencia mediante la biblioteca LatentPort.
- Compactacion de KV-cache (state compaction) para gestionar el estado de la inferencia.
- Compatibilidad con el ecosistema llama.cpp/ggml sobre CUDA en GPUs NVIDIA Blackwell SM120.
- Instalacion integrada en el paquete Python `latentport` mediante el subcomando `latentport install-native`.
- Fijado de la descarga nativa a una revision inmutable del repositorio de Hugging Face.
- No incluye capacidades de generacion: el modelo base, los pesos de puente (bridge weights) y los controladores NVIDIA se distribuyen por separado.

## Casos de uso

- Gestion del estado de inferencia en servidores Blackwell: desplegar el runtime nativo en maquinas con GPU SM120 que ejecutan llama.cpp bajo Windows x64 o Linux x64 con las CUDA soportadas.
- Compresion del KV-cache en servicios de chat extensos: aplicar la compactacion de estado para reducir la memoria ocupada por el cache en conversaciones de muchos turnos.
- Integracion en pipelines de Python: instalar el paquete `latentport` y descargar los binarios con `latentport install-native` para fijar una revision reproducible en entornos de produccion.
- Verificacion de cadena de suministro: comprobar con `package-native.json` y los recibos SHA-256 que los binarios en uso coinciden con los builds fijados por LatentPort 0.4.2.
- Mantenimiento de clientes con version fijada: usar los archivos antiguos documentados en `native-runtime.json` para clientes que ya tienen fijadas revisiones anteriores.
- Auditoria de licencias en redistribucion: conservar las notas de Apache-2.0 y MIT de los componentes parcheados de llama.cpp/ggml al empaquetar y distribuir los binarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los recibos SHA-256 verifican identidad de los binarios, no la calidad de las respuestas del modelo.

## Requisitos de hardware

- GPU: NVIDIA Blackwell SM120 (arquitectura documentada y unica soportada por los binarios precompilados).
- Sistemas operativos: Windows x64 con CUDA 13.0 y Linux x64 con CUDA 12.8; ABI nativa 2.
- VRAM estimada para inferencia: no disponible (depende del modelo base, los pesos de puente y la configuracion de KV-cache, que se distribuyen aparte).
- GPU recomendadas: no disponible; los binarios se dirigen a SM120, no se listan modelos concretos.
- Cabeza en GPU de consumo: no disponible. La arquitectura Blackwell incluye tarjetas GeForce de consumo, pero la documentacion no valida modelos concretos.
- Opciones de despliegue: biblioteca Python `latentport` con binarios nativos instalados mediante `latentport install-native`, sobre llama.cpp/ggml con CUDA. Se deben instalar las librerias CUDA y dependencias del backend segun la guia de instalacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo, por lo que no es comparable en parametros, contexto ni rendimiento con modelos de lenguaje. Como runtime, su alternativa natural seria lanzar llama.cpp compilado desde fuente para SM120 u otros backends CUDA, pero no hay datos de rendimiento publicados que permitan comparar en la informacion disponible.

| Aspecto | latentport/native-runtime | llama.cpp compilado desde fuente |
|---|---|---|
| Naturaleza | Binarios nativos precompilados (ABI 2) | Compilacion local |
| Plataformas validadas | Windows x64 (CUDA 13.0), Linux x64 (CUDA 12.8) | Segun la build |
| GPU | NVIDIA Blackwell SM120 | Segun flags de compilacion CUDA |
| Licencia | Apache-2.0 (LatentPort) + MIT (llama.cpp/ggml) | MIT |
| Verificacion de artefactos | SHA-256 en `package-native.json` | No aplica |
| Rendimiento publicado | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo: no genera texto ni resuelve tareas cognitivas; depende de un modelo base y de pesos de puente distribuidos por separado.
- Solo funciona en plataformas y GPU listadas: Windows x64 y Linux x64 con NVIDIA Blackwell SM120 y ABI 2; otras configuraciones requieren compilar y validar un build compatible.
- Requiere instalar CUDA y las dependencias del backend segun la guia; los controladores NVIDIA no se incluyen.
- Los recibos SHA-256 garantizan identidad de los binarios, no calidad de respuestas ni ausencia de defectos.
- Los archivos nuevos no incluyen `native-build.json` embebido; la documentacion de builds antiguos difiere de la actual.
- Licencia del repositorio: la fuente LatentPort es Apache-2.0 y llama.cpp/ggml es MIT; al redistribuir binarios deben conservarse ambas notas. No hay un campo de licencia declarado en la model card.
- Repositorio recien publicado (creado el 2026-11-14) con 0 descargas y 1 like: madurez de la comunidad no verificable.
- El repositorio ocupa 0.4 GB y fija descargas a revisiones inmutables; los clientes deben actualizar el pin al cambiar de version del paquete.
- No hay datos de rendimiento, latencia, sesgos ni alucinacion porque el artefacto no es un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentport/native-runtime
- GitHub del proyecto: https://github.com/LatentPort/latentport
- Instrucciones de compilacion nativa: https://github.com/LatentPort/latentport/tree/main/native
- Paquete en PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentacion de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
