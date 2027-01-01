# konstbet/cohere-transcribe-2.0-ONNX

## Resumen

Cohere Transcribe 2.0 en formato ONNX es una conversión del modelo de reconocimiento automático del habla (ASR) de Cohere Labs, un encoder-decoder basado en Conformer con 2.000 millones de parámetros. El repositorio `konstbet/cohere-transcribe-2.0-ONNX` es una copia autoalojada de la conversión de ONNX Community a Transformers.js, mantenida para el proyecto Brevier, y redistribuida bajo licencia Apache 2.0. Incluye pesos cuantizados q4f16 (para WebGPU con `shader-f16`) y q4 (para CPU o WebGPU sin soporte de fp16), además de copias comprimidas con zstd de los ficheros grandes de pesos.

El modelo cubre 14 idiomas, detecta automáticamente el idioma hablado y ofrece dos modos de transcripción: literal (conserva muletillas y repeticiones) y limpio (elimina disfluencias). Además, actúa como alineador forzado al generar marcas de tiempo a nivel de palabra mediante dos cabeceras auxiliares de temporización en el encoder.

Su relevancia actual radica en que permite ejecutar ASR de 2B parámetros íntegramente en el navegador o en entornos edge con `@huggingface/transformers` 4.4 o superior, sin depender de infraestructura GPU en servidor, algo poco habitual para un modelo de esta escala con marcas de tiempo y detección de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Conformer (FastConformer + Transformer decoder con grouped-query attention) |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (WebGPU con `shader-f16`), q4 (CPU / WASM / WebGPU sin `shader-f16`) |
| Idiomas soportados | 14: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino mandarín, japonés, coreano, vietnamita y árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data*`), con copias `.zst` comprimidas con zstd |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es un FastConformer con rotary position embeddings, normalización QK, activaciones SwiGLU y RMSNorm, que transforma el espectrograma log-Mel (audio a 16 kHz, mono) en representaciones acústicas. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de texto. Dos cabeceras pequeñas sobre el encoder predicen los tiempos de inicio y fin de cada palabra.

El entrenamiento es supervisado desde cero con entropía cruzada sobre los tokens de salida. Para las cabeceras de marcas de tiempo se emplean una pérdida CTC con riesgo bayesiano y una pérdida de entropía cruzada binaria. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática del idioma o selección manual.
- Generación de transcripciones en dos modos: literal (mantiene muletillas y repeticiones) y limpio (elimina disfluencias).
- Marcas de tiempo a nivel de palabra mediante dos cabeceras de temporización sobre el encoder.
- Alineación forzada: el modelo puede alinear un texto dado con un audio.
- Ejecución en navegador mediante Transformers.js 4.4 o superior, con backend WebGPU o WASM.
- Entrada de audio flexible: ficheros y URLs se remuestrean a 16 kHz y el audio multicanal se promedia a mono.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Subtitulado web en el navegador: el modelo puede transcribir audio de un reproductor o de una grabación subida por el usuario mediante Transformers.js y WebGPU, generando marcas de tiempo por palabra para sincronizar subtítulos sin enviar el audio a un servidor.
- Búsqueda y navegación por contenido audiovisual: las marcas de tiempo por palabra permiten indexar transcripciones y localizar frases concretas dentro de vídeos o pódcast de larga duración.
- Actas y notas de reuniones: el modo `clean` elimina muletillas y repeticiones, lo que reduce la limpieza posterior de transcripciones de reuniones multilingües con detección automática de idioma.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones o contenido para personas con discapacidad auditiva, ejecutada localmente en el cliente para no exponer datos personales.
- Alineación forzada en pipelines de datos: el modelo actúa como alineador, por lo que puede sincronizar guiones, subtítulos existentes o locuciones con el audio correspondiente para anotar datasets de entrenamiento.
- Atención al cliente con grabaciones: transcripción y sellado temporal de llamadas en varios idiomas para auditar calidad, cumplimiento normativo o generar registros de conversación sin depender de APIs externas.
- Prototipado offline en edge: despliegue con `dtype: 'q4'` y `device: 'wasm'` en entornos sin GPU para transcribir notas de voz o entradas cortas en aplicaciones de escritorio o web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ONNX suman 6,8 GB en el repositorio, incluyendo las variantes q4 y q4f16 y las copias `.zst`. Con cuantización q4 se espera una huella en torno a 1,5-2 GB, y con q4f16 algo mayor; el dato exacto por variante no está disponible.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Para WebGPU se requiere un adaptador con soporte de `shader-f16` si se usa q4f16; en caso contrario debe usarse q4.
- GPU de consumo: no se confirma compatibilidad con modelos concretos como RTX 4090 o similares; al ser una conversión orientada a navegador y WASM, el modelo está pensado también para CPU.
- Opciones de despliegue: `@huggingface/transformers` 4.4 o superior con pipeline `automatic-speech-recognition`, backend `webgpu` o `wasm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La memoria en CPU es restrictiva para un modelo de 2B parámetros; en WebGPU con q4f16 el rendimiento dependerá del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| konstbet/cohere-transcribe-2.0-ONNX | 2B | 14 | No disponible | Apache 2.0 | ONNX (q4, q4f16) | Conversión autoalojada para Transformers.js |
| onnx-community/cohere-transcribe-2.0-ONNX | 2B | 14 | No disponible | Apache 2.0 | ONNX | Conversión original de ONNX Community, incluida fp32 completa |
| CohereLabs/cohere-transcribe-2.0 | 2B | 14 | No disponible | Apache 2.0 | No disponible | Modelo base oficial en PyTorch |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | 14 | No disponible | Apache 2.0 | No disponible | Hermano pequeño con las mismas funciones |

La diferencia principal entre los repositorios ONNX es la inclusión de copias `.zst` y de los ficheros sin comprimir en este repositorio, mientras que la conversión de ONNX Community es la fuente original. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Repositorio no oficial: es una copia mantenida para Brevier, con 0 descargas y 0 likes en el momento de la consulta; conviene verificar que la fuente canónica siga siendo `onnx-community/cohere-transcribe-2.0-ONNX`.
- No incluye los pesos ONNX fp32 completos del repositorio original; si se necesita precisión completa, hay que acudir a la conversión original.
- La cuantización q4 puede degradar la precisión de la transcripción en audio ruidoso o con acentos marcados; no hay datos públicos de la pérdida de calidad.
- Riesgo de alucinación propio de modelos ASR: posible generación de texto plausible en segmentos con silencio, música o ruido fuerte.
- Limitación a 14 idiomas: el audio en otros idiomas puede ser transcrito erróneamente o detectado de forma incorrecta.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución y conservación del aviso de licencia.
- Requiere `@huggingface/transformers` 4.4 o superior para reconocer la arquitectura `cohere_asr_v2`; versiones anteriores no funcionan.
- El uso en CPU con un modelo de 2B parámetros puede ser lento para audios largos; no se han publicado cifras de latencia.
- Los ficheros `.zst` deben descomprimirse en el cliente (por ejemplo con `fzstd`), lo que añade complejidad de integración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/cohere-transcribe-2.0-ONNX
- Conversión original de ONNX Community: https://huggingface.co/onnx-community/cohere-transcribe-2.0-ONNX
- Modelo base oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Sitio de Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
