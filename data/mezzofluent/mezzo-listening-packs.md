# Mezzofluent/mezzo-listening-packs

## Resumen

Mezzo listening packs es una coleccion de ocho modelos de reconocimiento de voz exportados a ONNX en precision de 8 bits, uno por idioma (ingles, espanol, frances, aleman, italiano, portugues, ruso y neerlandes), publicada por Mezzofluent el 15 de diciembre de 2026. Cada fichero es una exportacion cuantizada de los modelos wav2vec2-large-xlsr-53 ajustados por Jonatas Grosman sobre `facebook/wav2vec2-large-xlsr-53` de Meta AI, y se usa para alineamiento forzado (forced alignment) de audio frente a texto.

La funcion concreta dentro de la aplicacion Mezzo es la sincronizacion de audiolibros con su libro impreso o electronico: los modelos alinean la pista de voz narrada con el texto para que las palabras se iluminen a medida que el narrador las lee. El repositorio no contiene un pipeline de pipeline_tag declarado; es un conjunto de artefactos de inferencia listos para ONNX Runtime, con un total de 2,8 GB y licencia Apache 2.0.

Su relevancia practica reside en el empaquetado: expone en un unico repositorio ocho modelos de 300 millones de parametros cuantizados a QUInt8, con entradas y salidas homogeneas, lo que simplifica el despliegue multiplataforma de alineamiento fonetico sin depender de PyTorch ni de toolchains de compilacion propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2-large-xlsr-53 con cabeza CTC (clasificacion temporal conexionista) |
| Parametros totales | Aproximadamente 300 millones por fichero (segun el modelo base wav2vec2-large-xlsr-53); valor exacto no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana de entrada depende del tramo de audio procesado, con una salida por cada 20 ms) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8 en operadores MatMul y Gemm) |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, portugues, ruso y neerlandes |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un fichero por idioma, `read_along_<codigo>_int8.onnx`) |

## Arquitectura y entrenamiento

Cada fichero procede de una familia de modelos wav2vec2-large-xlsr-53, cuya arquitectura combina un extractor de caracteristicas convolucional, un codificador de transformador y una cabeza de clasificacion CTC. El modelo base `facebook/wav2vec2-large-xlsr-53` fue preentrenado con el objetivo de enmascaramiento contrastivo sobre audio multilingue (por encima de 50 idiomas) y posteriormente ajustado por Jonatas Grosman en un idioma concreto usando Common Voice y otros corpus de voz abiertos. La salida es un tensor `logits` con una fila cada 20 milisegundos de audio sobre el vocabulario del modelo base (`vocab.json`).

Mezzofluent no ha entrenado modelos propios: ha recopilado exportaciones ONNX de terceros y las ha normalizado. El proceso incluye ONNX Runtime Dynamic Quantization con `weight_type=QUInt8`, limitada a los operadores MatMul y Gemm, aplicada a las exportaciones existentes (espanol, aleman e italiano de XDcobra; frances de Poulpidot; portugues y ruso de onnx-community; ingles de Okello, cuyas transposiciones de pesos se incorporaron y cuyas entradas y salidas se renombraron; neerlandes de XDcobra sin cambios). La entrada esperada es `input_values`, audio mono a 16 kHz normalizado a media cero y varianza unitaria.

## Capacidades

- Reconocimiento de voz (ASR) mediante decodificacion CTC en los ocho idiomas incluidos.
- Alineamiento forzado de audio frente a transcripcion, con resolucion temporal de 20 ms por fotograma, adecuado para resaltar palabras o frases en reproduccion sincronizada.
- Procesamiento por tramos de audio con normalizacion estandarizada (16 kHz, mono, media cero y varianza unitaria).
- Inferencia portatil mediante ONNX Runtime en CPU, GPU y plataformas moviles o de escritorio con backend ONNX compatible.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agentes: es un modelo acustico puro.
- No realiza traduccion ni comprension de texto; se limita a la transcripcion fonetica subyacente del audio.

## Casos de uso

