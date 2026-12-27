# eliehabib/cohere-transcribe-2.0-nano-localscribe-v4

## Resumen

Local Scribe Nano (v4) es un ajuste fino del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, empaquetado específicamente como bundle para Apple Silicon (Metal) y destinado a la aplicación Local Scribe. Lo desarrolla el usuario de Hugging Face eliehabib y su objetivo principal es mejorar la transcripción de árabe conversacional y de grabaciones con cambio de código (code-switching) entre árabe e inglés, un escenario especialmente difícil para los modelos ASR multilingües genéricos.

El ajuste se realizó mediante LoRA sobre las capas 1-23 del encoder y el decoder, con una fusión posterior al 0,7. El bundle ocupa 191 MB (ficheros `weights.bin`, `index.json` y `vocab.json`), el mismo tamaño que las versiones v2 y v3. Hereda del modelo base la cobertura de 14 idiomas y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque sustituye a Nano v3 corrigiendo uno de sus defectos más visibles (la escritura de números como palabras en árabe) y porque mejora notablemente la transcripción de árabe mezclado con inglés, manteniendo el rendimiento en el resto de idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basada en encoder-decoder (derivada de CohereLabs/cohere-transcribe-2.0-nano); no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bundle nativo en pesos binarios (`weights.bin`) para Apple Silicon/Metal; no se listan cuantizaciones GGUF/ONNX |
| Idiomas soportados | 14: ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` (bundle para Local Scribe en Apple Silicon/Metal) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano y se adapta con LoRA sobre las capas 1-23 del encoder y el decoder, con fusión de los adaptadores a factor 0,7. El bundle final pesa 191 MB, igual que las versiones v2 y v3, y está empaquetado para su uso en Apple Silicon con Metal a través de la aplicación Local Scribe.

Los datos de entrenamiento son conjuntos públicos de ASR: espnet/yodas (árabe y vídeos dialectales, CC-BY-4.0), facebook/omnilingual-asr-corpus (dialectos árabes, CC-BY-4.0), MohamedRashad/MASC-Arabic (CC-BY-4.0), marioraafat10/arzen-clean (CC-BY-SA-4.0), ismaeeelxd/Egyptian-Arabic-Lectures (MIT) y google/fleurs (14 idiomas, CC-BY-4.0). El autor indica que recortó clips largos en fragmentos cortos, añadió una copia alterada (velocidad, ruido, reverberación, limitación de banda) de muchos clips árabes y sustituyó o corrigió transcripciones y puntuación con salidas de Local Scribe Pro v2 y v3. Una ronda final añadió clips con números escritos en dígitos. Casablanca se usó solo para ajuste y prueba, nunca para entrenamiento.

## Capacidades

- Reconocimiento automático de voz (transcripción) en 14 idiomas: árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, chino, japonés y coreano.
- Transcripción de árabe conversacional y dialectal, con especial énfasis en egipcio y en árabe mezclado con inglés.
- Manejo de code-switching árabe-inglés y árabe-francés.
- Escritura de números como dígitos (mejora respecto a v3: 73 % frente a 28 % en clips con números de 10 o más, sobre 249 clips).
- Ejecución local en Apple Silicon con Metal mediante el bundle para Local Scribe.
- No consta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en árabe dialectal: el modelo rinde mejor que v3 en egipcio y en clips mezclados con inglés o francés (Casablanca, clips mixtos: CER 13,37 frente a 14,77 en v3), por lo que es adecuado para grabaciones informales de usuarios egipcios.
- Subtitulado de vídeos con code-switching árabe-inglés: en ArzEn obtiene CER de 5,34, lo que lo hace viable para contenido donde la frase alterna entre ambos idiomas.
- Transcripción local y privada en macOS: el bundle de 191 MB se ejecuta sobre Apple Silicon con Metal vía Local Scribe, sin enviar audio a la nube.
- Dictado en árabe con cifras: la mejora en escritura de números como dígitos (73 % de acierto frente al 28 % de v3) lo hace útil para dictado de importes, fechas o cantidades.
- Podcast y conferencias en árabe egipcio: el modelo mantiene WER de 4,56 en FLEURS árabe y 4,99 de media en los 13 conjuntos FLEURS no árabes, adecuado para grabaciones limpias de larga duración.
- Pipelines multilingües ligeros en local para desarrolladores que trabajan en iOS/macOS, aprovechando la licencia Apache 2.0 y la ausencia de dependencias de servidor.

## Benchmarks y rendimiento

Los datos disponibles comparan Nano v4 con v2 y v3 del mismo modelo (WER / CER en %, menor es mejor):

| Conjunto de prueba | Nano v2 | Nano v3 | Nano v4 |
|---|---:|---:|---:|
| ArzEn (árabe egipcio mezclado con inglés) | 34,34 / 18,77 | 17,84 / 5,33 | 18,65 / 5,34 |
| Casablanca, clips mezclados con inglés o francés | 32,49 / 21,48 | 25,39 / 14,77 | 24,29 / 13,37 |
| Casablanca, Egipto | 38,59 / 16,70 | 34,98 / 13,59 | 34,70 / 13,33 |
| Casablanca, EAU | 46,26 / 13,67 | 44,16 / 12,83 | 45,31 / 13,21 |
| FLEURS árabe | 4,94 / 1,86 | 4,14 / 1,32 | 4,56 / 1,65 |
| FLEURS inglés | 4,02 / 2,01 | 3,74 / 1,87 | 3,88 / 1,97 |
| FLEURS chino | 8,48 / 8,48 | 9,28 / 9,28 | 9,73 / 9,73 |
| Media de 13 conjuntos FLEURS no árabes | 5,12 / 2,94 | 5,02 / 2,89 | 4,99 / 2,90 |

| Conjuntos amplios | Nano v2 | Nano v3 | Nano v4 |
|---|---:|---:|---:|
| Dialectos Casablanca, 875 clips, CER | 11,03 | 10,35 | 10,65 |
| Clips con número de 10 o más, % escrito con dígitos (249 clips, mayor es mejor) | 38 % | 28 % | 73 % |

Los conjuntos de la primera tabla tienen unos 100 clips cada uno. Los conjuntos árabes usan el beam rescoring por defecto de Local Scribe. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K), ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible; el bundle pesa 191 MB en disco y está orientado a memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con soporte Metal (macOS), según el empaquetado específico del proyecto.
- GPU de consumo: no se declara compatibilidad con GPUs NVIDIA/AMD; el bundle está pensado para Apple Silicon.
- Opciones de despliegue: aplicación Local Scribe (https://localscribe.app) sobre Apple Silicon con Metal; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Nano v4 (este) | no disponible (bundle 191 MB) | no disponible | 14 | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Local Scribe Nano v3 | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face |
| Local Scribe Pro v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El autor recomienda Local Scribe Pro v4 (https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v4) para usos con dialectos intensos por su mayor precisión. No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La ganancia principal se concentra en árabe mezclado con inglés; entre los dialectos individuales, solo el egipcio mejora claramente.
- El chino empeora unas 1,25 puntos respecto a Nano v2 (CER 9,73 frente a 8,48).
- Dos números hablados seguidos pueden unirse, por ejemplo "six seven" transcrito como "6:7".
- En 5.965 clips de prueba, 4 cayeron en bucle de repetición; Local Scribe elimina la mayor parte de ese texto.
- En dialectos muy marcados, el autor recomienda Local Scribe Pro v4 por mayor precisión.
- Riesgo de alucinación propio de los modelos ASR (inserciones, bucles de repetición en silencios o audio degradado).
- Licencia Apache 2.0: permite uso comercial, aunque los conjuntos de datos de entrenamiento incluyen algunos con licencias CC-BY-4.0, CC-BY-SA-4.0 y MIT, cuyas condiciones pueden afectar a la redistribución del modelo entrenado.
- El bundle está empaquetado para Apple Silicon/Metal con Local Scribe; su uso fuera de ese entorno no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-v4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Local Scribe Pro v4: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v4
- Aplicación Local Scribe: https://localscribe.app
- Dataset espnet/yodas: https://huggingface.co/datasets/espnet/yodas
- Dataset facebook/omnilingual-asr-corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset MohamedRashad/MASC-Arabic: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Dataset marioraafat10/arzen-clean: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset ismaeeelxd/Egyptian-Arabic-Lectures: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
