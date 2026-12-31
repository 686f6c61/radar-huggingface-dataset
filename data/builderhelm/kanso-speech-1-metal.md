# BuilderHelm/Kanso-Speech-1-Metal

## Resumen
Kanso-Speech-1-Metal es un modelo de reconocimiento automatico del habla (ASR) en ingles disenado para dictado privado que se ejecuta integramente en la GPU de un Mac con Apple silicon. Lo desarrolla BuilderHelm como un fine-tuning de CohereLabs/cohere-transcribe-2.0-nano, reconstruido para funcionar sobre BuilderHelmMetal, un motor de inferencia escrito en Metal y Swift.

Su rasgo diferencial es que ofrece dos estilos de transcripcion con los mismos pesos: modo Verbatim, que conserva muletillas y correcciones tal como se pronuncian, y modo Clean, que elimina muletillas y reinicios para producir el texto que el usuario queria. El paquete ocupa 471 MB con pesos de 8 y 4 bits, por lo que cabe en memoria unificada de cualquier Mac Apple silicon.

Es relevante ahora porque demuestra que un modelo ASR afinado de ~0,5 GB puede procesar clips de 9,5 segundos en 28-31 ms en un M5 (unas 300 veces mas rapido que tiempo real), habilitando dictado local sin nube. Se distribuye en beta publica (build V11.1) bajo licencia Apache 2.0, solo para ingles y con un formato de pesos propio que no es compatible con Transformers, Core ML ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (derivada de Cohere Transcribe 2.0 Nano); el paquete contiene un encoder y dos conjuntos de capas de decoder (Verbatim y Clean) |
| Parametros totales | No disponible (el paquete pesa 471 MB con cuantizacion int8/int4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (int8) y 4 bits (int4) |
| Idiomas soportados | Ingles (en); el motor acepta otros idiomas pero el modelo no ha sido verificado en ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de BuilderHelmMetal: tensors.bin + manifest.json + tokenizer.json + SHA256SUMS |

## Arquitectura y entrenamiento
El modelo parte de Cohere Transcribe 2.0 Nano, un modelo ASR encoder-decoder. BuilderHelm lo ha reconstruido para el motor BuilderHelmMetal e incluye en un unico archivo de pesos un encoder junto con dos conjuntos de capas de decoder: uno entrenado para transcripcion literal (Verbatim) y otro para transcripcion limpia (Clean). El tokenizador de Cohere se distribuye sin cambios. El formato de pesos esta documentado en el repositorio del motor.

El fine-tuning se realizo sobre voz en ingles procedente de AMI, Common Voice y el split de entrenamiento de FLEURS, ademas de voz sintetica generada con Kokoro. No se usaron grabaciones de test en el entrenamiento. No se informa del numero de tokens ni del uso de RLHF o DPO. La innovacion principal es el doble decoder Verbatim/Clean en un solo paquete y la integracion nativa con Metal para inferencia en GPU de Apple silicon sin dependencias de PyTorch.

## Capacidades
- Reconocimiento automatico del habla en ingles con dos estilos de salida: Verbatim (conserva muletillas y correcciones) y Clean (elimina muletillas y reinicios).
- Transcripcion de audio muestreado a 16 kHz mono (por ejemplo, archivos .m4a).
- Inferencia local y privada en GPU de Apple silicon mediante BuilderHelmMetal, sin enviar audio a servicios externos.
- Integracion como libreria Swift (clase CohereTranscribe dentro del paquete BuilderHelmMetal) y mediante la CLI bhmetal.
- Procesamiento muy rapido: unos 300 ms de audio transcritos por cada ms de computo en M5 (aproximadamente 300x tiempo real).
- No soporta marcas de tiempo por palabra, subtitulos en directo, tool calling, agentes, vision ni audio bidireccional.

## Casos de uso
- Dictado personal en macOS: un usuario graba notas de voz y obtiene texto limpio con el modo Clean, ejecutando todo localmente en su Mac sin conexion a internet ni envio de audio a terceros.
- Correccion de estilo editorial por voz: el modo Verbatim permite revisar exactamente lo pronunciado (muletillas, correcciones, reinicios) mientras el modo Clean ofrece la version final, util para comparar intencion y resultado.
- Transcripcion de reuniones en local: a partir de audios de 16 kHz procedentes de AMI o grabaciones propias, el modelo transcribe reuniones completas por fragmentos a 300x tiempo real sin salir del dispositivo.
- Notas clinicas o legales en entorno privado: la ejecucion 100% on-device y la licencia Apache 2.0 permiten integrar dictado en aplicaciones con requisitos estrictos de privacidad, siempre revisando numeros y cifras.
- Automatizacion de notas en aplicaciones Swift: usando el paquete Swift, una app puede invocar prepare() al iniciar la grabacion y transcribe(_:language:style:) al finalizar, sin infraestructura de servidor.
- Extraccion de texto de grabaciones de campo: transcripcion rapida de audios de entrevistas o estudios en ingles con Common Voice o FLEURS como referencia de calidad, para pipelines de analisis posteriores.
- Prototipado e investigacion ASR en Apple silicon: banco de pruebas para medir latencia, consumo de memoria (0,54 GB en M5) y comparar decoders Verbatim/Clean sobre FLEURS.

## Benchmarks y rendimiento
Tasa de error de palabra (WER) medido sobre el split de test en ingles de FLEURS (647 clips), con BuilderHelmMetal y pesos de 8 y 4 bits. Menor es mejor; normalizacion de Whisper para ingles (ignora mayusculas y la mayor parte de la puntuacion).

| Modo | Cohere Transcribe 2.0 Nano original | Kanso-Speech-1 |
|---|---:|---:|
| Clean | 5,74% | 5,58% |
| Verbatim | 5,82% | 5,69% (*) |

(*) La diferencia en Verbatim tiene un intervalo de confianza del 95% que excluye cero; la diferencia en Clean se considera empate.

Metricas de velocidad y memoria en un Apple M5 con otras aplicaciones en ejecucion:

| Metrica | Original Nano | Kanso-Speech-1 |
|---|---:|---:|
| Tiempo mediano por clip FLEURS, Clean | 31 ms | 31 ms |
| Tiempo mediano por clip FLEURS, Verbatim | 30 ms | 28 ms |
| Memoria GPU | 0,49 GB | 0,54 GB |
| Descarga | 427 MB | 471 MB |

El clip mediano dura 9,5 segundos; la version Core ML equivalente tarda unos 117 ms en el mismo Mac. No se han publicado resultados de benchmarks para otros conjuntos (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) ni en otros chips.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 0,54 GB en GPU durante inferencia en M5 (8 y 4 bits); muy inferior al total unificado de cualquier Mac Apple silicon (8 GB o mas).
- GPU recomendadas: Apple M5 (unico chip medido). Chips anteriores (M1-M4) funcionaran segun el autor, pero con mayor latencia porque carecen de los aceleradores de matriz presentes en la GPU del M5.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon; no soportado en GPU NVIDIA/AMD ni mediante Transformers, Core ML o MLX.
- Software requerido: macOS 26 o superior, Xcode 26 o superior para compilar el motor, BuilderHelmMetal 0.2.0 o superior. Versiones anteriores cargan el modelo sin avisar pero generan transcripciones Clean con los pesos Verbatim.
- Opciones de despliegue: motor BuilderHelmMetal (CLI bhmetal o paquete Swift); para Neural Engine y macOS antiguos existe la version Core ML Kanso-Speech-1. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28-31 ms por clip de 9,5 s en M5 (aprox. 300x tiempo real). El modelo tarda ~117 ms en la version Core ML en el mismo chip; no hay datos de otros chips.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano descarga | Contexto | WER FLEURS EN | Licencia | Formato/ejecucion |
|---|---|---:|---|---:|---|---|
| Kanso-Speech-1-Metal | ASR encoder-decoder dual estilo | 471 MB | No disponible | 5,58% (Clean), 5,69% (Verbatim) | Apache 2.0 | Propietario BuilderHelmMetal, macOS 26+, GPU Apple silicon |
| Kanso-Speech-1 (Core ML) | Mismo modelo, otro runtime | No disponible | No disponible | Diferencia <0,01 puntos | Apache 2.0 | Core ML, Neural Engine, macOS antiguas |
| Cohere Transcribe 2.0 Nano | ASR base | 427 MB (paquete BuilderHelm) | No disponible | 5,74% (Clean), 5,82% (Verbatim) | No disponible | Transformers (base original) |
| Whisper (familia) | ASR generalista | Varía por tamaño | No disponible | No disponible | MIT/Apache (según versión) | Transformers, llama.cpp, varios |

Solo se dispone de datos comparativos del modelo base y de las dos versiones de Kanso-Speech-1; las cifras de Whisper no se proporcionan en la documentacion disponible.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgo; el modelo solo ha sido probado en ingles y con voces de FLEURS, AMI, Common Voice y voz sintetica Kokoro.
- Riesgo de alucinacion/errores: en modo Clean puede equivocarse en importes (se documento $17,50 en lugar de $1.750), no resolver siempre las correcciones (puede conservar el valor antiguo y el nuevo) y omitir detalles como elementos de una lista o citas entre corchetes. El autor recomienda revisar numeros importantes.
- Limitaciones de idioma: solo ingles; aunque el motor acepte otros idiomas, este modelo no se ha verificado en ellos.
- Restriccion de contexto: no admite marcas de tiempo por palabra ni subtitulos en directo; no adecuado para transcripcion en vivo.
- Compatibilidad: los archivos no funcionan con Transformers, Core ML ni MLX. Requiere BuilderHelmMetal 0.2.0 o superior; versiones anteriores generan transcripciones Clean incorrectas sin aviso.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE.md con los cambios realizados; Cohere Labs no respalda este modelo.
- Evaluacion sesgada: FLEURS se uso tambien para comparar versiones durante el desarrollo, por lo que puede sobreestimar la calidad; ademas mide lectura de frases, no dictado cotidiano. Las tasas con la normalizacion de Whisper no son comparables con otras metricas.
- Rendimiento dependiente del hardware: solo medido en un Mac M5; otros chips Apple silicon no han sido verificados y previsiblemente seran mas lentos.
- Version en beta publica (V11.1): con 0 descargas y 0 likes en Hugging Face, sin validacion externa todavia.

## Enlaces
- Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Speech-1-Metal
- Version Core ML: https://huggingface.co/BuilderHelm/Kanso-Speech-1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor BuilderHelmMetal (repositorio): https://github.com/BuilderHelm/BuilderHelmMetal
- Documentacion del formato de pesos: https://github.com/BuilderHelm/BuilderHelmMetal/blob/main/Documentation/WeightFormat.md
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
