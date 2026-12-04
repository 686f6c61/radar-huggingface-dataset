# dmvieira/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-fp16-onnx

## Resumen

`dmvieira/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-fp16-onnx` es una conversión a precisión fp16 del encoder del modelo de reconocimiento automático del habla (ASR) `alefiury/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx`, que a su vez deriva del modelo multilingüe NVIDIA Parakeet TDT 0.6B V3 y ha sido adaptado al portugués de Brasil con el corpus TAGARELA. Lo publica el usuario dmvieira como un artefacto puramente de despliegue: no entrena ni afina nada, solo reconvierte el encoder a fp16 manteniendo entradas y salidas en fp32 (`keep_io_types=True`) mediante `onnxruntime.transformers.float16`.

El problema que resuelve es el coste de inferencia del encoder en CPU: al reducir la precisión de los pesos del encoder a la mitad se recorta el uso de memoria y se acelera la ejecución en hardware sin GPU, sin degradar la calidad de transcripción. La validación publicada sobre 40 clips de test pt-BR de TAGARELA arroja un WER de 0.1170 tanto en fp32 como en fp16, con 40/40 transcripciones idénticas y una similitud coseno de 0.999998 en la salida del encoder.

Es relevante para equipos que despliegan ASR en portugués de Brasil con `onnx-asr` en entornos CPU o de recursos limitados, y que necesitan un artefacto drop-in compatible con el modelo base sin cambiar el pipeline de carga. El resto de componentes (`decoder_joint-model.onnx`, `nemo128.onnx`, `vocab.txt`, `config.json`) se copian sin modificar del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer TDT (tag `nemo-conformer-tdt`), encoder convertido a fp16 |
| Parametros totales | 0,6 B (aproximado, segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos; usa `nemo128.onnx` para preprocesado de audio) |
| Tipos de cuantizacion | fp16 en el encoder; fp32 en el resto de componentes; existen variantes int8 en otros repositorios de la comunidad |
| Idiomas soportados | portugues de Brasil (pt-BR), segun la adaptacion TAGARELA; el modelo base NVIDIA Parakeet TDT 0.6B V3 es multilingue, pero esta ficha no detalla la lista completa |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx` con datos externos, `decoder_joint-model.onnx`, `nemo128.onnx`) mas `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Conformer TDT (Token-and-Duration Transducer) de NVIDIA NeMo, con un encoder Conformer y un decoder-joint que predice simultaneamente tokens y duraciones. El modelo original Parakeet TDT 0.6B V3 fue entrenado por NVIDIA sobre datos multilingues; la variante `ptBR-TAGARELA` es un ajuste al portugués de Brasil sobre el corpus TAGARELA. Esta ficha concreta no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo ASR supervisado).

La innovación técnica de esta publicación es exclusivamente de despliegue: se convierte únicamente el encoder a fp16 con `keep_io_types=True`, de modo que la interfaz de entrada y salida permanece en fp32 y el grafo es compatible con el pipeline existente. Se conservan intactos el decoder-joint, el extractor de features (`nemo128.onnx`), el vocabulario y la configuración. La validación reportada (WER idéntico, transcripciones idénticas y similitud coseno de 0.999998) indica que la pérdida de precisión es despreciable en la práctica.

## Capacidades

