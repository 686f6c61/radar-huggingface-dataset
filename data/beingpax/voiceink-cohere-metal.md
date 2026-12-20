# beingpax/VoiceInk-Cohere-Metal

## Resumen

VoiceInk-Cohere-Metal es un repositorio de pesos cuantizados de Cohere Transcribe 2.0 y Cohere Transcribe 2.0 Nano, empaquetados en el formato del motor `cohere-metal`, un motor Metal escrito a mano que la aplicación VoiceInk utiliza para ejecutar modelos de reconocimiento automático del habla (ASR) sobre la GPU de Macs con Apple Silicon. El autor del repositorio es beingpax, y el modelo base es CohereLabs/cohere-transcribe-2.0 (junto con su variante nano), publicado por Cohere Labs bajo licencia Apache-2.0.

El repositorio no contiene un modelo nuevo, sino dos builds cuantizados listos para el motor: una versión nano en 8 bits (514 MB) y una versión 2.0 con encoder en 4 bits (q4b16) y decoder en 8 bits (1,38 GB). Ambos cubren 15 idiomas y están orientados a transcripción local con marcas de tiempo a nivel de palabra, con requisitos de macOS 26 o superior y GPU Apple Silicon.

Su relevancia práctica radica en que permite ejecutar ASR de calidad cercana a la referencia (1,51 % de WER en LibriSpeech test-clean con el encoder q4b16 frente a 1,55 % con 8 bits) a velocidades de 39x tiempo real en un M2 Pro, con un consumo de memoria muy reducido para el tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático del habla (ASR) con cabezales de marcas de tiempo de palabras |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (int8 con una escala fp32 por fila) y q4b16 (int4 con bloques de 16 y escala u8 por bloque más escala fp32 por fila) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de cohere-metal: `weights.bin`, `index.json`, `vocab.json` y `alignment.json` |

Detalle de los dos builds incluidos:

| Carpeta | Modelo fuente | Encoder | Decoder | Tamano |
|---|---|---|---|---|
| `cohere-transcribe-2.0-nano-q8` | cohere-transcribe-2.0-nano (commit `d99838e`) | 8 bits | 8 bits | 514 MB |
| `cohere-transcribe-2.0-q4b16` | cohere-transcribe-2.0 (commit `e7a14c4`) | 4 bits (q4b16) | 8 bits | 1,38 GB |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0, un sistema ASR de tipo encoder-decoder con cabezales de alineamiento para marcas de tiempo a nivel de palabra (`alignment.json`). El repositorio no aporta detalles sobre el número de capas, dimensiones ocultas, datos de entrenamiento ni si hubo fases de ajuste con RLHF o DPO; esa información corresponde a las model cards de Cohere Labs y no está incluida en la información disponible.

La innovación técnica de este repositorio reside en la cuantización y el empaquetado para `cohere-metal`. El formato q4b16 almacena pesos int4 firmados (dos por byte); cada bloque de 16 pesos tiene una escala u8 relativa al bloque de mayor magnitud de la fila, y cada fila tiene una escala fp32. El motor expande los pesos a int8 en la GPU antes de cada multiplicación, o una sola vez al cargar en Macs con al menos 32 GB de memoria de trabajo gráfica. El formato de 8 bits usa pesos int8 firmados con una escala fp32 por fila, igual que en cohere-metal original.

## Capacidades

- Reconocimiento automático del habla en 15 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Transcripción con marcas de tiempo a nivel de palabra mediante los cabezales de alineamiento incluidos en `alignment.json`.
- Modo limpio (clean mode) de transcripción, documentado en la evaluación del autor.
- Ejecución local sobre GPU Apple Silicon mediante el motor Metal `cohere-metal`, sin dependencias de servidores externos.
- Integración con la aplicación VoiceInk para dictado por voz.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en escritorio: VoiceInk utiliza estos pesos para transcribir voz a texto en tiempo real sobre la GPU del Mac, con latencias de 188 ms por clip en el build q4b16 sobre un M2 Pro, lo que permite una experiencia de dictado prácticamente instantánea.
- Transcripción de reuniones y notas de voz: el modelo produce marcas de tiempo por palabra, lo que facilita la generación de actas sincronizadas y la navegación por el audio transcrito.
- Subtitulado y generación de subtítulos: las marcas de tiempo a nivel de palabra permiten segmentar y alinear subtítulos en 15 idiomas sin servicios en la nube.
- Procesamiento por lotes de archivos de audio en local: la velocidad de 39x tiempo real (build 2.0 q4b16) y 137x tiempo real (nano 8 bits) en un M2 Pro hace viable transcribir horas de audio en minutos sin coste de API.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo con un motor Metal local, el audio no sale del Mac, lo que encaja en entornos sanitarios, legales o corporativos con datos sensibles.
- Transcripción multilingüe de contenido audiovisual: con soporte para 15 idiomas, el modelo puede transcribir entrevistas, pódcast o vídeos en distintos idiomas usando un único build.
- Integración en herramientas de accesibilidad: transcripción en directo de voz a texto para personas con dificultades auditivas o motoras, aprovechando la baja latencia del build nano (514 MB, 137x tiempo real).

