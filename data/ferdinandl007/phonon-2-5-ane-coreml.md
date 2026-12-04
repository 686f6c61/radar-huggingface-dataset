# ferdinandl007/phonon-2.5-ane-coreml

## Resumen

Phonon-2.5 ANE CoreML es una compilación Core ML del modelo de reconocimiento automático del habla Phonon-2.5 de Fermion Research, derivado a su vez de NVIDIA Parakeet TDT 0.6B v3. Su particularidad es que el encoder se ejecuta íntegramente en el Neural Engine (ANE) de los chips Apple Silicon, manteniendo transcripciones idénticas a la build GPU publicada por Muesli-HQ pero con un consumo energético mucho menor. El modelo lo publica el usuario ferdinandl007 y está pensado para integrarse en la librería FluidAudio en macOS 15 / iOS 18 o posterior.

El problema que resuelve es concreto: la build Core ML previa almacenaba los pesos del encoder como índices de paleta de 3 bits, un formato que el compilador del Neural Engine rechaza, lo que forzaba la ejecución en CPU. Esta versión reempaqueta esos pesos en un layout `sparse-g8` (máscara de 1 bit más paleta de 6 bits) que el ANE sí acepta, y además reescribe las operaciones `silu` y `sigmoid` para usar su definición matemática exacta, eliminando la deriva de activaciones que introducía la aproximación integrada del hardware.

El resultado, según la model card, es una transcripción bit a bit idéntica a la build GPU en las 83 muestras evaluadas, con un consumo de aproximadamente 2,6–3,0 J por minuto de audio frente a 18–23 J de la versión GPU, y a una velocidad de 124–126× tiempo real. El modelo soporta 25 idiomas y se distribuye con licencia CC-BY-4.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de NVIDIA Parakeet TDT 0.6B v3; encoder compilado a Core ML) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 0,6B, sin confirmar en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos paletizados: layout `sparse-g8` (máscara de 1 bit + paleta de 6 bits) en 240 matrices |
| Idiomas soportados | 25 idiomas (segun la model card; no se enumeran todos) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | Core ML (`Encoder.mlmodelc`); repo de 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una build de inferencia, no un entrenamiento nuevo. Se parte del checkpoint `FermionResearch/Phonon-2.5` (revision `2673618ad8636c8dfd20fe57e94d1f67f75bdeaa`) y se compila a Core ML mediante la herramienta FluidInference/mobius, en la ruta `models/stt/phonon-2.5/coreml`. La arquitectura subyacente corresponde a un modelo de reconocimiento del habla de tipo transducer TDT (Token-and-Duration Transducer) heredado de NVIDIA Parakeet TDT 0.6B v3, aunque la model card no detalla capas, dimensiones ni composición del dataset de entrenamiento original.

La innovación técnica de esta build se concentra en dos puntos. Primero, el reempaquetado de los pesos: las cinco matrices paletizadas originales se convierten a `sparse-g8`, de modo que las 240 matrices paletizadas quedan bit-exactas respecto al checkpoint y el compilador del ANE las acepta. Segundo, la sustitución de las operaciones de activación: el Neural Engine evalúa `silu` y `sigmoid` con una aproximación interna de baja precisión, fuente de la deriva de activaciones reportada aguas arriba; el script `tools/exact_sigmoid.py` reescribe las 72 operaciones `silu` y 24 `sigmoid` a sus definiciones exactas (`x / (1 + exp(-x))` y `1 / (1 + exp(-x))`) sin alterar las matemáticas ni los bytes de los pesos.

Solo difiere el fichero `Encoder.mlmodelc`. El preprocesador, el decoder, `JointDecisionv3` y el vocabulario se copian sin cambios de la build `Muesli-HQ/phonon-2.5-coreml` (revision `a042ef89966d289df295709b58ffdabb50bd2510`).

## Capacidades

- Reconocimiento automático del habla (ASR) con salida de transcripciones de texto.
- Soporte de 25 idiomas, entre ellos inglés, alemán, francés y español (los cuatro usados en la validación).
- Ejecución del encoder en el Neural Engine de Apple Silicon, con integración mediante FluidAudio y el contrato de componentes v3.
- Inferencia de baja energía: aproximadamente 2,6–3,0 J por minuto de audio.
- Alto throughput: 124–126× tiempo real en el hardware de validación.
- Compatibilidad con macOS 15 / iOS 18 o posterior.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá del habla ni modo de razonamiento.

## Casos de uso

- Transcripción local en aplicaciones macOS: integración mediante FluidAudio para convertir audio a texto en el propio dispositivo, aprovechando que el encoder corre en el Neural Engine y no consume GPU.
- Dictado en apps iOS: el modelo carga en iOS 18 o posterior y permite dictado en tiempo real con bajo consumo, adecuado para apps de notas o mensajería que priorizan batería.
- Subtitulado y actas de reuniones en el dispositivo: la velocidad de 124–126× tiempo real permite transcribir grabaciones largas en segundos, sin enviar audio a la nube.
- Procesamiento por lotes de archivos de audio: pipelines que recorren directorios de grabaciones y generan transcripciones, beneficiándose del bajo coste energético por minuto procesado.
- Transcripción multilingüe: al cubrir 25 idiomas, sirve para contenidos en inglés, alemán, francés, español y otros, útil en herramientas de documentación o accesibilidad.
- Prototipado e investigación en ASR sobre Apple Silicon: al ser una build Core ML reproducible con checksums y procedencia documentada, permite comparar precisión y consumo frente a la build GPU en experimentos controlados.
- Aplicaciones de accesibilidad: subtitulado en vivo de conversaciones o medios, con la ventaja de ejecución local y sin dependencia de servicios externos.

