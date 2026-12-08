# Lucasgitguy-co/LvW-Clone-GGUF

## Resumen

LvW-Clone-GGUF es la versión en formato GGUF del modelo LvW-Clone, un limpiador de voz (speech enhancement) orientado a preprocesar audio ruidoso antes de una etapa de clonación de voz. Lo desarrolla Lucas Van De Weerd bajo el identificador Lucasgitguy-co y se distribuye con licencia Apache-2.0. El modelo es deliberadamente pequeño: 2.382.659 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos ligeros ejecutables en CPU y en navegador.

La relevancia de esta ficha no está en el rendimiento bruto, sino en su función como componente de un pipeline: la model card indica que el archivo f16 se usa en el navegador (WebAssembly y WebGPU) mediante el proyecto webia, por delante de la clonación de voz de ZONOS3-Mini. Es, por tanto, una pieza de infraestructura de audio más que un modelo generativo de propósito general.

Conviene señalar desde el principio que el propio autor declara un «release gate» fallido: la clonación a partir de la muestra limpiada no superó a la clonación a partir de la muestra ruidosa en similitud de hablante. El modelo se publica, pero con esa advertencia explícita en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RE-USE (familia de modelos de 4 bloques, según audio.cpp); arquitectura exacta no disponible |
| Parámetros totales | 2.382.659 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f32 y f16 (archivos GGUF publicados) |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | Apache-2.0 (pesos derivados de RE-USE de NVIDIA, OpenMDW-1.1) |
| Formato de pesos | GGUF (safetensors como dato de parámetros del modelo base) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RE-USE, según la referencia de audio.cpp a modelos RE-USE de 4 bloques cargados con el parche audiocpp-reuse-depth.patch del repositorio re-use-lite. Los pesos derivan del modelo RE-USE de NVIDIA, distribuido bajo OpenMDW-1.1, cuya copia de licencia se incluye en el archivo LICENSE-OpenMDW del repositorio. No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni sobre si hubo etapas de ajuste fino con preferencias humanas.

La innovación técnica destacable no está en el entrenamiento sino en el empaquetado y el despliegue: la conversión a GGUF permite ejecutar el limpiador con audio.cpp tanto en CPU como en navegador con WebAssembly y WebGPU. La model card reporta la fidelidad de la conversión frente a la implementación en PyTorch: el archivo f32 alcanza una diferencia mínima/media de 65,9/74,5 dB y el f16 de 63,5/64,4 dB, lo que indica una cuantización muy fiel al original.

## Capacidades

- Limpieza y mejora de voz (speech enhancement) sobre audio de entrada ruidoso, con salida en formato audio-a-audio.
- Preprocesado para clonación de voz: se sitúa delante de la etapa de clonación de ZONOS3-Mini en el pipeline de webia.
- Ejecución en CPU mediante audio.cpp, con tarea s2s y familia reuse.
- Ejecución en navegador con WebAssembly y WebGPU (Chromium con WebGPU probado en Apple M4).
- Procesamiento de muestras cortas: en la prueba en navegador se limpiaron muestras de 3 a 11 segundos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual; el modelo opera sobre audio, no sobre texto.

## Casos de uso

- Preprocesado en pipelines de clonación de voz: colocar el limpiador antes del modelo de clonación para reducir ruido de fondo en la muestra de referencia. Es el uso previsto por el autor, aunque la model card advierte de que la puerta de calidad no se superó en similitud de hablante.
- Limpieza de grabaciones en el navegador: integración con webia para procesar audio de micrófono en tiempo de ejecución en Chromium con WebGPU, sin enviar el audio a un servidor.
- Herramienta de escritorio ligera: uso con audio.cpp en CPU para limpiar ficheros WAV por lotes en equipos sin GPU, dado el reducido tamaño del modelo (4,8 MiB en f16).
- Prototipado de cadenas de audio: servir como etapa de preprocesado en experimentos de voz donde se quiera evaluar el efecto de la limpieza sobre etapas posteriores (reconocimiento, clonación, diarización).
- Aplicaciones offline o embebidas: el tamaño en f16 (4,8 MiB) permite incluirlo en aplicaciones de escritorio o móviles con presupuesto de memoria muy ajustado.
- Evaluación comparativa de limpiadores: usar los dos archivos publicados (f32 y f16) como referencia de fidelidad de cuantización frente a PyTorch en experimentos de conversión.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Sí reporta métricas de fidelidad de la conversión y de latencia en navegador:

