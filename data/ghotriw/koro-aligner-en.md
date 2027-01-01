# ghotriw/koro-aligner-en

## Resumen

koro-aligner-en es un paquete de artefactos derivados del modelo NVIDIA stt_en_conformer_ctc_small, redistribuido por el desarrollador ghotriw para su uso en speech-align, una herramienta de alineación forzada (*forced alignment*) que determina en qué instante se pronuncia cada palabra de un texto inglés conocido dentro de una grabación de audio. El modelo original es un Conformer CTC en inglés, de tamano *small*, de NVIDIA, y el paquete lo ofrece convertido a tres formatos distintos: Core ML (para dispositivos Apple), ONNX int8 (para CPU en Android y otros entornos) y ONNX de tamano fijo compatible con NPU de Snapdragon.

El problema que resuelve es el de la alineación temporal palabra-audio, un paso previo habitual en transcripción de subtítulos, doblaje, datasets de voz y evaluacion de pronunciacion. El modelo no es un ASR generativo: emite predicciones CTC por fotograma que speech-align usa para localizar los límites de cada palabra.

Es relevante porque el paquete empaqueta en un repositorio de 0,2 GB las conversiones que los desarrolladores de apps de escritorio y moviles suelen tener que hacer ellos mismos (Core ML compilado, Core ML empaquetado, ONNX cuantizado a 8 bits y variante para NPU). No es una release oficial de NVIDIA y la model card lo declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (modelo base NVIDIA stt_en_conformer_ctc_small); descodificador CTC, no autorregresivo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de voz; ventana de audio no especificada en la informacion disponible) |
| Tipos de cuantizacion | int8 en el archivo ONNX (8-bit weights); la variante NPU usa entradas fijas y numeros que caben en 16 bits |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`conformer.mlmodelc` compilado y `conformer.mlpackage.zip`), ONNX int8 (`conformer.onnx`), ONNX para NPU Snapdragon (`conformer-npu.onnx`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA stt_en_conformer_ctc_small, un Conformer CTC (la combinacion habitual de bloques de auto-atencion y convoluciones) que predice secuencias de caracteres o subpalabras con la funcion de perdida CTC. Al no ser autorregresivo, la inferencia es rapida y paralelizable, lo que encaja con un uso de alineacion donde se necesita una matriz de emisiones por fotograma. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO: en un modelo CTC puro no es relevante el alineamiento de preferencias.

Las conversiones realizadas sobre el modelo original son las siguientes: para Core ML se uso `model.onnx` del repositorio sherpa-onnx y se convirtio con `tools/export_conformer.py` de speech-align; el archivo `conformer.mlmodelc` es el mismo modelo compilado con `coremlcompiler`. El `conformer.onnx` exporta los pesos a 8 bits (viene de `model.int8.onnx` de csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small) y `conformer-npu.onnx` es una variante con entrada de tamano fijo y numeros que caben en 16 bits generada con `benchmarks/android/tools/make_models.py`.

## Capacidades

- Reconocimiento de voz en ingles con CTC (emisiones por fotograma) orientado a alineacion forzada de texto conocido.
- Alineacion temporal palabra-a-clase para textos ingleses ya transcritos: localiza en que instante se pronuncia cada palabra.
- Ejecucion en CPU via ONNX Runtime (gracias a la cuantizacion int8 en el archivo ONNX).
- Ejecucion en dispositivos Apple via Core ML (iPad, iPhone y Mac), con dos artefactos: modelo compilado para descarga en tiempo de ejecucion y paquete para compilar con Xcode.
- Ejecucion en NPU de Snapdragon via ONNX de entrada fija y precision 16 bits.
- No es un modelo de proposito general: no incluye generacion libre, tool calling, agentes ni razonamiento.

## Casos de uso

- Subtitulacion sincronizada de videos: dado un guion transcripto, el modelo aporta emisiones CTC que speech-align usa para fijar el instante de inicio y fin de cada palabra y ajustar los subtitulos al audio con precision de fotograma.
- Doblaje y localizacion: alinear un guion traducido con la locucion original permite planificar la duracion de cada frase y sincronizar el doblaje; el Conformer small sobre CPU hace viable el proceso offline por lotes.
- Evaluacion de pronunciacion en apps de idiomas: comparar la ubicacion temporal predicha de cada palabra con la entrada del usuario permite señalar omisiones y desalineaciones sin necesidad de un modelo de ASR completo.
- Generacion de datasets de reconocimiento de voz: los tiempos de alineacion exactos permiten segmentar grabaciones largas en clips por palabra o por frase etiquetados para entrenamiento.
- Control de calidad de transcripciones: detectar palabras transcritas que no tienen correspondencia temporal en el audio para marcar posibles errores humanos.
- Aplicaciones moviles de notas de voz con resaltado en tiempo real: usando `conformer.mlmodelc` en iOS/iPadOS o `conformer-npu.onnx` en Android con Snapdragon, el resaltado de la palabra hablada se puede hacer en local sin nube.
- Accesibilidad (lectores de texto sincronizado): destacar la palabra que se esta leyendo en una grabacion de un libro para usuarios con discapacidad auditiva, alineando el texto del ebook con el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el archivo ONNX int8 esta pensado para CPU (Android y otros objetivos); por el tamano del repo (0,2 GB con todos los formatos), la inferencia cabe ampliamente en un movil y en cualquier portatil moderno, aunque no se especifica RAM ni latencia exacta.
- Inferencia en Apple: Core ML ejecuta el modelo en CPU, GPU o Neural Engine segun disponibilidad; no se indican requisitos minimos de version de iOS, iPadOS o macOS en la informacion disponible.
- Inferencia en NPU Snapdragon: la variante `conformer-npu.onnx` ha sido probada, segun la model card, solo en el benchmark de Android de speech-align; requiere una NPU Snapdragon con entrada de tamano fijo y precision 16 bits.
- GPU discreta: no se describe uso en GPU NVIDIA o AMD; el paquete no incluye variantes para CUDA/TensorRT.
- Opciones de despliegue: ONNX Runtime (modelos `.onnx`), Core ML (Xcode o descarga de `conformer.mlmodelc`), y la propia herramienta speech-align que coordina la alineacion con las emisiones del modelo. No se declara compatibilidad con vLLM, llama.cpp ni Ollama (no son aplicables a un modelo CTC de voz).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ghotriw/koro-aligner-en | Conformer CTC small, alineacion forzada | en | Core ML, ONNX int8, ONNX NPU | CC BY 4.0 | Paquete con conversiones listas para movil y escritorio |
| nvidia/stt_en_conformer_ctc_small | Conformer CTC small (upstream) | en | NeMo (.nemo) | CC BY 4.0 | Modelo base; requiere NeMo para inferencia |
| csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small | Conversiones ONNX de sherpa-onnx del mismo modelo | en | ONNX | CC BY 4.0 | Fuente de los archivos ONNX reutilizados aqui; no incluye Core ML |
| Whisper small | Encoder-decoder ASR | multi (con inglés) | safetensors, ONNX, GGUF | MIT | ASR generativo que puede usarse para timestamps, pero no esta disenado como alineador forzado |

## Limitaciones y advertencias

- No es un modelo de alineacion entrenado como tal: la alineacion se obtiene a partir de las emisiones CTC de un modelo ASR inglés; la calidad dependera de la coincidencia entre texto conocue y audio.
- Solo inglés: no soporta otros idiomas.
- No es una release oficial de NVIDIA; la model card lo indica expresamente. Conviene revisar la licencia y los avisos de atribucion antes de redistribuir.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion y mantener el aviso de licencia; los archivos derivados pueden heredar obligaciones de atribucion al modelo base de NVIDIA.
- La variante `conformer-npu.onnx` solo se ha probado en el benchmark de Android de speech-align segun la model card; el soporte en produccion es experimental.
- No se proporcionan metricas de precision (WER, error de alineacion en milisegundos), latencia ni consumo energetico.
- La cuantizacion int8 y la variante de 16 bits para NPU pueden degradar ligeramente la exactitud frente al modelo original en float.
- Al ser un modelo pequeno, no se espera un rendimiento comparable al de modelos ASR grandes en audio ruidoso o con solapamientos de voz.
- No se especifica el tamano maximo de audio, el tamaño de ventana ni el requisito exacto de muestreo; los scripts de speech-align son los que determinan la interfaz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghotriw/koro-aligner-en
- Repositorio speech-align: https://github.com/ghotriw/speech-align
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Conversiones ONNX de csukuangfj: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivo LICENSE del repositorio: https://huggingface.co/ghotriw/koro-aligner-en/blob/main/LICENSE
