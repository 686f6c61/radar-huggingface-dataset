# ideaplexa/cohere-transcribe-2.0-coreml

## Resumen

`ideaplexa/cohere-transcribe-2.0-coreml` es una conversión a Core ML con cuantización INT8 de 8 bits (`q8`, receta `XFold`) del modelo de reconocimiento automático del habla [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), un modelo de 2B parámetros con encoder Conformer y decoder autorregresivo. El paquete lo publica el usuario `ideaplexa` a partir de la conversión previa de `FluidInference/cohere-transcribe-2.0-coreml`, y está pensado para ejecutarse en Apple Silicon a través de FluidAudio y la aplicación Voicetypr.

El problema técnico que resuelve es doble: una cuantización INT8 ingenua del encoder Conformer degrada la transcripción porque las activaciones FFN de alto rango dinámico desbordan los rangos intermedios de FP16/INT8; además, mantener demasiados pesos en FP16 supera el límite de colocación de ~2 GiB del Apple Neural Engine (ANE) y fuerza al encoder completo a ejecutarse en CPU. La receta `XFold` protege las proyecciones propensas al desbordamiento y deja el encoder en 1,99 GB, de modo que cabe en el ANE, mientras que el decoder autorregresivo con caché KV externa (151,5 MB) se ejecuta en CPU.

