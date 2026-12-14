# anusoft/konjac-nano-zh-4-coreml

## Resumen

Konjac Nano zh-4 para Core ML es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, adaptada y cuantizada por el usuario anusoft para su ejecución nativa en dispositivos Apple mediante Core ML. El paquete está especializado en mandarín (zh) y deriva de una cuantización Q8 previa de FluidInference, sobre la que se ha aplicado una mezcla de precisión: codificador denso en INT4, convoluciones en INT8 y decodificador en INT4. No se ha realizado entrenamiento adicional; se trata exclusivamente de una conversión y compresión de pesos.

El modelo resuelve la transcripción de voz a texto en mandarín sobre hardware Apple, con un enfoque claro en eficiencia: el paquete ocupa 0,3 GB y el footprint máximo medido durante la inferencia es de aproximadamente 634 MB. La variante zh-4 conserva el vocabulario original completo del modelo base, a diferencia de otras variantes que especializan por sistema de escritura. Es relevante para desarrolladores que necesitan ASR local, sin conexión y con baja latencia en macOS, iOS o iPadOS, evitando el coste y la dependencia de servicios en la nube.

La información disponible sobre arquitectura interna, número de parámetros y longitud de contexto es limitada: la model card no detalla estos extremos del modelo base, por lo que varios campos de la ficha se indican como no disponibles. Los datos de rendimiento publicados se limitan a una partición de prueba propia del autor (Konjac Mac test split, 40 enunciados por idioma, 14 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de reconocimiento del habla (derivado de CohereLabs/cohere-transcribe-2.0-nano); codificador denso y decodificador con frontend mel; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona 2160 tokens) |
| Tipos de cuantizacion | Codificador denso INT4, convoluciones INT8, decodificador INT4 (mezcla de precisión) |
| Idiomas soportados | Chino mandarín (zh); puede emitir otros idiomas de forma residual |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes compilables en dispositivo Apple); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML del modelo base CohereLabs/cohere-transcribe-2.0-nano, que a su vez es un sistema de ASR con frontend mel y decodificador greedy con caché. La cadena de derivación es explícita: parte de la cuantización Q8 publicada por FluidInference (cohere-transcribe-2.0-nano-coreml) y aplica una compresión mixta adicional: INT4 en el codificador denso, INT8 en las convoluciones y INT4 en el decodificador. El paquete incluye los ficheros routing.json y vocab.json con el prompt local, el ancho de logits y los identificadores de token necesarios para la decodificación.

No se ha realizado entrenamiento adicional ni ajuste fino: la model card indica explícitamente "No additional training". Por tanto, no hay datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO, ya que esos datos pertenecen al modelo base y no se reproducen en esta ficha. La innovación técnica destacable es la mezcla de cuantización por componente (INT4/INT8) orientada a minimizar el footprint en memoria manteniendo la precisión del decodificador, junto con la compilación obligatoria de ambos paquetes en el dispositivo Apple de destino.

## Capacidades

- Reconocimiento automático del habla en chino mandarín a partir de audio de 16 kHz mono.
- Transcripción con el frontend mel original del modelo base y decodificación greedy con caché.
- Conservación del vocabulario original completo en esta variante (a diferencia de otras variantes especializadas por sistema de escritura).
- Emisión residual de otros idiomas, aunque el modelo está especializado en zh.
- Ejecución local en dispositivos Apple mediante Core ML, sin dependencia de red.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en mandarín en macOS: el modelo procesa audio de 16 kHz mono y devuelve texto con una mediana de 719 ms por clip completado, adecuado para dictado y actas en local.
- Subtitulado de contenido audiovisual en chino: con un RTF de 0,0707, el modelo transcribe aproximadamente 14 segundos de audio por cada segundo de cómputo, lo que permite generar subtítulos de forma casi interactiva.
- Aplicaciones iOS/iPadOS de accesibilidad: al compilarse en el dispositivo y ocupar un footprint máximo de 634 MB, puede integrarse en apps de dictado o lectura de voz sin enviar audio a servidores externos.
- Procesamiento por lotes de archivos de audio en un Mac: la baja latencia p95 (1628 ms) permite encolar transcripciones de clips cortos en pipelines locales de datos.
- Asistentes de voz privados: al no requerir conexión, encaja en escenarios con requisitos de privacidad donde el audio no puede salir del dispositivo.
- Investigación en ASR de bajo consumo: sirve como referencia para estudiar el impacto de la cuantización mixta INT4/INT8 en la tasa de error de caracteres en mandarín (CER del 8,87 % en la partición de prueba del autor).

## Benchmarks y rendimiento

Datos publicados en la model card (Konjac Mac test split, 40 enunciados por idioma, 14 de diciembre de 2026; tiempos medidos sobre clips completos; iPhone e iPad no medidos):

| Metrica | Valor |
|---|---|
| CER en mandarín | 8,87 % |
| Latencia mediana | 719,1 ms |
| Latencia p95 | 1628,4 ms |
| RTF | 0,0707 |
| Footprint máximo | 634 243 664 bytes (aprox. 634 MB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones directas con otros sistemas ASR.

## Requisitos de hardware

- Footprint máximo medido en inferencia: aproximadamente 634 MB, según la model card.
- Tamaño del repositorio: 0,3 GB, lo que facilita el despliegue en dispositivos con almacenamiento limitado.
- Hardware objetivo: dispositivos Apple (Mac, iPhone, iPad) con soporte Core ML; los paquetes deben compilarse en el dispositivo de destino.
- No se documentan requisitos de VRAM para GPU NVIDIA ni compatibilidad con A100, H100 o RTX 4090, ya que el formato es Core ML.
- Opciones de despliegue: exclusivamente Core ML; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 719,1 ms y p95 de 1628,4 ms por clip en Mac; RTF de 0,0707. No hay datos de rendimiento en iPhone o iPad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Konjac Nano zh-4 Core ML | no disponible | no disponible (2160 tokens mencionados) | CER mandarín 8,87 % en test propio | Apache 2.0 | Core ML para Apple |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| FluidInference/cohere-transcribe-2.0-nano-coreml (Q8) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Core ML, Q8 |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría; la comparación se limita a la cadena de derivación documentada.

## Limitaciones y advertencias

- Modelo especializado en mandarín; el rendimiento en otros idiomas es residual y no está evaluado.
- CER del 8,87 % en la partición de prueba del autor implica un margen de error apreciable en producción, especialmente en audio ruidoso o con acentos no representados.
- Los benchmarks proceden de una partición propia de 40 enunciados por idioma; no hay validación independiente ni mediciones en iPhone o iPad.
- No se debe mezclar paquetes entre variantes: la model card advierte explícitamente contra combinar packs distintos.
- Requiere audio de 16 kHz mono y el frontend mel original; desviarse de ese formato puede degradar la transcripción.
- La compilación debe realizarse en el dispositivo Apple de destino, lo que añade un paso de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar NOTICE.txt y LICENSE.txt incluidos en el repositorio.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento con dialectos del chino distintos del mandarín estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anusoft/konjac-nano-zh-4-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cuantización Q8 de origen: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e/q8
