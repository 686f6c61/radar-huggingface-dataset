# AxonPod/voxalign-xlsr-53-portuguese

## Resumen

voxalign-xlsr-53-portuguese es un modelo de alineamiento forzado (forced alignment) para portugues, publicado por AxonPod. No transcribe audio: recibe una grabacion junto con el texto que se pronuncia en ella y devuelve las marcas temporales de inicio y fin de cada palabra. Se trata de una conversion del modelo jonatasgrosman/wav2vec2-large-xlsr-53-portuguese a pesos de 16 bits en formato Burn, sin reentrenamiento adicional.

El modelo esta pensado para ejecutarse dentro de voxalign, una herramienta y biblioteca en Rust que realiza el alineamiento en local, sobre GPU (Metal, Vulkan, CUDA) o CPU, sin dependencias de Python ni servicios en la nube. Esto lo hace adecuado para pipelines de subtitulado, sincronizacion de audiolibros y segmentacion de corpus de voz.

La relevancia practica esta en su licencia Apache-2.0 y en su integracion en un ecosistema Rust nativo, que simplifica el despliegue en produccion frente a alternativas basadas en Python. Forma parte de una familia de modelos voxalign que cubre mas de quince idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53), adaptada para alineamiento forzado |
| Parametros totales | no disponible (el modelo base wav2vec2-large ronda los 300M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 16 bits (16-bit Burn); otras cuantizaciones no disponibles |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16-bit); repo de 0.6 GB |

## Arquitectura y entrenamiento

El modelo deriva de jonatasgrosman/wav2vec2-large-xlsr-53-portuguese, un modelo basado en wav2vec2 XLSR-53 fine-tuneado para reconocimiento de voz en portugues. AxonPod lo ha convertido a pesos de 16 bits en formato Burn para su uso con la biblioteca voxalign, sin entrenamiento adicional. La funcion del modelo en este contexto es la de un alineador forzado: dado un audio y su transcripcion, produce las marcas temporales de cada palabra.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original, el numero de tokens, ni sobre el uso de RLHF/DPO, ya que la model card solo documenta la conversion de formato. La innovacion principal no reside en el entrenamiento sino en el empaquetado: pesos Burn de 16 bits ejecutables en GPU y CPU desde Rust, sin Python ni servicios externos.

## Capacidades

- Alineamiento forzado de audio y texto: devuelve inicio y fin de cada palabra.
- No realiza transcripcion; requiere el texto de antemano.
- Ejecucion en local sobre GPU (Metal, Vulkan, CUDA) o CPU mediante voxalign.
- Integracion como biblioteca Rust y como herramienta de linea de comandos.
- Uso en pipelines de subtitulado y segmentacion de audio.
- Soporte exclusivo del idioma portugues.
- No dispone de tool calling, agentes, vision ni audio mas alla del alineamiento.

## Casos de uso

- Sincronizacion de subtitulos: dado el dialogo en texto y la pista de audio de una pelicula, el modelo genera las marcas temporales por palabra para ajustar los subtitulos con precision.
- Resaltado de audiolibros: con el texto del libro y la narracion, permite resaltar la frase que se esta reproduciendo en tiempo real.
- Karaoke y letras sincronizadas: alinea la letra de una cancion con la grabacion para resaltar la linea activa.
- Segmentacion de corpus de voz: corta grabaciones largas en frases o palabras para construir datasets de habla portuguesa.
- Control de calidad de locuciones: verifica que el audio grabado coincide con el guion y detecta omisiones o desajustes temporales.
- Investigacion fonetica: obtiene tiempos por palabra para analisis de ritmo, pausas y duracion en estudios de habla.
- Edicion de video asistida: localiza fragmentos por palabra para cortes precisos sin transcripcion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo ocupa 0.6 GB en pesos de 16 bits, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU compatible con Metal, Vulkan o CUDA; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del repo (0.6 GB) y el uso de pesos de 16 bits.
- Opciones de despliegue: voxalign (herramienta CLI y biblioteca Rust); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| voxalign-xlsr-53-portuguese | Portugues | wav2vec2 XLSR-53 | Apache-2.0 | Burn 16-bit | Hugging Face |
| jonatasgrosman/wav2vec2-large-xlsr-53-portuguese | Portugues | wav2vec2 XLSR-53 | Apache-2.0 | safetensors/PyTorch | Hugging Face |
| voxalign-xlsr-53-spanish | Espanol | wav2vec2 XLSR-53 | Apache-2.0 | Burn 16-bit | Hugging Face |
| voxalign-mms-300m | Multilingue | MMS 300M | CC-BY-NC-4.0 | Burn 16-bit | Hugging Face |

El modelo original de Jonatas Grosman es la referencia directa y comparte arquitectura y licencia, pero esta pensado para ejecucion en Python; voxalign ofrece el mismo modelo empaquetado para Rust y GPU nativa. La variante en espanol cubre otro idioma con el mismo enfoque, y la multilingue amplia cobertura a costa de una licencia no comercial.

## Limitaciones y advertencias

- Requiere el texto exacto de lo pronunciado; no transcribe ni tolera bien discrepancias grandes entre audio y texto.
- Solo soporta portugues; no es multilingue.
- Al derivar de un modelo de reconocimiento de voz, puede heredar sesgos acusticos del dataset original (variedades dialectales, calidad de grabacion).
- No se documentan metricas de precision temporal ni benchmarks, por lo que el rendimiento real debe validarse en el caso de uso concreto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- El modelo esta pensado para ejecutarse con voxalign; su uso fuera de ese ecosistema no esta documentado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-portuguese
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Biblioteca Burn: https://burn.dev
- Modelo voxalign en espanol: https://huggingface.co/AxonPod/voxalign-xlsr-53-spanish
- Modelo voxalign multilingue: https://huggingface.co/AxonPod/voxalign-mms-300m
