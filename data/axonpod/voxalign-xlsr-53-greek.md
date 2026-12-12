# AxonPod/voxalign-xlsr-53-greek

## Resumen

voxalign-xlsr-53-greek es un modelo de alineamiento forzado (forced alignment) para griego moderno, publicado por AxonPod como parte de la familia voxalign. No es un modelo de reconocimiento automatico del habla: recibe una grabacion de audio junto con la transcripcion exacta de lo que se dice en ella y devuelve las marcas temporales de inicio y fin de cada palabra. Resuelve, por tanto, el problema de sincronizar texto y audio cuando ya se dispone del texto.

Tecnicamente es una conversion del modelo jonatasgrosman/wav2vec2-large-xlsr-53-greek a pesos de 16 bits en formato Burn, sin reentrenamiento adicional. La arquitectura subyacente es wav2vec2-large con preentrenamiento XLSR-53 (multilingue), afinada originalmente para griego y aqui reconfigurada para su uso con la herramienta voxalign, un programa y libreria en Rust que ejecuta todo el proceso en local sobre GPU (Metal, Vulkan, CUDA) o CPU, sin dependencias de Python ni servicios en la nube.

Su relevancia es practica: cubre un hueco en el ecosistema de alineamiento forzado para griego con una licencia permisiva (Apache-2.0) y un binario nativo de bajo peso (0,6 GB de repositorio), lo que facilita el despliegue en entornos de produccion sin infraestructura Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + auto-atencion sobre representaciones de audio), preentrenamiento XLSR-53 |
| Parametros totales | no disponible (el modelo base wav2vec2-large ronda los 300M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 16 bits (16-bit Burn); no se detallan otras variantes |
| Idiomas soportados | griego (el) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16-bit), convertidos desde el modelo base de Hugging Face |
| Tamano del repositorio | 0,6 GB |
| Tarea | Alineamiento forzado (no transcripcion) |
| Modelo base | jonatasgrosman/wav2vec2-large-xlsr-53-greek |
| Libreria | voxalign |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-large con preentrenamiento XLSR-53, un esquema de representaciones de audio auto-supervisadas entrenadas sobre habla multilingue que proporciona representaciones acusticas robustas para lenguas con pocos recursos. Sobre esa base, el modelo original de Jonatas Grosman fue afinado para griego; la version de AxonPod es una conversion de esos pesos a 16 bits en formato Burn, sin entrenamiento adicional ni ajuste fino posterior.

La innovacion relevante no esta en el modelo en si, sino en el runtime: voxalign es un programa y libreria en Rust que ejecuta el alineamiento completamente en local, sobre GPU (Metal, Vulkan, CUDA) o CPU, sin Python ni servicios en la nube. La conversion a Burn permite integrar el modelo en pipelines nativos y reducir la dependencia de stacks de aprendizaje profundo basados en Python. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF o DPO, ya que el modelo no fue reentrenado por AxonPod.

## Capacidades

- Alineamiento forzado de audio y texto: devuelve el tiempo de inicio y fin de cada palabra de una transcripcion dada.
- Sincronizacion de subtitulos con dialogos cuando se dispone del texto.
- Resaltado de texto sincronizado para audiolibros o canciones.
- Segmentacion de grabaciones largas en frases o palabras, util para construir datasets de voz.
- Ejecucion local en GPU (Metal, Vulkan, CUDA) o CPU mediante la herramienta voxalign.
- Integracion como libreria Rust en pipelines propios.
- No realiza transcripcion automatica: requiere el texto de entrada.
- Capacidades multilingues limitadas al griego en este modelo concreto (la familia incluye variantes para otros idiomas y un modelo multilingue MMS-300M con licencia distinta).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del alineamiento.

## Casos de uso

- Sincronizacion de subtitulos en cine y video: partiendo del guion o la transcripcion, el modelo genera las marcas temporales por palabra para producir subtitulos ajustados al habla, evitando el coste de un ASR completo cuando el texto ya existe.
- Audiolibros con resaltado sincronizado: se alinea el texto del libro con la narracion para resaltar la palabra o frase que se esta reproduciendo, aprovechando que el texto esta disponible de antemano.
- Karaoke y letras sincronizadas: alineamiento de la letra de una cancion con la grabacion para animaciones palabra a palabra.
- Construccion de datasets de voz: segmentacion automatica de grabaciones largas en utterances o palabras con marcas temporales precisas, lo que acelera la anotacion para entrenamiento de modelos ASR o TTS.
- Investigacion fonetica y prosodia: extraccion de duraciones y limites de palabras para analisis acustico, al ejecutarse en local y permitir procesar corpus sin enviar audio a la nube.
- Herramientas de accesibilidad: generacion de transcripciones sincronizadas o navegacion por audio basada en texto para personas con discapacidad auditiva o cognitiva.
- Procesamiento por lotes en servidores sin Python: al ser una libreria Rust con soporte CUDA/Vulkan/Metal, encaja en pipelines de produccion nativos donde no se quiere desplegar un stack de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB y los pesos son de 16 bits, por lo que la huella en memoria es moderada y compatible con GPU de consumo.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Metal (Apple), Vulkan y CUDA, lo que cubre GPUs de consumo y de datacenter.
- Cabe en GPU de consumo: si, dado el tamano del repositorio y el uso de pesos de 16 bits; no se detallan modelos minimos.
- Opciones de despliegue: herramienta de linea de comandos voxalign (`voxalign --model AxonPod/voxalign-xlsr-53-greek --audio speech.wav --text speech.txt`) y como libreria Rust; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| voxalign-xlsr-53-greek (este) | Griego | wav2vec2-large XLSR-53 (16-bit Burn) | Apache-2.0 | Burn | Conversion sin reentrenamiento; runtime Rust local |
| jonatasgrosman/wav2vec2-large-xlsr-53-greek | Griego | wav2vec2-large XLSR-53 | Apache-2.0 | safetensors (Hugging Face) | Modelo base original; requiere stack Python |
| voxalign-mms-300m | Multilingue | MMS-300M | CC-BY-NC-4.0 | Burn | Variante multilingue de la familia; licencia no comercial |
| Otras variantes voxalign-xlsr-53 (arabe, chino, espanol, etc.) | Varios | wav2vec2-large XLSR-53 | Apache-2.0 | Burn | Misma receta de conversion para otros idiomas |

## Limitaciones y advertencias

- No transcribe: necesita el texto exacto de lo que se dice; si la transcripcion no coincide con el audio, el alineamiento fallara o sera impreciso.
- Solo griego: no cubre otras lenguas; para multilingue existe voxalign-mms-300m, con licencia CC-BY-NC-4.0 (no comercial).
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original y de las dependencias del runtime.
- Sin reentrenamiento: al ser una conversion de pesos, hereda los sesgos y limitaciones del modelo original de Jonatas Grosman.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el alineamiento puede producir marcas temporales incorrectas ante ruido, solapamientos de habla o discrepancias texto-audio.
- No se documentan limites de longitud de audio ni de contexto; conviene validar en grabaciones largas antes de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision en la informacion proporcionada.
- Comunidad y adopcion minimas: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-greek
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-greek
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Runtime Burn: https://burn.dev
- Variante multilingue: https://huggingface.co/AxonPod/voxalign-mms-300m
