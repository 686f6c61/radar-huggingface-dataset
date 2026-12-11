# lm-kit/cohere-transcribe-2.0-gguf

## Resumen

Cohere Transcribe 2.0 en formato GGUF es una conversión y cuantización del modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere y Cohere Labs, empaquetada por lm-kit para su uso con la librería LM-Kit.NET y el ecosistema llama.cpp. El modelo resuelve la transcripción de audio a texto en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) y se distribuye en dos variantes: Transcribe 2 (2,27 GB) y Transcribe 2 Nano (473 MB), cada una compuesta por un decodificador en GGUF y su codificador de audio `mmproj` correspondiente.

La relevancia actual del modelo radica en que permite ejecutar reconocimiento de voz local, sin depender de servicios en la nube, con una licencia permisiva (Apache 2.0). La cuantización Q8_0 reduce el peso respecto a los pesos originales y facilita el despliegue en entornos de escritorio y servidores modestos. El dato de parámetros registrado en safetensors para el repositorio es de 83.901.440, aunque no se especifica a qué variante corresponde ni si incluye únicamente el decodificador.

El modelo es una conversión de pesos, no un entrenamiento nuevo: GGML convirtió y cuantizó los pesos originales, y las copias alojadas en este repositorio son idénticas byte a byte a las conversiones de referencia de ggml-org. La conversión a llama.cpp excluye las cabezas de alineación a nivel de palabra, por lo que las marcas temporales corresponden al intervalo de audio procesado por segmento y no a alineaciones palabra por palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR con decodificador y codificador de audio `mmproj`) |
| Parametros totales | 83.901.440 (dato de safetensors del repositorio; variante no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador + `mmproj` de audio) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. El pipeline declarado es `automatic-speech-recognition` y el formato de distribución es GGUF, con un decodificador y un codificador de audio separado (`mmproj`), un esquema habitual en modelos multimodales convertidos a llama.cpp. La model card no documenta el tipo de transformer, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable en esta ficha es el propio proceso de conversión: GGML convirtió y cuantizó los pesos originales a Q8_0, y la conversión excluye las cabezas de alineación a nivel de palabra. Esto implica que el modelo no produce alineaciones palabra a palabra, sino marcas temporales por segmento correspondientes al intervalo de audio procesado. No se documentan otras innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en 14 idiomas.
- Reconocimiento automático del habla multilingüe, incluyendo árabe, griego, japonés, coreano, chino, vietnamita y las principales lenguas europeas.
- Generación de marcas temporales por segmento (intervalo de audio procesado).
- Ejecución local mediante LM-Kit.NET (`LM.LoadFromModelID` + `LMKit.Speech.SpeechToText`) y el ecosistema llama.cpp.
- Dos variantes de tamaño: Transcribe 2 (mayor precisión esperada) y Transcribe 2 Nano (menor huella, 473 MB).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo: el modelo transcribe audio a texto con marcas temporales por segmento, lo que permite generar subtítulos sincronizados sin depender de APIs externas.
- Actas y notas de reuniones: transcripción local de conversaciones multi-participante en inglés, español, francés o alemán, con la ventaja de que el audio no sale del equipo.
- Atención al cliente con voz: integración en pipelines de LM-Kit.NET para convertir llamadas o mensajes de voz en texto antes de pasarlos a un LLM de respuesta.
- Dictado y accesibilidad: aplicaciones de escritorio que convierten voz a texto en tiempo real para usuarios con movilidad reducida, usando la variante Nano por su menor consumo de recursos.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos de audio para construir índices de búsqueda textual sobre grabaciones.
- Investigación lingüística multilingüe: análisis de corpus de audio en 14 idiomas con un único modelo, gracias a la cobertura multilingüe y a la licencia Apache 2.0.
- Despliegue en entornos con restricciones de privacidad: el formato GGUF y la ejecución local permiten procesar audio sensible sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante Transcribe 2 ocupa 2,27 GB en disco y la Nano 473 MB; la VRAM necesaria para inferencia debe sumar el decodificador y el `mmproj`, por lo que se estima en torno a 2,5-3 GB para la variante completa y menos de 1 GB para la Nano (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: por el tamaño de los pesos Q8_0, es probable que ambas variantes quepan en GPUs de consumo con 4-8 GB de VRAM, aunque no se confirma.
- Opciones de despliegue: LM-Kit.NET (`LM.LoadFromModelID`, `LMKit.Speech.SpeechToText`), LM-Kit One y el ecosistema llama.cpp (las conversiones de referencia son de ggml-org).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos ASR en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (esta ficha) | 83.901.440 (safetensors, variante no especificada) | No disponible | 14 | Apache 2.0 | GGUF Q8_0 |
| Cohere Transcribe 2.0 Nano | No disponible | No disponible | 14 | Apache 2.0 | GGUF Q8_0 |
| Alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La conversión excluye las cabezas de alineación a nivel de palabra: no se obtienen marcas temporales por palabra, solo por segmento.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo ASR, existe riesgo de transcripciones incorrectas en audio con ruido, acentos marcados o vocabulario especializado.
- La cobertura lingüística se limita a los 14 idiomas declarados; otros idiomas no están soportados.
- No se especifica la longitud máxima de audio procesable ni la ventana de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Cohere Labs.
- Las copias son idénticas byte a byte a las conversiones de ggml-org; cualquier problema de la conversión original se hereda.
- No se documentan requisitos de hardware ni rendimiento, por lo que el despliegue en producción requiere validación empírica previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/cohere-transcribe-2.0-gguf
- Modelo base Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión de referencia Transcribe 2 (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-GGUF/tree/857b4c8f763d4a383f2a433fd599272fcd867b3d
- Conversión de referencia Transcribe 2 Nano (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/c1ffaef6eff43e072d9f45079de4176223cc8021
