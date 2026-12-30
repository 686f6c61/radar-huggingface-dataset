# Gaivoronsky/parakeet-tdt-0.6b-onnx-int8

## Resumen

Repositorio de cuantización de los modelos Parakeet TDT 0.6B de NVIDIA: contiene copias en formato ONNX con cuantización int8 de nvidia/parakeet-tdt-0.6b-v2 y nvidia/parakeet-tdt-0.6b-v3, un sistema de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros basado en arquitectura TDT (Token-and-Duration Transducer). El autor original de los modelos es NVIDIA; la conversión a ONNX e int8 la realizó el usuario istupakov, y este repositorio las distribuye para el proyecto Tandem, que las descarga en tiempo de ejecución.

La relevancia práctica está en el formato: al estar en ONNX con cuantización int8, el modelo puede ejecutarse en CPU y GPU sin necesidad de las librerías NeMo completas, por ejemplo con onnxruntime, lo que reduce el peso a un repositorio de 1,3 GB y facilita el despliegue embebido de transcripción de audio. El directorio `v3` cubre 25 idiomas europeos con detección automática del idioma y el directorio `v2` está orientado a inglés.

Conviene tener en cuenta que este repositorio no es el origen del modelo ni de la cuantización: según la propia model card, los repositorios de istupakov contienen versiones más recientes de los ficheros y son el punto de partida recomendado si no se usa Tandem. El contenido de este repositorio es una copia sin modificaciones de las versiones publicadas por Zackriya Solutions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), transcriber encoder-decoder de ASR |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (modelos ONNX `*.int8.onnx`); el modelo original es de precisión completa |
| Idiomas soportados | `v3`: 25 idiomas europeos con detección automática; `v2`: inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8) y configuracion JSON; incluye `nemo128.onnx`, `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

Parakeet TDT es un modelo de ASR tipo transducer con mecanismo TDT (Token-and-Duration Transducer), en el que el decodificador predice conjuntamente el token y su duración, lo que permite emitir varios tokens por paso de decodificación sin los problemas de colapso típicos de los CTC. La arquitectura se compone de un encoder de audio (procesado de características tipo NeMo, con `nemo128.onnx` como extractor de características en este paquete), un decoder y un joint model; los ficheros ONNX cuantizados a int8 son precisamente `encoder-model.int8.onnx` y `decoder_joint-model.int8.onnx`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF y DPO (no aplicables a un modelo ASR). La conversión a ONNX e int8 no modifica la arquitectura, solo reduce la precisión de los pesos a enteros de 8 bits. Cada fichero incluye su hash SHA-256 en la model card para verificar la integridad de la copia.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con timestamps por token y duración.
- Detección automática del idioma en la variante `v3` (25 idiomas europeos); la variante `v2` procesa inglés.
- Ejecución sobre CPU y GPU mediante ONNX Runtime, sin dependencias de NeMo.
- Inferencia en streaming o por lotes según cómo se alimente el encoder.
- No incluye generación de texto abierto, razonamiento, visión, tool calling, agentes ni modo de pensamiento: el modelo está especializado exclusivamente en ASR.
- Capacidades multilingües limitadas a los 25 idiomas europeos de `v3` y al inglés de `v2`.

## Casos de uso

- Transcripción de reuniones y videollamadas en local: el modelo puede procesar audio en ONNX Runtime sobre CPU o GPU sin subir el audio a servicios en la nube, y la variante `v3` detecta el idioma automáticamente para reuniones con participantes de varios países.
- Subtitulado y generación de transcripciones en aplicaciones de escritorio: el tamaño de 1,3 GB del repo y la cuantización int8 permiten distribuir el modelo dentro de una app (Tandem es un ejemplo real de este uso) y ejecutarlo en portátiles sin GPU dedicada.
- Atención al cliente con grabaciones de llamadas: transcripción por lotes de archivos cortos en pipelines de ONNX Runtime para alimentar búsqueda y análisis posterior.
- Accesibilidad y dictado por voz: integración en herramientas de escritura para convertir voz en texto con timestamps por token, útil para edición por pulsaciones.
- Indexado y búsqueda de archivos de audio en archivos o bibliotecas: transcripción masiva de episodios, podcasts o grabaciones legales para crear índices de texto explotables.
- Validación de datos de entrenamiento ASR: usar el modelo como transcriber de referencia para comparar con datos etiquetados o generar pseudo-etiquetas en inglés (v2) y en los idiomas europeos de v3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de WER, latencia ni throughput; para referencias de calidad habría que consultar los repositorios de NVIDIA de parakeet-tdt-0.6b-v2 y v3.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 0,6B parámetros en int8, el peso de los ficheros ronda el orden de un gigabyte o menos, pero no hay cifra de memoria de pico publicada.
- GPU recomendadas: no disponibles en la información proporcionada; al ejecutarse con ONNX Runtime, es compatible con GPUs NVIDIA (CUDA/TensorRT según proveedor ejecutivo) y con aceleradores compatibles con ONNX Runtime.
- Compatibilidad con GPU de consumo: la cuantización int8 y el tamaño del modelo lo hacen viable en GPUs de consumo según el proveedor de ejecución de ONNX Runtime, aunque no hay datos de latencia publicados.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no hay soporte documentado en este repo para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguage generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gaivoronsky/parakeet-tdt-0.6b-onnx-int8 (este) | 0,6B | v3: 25 europeos; v2: inglés | ONNX int8 | CC BY 4.0 | Este repo (copia para Tandem) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | 25 europeos | ONNX | CC BY 4.0 | HF, versiones más recientes |
| istupakov/parakeet-tdt-0.6b-v2-onnx | 0,6B | inglés | ONNX | CC BY 4.0 | HF, versiones más recientes |
| nvidia/parakeet-tdt-0.6b-v2 / v3 | 0,6B | inglés / 25 europeos | NeMo (original) | CC BY 4.0 | HF oficial de NVIDIA |

El modelo base es el mismo en las tres filas; las diferencias están en el formato y en la actualidad de los ficheros. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es una copia de ficheros hechos por terceros (istupakov) a partir de modelos de NVIDIA; el autor declara que no modificó nada, pero no es el origen del modelo. Los repositorios de istupakov tienen versiones más recientes y son el punto de partida recomendado si no se usa Tandem.
- La variante `v2` solo admite inglés; la `v3` cubre 25 idiomas europeos, por lo que otros idiomas no están soportados.
- Al ser una cuantización int8, puede haber una pérdida de precisión (WER) frente al modelo original en precisión completa; no hay cifras publicadas en este repo.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a NVIDIA (y, en su caso, a los autores de la conversión y de la copia).
- No hay datos publicados de sesgos, alucinación en transcripción (inserciones espurias) ni comportamiento en audio con ruido en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la verificación de integridad debe hacerse con los hashes SHA-256 de la model card.
- No hay información sobre longitud máxima de audio soportada, requisitos de sample rate ni latencia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gaivoronsky/parakeet-tdt-0.6b-onnx-int8
- Modelo base v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Conversión ONNX v3 (istupakov): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Conversión ONNX v2 (istupakov): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Origen de las copias (Zackriya Solutions): https://huggingface.co/zackriya
- Proyecto Tandem: https://github.com/Gaivoronsky/tandem
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