## Benchmarks y rendimiento

Evaluación sobre 500 clips de LibriSpeech test-clean (40 hablantes), inglés, modo limpio, marcas de tiempo activadas, en un Apple M2 Pro:

| Modelo | WER | Velocidad | Mediana por clip |
|---|---|---|---|
| 2.0, encoder q4b16 | 1,51 % | 39x tiempo real | 188 ms |
| 2.0, encoder 8 bits (referencia) | 1,55 % | 41x tiempo real | 179 ms |
| 2.0 Nano, 8 bits | 1,85 % | 137x tiempo real | No disponible |

El autor indica además que los builds q4b16 y 8 bits de 2.0 produjeron el mismo texto normalizado en 494 de 500 clips. No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros idiomas o en conjuntos como Common Voice) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon y macOS 26 o posterior; el motor `cohere-metal` está escrito específicamente para Metal.
- Memoria para el build nano 8 bits: 514 MB de pesos, por lo que cabe holgadamente en cualquier Mac con Apple Silicon.
- Memoria para el build 2.0 q4b16: 1,38 GB de pesos; el motor puede expandir los pesos a int8 una sola vez al cargar en Macs con al menos 32 GB de memoria de trabajo gráfica, lo que aumenta el consumo de memoria pero reduce el coste por multiplicación.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra); los datos de rendimiento publicados corresponden a un M2 Pro.
- No es compatible con GPU NVIDIA, AMD ni con CPU x86, al depender del motor Metal.
- Opciones de despliegue: únicamente el motor `cohere-metal` (repositorio GitHub de Beingpax) y la aplicación VoiceInk; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 188 ms de mediana por clip y 39x tiempo real con el build 2.0 q4b16; 137x tiempo real con el build nano 8 bits, ambos en un M2 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceInk-Cohere-Metal (2.0 q4b16) | No disponible | No disponible | 1,51 % WER en LibriSpeech test-clean | Apache-2.0 | Hugging Face, solo Apple Silicon |
| Cohere Transcribe 2.0 (original) | No disponible | No disponible | 1,55 % WER en LibriSpeech test-clean (build 8 bits de referencia) | Apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano (original) | No disponible | No disponible | 1,85 % WER en LibriSpeech test-clean (build 8 bits) | Apache-2.0 | Hugging Face |
| Whisper (familia de OpenAI) | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |

La comparativa se limita a los tres builds de la familia Cohere Transcribe documentados en la información disponible; no se han proporcionado datos de otros sistemas ASR para una comparación cuantitativa.

## Limitaciones y advertencias

- Dependencia exclusiva de Apple Silicon y macOS 26 o posterior: no puede ejecutarse en GPU NVIDIA, AMD, CPU x86 ni en versiones anteriores de macOS.
- El formato de pesos es propietario de `cohere-metal` (`weights.bin` + `index.json`), por lo que no es directamente cargable en frameworks estándar como transformers, vLLM o llama.cpp.
- Los benchmarks publicados se limitan a inglés (LibriSpeech test-clean) en modo limpio; no hay datos de WER en los otros 14 idiomas ni en audio con ruido o solapamiento de hablantes.
- Riesgo de alucinación en ASR: como cualquier modelo de transcripción, puede generar texto plausible en segmentos de silencio o audio degradado; no se documentan mecanismos de detección de silencio en la información disponible.
- La cuantización q4b16 introduce una diferencia de texto normalizado en 6 de 500 clips respecto al build de 8 bits, aunque mejora ligeramente el WER agregado.
- La expansión de pesos a int8 al cargar en Macs con 32 GB o más de memoria de trabajo gráfica incrementa el uso de memoria respecto a los 1,38 GB del archivo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las model cards de Cohere Labs para condiciones adicionales de los modelos base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beingpax/VoiceInk-Cohere-Metal
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal: https://github.com/Beingpax/cohere-metal
- Aplicación VoiceInk: https://github.com/Beingpax/VoiceInk