| Métrica | Valor |
|---|---|
| Diferencia f32 frente a PyTorch (mín. / media) | 65,9 / 74,5 dB |
| Diferencia f16 frente a PyTorch (mín. / media) | 63,5 / 64,4 dB |
| Latencia en Chromium + WebGPU (Apple M4), muestras de 3 a 11 s | 1,3 a 4,4 s |
| Diferencia en navegador frente a salida de PyTorch | 28 a 46 dB |
| Resultado de la puerta de calidad | Fallida: la clonación desde la muestra limpia no supera a la clonación desde la muestra ruidosa en similitud de hablante |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,38 millones de parámetros y pesos f16 de 4,8 MiB, el modelo cabe holgadamente en cualquier GPU consumer y en memoria de sistema.
- GPU recomendadas: no se especifican modelos concretos; la prueba documentada se realizó en un Apple M4 con WebGPU.
- Cabe en GPU consumer: sí, por tamaño; cualquier GPU integrada o dedicada reciente es suficiente. También funciona en CPU.
- Opciones de despliegue: audio.cpp (CLI audiocpp_cli con tarea s2s, familia reuse y backend cpu), y en navegador mediante WebAssembly/WebGPU a través de webia. Requiere el parche audiocpp-reuse-depth.patch de re-use-lite para cargar modelos RE-USE de 4 bloques.
- Latencia y throughput: en navegador con WebGPU sobre Apple M4, entre 1,3 y 4,4 s para muestras de 3 a 11 s. No se documenta throughput en CPU ni en GPU dedicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros limpiadores de voz en la información proporcionada. Como referencia estructural, el modelo base LvW-Clone (del mismo autor) es el punto de comparación natural, y los pesos derivan de RE-USE de NVIDIA. No hay datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| LvW-Clone-GGUF | 2.382.659 | GGUF (f32, f16) | Apache-2.0 | Esta ficha; puerta de calidad fallida |
| LvW-Clone | no disponible | safetensors | Apache-2.0 | Modelo base del que deriva esta conversión |
| RE-USE (NVIDIA) | no disponible | no disponible | OpenMDW-1.1 | Origen de los pesos según la model card |

## Limitaciones y advertencias

- La puerta de calidad declarada por el autor está fallida: la clonación desde la muestra limpiada no mejora la similitud de hablante respecto a la muestra ruidosa. No debe asumirse una mejora en pipelines de clonación sin validación propia.
- El modelo es un limpiador de audio, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se documentan sesgos, pero al derivar de pesos de RE-USE de NVIDIA hereda las características y posibles sesgos de ese modelo base.
- Riesgo de artefactos de audio: la limpieza puede introducir distorsión; la diferencia de 28 a 46 dB frente a PyTorch en navegador indica que la salida no es idéntica a la implementación de referencia.
- Idiomas soportados no documentados; el comportamiento en lenguas distintas del inglés no está caracterizado.
- Restricciones de licencia: el código y los pesos se distribuyen como Apache-2.0, pero los pesos derivan de RE-USE bajo OpenMDW-1.1; es necesario revisar NOTICE y LICENSE-OpenMDW antes de un uso comercial.
- El autor declara no estar afiliado ni respaldado por Zyphra, NVIDIA ni Inworld.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo de 0,0 GB; la adopción y el mantenimiento son inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Clone-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Clone
- audio.cpp: https://github.com/0xShug0/audio.cpp
- webia: https://github.com/Gitguy268/webia
- re-use-lite (parche audiocpp-reuse-depth.patch): https://github.com/Gitguy268/re-use-lite