- Reconocimiento automático del habla (ASR) en portugués de Brasil, con salida de transcripción de texto.
- Modelo transducer TDT: emite tokens y duraciones, adecuado para alineamiento temporal y streaming por segmentos.
- Inferencia en CPU mediante `onnx-asr` (validado con la versión 0.12.0) y en GPU mediante ONNX Runtime.
- Compatible como reemplazo directo del modelo base `alefiury/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx` sin cambios en el código de carga.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo especializado de voz a texto.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y actas en portugués de Brasil: el modelo convierte audio de reuniones en texto con un WER de referencia de 0.1170 en el conjunto de test de TAGARELA, suficiente para generar borradores que un humano revisa.
- Subtitulado de vídeo y podcasts: al ser un transducer TDT con predicción de duraciones, puede segmentar y alinear la transcripción con marcas temporales para generar subtítulos sincronizados.
- Servicio de STT en producción sobre CPU: el encoder en fp16 reduce memoria y acelera la inferencia en servidores sin GPU, integrándose vía `onnx-asr` en un microservicio HTTP.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de call center en pt-BR a texto para análisis de calidad, búsqueda y cumplimiento normativo.
- Generación de notas clínicas o legales a partir de dictado: el modelo transcribe dictados en portugués de Brasil y alimenta un pipeline posterior de resumen o extracción de entidades.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo histórico de audio para hacerlo buscable por texto, aprovechando el bajo coste del encoder fp16 en clústeres de CPU.
- Preetiquetado de datasets de voz: uso del modelo para generar transcripciones iniciales que luego se corrigen manualmente, acelerando la anotación de corpus en pt-BR.

## Benchmarks y rendimiento

| Metrica | fp32 | fp16 |
|---|---|---|
| WER en 40 clips de test pt-BR TAGARELA | 0.1170 | 0.1170 |
| Transcripciones identicas | 40/40 | 40/40 |
| Similitud coseno de salida del encoder | referencia | 0.999998 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), por no ser aplicables a un modelo ASR. Tampoco se detallan cifras de latencia o throughput absolutos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; el repositorio ocupa 1,3 GB, por lo que el encoder fp16 y el resto de componentes caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de memoria para inferencia ONNX Runtime; en la practica el modelo esta pensado para CPU.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y superiores.
- Despliegue: `onnx-asr` (version validada 0.12.0), ONNX Runtime en CPU o GPU, y contenedores de la comunidad como el repositorio `bgeneto/parakeet-tdt-0.6b-v3-ptBR-tagarela-onnx-int8` que sirven STT para pt-BR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dmvieira/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-fp16-onnx (este) | ~0,6 B | segmentos via `nemo128.onnx` | WER 0.1170 en test pt-BR TAGARELA | CC-BY-4.0 | Hugging Face |
| alefiury/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx (base) | ~0,6 B | idem | misma referencia fp32 | CC-BY-4.0 | Hugging Face |
| bgeneto/parakeet-tdt-0.6b-v3-ptBR-tagarela-onnx-int8 | ~0,6 B | idem | no disponible en la informacion | no disponible | GitHub |

No se dispone de datos comparativos frente a otros modelos ASR (por ejemplo Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo nuevo: hereda todas las limitaciones del modelo base `alefiury/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx` y del Parakeet TDT 0.6B V3 de NVIDIA.
- Solo se ha validado en 40 clips de test pt-BR de TAGARELA; el rendimiento fuera de ese dominio (acentos, ruido, jerga, audio telefónico) no está documentado.
- Idioma restringido en la práctica a portugués de Brasil; no se detalla el comportamiento multilingüe.
- Riesgo de errores de transcripción y de alucinación de texto en audio con ruido o solapamiento de hablantes; el WER de 0.1170 implica aproximadamente un 12 % de palabras erróneas en el conjunto de test.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y respetar los términos del modelo base y de NVIDIA.
- La carga debe hacerse con `onnx_asr.load_model('parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx', path)` sin sufijo de cuantización; usar el nombre con sufijo `-fp16` puede provocar errores de resolución.
- El repositorio tiene pocas descargas (18) y ningún "like", por lo que no hay evidencia de uso en producción a gran escala.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/dmvieira/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-fp16-onnx
- Modelo base: https://huggingface.co/alefiury/parakeet-tdt-0.6b-v3-ptBR-TAGARELA-onnx
- Ficha en OpenModelStats: https://openmodelstats.com/models/alefiury/parakeet-tdt-0.6b-v3-ptbr-tagarela-onnx
- Repositorio comunitario int8: https://github.com/bgeneto/parakeet-tdt-0.6b-v3-ptBR-tagarela-onnx-int8
- Script de descarga del repositorio int8: https://github.com/bgeneto/parakeet-tdt-0.6b-v3-ptBR-tagarela-onnx-int8/blob/master/download_model.py
