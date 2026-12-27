# eliehabib/cohere-transcribe-2.0-localscribe-pro-v4

## Resumen

Local Scribe Pro v4 es un paquete de reconocimiento automático del habla (ASR) preempaquetado para Apple Silicon con Metal, derivado mediante ajuste fino (LoRA) de CohereLabs/cohere-transcribe-2.0, un modelo Apache 2.0. Lo mantiene el usuario eliehabib para la aplicación Local Scribe y su objetivo concreto es corregir la regresión de puntuación y de hamzas en árabe dialectal que introdujo la versión v3, manteniendo a la vez la mejora de v3 en audio que mezcla árabe con inglés. El paquete ocupa 870 MB en disco y se distribuye como bundle propio (weights.bin, index.json, vocab.json y carpeta align/), en lugar de pesos estándar tipo safetensors o GGUF.

La relevancia de esta versión es acotada pero clara para el nicho de ASR en dispositivos Apple: cubre 14 idiomas (árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, chino, japonés y coreano), incluye cabeceras de alineación temporal a nivel de palabra y casos de code-switching árabe-inglés. El entrenamiento se hizo sobre corpus públicos con licencias permisivas (YODAS, Omnilingual ASR Corpus, Arzen, Egyptian-Arabic-Lectures y FLEURS) y la licencia final es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de CohereLabs/cohere-transcribe-2.0; el autor menciona encoder con al menos 48 capas y decoder) |
| Parametros totales | no disponible (bundle de pesos de 870 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Bundle propio: weights.bin, index.json, vocab.json, align/ |

Otros datos del repositorio: tamano del repo 0,9 GB, pipeline automatic-speech-recognition, descargas 0, likes 0, creado y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

El modelo se deriva de CohereLabs/cohere-transcribe-2.0, un modelo de reconocimiento de voz con encoder y decoder de tipo transformer; la model card no detalla la arquitectura del modelo base ni el número de parámetros. El ajuste fino se realizó con LoRA sobre las capas del encoder 24 a 47 y sobre el decoder, y los adaptadores se fusionaron con un factor de 0,7. El bundle incluye cabeceras de alineación temporal a nivel de palabra (carpeta align/), lo que permite obtener timestamps por palabra.

Los datos de entrenamiento son públicos: espnet/yodas (vídeos dialectales en árabe, CC-BY-4.0), facebook/omnilingual-asr-corpus (dialectos árabes, CC-BY-4.0), marioraafat10/arzen-clean (CC-BY-SA-4.0), ismaeeelxd/Egyptian-Arabic-Lectures (MIT) y google/fleurs (14 idiomas, CC-BY-4.0). Los clips largos se trocearon en segmentos cortos y muchas transcripciones o su puntuación se sustituyeron o corrigieron con salidas de Local Scribe Pro v2 y v3. Una última ronda corta añadió clips con números escritos en cifras. No se menciona RLHF, DPO ni otro ajuste por preferencias.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con foco especial en árabe dialectal y audio con code-switching árabe-inglés (también evaluado con francés).
- Salida con puntuación restaurada (comas, puntos, signos de interrogación) y ortografía árabe con hamzas y maddas.
- Cabeceras de alineación temporal a nivel de palabra (word-level timing heads), útiles para subtitulado y sincronización.
- Normalización parcial de números: en el conjunto de 249 clips árabes con números de 10 o más, el 74 % se transcribe con cifras.
- Ejecución optimizada para Apple Silicon con Metal, empaquetada para la aplicación Local Scribe.
- No se describe soporte de tool calling, modo razonamiento, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de vídeos en dialectos árabes: las cabeceras de alineación por palabra permiten generar subtítulos sincronizados sin un alineador externo.
- Transcripción de clases y conferencias en árabe egipcio (dataset Egyptian-Arabic-Lectures): el modelo se entrenó específicamente con material de este tipo.
- Contenido mixto árabe-inglés o árabe-francés: en el set ArzEn alcanza un WER de 10,38 % frente al 22,86 % de v2, lo que lo hace apto para creadores que mezclan idiomas.
- Editorial y periodismo: la restauración de puntuación (12,7 signos por 100 palabras frente a 0,4 en v3) y de hamzas reduce el trabajo de posedición manual.
- Aplicaciones locales de dictado en Mac: el bundle de 870 MB con soporte Metal encaja en una app de escritorio sin dependencias de nube.
- Archivo y digitalización de audio en varios idiomas (FLEURS): cobertura de 14 idiomas con CER medio de 3,41 % en el conjunto de 13 idiomas no árabes de FLEURS.
- Extracción de cifras y datos de grabaciones: el 74 % de transcripción en cifras ayuda en formularios, direcciones o registros hablados.

## Benchmarks y rendimiento

WER / CER en %, cuanto más bajo mejor:

| Conjunto de prueba | Pro v2 | Pro v3 | Pro v4 |
|---|---:|---:|---:|
| ArzEn (árabe egipcio con inglés) | 22,86 / 9,12 | 9,92 / 4,11 | 10,38 / 4,32 |
| Casablanca, clips con inglés o francés | 25,24 / 14,51 | 19,56 / 10,80 | 20,27 / 11,71 |
| Casablanca, Egipto | 30,42 / 11,14 | 28,80 / 10,58 | 29,75 / 10,53 |
| Casablanca, EAU | 41,28 / 11,38 | 39,56 / 10,74 | 40,90 / 11,28 |
| FLEURS árabe | 3,03 / 1,28 | 2,71 / 1,12 | 3,13 / 1,11 |
| FLEURS inglés | 2,93 / 1,67 | 2,89 / 1,48 | 3,12 / 1,73 |
| Media de 13 conjuntos FLEURS no árabes | 3,34 / 2,06 | 3,43 / 2,11 | 3,41 / 2,11 |

Dialectos de Casablanca (875 clips):

| Métrica | Pro v2 | Pro v3 | Pro v4 |
|---|---:|---:|---:|
| CER | 8,96 | 8,40 | 8,63 |
| Signos de puntuación por 100 palabras | 11,7 | 0,4 | 12,7 |
| Transcripciones terminadas en punto o interrogación | 49 % | 2 % | 54 % |
| Proporción de alefs con hamza o madda | 0,22 | 0,01 | 0,21 |

Conjuntos de la primera tabla con unos 100 clips cada uno; los conjuntos árabes usan el beam rescoring por defecto de Local Scribe. Casablanca se usó solo para ajuste y prueba, nunca para entrenamiento. No se han publicado resultados de MMLU, HumanEval ni GSM8K al no ser un modelo de texto.

## Requisitos de hardware

- Bundle de 870 MB en disco; la VRAM/unified memory de inferencia no está indicada, pero el tamaño del paquete sugiere un consumo moderado y compatible con equipos de gama media de Apple Silicon.
- Optimizado para Apple Silicon con Metal (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no se menciona soporte para GPU NVIDIA ni CPU x86.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es a través de Local Scribe o de cargadores propios que lean weights.bin, index.json, vocab.json y align/.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Foco | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Local Scribe Pro v4 | 14 | Árabe dialectal, code-switching, Apple Silicon | Apache 2.0 | HF (eliehabib), bundle propio | Puntuación y hamzas restauradas; alineación por palabra |
| Local Scribe Pro v3 | 14 | Igual | Apache 2.0 | HF (eliehabib) | Mejor WER en ArzEn y Casablanca, pero casi sin puntuación (0,4/100 palabras) |
| Local Scribe Pro v2 | 14 | Igual | Apache 2.0 | HF (eliehabib) | Puntuación buena, mucho peor en ArzEn (22,86) |
| CohereLabs/cohere-transcribe-2.0 | no disponible en la información | ASR general | Apache 2.0 | HF (CohereLabs) | Modelo base sin el ajuste de dialectos árabes ni cabeceras de alineación |

## Limitaciones y advertencias

- La precisión en dialectos no mejoró respecto a v3: las diferencias en los conjuntos árabes están dentro del ruido estadístico.
- En FLEURS inglés el CER es 0,24 puntos peor que v3 y está a nivel de v2.
- El WER en dialectos del Golfo (Casablanca EAU) sigue siendo alto (40,90 %) y en Egipto ronda el 29,75 %; no es apto sin revisión humana en esos dialectos.
- Riesgo habitual de alucinación y errores en nombres propios o audio ruidoso, agravado en dialectos poco representados.
- Solo ejecución verificada en Apple Silicon con Metal; no hay datos de soporte en CUDA o CPU.
- Licencia Apache 2.0 heredada del base model; los datasets de entrenamiento tienen licencias diversas (MIT, CC-BY-4.0, CC-BY-SA-4.0), conviene revisar la atribución en productos comerciales.
- Creado y actualizado el mismo día, con 0 descargas y 0 likes: no hay evidencia de uso en producción.
- Formato de pesos propietario (weights.bin) no estándar, lo que dificulta la integración con herramientas habituales de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicación Local Scribe: https://localscribe.app
- Dataset espnet/yodas: https://huggingface.co/datasets/espnet/yodas
- Dataset facebook/omnilingual-asr-corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset marioraafat10/arzen-clean: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset ismaeeelxd/Egyptian-Arabic-Lectures: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