## Benchmarks y rendimiento

Datos de validación publicados en la model card (Mac con Apple Silicon, macOS 26, FluidAudio 0.18.4; comparación del encoder en ventana de 15 segundos contra el encoder fp32 de PyTorch; transcripciones sobre 83 clips públicos: 3 de LibriSpeech y 20 de FLEURS por idioma para inglés, alemán, francés y español, tres pasadas):

| Encoder | Dispositivo | Coseno vs fp32 | NRMSE vs fp32 | Transcripciones idénticas a la build GPU |
|---|---|---:|---:|---:|
| Publicado 3-bit | GPU | 0,999997 | 0,0012 | — |
| sparse-g8, sigmoid integrado | Neural Engine | 0,999546 | 0,0314 | 77/83 |
| **Este encoder** | **Neural Engine** | **0,999996** | **0,0020** | **83/83** |

Consumo energético medido con los contadores IOReport, con la línea base en reposo restada: aproximadamente 2,6–3,0 J por minuto de audio en el Neural Engine frente a 18–23 J de la build GPU, a 124–126× tiempo real (la build GPU, 111–119×). El autor advierte que son resultados de una sola máquina y 83 clips, no un benchmark completo. No se publican resultados de MMLU, HumanEval, GSM8K ni métricas WER en la información disponible.

## Requisitos de hardware

- Hardware: chips Apple Silicon con Neural Engine; el modelo está compilado para Core ML y no se ejecuta en GPU NVIDIA ni en CPU x86.
- Sistema operativo: macOS 15 / iOS 18 o posterior.
- VRAM: no aplica; el consumo es de memoria unificada del SoC Apple, sin cifra publicada. El repositorio ocupa 0,4 GB.
- GPU recomendadas: no aplica (build para Neural Engine); la build GPU de referencia se ejecuta en Apple Silicon.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon compatibles con macOS 15 / iOS 18.
- Despliegue: Core ML a través de FluidAudio (`AsrModels.loadLocal` con `encoderComputeUnits: .cpuAndNeuralEngine`); no se documentan vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un LLM.
- Latencia: la primera carga compila el encoder para el Neural Engine (alrededor de un minuto); las cargas posteriores tardan menos de un segundo.
- Throughput: 124–126× tiempo real; energía de 2,6–3,0 J por minuto de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/idiomas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-2.5 ANE CoreML (este) | ASR Core ML para Neural Engine | 25 idiomas | 83/83 transcripciones idénticas a la build GPU; 2,6–3,0 J/min; 124–126× tiempo real | CC-BY-4.0 (pesos), Apache-2.0 (código) | Hugging Face |
| Muesli-HQ/phonon-2.5-coreml | ASR Core ML build GPU | 25 idiomas (mismo modelo base) | Coseno 0,999997 vs fp32; 18–23 J/min; 111–119× tiempo real | no disponible en la información | Hugging Face |
| FermionResearch/Phonon-2.5 | ASR checkpoint original | 25 idiomas | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- La validación se limita a una sola máquina Apple Silicon, 83 clips y tres pasadas; el propio autor indica que no es un benchmark completo.
- Solo se han probado transcripciones en inglés, alemán, francés y español, aunque se declaran 25 idiomas; el rendimiento en el resto no está verificado.
- Dependencia estricta de hardware y sistema: requiere Apple Silicon, Neural Engine y macOS 15 / iOS 18 o posterior; no es portable a otras plataformas.
- La primera carga en cada dispositivo tarda alrededor de un minuto por la compilación del encoder para el ANE.
- Riesgo de alucinación inherente a los modelos ASR (inserciones u omisiones en audio ruidoso o con acentos no vistos); no se documentan tasas de error.
- Sesgos: no se documentan sesgos conocidos ni composición del dataset de entrenamiento original.
- Licencia: los pesos son CC-BY-4.0, lo que exige atribución; el código es Apache-2.0. El repositorio incluye `NOTICE` con la cadena de atribución (NVIDIA, Fermion Research, Muesli-HQ) y no implica el aval de dichas entidades.
- El modelo base deriva de NVIDIA Parakeet TDT 0.6B v3; conviene revisar las condiciones de la licencia original del checkpoint antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ferdinandl007/phonon-2.5-ane-coreml
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2.5
- Build GPU de referencia: https://huggingface.co/Muesli-HQ/phonon-2.5-coreml
- Herramienta de conversión: https://github.com/FluidInference/mobius
- Librería de inferencia: FluidAudio (referenciada en la model card, sin URL directa en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada
