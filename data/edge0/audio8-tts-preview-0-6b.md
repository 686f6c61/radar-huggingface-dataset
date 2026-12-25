# Edge0/Audio8-TTS-Preview-0.6b

## Resumen

Audio8 TTS Preview 0.6B es un modelo de texto a voz (TTS) multilingue con clonacion de voz zero-shot, desarrollado por Edge0. Con 601.159.424 parametros (excluyendo el codec), resuelve la sintesis de voz de alta fidelidad a 44,1 kHz a partir de texto, incluyendo la posibilidad de imitar una voz de referencia sin entrenamiento adicional. Su relevancia actual radica en que ofrece calidad de nivel SOTA a una escala compacta de 0.6B, lo que permite despliegue en GPU de consumo e incluso en CPU mediante una variante ONNX INT4.

El modelo emplea una arquitectura DualAR (dos transformadores autorregresivos) inspirada en Fish Audio S2 Pro: un transformador lento que predice un token semantico por frame de audio y un transformador rapido que predice los codebooks del codec condicionado en el estado oculto del lento. Incluye su propio codec neuronal de audio a 44,1 kHz, tokenizador y procesador, empaquetados en el mismo repositorio.

Soporta 11 idiomas (cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español) bajo licencia Apache 2.0. Se trata de una version preview, con cobertura linguistica intencionalmente limitada y con planes de ampliacion en futuras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (dos transformadores autorregresivos: Slow AR y Fast AR) inspirada en Fish Audio S2 Pro |
| Parametros totales | 601.159.424 (excluyendo el codec) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | FP16/BF16 (checkpoint principal); variante ONNX INT4 (weight-only INT4 en pesos AR, FP16 en activaciones, KV cache y codec) |
| Idiomas soportados | yue, zh, nl, en, fr, de, it, ja, ko, pl, es (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); ONNX INT4 en repositorio separado |

Detalles adicionales de arquitectura:

| Componente | Configuracion |
|---|---|
| Slow AR | 24 capas, anchura 896, 14 cabezas de atencion, 2 KV heads |
| Fast AR | 4 capas, anchura 896, 14 cabezas de atencion, 2 KV heads |
| Tokens acusticos | 10 codebooks, 4.096 entradas por codebook |
| Codec | 44,1 kHz, 2.048 muestras por frame (~21,5 frames/s) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura DualAR de dos transformadores autorregresivos. El Slow AR (24 capas, anchura 896, 14 cabezas de atencion con 2 KV heads) predice un token semantico por cada frame de audio. El Fast AR (4 capas, mismas dimensiones) predice los codebooks del codec para ese frame, condicionado en el estado oculto del Slow AR y en los codebooks previos. Los tokens acusticos se representan con 10 codebooks de 4.096 entradas cada uno. El codec neuronal integrado, a 44,1 kHz con 2.048 muestras por frame (~21,5 frames/s), se encarga tanto de la codificacion del audio de referencia como de la decodificacion a forma de onda, por lo que no se necesita un checkpoint de codec externo.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La inspiracion arquitectonica declarada es Fish Audio S2 Pro. El modelo se distribuye con codigo remoto de Transformers (`trust_remote_code=True`) y requiere `transformers>=4.57.0,<5`, `torch>=2.5.0` y `torchaudio>=2.5.0`.

## Capacidades

