# mikwiseman/openramble-second-ear-english

## Resumen

OpenRamble Second Ear English es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por mikwiseman (WaiWai, LLC) como componente opcional del dictado por voz Ramble para macOS. Deriva de CohereLabs/cohere-transcribe-2.0 (Cohere Labs) mediante cuantización a 3 bits (GGUF Q3_K_S) y un ajuste adicional orientado a susurros y voz de baja intensidad, además de una adaptación para seguimiento de voz de un hablante objetivo.

El modelo está pensado como una "segunda pasada" de dictado: lee una transcripción en inglés por segunda vez y la reescribe con menos errores. Se publica en formato GGUF con un archivo auxiliar propietario (`.orearlk`) que indica al modelo qué voz seguir. Con 2.147.302.279 parámetros según los metadatos del Hub y un repositorio de 1,0 GB, está orientado a ejecución local en Apple silicon con al menos 16 GB de memoria.

Su relevancia es limitada pero concreta: cubre un nicho poco servido (ASR de susurros y separación de hablante objetivo en dictado personal) y lo hace con licencia Apache 2.0, aunque la ausencia de publicación de benchmarks y el formato propietario del archivo auxiliar restringen su adopción fuera del ecosistema OpenRamble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de CohereLabs/cohere-transcribe-2.0; el repositorio solo indica pipeline automatic-speech-recognition) |
| Parametros totales | 2.147.302.279 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3_K_S (3 bits); archivo auxiliar propietario `.orearlk` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`second-ear-en-whisper-Q3_K_S.gguf`, 971.461.408 bytes) + `.orearlk` (23.473.536 bytes) |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna en la información disponible. El modelo es una versión cuantizada de CohereLabs/cohere-transcribe-2.0, según el campo `base_model_relation: quantized`, y el autor declara haberlo "reducido" y reentrenado/adpatado posteriormente sobre susurros y voz tranquila. Se incluye un archivo auxiliar propio (`.orearlk`) que codifica información de voz para el seguimiento de un hablante concreto.

Los datos de ajuste declarados por el autor son colecciones públicas de audio, ruido y reverberación, sin grabaciones propias: LibriSpeech, Google FLEURS, AMI Meeting Corpus, `thelarryproject/scotus` (CC BY 4.0), YODAS-Granary (CC BY 3.0/CC BY 4.0), Mozilla Common Voice 22 (CC0 1.0) y Russian LibriSpeech OpenSLR 96 (dominio público en EE. UU.). Para ruido y salas: RealMAN, BUT ReverbDB, SONYC-UST, CHiME-3 (CC BY 4.0), FSD50K (solo clips CC0), MUSAN (CC BY 4.0 y partes libres) y OpenSLR 28 (Apache 2.0). Las mediciones de voz durante el entrenamiento usaron WeSpeaker ResNet34-LM (CC BY 4.0), que no forma parte de los archivos distribuidos. No se especifican número de tokens de audio, horas de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto sin marcas temporales.
- Transcripción de susurros y voz de baja intensidad, mejorada respecto al modelo base según el autor.
- Seguimiento de hablante objetivo ("target-speaker ASR") mediante el archivo `.orearlk`, que indica al modelo a qué voz atender.
- Segunda pasada de corrección sobre una transcripción previa ("segunda oreja") para reducir errores de dictado.
- Ejecución local en Apple silicon a través del motor OpenRamble y de la app Ramble para Mac 0.72 o posterior.
- No soporta marcas temporales: Ramble las obtiene de su primer modelo.
- Sin soporte declarado de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Dictado personal en macOS: el modelo actúa como segunda pasada sobre la transcripción inicial de Ramble, reescribiendo el texto con menos errores en equipos Apple silicon con 16 GB o más de memoria.
- Dictado en entornos silenciosos o con voz muy baja: el ajuste específico en susurros permite transcribir correctamente entradas de micrófono de bajo volumen donde modelos ASR estándar fallan.
- Reuniones con varios hablantes y foco en una persona: con el archivo `.orearlk` asociado a una voz concreta, el modelo filtra el resto de voces y transcribe solo al hablante objetivo.
- Notas de voz en entornos con ruido de fondo o reverberación: el entrenamiento incluye RealMAN, BUT ReverbDB, CHiME-3 y MUSAN, lo que mejora la robustez frente a ruido y salas reales.
- Transcripción de audio de dominio público y corpus académicos en inglés (LibriSpeech, FLEURS, AMI, Common Voice) en experimentos de investigación sobre ASR de susurros.
- Prototipado de pipelines de ASR local sin envío de audio a la nube, aprovechando la licencia Apache 2.0 y el formato GGUF para integración en el motor OpenRamble.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: el autor indica un requisito de 16 GB de memoria en Apple silicon para usar el modelo dentro de Ramble 0.72 o posterior.
- VRAM estimada: no disponible. El archivo de pesos ocupa 971.461.408 bytes (~0,97 GB) en Q3_K_S; a eso se suma el archivo `.orearlk` de 23.473.536 bytes y la sobrecarga del motor.
- GPU recomendadas: no se especifican; el uso documentado es en Apple silicon (Mac). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos publicados; el único entorno soportado documentado es Apple silicon con 16 GB.
- Opciones de despliegue: motor OpenRamble (repositorio GitHub mikwiseman/openramble) y la app Ramble para Mac. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI; el archivo `.orearlk` usa un formato propio que otros programas no pueden leer.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Second Ear English | 2.147.302.279 | no disponible | Inglés | Apache 2.0 | Hugging Face (GGUF) |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Alternativas ASR de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de terceros en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo inglés: el autor indica que no comprobó otros idiomas tras el ajuste.
- Sin seguimiento de voz configurado, transcribe a todos los hablantes que escucha.
- No devuelve marcas temporales; Ramble las toma de su primer modelo.
- El archivo `.orearlk` tiene un formato propio y solo lo lee el motor de OpenRamble, lo que limita la portabilidad a otras herramientas.
- No hay benchmarks publicados, por lo que no se puede verificar la mejora frente al modelo base con cifras objetivas.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: ecosistema muy reducido y poca validación externa.
- Requiere Apple silicon y 16 GB de memoria según la documentación del autor.
- Riesgo de alucinación en audio ruidoso o voces no representadas en los datos de ajuste: no se documentan tasas de error.
- Uso comercial permitido por la licencia Apache 2.0, pero los datos de entrenamiento incluyen colecciones con condiciones variadas (CC BY 4.0, CC BY 3.0, CC0 1.0, Apache 2.0, dominio público en EE. UU.) cuyos autores no avalan el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-second-ear-english
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor OpenRamble: https://github.com/mikwiseman/openramble/tree/main/engine
- Sitio del producto Ramble: https://ramble.is
