# Ilba/whisper-large-v3-turbo_timestamped-webgpu-ios

## Resumen

Ilba/whisper-large-v3-turbo_timestamped-webgpu-ios es un repackaging del modelo Whisper large-v3-turbo de OpenAI (licencia MIT) en formato ONNX y cuantizacion `q4f16`, optimizado para ejecutarse en navegadores con WebGPU, incluido Safari en iOS. El autor parte de los pesos ya cuantizados y con marcas de tiempo a nivel de palabra de `onnx-community/whisper-large-v3-turbo_timestamped` (revision `b3f77bf9a8c4d5ea3415827033d1ffea7955fd9a`) y los reorganiza para que quepan en el navegador de un telefono.

La modificacion principal es doble: por un lado, los pesos se separan en archivos `.onnx_data` para que ONNX Runtime Web los envie directamente a la GPU sin copiar todo el modelo por su memoria interna (se carga con `use_external_data_format: true`); por otro, el encoder se trocea en ocho archivos de cuatro capas cada uno (`onnx-split/`), ejecutados secuencialmente con retorno al CPU entre partes, para evitar que Safari mate el proceso GPU cuando una tarea excede los 3 segundos. La carpeta `onnx/` contiene el encoder sin trocear para navegadores sin ese limite.

El repositorio ocupa 0,9 GB y esta pensado para tareas de reconocimiento automatico del habla (ASR) con marcas de tiempo por palabra, en un unico paso y sin servidor. Su relevancia radica en que permite inferencia ASR de un modelo de la familia Whisper large en WebGPU dentro de un navegador movil con memoria de GPU limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, arquitectura original de OpenAI) |
| Parametros totales | no disponible (el repositorio pesa 0,9 GB en cuantizacion q4f16; no se indica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun la medicion del autor) |
| Tipos de cuantizacion | q4f16 (encoder y decoder combinados) |
| Idiomas soportados | no disponible en la informacion proporcionada (hereda los de Whisper large-v3-turbo, aunque no se lista en la ficha) |
| Licencia | MIT |
| Formato de pesos | ONNX (con external data `.onnx_data`); version troceada en `onnx-split/` (8 archivos de 4 capas) y version unica en `onnx/` |
| Libreria | transformers.js |
| Pipeline | automatic-speech-recognition |
| Modelo base | onnx-community/whisper-large-v3-turbo_timestamped |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo de OpenAI: un encoder y un decoder transformer disenados para transcripcion automatica del habla, con prediccion de marcas de tiempo a nivel de palabra. El autor no ha reentrenado ni modificado los pesos: mantiene los mismos valores y resultados que el modelo base `onnx-community/whisper-large-v3-turbo_timestamped`, del que toma la cuantizacion `q4f16`.

La innovacion tecnica de este repositorio es de despliegue, no de aprendizaje: los pesos se almacenan en archivos `.onnx_data` externos que ONNX Runtime Web transfiere a la GPU directamente desde archivo, y el encoder se parte en ocho segmentos de cuatro capas para respetar el limite de 3 segundos del proceso GPU de Safari en iOS. El decoder se entrega fusionado (*merged decoder*). Para ello se carga con `use_external_data_format: true`. El autor reporta que en un iPhone 17 Pro Max con Safari, WebGPU y la compilacion JSPI de ONNX Runtime Web se procesan 30 s de audio en unos 20 s usando aproximadamente 1 GB de buffers de GPU.

No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO), por lo que se considera no disponible en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo inferencia sobre audio de hasta 30 s por segmento.
- Generacion de marcas de tiempo a nivel de palabra (*word timestamps*) gracias a las cabeceras de alineamiento del modelo base.
- Ejecucion local en navegador con transformers.js y WebGPU, sin necesidad de backend.
- Compatibilidad con el formato ONNX external data para carga directa en GPU.
- Ejecucion troceada del encoder (`onnx-split/`) para entornos con limites estrictos de tiempo en el proceso GPU (Safari en iOS).
- Version de encoder sin trocear (`onnx/`) para navegadores sin ese limite.
- Capacidades de traduccion o multilingues: no disponibles de forma explicita en la informacion proporcionada.
- No se menciona soporte de tool calling, agentes ni vision.

## Casos de uso

