# jssaluja/sggs-asr-sravaani-v5-coreml

## Resumen

SGGS ASR SraVaani v5 Core ML es una exportación del checkpoint CTC de reconocimiento automático de voz (ASR) del modelo SraVaani-1.0, especializado en gurbani (texto religioso sij en panyabí). El modelo base lo desarrolla ARTPARK-IISc, mientras que esta variante la publica el usuario jssaluja como conversión a formato Core ML para su despliegue en dispositivos Apple (iOS 17.0 o superior). El objetivo es permitir la transcripción de audio en panyabí directamente en el dispositivo, sin depender de servidores externos.

Se trata de un modelo acústico CTC de ventana fija de 8 segundos, con una arquitectura derivada del transformer de SraVaani-1.0 y un tokenizador SentencePiece de 512 piezas. La exportación incluye dos paquetes `.mlpackage`: uno con pesos en FP16 y otro con pesos comprimidos a int8 por canal. El modelo no incluye modelo de lenguaje, alineamiento forzado, marcas de tiempo ni identificadores de versículos, por lo que su salida son log-probabilidades CTC que deben decodificarse externamente.

La relevancia de esta ficha radica en que documenta una conversión práctica de un modelo ASR de nicho a Core ML, con un enfoque explícito en la reproducibilidad (scripts de conversión y verificación de paridad) y en la transparencia sobre las limitaciones de validación: el autor advierte que los paquetes no se han ejecutado en macOS ni en iPhone, por lo que no hay métricas de precisión, latencia ni uso de memoria en el runtime de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico CTC basado en el transformer de SraVaani-1.0, exportado a Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 8 segundos de audio (128.000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP16 (pesos y cómputo) e int8 por canal simétrico (pesos comprimidos, cómputo FP16) |
| Idiomas soportados | Panyabí (pa) |
| Licencia | no disponible |
| Formato de pesos | `.mlpackage` (Core ML ML Program), tokenizador `bpe.model` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es una exportación Core ML del checkpoint CTC promediado de la versión 5 del modelo SraVaani, que a su vez se basa en la arquitectura de SraVaani-1.0 de ARTPARK-IISc. La conversión parte del grafo ONNX v5 correspondiente y restaura los pesos MatMul en coma flotante desde el checkpoint final antes de la conversión a Core ML. El resultado es un modelo acústico que procesa ventanas fijas de 8 segundos de audio mono a 16 kHz y produce log-probabilidades CTC con una resolución de 80 ms por fotograma (100 fotogramas de salida y 513 clases, incluyendo el token blank con ID 512).

El entrenamiento original se detalla en la model card del modelo ONNX, no en esta ficha. La innovación técnica principal de esta variante es la exportación a Core ML ML Program con dos opciones de cuantización (FP16 e int8 por canal), junto con un conjunto de scripts para reproducir la conversión y verificar la paridad entre el grafo TorchScript de entrada y el ONNX FP32 restaurado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en panyabí, orientado específicamente a la transcripción de gurbani.
- Salida de log-probabilidades CTC por fotograma, que requieren decodificación externa (argmax, colapso de duplicados y eliminación del token blank).
- Tokenizador SentencePiece de 512 piezas incluido en el repositorio (`bpe.model`).
- Ejecución en dispositivo mediante Core ML, con soporte para iOS 17.0 o superior.
- Dos variantes de cuantización para adaptarse a restricciones de memoria y cómputo.
- No incluye modelo de lenguaje, alineamiento forzado, marcas de tiempo ni identificadores de versículos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento multimodal.

## Casos de uso

- Transcripción de gurbani en dispositivos iOS: el modelo puede integrarse en una aplicación nativa que capture audio de 8 segundos y lo transcriba localmente, sin enviar datos a servidores externos, gracias a la exportación Core ML y a la ventana fija de entrada.
- Aplicaciones de estudio religioso sij: un usuario podría grabar la recitación de un versículo y obtener una transcripción en panyabí para compararla con el texto canónico, usando el tokenizador incluido y un índice de versículos construido externamente.
- Herramientas de accesibilidad para hablantes de panyabí: la transcripción en dispositivo permite generar subtítulos o texto de apoyo en tiempo real en entornos con conectividad limitada, aprovechando la inferencia local.
- Archivado y catalogación de audio: el modelo puede procesar grabaciones de gurbani por ventanas de 8 segundos y generar transcripciones que sirvan como metadatos para bibliotecas de audio.
- Investigación lingüística: la salida de log-probabilidades CTC permite analizar la confianza del modelo por fotograma y estudiar patrones de reconocimiento en panyabí, con la posibilidad de comparar las variantes FP16 e int8.
- Prototipado de ASR en el ecosistema Apple: los desarrolladores pueden usar los scripts de conversión y el paquete Core ML como base para experimentar con modelos ASR de nicho en iOS, verificando la paridad antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones realizadas no ejecutan los paquetes Core ML compilados en macOS ni en iPhone, y que no se miden precisión, latencia, uso de memoria ni compatibilidad con Neural Engine en el runtime de Apple.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está pensado para ejecutarse en dispositivos Apple mediante Core ML, no en GPUs convencionales.
- GPU recomendadas: no aplica para el despliegue objetivo; el runtime es Core ML en iOS 17.0 o superior.
- Compatibilidad con GPU de consumo: no disponible; la model card no documenta compatibilidad con Neural Engine ni con GPU de Apple.
- Opciones de despliegue: Core ML ML Program (`.mlpackage`), compilado mediante Xcode o `MLModel.compileModel(at:)`. El autor proporciona `scripts/check_apple_runtime.py` para comparaciones en el lado Apple.
- Latencia y throughput: no disponibles; no se han medido en el runtime de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SGGS ASR SraVaani v5 Core ML | no disponible | Ventana fija de 8 s | Panyabí | no disponible | `.mlpackage` |
| SraVaani-1.0 (ARTPARK-IISc) | no disponible | no disponible | Panyabí y otros | no disponible | no disponible |
| sggs-asr-sravaani-v5-onnx (jssaluja) | no disponible | Ventana fija de 8 s | Panyabí | no disponible | ONNX |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de modelos alternativos de ASR en panyabí con características equiparables en la información proporcionada. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo es un modelo acústico CTC: no incluye modelo de lenguaje, alineamiento forzado, marcas de tiempo ni identificadores de versículos, por lo que la decodificación y el post-procesado deben implementarse externamente.
- La ventana de entrada es fija de 8 segundos; los audios más cortos deben rellenarse por la derecha y las predicciones sobre la región rellenada deben descartarse.
- La validación realizada no ejecuta los paquetes Core ML compilados en macOS ni en iPhone, por lo que no hay garantías medidas de precisión, latencia, memoria ni compatibilidad con Neural Engine.
- El modelo está especializado en gurbani y panyabí; no se documenta su rendimiento en otros dominios o variantes dialectales.
- La licencia no está disponible, lo que impide confirmar las condiciones de uso comercial.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La fecha de creación indicada (2026-12-11) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-coreml)
- [Modelo base SraVaani-1.0](https://huggingface.co/ARTPARK-IISc/SraVaani-1.0)
- [Checkpoint v5 de gurbani CTC](https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first/tree/1f022c4d84b9938cfe703e9626bf23d4fa129eff)
- [Grafo ONNX v5](https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx/tree/4a878c8de0453b4e010d49b42f7b16c1c2077c75)
- [Model card del modelo ONNX](https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx)
