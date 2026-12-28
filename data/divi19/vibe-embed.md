# Divi19/vibe-embed

## Resumen

vibe-embed v1.3 es un sistema de embeddings de audio y texto para recuperacion de musica por descripcion semantica ("rainy Sunday coffee shop", "upbeat but melancholic, no vocals"), desarrollado por el usuario Divi19 y publicado en Hugging Face bajo licencia Apache-2.0. El modelo proyecta canciones y descripciones textuales en un unico espacio vectorial de 512 dimensiones, lo que permite buscar en una biblioteca musical por texto o encontrar canciones con una "vibra" similar a otra cancion.

El sistema combina dos componentes: un codificador de audio EfficientAT mn20_as (35 MB en 8 bits, 72 MB en precision completa) y un codificador de texto basado en Qwen3-Embedding-0.6B con una capa adicional entrenada (664 MB en 8 bits, 2396 MB en precision completa). Todo se distribuye en formato ONNX y esta disenado para ejecutarse en CPU, incluidas Raspberry Pi, lo que lo hace adecuado para servidores musicales autoalojados.

La version 1.3 reentrena el lado de busqueda con 98.548 busquedas y traducciones nuevas, anade malayo e indonesio y reduce el archivo de busqueda de 818 MB a 664 MB sin requerir reindexado de las canciones ya procesadas. El modelo se integra en AudioMuse-AI mediante un plugin y dispone de una demo publica en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder multimodal: EfficientAT mn20_as (audio) + Qwen3-Embedding-0.6B con capa entrenada (texto) |
| Parametros totales | No disponible (el modelo base de texto es Qwen3-Embedding-0.6B; el encoder de audio se distribuye como ONNX sin indicar parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto: hasta 256 tokens. Audio: ventanas de 10 segundos (se conserva la ultima ventana si tiene al menos 2 segundos) |
| Tipos de cuantizacion | Int8 (8 bits) y precision completa (float32) |
| Idiomas soportados | Ingles, espanol, aleman, frances, portugues de Brasil, japones, malayo e indonesio |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`audio_encoder_int8.onnx`, `audio_encoder.onnx`, `text_encoder_int8.onnx`, `text_encoder.onnx` con fichero `.data`) |

## Arquitectura y entrenamiento

vibe-embed es un modelo de doble codificador que alinea audio y texto en un mismo espacio vectorial de 512 dimensiones. El codificador de audio es EfficientAT mn20_as, que procesa audio mono a 32 kHz en ventanas de 10 segundos; los vectores de cada ventana se promedian y normalizan para obtener el embedding final de la cancion. El codificador de texto parte de Qwen3-Embedding-0.6B con una capa entrenada adicional, aplica un prompt de instruccion definido en `config.json` y usa padding por la izquierda con un maximo de 256 tokens.

El entrenamiento se realizo exclusivamente con musica bajo licencias CC0, CC BY y dominio publico, con cada cancion acreditada en `CREDITS.csv`. La version 1.3 reentreno el lado de busqueda con 98.548 busquedas y traducciones adicionales, incorporando malayo e indonesio. El modelo de audio no cambio respecto a la version 1.2, por lo que las canciones ya indexadas conservan sus vectores. La model card menciona como "teacher" a un sistema LCO-Omni-7B con LoRA y e5-omni-7B que no se ha publicado.

## Capacidades

- Generacion de embeddings de audio para canciones (vector de 512 dimensiones por pista).
- Generacion de embeddings de texto para descripciones semantico-musicales.
- Recuperacion texto-a-audio: busqueda de canciones a partir de descripciones en lenguaje natural.
- Recuperacion audio-a-audio: encontrar canciones con una vibra similar a otra pista.
- Similitud coseno directa entre vectores de consulta y vectores de canciones.
- Soporte multilingue en 8 idiomas para las consultas de texto.
- Ejecucion en CPU, incluida Raspberry Pi, gracias a los ficheros ONNX cuantizados en int8.
- Integracion como plugin en AudioMuse-AI para indexar bibliotecas musicales autoalojadas.
- No dispone de tool calling, modo de razonamiento explicito, vision ni generacion de texto libre.

## Casos de uso

- Busqueda semantica en bibliotecas musicales personales: indexar una coleccion local con el codificador de audio y permitir consultas como "algo para una noche larga conduciendo" mediante similitud coseno en el espacio de 512 dimensiones.
- Descubrimiento por similitud entre canciones: dada una pista de referencia, recuperar las canciones mas cercanas en el espacio vectorial para construir listas de reproduccion por afinidad de "vibra".
- Servidores musicales autoalojados: integrar el plugin de AudioMuse-AI para anadir busqueda por descripcion a un servidor Navidrome o similar sin salir de la maquina local.
- Despliegue en dispositivos de bajo consumo: el codificador de audio de 35 MB en int8 y una busqueda de 219 ms con 4 hilos en un AMD EPYC 7B12 permiten ejecutar la indexacion en Raspberry Pi o mini-PC.
- Clasificacion y etiquetado automatico de catalogos: usar los embeddings de audio para agrupar canciones por clusters de estilo o etiquetar bibliotecas sin metadatos.
- Aplicaciones multilingues de musica: consultas en espanol, aleman, frances, portugues, japones, malayo o indonesio sobre un mismo indice de canciones, util para plataformas con audiencia internacional.
- Recomendacion en pipelines de streaming: combinar el embedding de texto de la ultima cancion escuchada con el de una consulta del usuario para generar recomendaciones en tiempo real con latencias de unos 200 ms por busqueda.