El bundle pesa 2,26 GB (un 48 % menos que los 4,34 GB del FP16) y soporta 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. La propuesta es relevante para desarrolladores que necesitan ASR multilingüe local en macOS/Apple Silicon con el WER del modelo de 2B y la latencia de un pipeline optimizado para ANE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder autorregresivo con caché KV externa (familia cohere_asr_v2) |
| Parametros totales | 2B (según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`q8`, receta `XFold`) en encoder y decoder (`v5Int8`); referencia FP16 del bundle original |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), repartido en `cohere_encoder_v3`, `cohere_decoder_cache_external_v5_int8`, `cohere_cross_kv`, `cohere_alignment_head`; más `vocab.json` y `alignment_tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0 (2B), un sistema ASR con encoder Conformer y decoder autorregresivo. Esta versión Core ML conserva esa estructura y la empaqueta en cuatro submodelos ejecutables por Core ML: encoder (`v3`, 1.987.398.272 bytes de pesos), decoder con caché KV externa (`v5_int8`, 151.537.728 bytes), `cross_kv` (33.560.192 bytes) y head de alineación para timestamps (84.969.024 bytes). Los ficheros `vocab.json` (322.131 bytes) y `alignment_tokenizer.json` (1.639.617 bytes) acompañan al bundle.

La innovación técnica es la cuantización protegida `XFold`: en lugar de cuantizar a INT8 todos los pesos, se preservan en precision superior determinadas proyecciones sensibles al rango dinámico para evitar los desbordamientos en las activaciones FFN del encoder. Además, se fija un reparto de cómputo recomendado: encoder en `.cpuAndNeuralEngine` y decoder en `.cpuOnly` con `decoderVariant: .v5Int8`. El autor advierte explícitamente de no usar `.cpuAndGPU` ni `.all`, porque en sus pruebas con Metal GPU en M4 Pro los tiempos subían a 4–7 s por clip y la precisión empeoraba. También señala que FluidAudio asigna por defecto `.v5` (decoder FP16) a `.transcribe2`, por lo que hay que pasar `decoderVariant: .v5Int8` de forma explícita al cargar `q8/`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada; solo consta la arquitectura ASR y el hecho de que esta ficha es una cuantización de la conversión de FluidInference.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas, con modo de idioma conocido y modo verbatim.
- Decodificación autorregresiva con caché KV externa y head de alineación para timestamps de palabra (opcional, `wordTimestamps: false` en el ejemplo de uso).
- Ejecución local en Apple Silicon con reparto de cómputo controlable entre CPU, GPU y Neural Engine.
- Optimización específica para el ANE: encoder de 1,99 GB colocado en el Neural Engine y decoder en CPU para evitar la sobrecarga de despacho por paso del ANE y la inestabilidad de la GPU de Core ML.
- Integración con FluidAudio (0.18.8+) y con la app Voicetypr del mismo autor.
- Peso reducido un 48 % frente al FP16 (2,26 GB frente a 4,34 GB) manteniendo el mismo WER en el conjunto de evaluación.
- Multilingüe con cobertura declarada de árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.

## Casos de uso

- Dictado por voz en macOS: el paquete está pensado para Voicetypr y FluidAudio, de modo que una app de dictado puede transcribir en local con el encoder en ANE y el decoder en CPU, sin enviar audio a la nube y con el WER del modelo de 2B (5,11 % en el agregado de 7 idiomas del benchmark).
- Transcripción de reuniones y notas de voz en español, inglés, francés, alemán, etc.: los tiempos p50/p95 reportados (373,4 / 496,7 ms por clip) permiten un flujo casi interactivo en Apple silicon, siempre que se use el split `NE / CPU` recomendado.
- Subtitulado con marcas de tiempo: el bundle incluye `cohere_alignment_head.mlmodelc` y `alignment_tokenizer.json`, por lo que puede generar timestamps de palabra si se activa `wordTimestamps: true`, útil para vídeo o transcripciones alineadas.
- Pipeline de ASR offline en portátiles Apple: el uso de memoria del host baja de 4,50 GB (FP16 en CPU) a 0,46 GB (q8 NE/CPU), lo que permite ejecutar la transcripción en macOS sin agotar la RAM del sistema.
- Atención al cliente o captura de voz en local para cumplimiento de privacidad: al ejecutarse con Core ML en el dispositivo, el audio no sale del equipo, lo que encaja en escenarios con requisitos de residencia de datos.
- Transcripción multilingüe de contenido: soporte de 14 idiomas, incluidos japonés (CER 1,97 %) y coreano (WER 8,74 %), adecuado para analizar grabaciones de personas en varios idiomas sin cambiar de modelo.
- Integración en apps Swift: la API de FluidAudio (`CoherePipeline.loadModels`) permite cargar `q8/` directamente en un proyecto Swift con Core ML.

## Benchmarks y rendimiento

El autor publica un benchmark sobre 120 clips disjuntos de FLEURS en 8 idiomas (15 por idioma: en, es, de, pl, ar, vi, ja, ko), medido en un Apple M4 Pro (48 GB), macOS 27.2.1 y FluidAudio 0.18.8, con idioma conocido, modo verbatim y timestamps desactivados.

| Modelo y unidades (`Enc / Dec`) | Tamano del bundle | WER 7 idiomas | CER japonés | Texto exacto vs FP16 | Enc medio | Dec medio | p50 / p95 total | RSS del host |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2B FP16 (`CPU / CPU`) | 4,34 GB | 5,11 % | 1,97 % | 120 / 120 | 515,6 ms | 210,5 ms | 719,5 / 861,8 ms | 4,50 GB |
| 2B `q8` XFold (`NE / CPU`, recomendado) | 2,26 GB | 5,11 % | 1,97 % | 118 / 120 | 179,7 ms | 203,1 ms | 373,4 / 496,7 ms | 0,46 GB |
| 2B `q8` XFold (`NE / NE`) | 2,26 GB | 5,11 % | 1,97 % | 118 / 120 | 180,4 ms | 344,9 ms | 499,2 / 738,2 ms | 0,23 GB |
| Nano Q8 (`NE / NE`, 450M) | 0,51 GB | 6,44 % | 2,76 % | 88 / 120 | 48,8 ms | 174,4 ms | 212,5 / 344,5 ms | 0,29 GB |

Desglose por idioma (WER; japonés en CER), 15 clips por idioma:

| Idioma | 2B FP16 (`CPU / CPU`) | 2B `q8` XFold (`NE / CPU`) | Nano Q8 (`NE / NE`) | Diferencia 2B q8 vs Nano Q8 |
|---|---:|---:|---:|---:|
| en | 3,77 % | 3,77 % | 5,35 % | -1,57 pp |
| es | 1,67 % | 1,67 % | 2,51 % | -0,84 pp |
| de | 1,93 % | 1,93 % | 2,21 % | -0,28 pp |
| pl | 3,07 % | 3,07 % | 5,75 % | -2,68 pp |
| ar | 14,02 % | 14,33 % | 15,85 % | -1,52 pp |
| vi | 4,33 % | 4,09 % | 6,01 % | -1,92 pp |
| ja (CER) | 1,97 % | 1,97 % | 2,76 % | -0,79 pp |
| ko | 8,74 % | 8,74 % | 9,22 % | -0,49 pp |

El autor indica además un tiempo de carga en caché caliente de 0,63 s en M4 Pro tras la compilación inicial del plan del ANE; la primera ejecución en frío tarda más.

## Requisitos de hardware

- Entorno: Apple Silicon con Core ML y macOS; las mediciones son de un Apple M4 Pro con 48 GB de RAM y macOS 27.2.1, con FluidAudio 0.18.8.
- VRAM/ANE: el encoder ocupa 1,99 GB de pesos, deliberadamente por debajo del umbral de ~2 GiB del Apple Neural Engine; el bundle completo pesa 2,26 GB.
- Memoria del host: RSS de 0,46 GB con el split `NE / CPU` recomendado, frente a 4,50 GB del FP16 en CPU y 0,23 GB con `NE / NE`.
- GPU recomendadas: el modelo no está pensado para GPU; el autor advierte de no usar `.cpuAndGPU` ni `.all` (4–7 s por clip y precisión degradada en sus pruebas). Para GPU NVIDIA no hay soporte Core ML en esta ficha.
- Cabeza en GPU de consumo: no aplica en el sentido x86; su entorno objetivo son Mac con Neural Engine. No se aportan mediciones en Mac de 8 GB o 16 GB ni en versiones anteriores de macOS.
- Despliegue: Core ML con FluidAudio (0.18.8+) y la app Voicetypr. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia: por clip, p50 373,4 ms y p95 496,7 ms con el split recomendado (`NE / CPU`); 499,2 / 738,2 ms en `NE / NE`; 212,5 / 344,5 ms para el baseline Nano Q8. El tiempo de encoder es 179,7 ms y el de decoder 203,1 ms en `NE / CPU`. El throughput total no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Vulnerabilidad de idiomas | Tamaño de pesos | WER 7 idiomas (FLEURS) | CER japones | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| 2B FP16 (`CPU / CPU`) | 2B | 14 | 4,34 GB | 5,11 % | 1,97 % | Apache 2.0 | Conversión FluidInference Core ML |
| 2B `q8` XFold (`NE / CPU`) | 2B | 14 | 2,26 GB | 5,11 % | 1,97 % | Apache 2.0 | Este paquete (ideaplexa) |
| Nano Q8 (`NE / NE`) | 450M | No disponible (14 en el bundle completo) | 0,51 GB | 6,44 % | 2,76 % | Apache 2.0 | Baseline Core ML citado por el autor |

El paquete de este repositorio iguala el WER del FP16 con la mitad de tamaño y menos de una décima parte del RSS del host, y supera al baseline Nano Q8 en los ocho idiomas evaluados (las mayores ventajas están en polaco, -2,68 pp, y vietnamita, -1,92 pp). No hay otras alternativas comparables publicadas en la información proporcionada.

## Limitaciones y advertencias

- No usar `.cpuAndGPU` ni `.all` con Core ML: el autor reporta ejecuciones lentas (4–7 s por clip) y precisión degradada con Metal GPU en M4 Pro.
- Hay que pasar `decoderVariant: .v5Int8` explícitamente en FluidAudio al cargar `q8/`; de lo contrario la librería usa `.v5` (decoder FP16), que no corresponde a los pesos INT8.
- La medición cubre 120 clips de FLEURS en 8 de los 14 idiomas soportados; el rendimiento en griego, neerlandés, italiano, francés, portugués y chino no está reportado.
- No se han medido el rendimiento y la memoria en Mac de 8 GB o 16 GB ni en versiones anteriores de macOS.
- El árabe tiene un WER notablemente alto (14,33 %) frente al resto de idiomas; conviene validar antes de usarlo en producción para esa lengua.
- La primera ejecución en frío compila el plan del ANE y es más lenta que la carga en caché caliente (0,63 s).
- El modelo base no incluye datos de entrenamiento, sesgos ni composición del dataset en esta ficha; no se puede evaluar su robustez fuera de FLEURS.
- Riesgo de alucinación o de transcripciones incorrectas en audio ruidoso o con solapamiento de voces: no hay datos de este tipo en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; se deben conservar `LICENSE` y `NOTICE` y cumplir la atribución a Cohere Labs y a FluidInference (repositorios base y conversión).
- El paquete se publica en formato Core ML exclusivamente; no hay pesos portables a x86, CUDA o GGUF en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ideaplexa/cohere-transcribe-2.0-coreml
- Repo de pesos base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión Core ML original: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Biblioteca FluidAudio: https://github.com/FluidInference/FluidAudio
- Aplicación Voicetypr: https://github.com/ideaplexa/voicetypr
