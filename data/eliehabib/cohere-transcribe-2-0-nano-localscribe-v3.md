# eliehabib/cohere-transcribe-2.0-nano-localscribe-v3

## Resumen

Local Scribe Nano v3 es un ajuste fino del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, distribuido por eliehabib como paquete listo para ejecutarse sobre Apple Silicon con Metal, orientado a la aplicación Local Scribe. El ajuste está especializado en árabe conversacional y en cambio de código (code-switching) árabe-inglés, un escenario con poca cobertura en los modelos ASR generalistas.

El entrenamiento se realizó con LoRA sobre las capas 1-23 del encoder y el decoder, con una mezcla posterior a 0,7. El paquete ocupa 191 MB (`weights.bin`, `index.json`, `vocab.json`) y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales del upstream.

Su relevancia radica en las mejoras medidas sobre el modelo base Nano v2 en árabe dialectal (por ejemplo, WER/CER de 34,34/18,77 a 17,84/5,33 en ArzEn) manteniendo el tamaño del paquete y el rendimiento en 13 conjuntos FLEURS no árabes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal encoder-decoder para ASR (detalles de capas y dimensiones no disponibles; ajuste LoRA sobre encoder capas 1-23 y decoder) |
| Parametros totales | No disponible (tamano del paquete: 191 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; formato de pesos propietario del bundle (`weights.bin`) |
| Idiomas soportados | 14: ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` (bundle propio para Local Scribe; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0-nano` (Apache 2.0) y se especializa mediante LoRA aplicado a las capas 1-23 del encoder y al decoder, con fusión final a escala 0,7. El objetivo declarado es mejorar el reconocimiento de árabe conversacional y de mezclas árabe-inglés en entornos Apple Silicon con backend Metal.

Los datos de entrenamiento proceden de `espnet/yodas` (árabe y vídeos dialectales), `facebook/omnilingual-asr-corpus` (dialectos árabes), `MohamedRashad/MASC-Arabic`, `marioraafat10/arzen-clean`, `ismaeeelxd/Egyptian-Arabic-Lectures` y `google/fleurs` (14 idiomas). Las modificaciones aplicadas incluyen segmentación de clips largos, aumento de datos para clips árabes (velocidad, ruido, reverberación y limitación de banda) y sustitución o corrección de transcripciones o su puntuación con la salida de Local Scribe Pro v2 y v3. No se informa del número de tokens, horas de audio ni del uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, chino, japonés y coreano.
- Especialización en árabe dialectal, especialmente egipcio, y en cambio de código árabe con inglés (y árabe con francés en menor medida).
- Generación de transcripciones con puntuación; parte de las transcripciones de entrenamiento se regeneraron desde Local Scribe Pro v2 y v3.
- Ejecución local empaquetada para Apple Silicon con backend Metal (bundle de pesos independiente del formato de Hugging Face Transformers).
- Rescoring con haz por defecto de Local Scribe (beam rescoring) en los conjuntos árabes evaluados.
- No se documentan capacidades de visión, audio-visual, tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Transcripción de conversaciones bilingües árabe-inglés en aplicaciones de mensajería o notas de voz en macOS/iOS, aprovechando la mejora en ArzEn (WER de 34,34 a 17,84).
- Subtitulado y transcripción de clases o seminarios en egipcio (el dataset de entrenamiento incluye `Egyptian-Arabic-Lectures`) para generar actas o resúmenes en dispositivos Apple Silicon sin conectar a la nube.
- Aplicaciones de dictado o asistente personal en Apple Silicon: el bundle de 191 MB se ejecuta con Metal y puede integrarse en utilidades de escritorio con latencia local, sin depender de servicios externos.
- Indexación y búsqueda de archivos de audio en árabe dialectal (por ejemplo, entrevistas o pódcasts de hablantes egipcios), donde los ASR multilingües suelen degradarse en dialectos.
- Punto de partida para nuevos ajustes LoRA sobre el modelo base: el autor publica la receta de entrenamiento (capas del encoder y escalado de fusión) y el formato del bundle, útil para equipos que quieran adaptar a otros dialectos.
- Pruebas de pipelines ASR multilingües en CI que verifiquen el comportamiento en 14 idiomas con FLEURS (WER medio de 5,02 en los 13 conjuntos no árabes) antes de desplegar un modelo de mayor tamaño.

## Benchmarks y rendimiento

Métricas WER / CER en porcentaje (menor es mejor), unos 100 clips por conjunto. Los conjuntos árabes usan el beam rescoring por defecto de Local Scribe.

| Conjunto de prueba | Nano v2 | Nano v3 |
|---|---:|---:|
| ArzEn (árabe egipcio mezclado con inglés) | 34,34 / 18,77 | 17,84 / 5,33 |
| Casablanca, clips mezclados con inglés o francés | 32,49 / 21,48 | 25,39 / 14,77 |
| Casablanca, Egipto | 38,59 / 16,70 | 34,98 / 13,59 |
| Casablanca, EAU | 46,26 / 13,67 | 44,16 / 12,83 |
| FLEURS árabe | 4,94 / 1,86 | 4,14 / 1,32 |
| FLEURS inglés | 4,02 / 2,01 | 3,74 / 1,87 |
| FLEURS chino | 8,48 / 8,48 | 9,28 / 9,28 |
| Media de 13 conjuntos FLEURS no árabes | 5,12 / 2,94 | 5,02 / 2,89 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/espacio para inferencia: el paquete completo ocupa 191 MB; no se especifica huella en memoria durante la inferencia.
- Plataforma objetivo: Apple Silicon con backend Metal según las etiquetas del repo y el empaquetado para Local Scribe.
- GPUs NVIDIA (A100, H100, RTX 4090) y CUDA: no disponibles en este bundle, que está empaquetado para Local Scribe/Metal.
- Opciones de despliegue: Local Scribe (https://localscribe.app) y su bundle propio (`weights.bin`, `index.json`, `vocab.json`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Local Scribe Nano v3 (este modelo) | Bundle de 191 MB | 14 | Apache 2.0 | Mejor WER/CER en árabe-inglés y FLEURS árabe/inglés; chino 0,8 puntos peor que v2 |
| Nano v2 (modelo base de la misma familia) | Bundle de 191 MB | 14 | Apache 2.0 | ArzEn 34,34/18,77; FLEURS chino 8,48/8,48 |
| Local Scribe Pro v3 (`eliehabib/cohere-transcribe-2.0-localscribe-pro-v3`) | No disponible | No disponible | Apache 2.0 (según repo) | Recomendado por el autor para uso intensivo con dialectos |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | Apache 2.0 | Modelo base sin ajuste específico de dialectos |

## Limitaciones y advertencias

- Las mayores ganancias se concentran en árabe mezclado con inglés; entre dialectos individuales, solo el egipcio mejora con claridad.
- El cambio en EAU está dentro del ruido estadístico y el jordano-palestino no mejora (CER de 9,62 a 9,70 en 300 clips).
- El chino empeora 0,8 puntos frente a Nano v2 (CER 9,28 frente a 8,48).
- Para uso intensivo con dialectos el autor recomienda Local Scribe Pro en lugar de Nano v3.
- Las transcripciones de entrenamiento se corrigieron parcialmente con salidas de Local Scribe Pro v2/v3, lo que introduce dependencia del comportamiento de esos modelos.
- El conjunto Casablanca se usó solo para ajuste y pruebas, pero una versión de prueba anterior influyó en los datos de entrenamiento de esta versión.
- No hay datos sobre sesgos, riesgo de alucinación en ASR, latencia, requisitos de memoria en inferencia ni contexto de audio máximo.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones de la licencia y de los conjuntos de datos de terceros (varias licencias CC-BY-4.0 y CC-BY-SA-4.0 en los datos de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-v3
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Local Scribe Pro v3: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v3
- Local Scribe: https://localscribe.app
- Dataset `espnet/yodas`: https://huggingface.co/datasets/espnet/yodas
- Dataset `facebook/omnilingual-asr-corpus`: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset `MohamedRashad/MASC-Arabic`: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Dataset `marioraafat10/arzen-clean`: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset `ismaeeelxd/Egyptian-Arabic-Lectures`: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