- Dictado y transcripcion en aplicaciones web moviles: al cargar el modelo con `use_external_data_format: true` y WebGPU, una PWA puede transcribir notas de voz directamente en el telefono sin enviar audio a un servidor, usando el encoder troceado para sobrevivir a los limites de Safari en iOS.
- Subtitulado de videos cortos con marcas por palabra: las marcas de tiempo por palabra permiten generar subtitulos alineados y resaltar la palabra activa en reproductores web, con una ventana de 30 s por segmento que cubre clips cortos sin trocear el audio.
- Busqueda sobre grabaciones: al disponer de timestamps por palabra, es posible indexar reuniones o clases y devolver fragmentos exactos para consultas de busqueda dentro de un navegador.
- Herramientas de accesibilidad en paginas web: transcripcion en tiempo real de audio capturado por el microfono en el cliente, mostrando el texto en un panel de subtitulos sin dependencia de servicios externos.
- Prototipado de aplicaciones ASR sin infraestructura: el investigador o desarrollador puede evaluar Whisper large-v3-turbo en cuantizacion q4f16 directamente en un navegador de escritorio utilizando `onnx/`, sin desplegar servidores ni contenedores.
- Transcripcion en entornos con privacidad estricta: al ejecutarse integramente en el dispositivo, evita enviar contenido sensible (entrevistas, llamadas, notas medicas) a terceros, lo cual encaja en aplicaciones de salud o legal con requisitos de confidencialidad.
- Comparacion de calidad de cuantizacion en el borde: al compartir pesos con el modelo base, sirve como referencia para validar si la cuantizacion `q4f16` mantiene resultados aceptables antes de integrar un modelo mayor en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es una medicion aproximada en iPhone 17 Pro Max con Safari, WebGPU y la compilacion JSPI de ONNX Runtime Web: 30 s de audio procesados en unos 20 s, con un uso aproximado de 1 GB de buffers de GPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica aproximadamente 1 GB de buffers de GPU en un iPhone 17 Pro Max con la cuantizacion `q4f16` y el encoder troceado.
- GPU recomendadas: entornos con WebGPU (incluido Safari en iOS y Chrome/Edge en escritorio). No se especifican modelos de GPU dedicadas.
- Compatibilidad con GPU de consumo: el autor reporta ejecucion en un telefono (iPhone 17 Pro Max), por lo que cabe en GPU integrada o movil con soporte WebGPU.
- Opciones de despliegue: transformers.js con ONNX Runtime Web (compilacion JSPI para el caso de Safari en iOS). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 30 s de audio en unos 20 s en un iPhone 17 Pro Max con Safari, WebGPU y JSPI. No se ofrecen cifras para otros dispositivos.
- Almacenamiento: 0,9 GB de repositorio; debe considerarse el espacio en disco/navegador para los archivos `.onnx_data` y las dos variantes del encoder (`onnx` y `onnx-split`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ilba/whisper-large-v3-turbo_timestamped-webgpu-ios | no disponible (repo 0,9 GB en q4f16) | no disponible (ventana de audio de 30 s) | ~30 s de audio en ~20 s en iPhone 17 Pro Max con WebGPU | MIT | Hugging Face, transformers.js |
| onnx-community/whisper-large-v3-turbo_timestamped | no disponible en esta ficha | no disponible | base del anterior, mismos pesos y resultados | MIT (heredado de Whisper de OpenAI) | Hugging Face, ONNX |
| Whisper large-v3-turbo de OpenAI | no disponible en esta ficha | no disponible | no disponible en esta ficha | MIT | Repositorio GitHub de OpenAI |

Los tres modelos comparten pesos y resultados; las diferencias estan en el empaquetado ONNX, la cuantizacion `q4f16` y el troceado del encoder para WebGPU en iOS, junto con las mediciones de rendimiento proporcionadas por el autor del repackaging.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido, musica o voz lejana; el autor no aporta datos de evaluacion de calidad tras la cuantizacion `q4f16`.
- Limitaciones de contexto e idioma: no se documentan en la ficha los idiomas soportados ni las restricciones especificas de contexto mas alla de la ventana de audio de 30 s por segmento.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; conviene citar a OpenAI y mantener el aviso de licencia original.
- Caveat de produccion: la cuantizacion `q4f16` puede degradar ligeramente la precision frente a los pesos originales en fp16/fp32, aunque el autor afirma mantener los mismos resultados que el modelo base.
- Caveat de plataforma: en Safari (iOS) es necesario usar el encoder troceado (`onnx-split/`) y ejecutar las partes en secuencia con retorno al CPU entre ellas; en otros navegadores puede usarse el encoder unico (`onnx/`). El limite de 3 segundos del proceso GPU de Safari condiciona cualquier modificacion del pipeline.
- Caveat de memoria: aproximadamente 1 GB de buffers de GPU en un iPhone 17 Pro Max es un consumo alto para dispositivos con menos memoria de GPU; conviene medir en cada objetivo antes de publicar.
- Caveat de modelo base: no se ha verificado en la informacion disponible si el troceado y los archivos `.onnx_data` mantienen exactamente los mismos resultados en todos los navegadores; el autor afirma que si en el modelo de origen.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Ilba/whisper-large-v3-turbo_timestamped-webgpu-ios
- Modelo base: https://huggingface.co/onnx-community/whisper-large-v3-turbo_timestamped
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, demos o repositorios) que puedan citarse.
