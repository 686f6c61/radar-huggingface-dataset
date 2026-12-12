# AxonPod/voxalign-xlsr-53-dutch

## Resumen

voxalign-xlsr-53-dutch es un modelo de alineamiento forzado (forced alignment) para neerlandes publicado por AxonPod. No transcribe audio: recibe una grabacion junto con el texto exacto que se pronuncia en ella y devuelve el instante de inicio y fin de cada palabra. Es, por tanto, una herramienta de sincronizacion temporal, no un sistema ASR.

Tecnicamente es una conversion del modelo jonatasgrosman/wav2vec2-large-xlsr-53-dutch (arquitectura wav2vec2-large, unos 300 millones de parametros) a pesos de 16 bits en formato Burn, sin reentrenamiento adicional. El autor lo ha empaquetado para que funcione con voxalign, un programa y libreria en Rust que ejecuta todo el proceso en local sobre GPU (Metal, Vulkan, CUDA) o CPU, sin dependencias de Python ni servicios en la nube.

Su relevancia es practica: cubre una necesidad concreta del pipeline de subtitulado, audiolibros y creacion de datasets de voz, donde ya se dispone de la transcripcion y solo falta la marca temporal por palabra. La licencia Apache-2.0, heredada del modelo original, facilita su integracion en productos comerciales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + encoder de autoatencion), convertido a Burn |
| Parametros totales | aproximadamente 300 M (heredados de wav2vec2-large-xlsr-53) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la implementacion de voxalign) |
| Tipos de cuantizacion | pesos de 16 bits (FP16/BF16 segun backend); no se documentan otras cuantizaciones |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16-bit); tamano del repositorio 0,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es wav2vec2-large-xlsr-53, un encoder de voz preentrenado sobre 53 idiomas con XLSR (cross-lingual speech representations) y afinado por Jonatas Grosman para reconocimiento de voz en neerlandes. Sobre esa base, voxalign lo emplea para alineamiento forzado: se calculan las emisiones del encoder y se aplica una busqueda de caminos (tipicamente CTC) restringida al texto de entrada para obtener los limites temporales de cada palabra.

La conversion realizada por AxonPod consiste en transformar los pesos originales a 16 bits en el formato de Burn, sin entrenamiento adicional ni ajuste fino. No se documentan en la informacion disponible detalles sobre el dataset de alineamiento, el numero de tokens de entrenamiento ni el uso de RLHF o DPO, ya que no hubo fase de entrenamiento propia. La innovacion tecnica relevante no esta en el modelo sino en el runtime: voxalign permite ejecutar la inferencia en Rust sobre Metal, Vulkan y CUDA, eliminando la dependencia de Python y de infraestructura en la nube.

## Capacidades

- Alineamiento forzado a nivel de palabra: dada una grabacion y su transcripcion, devuelve inicio y fin de cada palabra.
- Sincronizacion de subtitulos con precision temporal cuando se dispone del guion o del dialogo en texto.
- Segmentacion de grabaciones largas en unidades (frases, palabras) para construir datasets de voz.
- Generacion de marcas temporales para resaltado de texto en audiolibros y canciones.
- Ejecucion local en GPU (Metal, Vulkan, CUDA) o CPU mediante el binario y la libreria Rust de voxalign.
- No realiza transcripcion automatica: requiere el texto de entrada de forma obligatoria.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del alineamiento.

## Casos de uso

- Subtitulado de cine y video con guion previo: se pasa el audio y el texto del dialogo a voxalign y se obtienen los tiempos por palabra para generar subtitulos sincronizados sin ajuste manual.
- Resaltado de texto en audiolibros: el modelo proporciona los limites temporales de cada palabra, lo que permite iluminar el texto a medida que se reproduce la narracion.
- Karaoke y letras sincronizadas: con la letra como texto de entrada, se obtienen las marcas de cada palabra para animaciones o visualizaciones en reproductores.
- Creacion de datasets de voz: se trocean grabaciones largas en segmentos por frase o palabra, lo que facilita la anotacion y el entrenamiento de modelos ASR o TTS.
- Control de calidad de transcripciones: comparando los tiempos alineados con la duracion real se detectan omisiones o desajustes en transcripciones existentes.
- Investigacion en fonetica y prosodia: la alineacion por palabra permite medir duraciones y pausas en corpus de habla neerlandesa de forma reproducible y local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en 16 bits para un modelo de aproximadamente 300 M de parametros, mas el coste de las activaciones sobre la ventana de audio.
- GPU recomendadas: cualquier GPU con soporte Metal, Vulkan o CUDA; una RTX 4090 o A100 es sobredimensionada para este modelo, que prioriza compatibilidad sobre rendimiento bruto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta e incluso en GPUs integradas con soporte Vulkan o Metal.
- Opciones de despliegue: binario y libreria voxalign (Rust); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxalign-xlsr-53-dutch | aproximadamente 300 M | no disponible | Alineamiento forzado (nl) | Apache-2.0 | Hugging Face, runtime voxalign |
| jonatasgrosman/wav2vec2-large-xlsr-53-dutch | aproximadamente 300 M | no disponible | ASR (nl) | Apache-2.0 | Hugging Face, transformers |
| voxalign-mms-300m | aproximadamente 300 M | no disponible | Alineamiento forzado multilingue | CC-BY-NC-4.0 | Hugging Face, runtime voxalign |

La diferencia clave frente al modelo de Grosman es la funcion: aquel transcribe, este alinea. Frente a voxalign-mms-300m, la variante neerlandesa ofrece licencia Apache-2.0 (uso comercial permitido), mientras que la multilingue queda restringida a uso no comercial por su licencia CC-BY-NC-4.0.

## Limitaciones y advertencias

- Requiere el texto exacto de lo pronunciado; no transcribe ni tolera bien discrepancias grandes entre audio y texto.
- Solo cubre neerlandes; para otros idiomas debe usarse el modelo voxalign correspondiente.
- Al derivar de un modelo afinado sobre corpus de habla, puede heredar sesgos acusticos hacia determinados acentos, registros o calidades de grabacion.
- El alineamiento puede degradarse con ruido de fondo, solapamiento de hablantes o musica, ya que no esta disenado para separar fuentes.
- No se documentan limites de duracion de audio; grabaciones muy largas pueden requerir segmentacion previa.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia publica de calidad en produccion.
- El formato Burn limita el uso a la herramienta voxalign; no es directamente cargable con transformers ni con runtimes Python estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-dutch
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-dutch
- Runtime Burn: https://burn.dev
- Modelo multilingue voxalign: https://huggingface.co/AxonPod/voxalign-mms-300m