- Sintesis de voz multilingue en 11 idiomas: cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español.
- Clonacion de voz zero-shot: imita una voz a partir de un audio de referencia y su transcripcion exacta, sin entrenamiento adicional.
- Generacion sin referencia: permite sintetizar voz sin audio de referencia omitiendo `reference_audio` y `reference_text`.
- Salida de audio a 44,1 kHz mediante codec neuronal integrado (codificacion y decodificacion en el mismo repositorio).
- Control de generacion mediante parametros de muestreo: `temperature`, `top_p`, `top_k`, `max_new_tokens`.
- Soporte de batching en inferencia (el repositorio de GitHub menciona inferencia por lotes).
- Soporte de ajuste fino supervisado (supervised fine-tuning) segun el repositorio de GitHub.
- Despliegue en CPU via ONNX Runtime con variante INT4, incluyendo CLI, servicio web y HTTP, streaming PCM y registro de voces.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de la referencia de voz, ni modo de razonamiento.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo sintetiza texto largo en 11 idiomas a 44,1 kHz con una ventana de hasta 2.048 posiciones empaquetadas de texto/audio, adecuada para parrafos extensos y para mantener coherencia de voz mediante clonacion zero-shot.
- Clonacion de voz para doblaje y localizacion: a partir de una grabacion de referencia y su transcripcion, se genera la misma voz en otro de los idiomas soportados, lo que permite doblar contenido sin locutores adicionales.
- Asistentes de voz y agentes conversacionales: la generacion sin referencia permite crear voces sinteticas para respuestas habladas en tiempo real; el despliegue ONNX INT4 en CPU (~1 GiB tras la carga en Apple M2) facilita integrarlo en entornos sin GPU.
- Accesibilidad y lectura de pantalla: sintesis de texto a voz de alta fidelidad (44,1 kHz) para aplicaciones de lectura asistida, con soporte de espanol, ingles, frances, aleman, etc.
- Generacion de contenido para video y podcast: produccion de locuciones en multiples idiomas con una voz consistente mediante registro de voces en el flujo ONNX (voice registration).
- Prototipado de interfaces de voz en desarrollo: el modelo se carga con `AutoModel` y `AutoProcessor` de Transformers y permite control fino de muestreo (`temperature`, `top_p`, `top_k`), lo que agiliza iteraciones en pipelines de sintesis.
- Servicios HTTP de TTS en produccion ligera: la variante ONNX INT4 incluye servicio web y HTTP con streaming PCM, sin dependencia de PyTorch ni Transformers tras la descarga, adecuada para despliegues de baja memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 601.159.424 parametros en BF16/FP16, el checkpoint ocupa aproximadamente 1,2 GB en pesos, mas KV cache y codec; el repo completo pesa 2,6 GB.
- GPU recomendadas: la model card indica que se recomienda una GPU con CUDA, sin especificar modelos concretos (A100, H100, RTX 4090, etc. no se mencionan).
- Cabe en GPU de consumo: si, segun el tamano de pesos (~1,2 GB en BF16), aunque la model card no enumera GPU concretas.
- Despliegue en CPU: variante ONNX INT4 con ONNX Runtime `CPUExecutionProvider`, sin CUDA; aproximadamente 1 GiB de memoria tras la carga en la configuracion probada con Apple M2.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (PyTorch, CUDA o CPU); ONNX Runtime (variante INT4, con CLI, servicio web/HTTP y streaming PCM). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Audio8 TTS Preview 0.6B | 601.159.424 (sin codec) | Hasta 2.048 posiciones | 11 | Apache 2.0 | DualAR, clonacion zero-shot, codec 44,1 kHz integrado, variante ONNX INT4 |
| Fish Audio S2 Pro | no disponible | no disponible | no disponible | no disponible | Citado como inspiracion arquitectonica; datos no disponibles en la informacion proporcionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos TTS comparables |

## Limitaciones y advertencias

- Version preview: la cobertura linguistica esta limitada intencionalmente a los 11 idiomas recomendados; se planea ampliar el multilingue y el soporte de dialectos chinos en futuras versiones.
- La clonacion zero-shot exige que la transcripcion de referencia coincida exactamente con el contenido hablado en el audio de referencia; una transcripcion incorrecta degrada el resultado.
- Requiere `trust_remote_code=True` y codigo personalizado de Transformers, lo que implica revisar los ficheros del repositorio antes de ejecutarlo.
- Dependencias de version estrictas: `transformers>=4.57.0,<5`, `torch>=2.5.0`, `torchaudio>=2.5.0`, Python 3.10 o superior.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad objetivas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una version preview conviene validar la calidad y estabilidad antes de llevarla a produccion.
- En la variante ONNX INT4, el registro de voces libera las sesiones de sintesis antes de cargar el codificador del codec para controlar el pico de memoria; hay que tener en cuenta este comportamiento en despliegues concurrentes.
- No se dispone de datos de latencia ni throughput para planificar capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- Variante ONNX INT4: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Demo en vivo: https://edge0-ai.github.io/Audio8_TTS/preview-0.6b/
- Web de Edge0: https://edge0.ai/
- Licencia: https://github.com/Edge0-AI/Audio8_TTS/blob/master/LICENSE
- Proyecto inspirador (Fish Audio S2 Pro): https://github.com/fishaudio/fish-speech
