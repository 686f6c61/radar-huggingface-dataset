# m-moravcik/parakeet-tdt-0.6b-v3-sk-coreml

## Resumen

Parakeet TDT 0.6B v3 SK Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla `kinit/parakeet-tdt-0.6b-v3-sk`, un ajuste fino en eslovaco realizado por KInIT sobre `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA. El modelo original emplea la arquitectura TDT (Token-and-Duration Transducer) de la familia NeMo, con codificador, decodificador y módulo de decisión conjunta, y está especializado en transcripción de voz en eslovaco. El autor de esta conversión es `m-moravcik`.

La relevancia de esta variante radica en que permite ejecutar el modelo en dispositivos Apple mediante el framework Core ML, sin necesidad de NeMo ni de infraestructura de servidor. La conversión cuantiza el codificador con palettización k-means de 6 bits y mantiene decodificador y módulo conjunto en float16, lo que reduce el tamaño del paquete a unos 483 MB repartidos en 21 archivos.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño declarado de 0.0 GB, lo que sugiere que el paquete no está contabilizado correctamente en la ficha de Hugging Face o que la medición del repositorio no refleja los archivos `.mlmodelc`. Se publica bajo licencia CC BY 4.0 y no incluye pesos reentrenados: es una conversión de formato pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), familia NeMo; convertida a Core ML |
| Parametros totales | 0,6 B (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Palettizacion k-means de 6 bits en el codificador; float16 en decodificador y módulo de decisión conjunto |
| Idiomas soportados | Eslovaco (sk) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlmodelc` (Core ML); incluye `parakeet_vocab.json` |
| Pipeline | Automatic speech recognition |
| Libreria | coreml |
| Tamano del paquete | 483 106 251 bytes en 21 archivos |
| Modelo base | `kinit/parakeet-tdt-0.6b-v3-sk` (revision `45003b0f84e6013400f05cb5eff564461d5f4774`) |
| Autor de la conversion | m-moravcik |
| Fecha de conversion | 22 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA, un transductor basado en un codificador de tipo conformer, un decodificador autorregresivo y un módulo de decisión conjunta que predice de forma simultánea el token siguiente y su duración. Esta combinación permite emitir varios tokens por paso de decodificación y reducir la latencia en comparación con un transductor convencional. La conversión a Core ML separa el modelo en cuatro artefactos: `Encoder.mlmodelc`, `Decoder.mlmodelc`, `JointDecisionv3.mlmodelc` y `Preprocessor.mlmodelc`, acompañados de `parakeet_vocab.json`.

El preprocesador y el vocabulario se tomaron sin cambios de `FluidInference/parakeet-tdt-0.6b-v3-coreml`. El ajuste fino en eslovaco corresponde a KInIT sobre el modelo base de NVIDIA; en la información disponible no se detallan el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de técnicas de alineación como RLHF o DPO. No se han reentrenado pesos en esta conversión: solo se ha transformado el formato y se ha cuantizado el codificador.

## Capacidades

- Reconocimiento automático del habla en eslovaco a partir de audio.
- Decodificación TDT con emisión de múltiples tokens y duraciones por paso, orientada a baja latencia.
- Ejecución nativa en el ecosistema Apple mediante Core ML (dispositivos con Neural Engine o GPU Apple).
- Inferencia local sin dependencias de NeMo ni de servidores de terceros.
- Empaquetado en `.mlmodelc`, apto para integración en aplicaciones macOS, iOS o similares.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido, por ser un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en eslovaco en aplicaciones de escritorio para macOS: el modelo se integra como `.mlmodelc` en una app nativa y procesa el audio localmente, sin enviar datos a servicios en la nube.
- Subtitulado de vídeo y podcast en eslovaco: el paquete de ~483 MB permite ejecutar la transcripción en un Mac o en un dispositivo Apple sin GPU dedicada, generando transcripciones sincronizables con la pista de audio.
- Dictado por voz en herramientas de productividad: al ejecutarse sobre Neural Engine, la latencia es baja y el modelo puede invocarse en tiempo real desde un editor de texto o un campo de formulario.
- Indexación y búsqueda de archivos de audio en archivos corporativos eslovacos: la transcripción local evita problemas de privacidad cuando el material contiene datos sensibles o confidenciales.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en eslovaco, ejecutadas en el propio dispositivo del usuario.
- Procesamiento por lotes en estaciones de trabajo Mac: automatización de transcripciones de llamadas o grabaciones mediante scripts que invocan el modelo Core ML, aprovechando que no requiere servidor ni dependencias de Python pesadas.
- Prototipado de asistentes de voz en eslovaco: el modelo sirve como componente ASR de un pipeline local junto a un LLM también ejecutado en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete ocupa aproximadamente 483 MB en disco, lo que corresponde a un modelo de 0,6 B parámetros con el codificador cuantizado a 6 bits y el resto en float16.
- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada; por tamaño, el modelo es apto para memoria unificada de equipos Apple de gama media.
- GPU recomendadas: no disponible; el destino natural de Core ML son chips Apple (series M) con Neural Engine, aunque también puede ejecutarse en CPU.
- Cabe en hardware de consumo: sí, presumiblemente en cualquier Mac con chip Apple Silicon; no hay datos sobre GPUs NVIDIA o AMD.
- Opciones de despliegue: exclusivamente Core ML (`.mlmodelc`). No se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `m-moravcik/parakeet-tdt-0.6b-v3-sk-coreml` | 0,6 B | no disponible | CC BY 4.0 | Core ML | Hugging Face |
| `kinit/parakeet-tdt-0.6b-v3-sk` | 0,6 B | no disponible | no disponible | NeMo (modelo base) | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | no disponible | no disponible | NeMo | Hugging Face |
| `FluidInference/parakeet-tdt-0.6b-v3-coreml` | 0,6 B | no disponible | no disponible | Core ML | Hugging Face |

Los tres primeros son la misma familia: el modelo de NVIDIA, su ajuste fino en eslovaco por KInIT y la conversión a Core ML objeto de esta ficha. El cuarto es la conversión Core ML del modelo base, de la que se reutilizan el preprocesador y el vocabulario.

## Limitaciones y advertencias

- Solo soporta eslovaco; no hay evidencia en la información disponible de capacidades multilingües.
- El modelo no ha sido reentrenado en esta conversión, por lo que hereda los sesgos y errores del ajuste fino de KInIT y del modelo base de NVIDIA.
- Riesgo de alucinación inherente a los modelos ASR, especialmente con audio ruidoso, acentos no representados o vocabulario técnico fuera de dominio.
- No se han publicado métricas de calidad (WER, CER) en la información disponible, por lo que no es posible verificar el rendimiento de esta cuantización frente al modelo original.
- La licencia CC BY 4.0 permite uso comercial con atribución obligatoria a KInIT, NVIDIA y m-moravcik; es necesario incluir el crédito correspondiente.
- El paquete está orientado exclusivamente a Core ML: no es directamente utilizable en servidores Linux con GPUs NVIDIA sin reconvertir el modelo.
- El tamaño declarado del repositorio en Hugging Face (0.0 GB) no coincide con los 483 106 251 bytes indicados en la model card; conviene verificar los archivos antes de integrarlos.
- No se ofrecen garantías por parte de los autores del modelo.
- El módulo de decisión conjunto se denomina `JointDecisionv3.mlmodelc`, lo que sugiere una versión específica de la implementación Core ML; la compatibilidad con versiones antiguas de Core ML no está documentada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m-moravcik/parakeet-tdt-0.6b-v3-sk-coreml
- Modelo base (ajuste fino eslovaco): https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión Core ML del modelo base: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