- Sincronizacion de audiolibros con texto: Mezzo usa los modelos para alinear la narracion con el capitulo del libro y que la aplicacion ilumine cada palabra; el horizonte de 20 ms por fotograma ofrece la granularidad necesaria para lectura acompanada.
- Generacion de subtitulos con marcas de tiempo: suministrar audio y transcripcion al modelo para obtener fuerzas de tiempo por token y exportar SRT o WebVTT; es el caso clasico de una cabeza CTC con alineamiento forzado.
- Entrenamiento de sistemas de pronunciacion y correccion fonetica: las probabilidades por fotograma permiten comparar la produccion del usuario con la esperada en aplicaciones de aprendizaje de idiomas.
- Busqueda y anotacion de archivos de audio en archivos historicos: alinear transcripciones existentes con grabaciones de radio, podcast o entrevistas permite crear indices temporales sin pasar por un ASR completo en la nube.
- Verificacion de calidad de locucion en produccion de audio: comprobar que una narracion grabada coincide con el guion y detectar omisiones o cambios de orden mediante la alineacion.
- Transcripcion offline en aplicaciones de escritorio o moviles: el tamano INT8 por idioma y el formato ONNX permiten ejecutar el reconocimiento localmente en dispositivos con recursos limitados.
- Segmentacion de audio en tareas de formacion o accesibilidad: dividir grabaciones largas en frases o palabras activables para navegacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,8 GB en total para ocho ficheros, lo que corresponde aproximadamente a 350 MB por modelo INT8; en ejecucion, la memoria adicional para activaciones es moderada, aunque no se documentan cifras exactas.
- GPU recomendadas: no disponibles de forma especifica en la informacion proporcionada; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3090 o superiores) es compatible.
- Compatibilidad con GPU de consumo: si, los ficheros INT8 de 300 millones de parametros caben holgadamente en GPUs de consumo actuales e incluso en GPUs integradas, segun la documentacion ausente no disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es el camino natural; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es autoregresivo de texto sino un acoustic encoder CTC.
- Latencia y throughput estimados: no disponibles; dependen del backend y del hardware, no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mezzo listening packs (este repo) | ~300 M por idioma, INT8 | Audio, salida cada 20 ms; longitud de ventana no disponible | No publicado | Apache 2.0 | ONNX, 8 idiomas |
| jonatasgrosman/wav2vec2-large-xlsr-53 (modelos base) | ~300 M | Igual arquitectura | Referencia de la que derivan | Apache 2.0 | Hugging Face, PyTorch |
| wav2vec2-large-xlsr-53 de facebook | ~317 M | Audio, preentrenamiento multilingue | Ampliamente reportado en Common Voice | Apache 2.0 | Hugging Face |

Los modelos base de Jonatas Grosman son la referencia directa: Mezzofluent solo aporta la cuantizacion INT8 y el empaquetado homogeneo por idioma. `facebook/wav2vec2-large-xlsr-53` es el preentrenamiento original, mas general pero sin ajuste por idioma. No se dispone de comparaciones con otros modelos de alineamiento forzado (por ejemplo, WhisperX o Montreal Forced Aligner) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: los modelos base se entrenaron principalmente con Common Voice y otros corpus abiertos; su rendimiento puede degradarse con acentos, ruido de fondo o audio de baja calidad, riesgo no cuantificado en la informacion disponible.
- Alucinacion: al ser un modelo acustico CTC, no genera texto creativo, pero puede producir transcripciones incorrectas o saltos en silencios y segmentos con musica.
- Limitaciones de contexto e idioma: solo cubre ocho idiomas y no dispone de capacidad para otros; la alineacion depende de una transcripcion de referencia razonable.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; los modelos derivados deben conservar los avisos de licencia y de atribucion a los autores originales.
- Advertencias para produccion: la cuantizacion INT8 puede reducir la precision respecto a los modelos en FP32; la cuantizacion se limita a MatMul y Gemm, pero no se documenta la degradacion medida. El repositorio no indica la precision esperada por idioma ni proporciona un script de evaluacion.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que la validacion comunitaria es nula.
- No esta claro si el pipeline_tag deberia ser ASR o alineamiento; la etiqueta no se proporciona, y la ausencia de documentacion sobre la firma de entrada/salida adicional a la descripcion textual puede requerir pruebas previas antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mezzofluent/mezzo-listening-packs
- Modelo base de Meta AI: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelos base de Jonatas Grosman: https://huggingface.co/jonatasgrosman