## Benchmarks y rendimiento

Resultados medidos por el autor con el mismo codigo para todos los modelos. IncompeBench: 500 busquedas escritas sobre 1.574 canciones con licencias permisivas, nDCG@10 x 100. Song Describer: un caption por grabacion, recall@10.

| Modelo | Tamano | Licencia | IncompeBench lenient | IncompeBench strict | Song Describer R@10 |
|---|---|---|---|---|---|
| vibe-embed v1.3, ficheros 8-bit publicados | 35 MB audio + 664 MB busqueda | Apache-2.0 | 72.1 | 62.4 | 47.5 |
| vibe-embed v1.2, ficheros 8-bit publicados | 35 MB audio + 818 MB busqueda | Apache-2.0 | 71.8 | 62.1 | 47.1 |
| vibe-embed v1.2, precision completa | 72 MB + 2396 MB | Apache-2.0 | 72.0 | 62.2 | 47.1 |
| Teacher (LCO-Omni-7B + LoRA con e5-omni-7B, no publicado) | 2 x 7B | No disponible | 79.2 | 71.2 | 58.8 |

Desglose adicional de v1.3 frente a v1.2 en el conjunto de test: IncompeBench lenient 72.8 frente a 72.7; IncompeBench strict 63.4 frente a 63.2; Song Describer R@10 45.1 frente a 45.3; VibeBench nDCG@10 (rescalado) 0.719 frente a 0.717; IncompeBench en otros 5 idiomas (media, test) 68.9 frente a 68.6. Latencia de una busqueda con 4 hilos de un AMD EPYC 7B12 en Colab: 219 ms (v1.3) frente a 221 ms (v1.2).

## Requisitos de hardware

- VRAM/RAM para inferencia: el codificador de audio en int8 ocupa 35 MB y el de texto 664 MB; en precision completa, 72 MB y 2396 MB respectivamente. Al ejecutarse en ONNX sobre CPU, no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU. Cualquier GPU con soporte de onnxruntime puede acelerar la inferencia, pero no hay datos publicados.
- Cabe en GPU de consumo: si, aunque el caso de uso principal es CPU; los tamanos (menos de 1 GB en int8) permiten ejecutarlo en cualquier GPU de consumo.
- Dispositivos de bajo consumo: el autor indica soporte para Raspberry Pi y ejecucion en CPU.
- Opciones de despliegue: onnxruntime (version 1.28 o superior para el fichero de busqueda en 8 bits), numpy y tokenizers en Python; plugin de AudioMuse-AI.
- Latencia y throughput estimados: 219 ms por busqueda con 4 hilos de un AMD EPYC 7B12 en Colab (v1.3, ficheros 8-bit). No se publican cifras de throughput de indexacion de audio.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vibe-embed v1.3 | 35 MB audio + 664 MB busqueda (int8) | Texto 256 tokens; audio ventanas de 10 s | IncompeBench strict 62.4; Song Describer R@10 47.5 | Apache-2.0 | Hugging Face, ONNX |
| vibe-embed v1.2 | 35 MB + 818 MB (int8) | Igual | IncompeBench strict 62.1; Song Describer R@10 47.1 | Apache-2.0 | Hugging Face, ONNX (revision `v1.2`) |
| Teacher (LCO-Omni-7B + LoRA con e5-omni-7B) | 2 x 7B | No disponible | IncompeBench strict 71.2; Song Describer R@10 58.8 | No disponible | No publicado |
| DCLAP (modelo actual de AudioMuse-AI) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible | Usado en AudioMuse-AI |

## Limitaciones y advertencias

- El codificador de audio es fijo entre versiones (v1.2 y v1.3 comparten el mismo modelo de audio); las mejoras de v1.3 se limitan al lado de busqueda.
- La longitud de contexto de texto esta limitada a 256 tokens, suficiente para descripciones cortas pero no para consultas largas o documentos extensos.
- El audio se procesa en ventanas de 10 segundos; la ultima ventana solo se conserva si tiene al menos 2 segundos, lo que puede descartar fragmentos finales muy cortos.
- Los resultados en Song Describer R@10 (47.5) y en IncompeBench strict (62.4) son inferiores a los del teacher no publicado (58.8 y 71.2 respectivamente), por lo que existe margen de mejora frente al modelo docente.
- El entrenamiento se realizo solo con musica bajo licencias CC0, CC BY y dominio publico; el comportamiento sobre catalogos con otros estilos o generos poco representados no esta documentado.
- La evaluacion multilingue se basa en textos traducidos, no en consultas nativas; los resultados por idioma pueden variar y se publican en `results/v1.3/languages.md`.
- Los datos de rendimiento corresponden a mediciones del propio autor con su codigo; no hay evaluaciones independientes publicadas.
- Requiere onnxruntime 1.28 o superior para el fichero de busqueda en 8 bits.
- El modelo no es generativo: no produce texto, codigo ni respuestas; solo genera embeddings para recuperacion.

## Enlaces

- Hugging Face: https://huggingface.co/Divi19/vibe-embed
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Divi19/vibe-search
- Dataset de benchmark VibeBench: https://huggingface.co/datasets/Divi19/vibebench
- Manifiesto del plugin de AudioMuse-AI: https://huggingface.co/Divi19/vibe-embed/resolve/main/plugin/manifest.json
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
