# HectorRguez/ZONOS3-Small-TTS-Pruned-42B-NVFP4

## Resumen

ZONOS3-Small-TTS-Pruned-42B-NVFP4 es una version podada y orientada exclusivamente a texto-a-voz (TTS) del modelo Zyphra/ZONOS3-Small, publicado por el usuario HectorRguez en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) que pasa de 61B parametros totales a 42,5B totales con 3,9B activos, mediante la eliminacion de componentes no dedicados a TTS: expertos de chat y ASR, la cabeza `head.text`, el `codec_encoder` y el `teacher`.

El objetivo es reducir la huella de memoria para que el modelo quepa en una unica GPU de 32 GB, como una RTX 5090, manteniendo los pesos de los expertos retenidos en formato NVFP4 exactos bit a bit respecto al original y la parte densa (`lm_dense`) en BF16. El modelo pesa 24,80 GiB (21,30 GiB de expertos y 3,50 GiB de denso) frente a los 34,68 GiB del original.

Es relevante porque demuestra que es posible recortar sustancialmente un MoE de gran tamano para una tarea concreta (TTS) sin degradar la calidad percibida, con un WER y un UTMOS practicamente identicos en las evaluaciones proporcionadas, y con un pico de VRAM de 29,77 GiB frente a 41,11 GiB en la configuracion evaluada. Soporta diez idiomas y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con decodificador ZAC-1 y estado GDN |
| Parametros totales | 42,5B |
| Parametros activos | 3,9B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos) y BF16 (`lm_dense`); precision mixta |
| Idiomas soportados | en, es, fr, de, it, pt, ja, zh, ko, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 29,7 GB |
| Pipeline | text-to-speech |
| Libreria | zonos3 |
| Modelo base | Zyphra/ZONOS3-Small |

## Arquitectura y entrenamiento

El modelo es una variante podada de Zyphra/ZONOS3-Small, un MoE de 61B parametros del que se han eliminado los componentes ajenos a la sintesis de voz: los expertos de chat y de reconocimiento automatico del habla (ASR), la cabeza de texto `head.text`, el `codec_encoder` y el `teacher`. Tras la poda quedan 42,5B parametros totales y 3,9B activos. Los expertos retenidos conservan los pesos NVFP4 originales de Zyphra sin modificacion (bit a bit), mientras que `lm_dense` mantiene pesos BF16 exactos. El manifiesto de poda, con los indices de expertos conservados por capa (8.272 de 12.032, una media de 176 de 256 por capa) y los digests SHA-256, se incluye en `pruning_manifest.json`.

La evaluacion end-to-end indicada en la model card se realizo con `zonos3-small-batch` usando decodificador ZAC-1 `keep2`, estado GDN en `fp16` y las mismas semillas que el modelo original. No se proporciona informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO; el modelo hereda el entrenamiento del modelo base Zyphra/ZONOS3-Small, cuyo detalle no figura en la informacion disponible.

## Capacidades

- Generacion de voz (text-to-speech) a partir de texto en diez idiomas: ingles, espanol, frances, aleman, italiano, portugues, japones, chino, coreano y ruso.
- Sintesis con decodificador ZAC-1 y estado GDN, segun la evaluacion descrita en la model card.
- Capacidad multilingue: la model card declara soporte para los diez idiomas indicados.
- Orientacion exclusiva a TTS: la variante podada elimina los modulos de chat y ASR, por lo que no realiza conversacion de texto ni transcripcion de audio.
- Soporte de tool calling / function calling: no disponible o no aplicable a un modelo TTS.
- Soporte de agentes y multi-step reasoning: no disponible o no aplicable a un modelo TTS.
- Capacidades especiales (modo thinking, vision, audio de entrada): no se documenta ninguno en la informacion disponible; el pipeline declarado es text-to-speech.

## Casos de uso

- Sintesis de voz en local en una unica GPU de 32 GB: el modelo pesa 24,80 GiB y alcanza un pico de 29,77 GiB en la configuracion `B=64`, `keep2`, `fp16` GDN, por lo que puede desplegarse en una RTX 5090 o similar sin necesidad de clúster.
- Generacion de audiolibros y narracion por lotes: el modelo admite procesado por lotes (`B=64` en la evaluacion con `zonos3-small-batch`) y bajas tasas de error de palabra (4,90% en Moby-Dick EN, 0,74% en Don Quixote ES), adecuado para convertir textos largos en audio.
- Voces para asistentes y aplicaciones multilingues: al cubrir diez idiomas, un unico modelo puede servir contenido en ingles, espanol, frances, aleman, italiano, portugues, japones, chino, coreano y ruso.
- Prototipado de sistemas TTS en investigacion: al ser una variante podada con manifiesto de expertos (`pruning_manifest.json`) y digests SHA-256, facilita reproducir el recorte y comparar resultados frente al modelo base.
- Despliegue en entornos con restricciones de memoria: los 24,80 GiB de pesos frente a los 34,68 GiB del original permiten ejecutar el modelo en GPUs de 32 GB en lugar de requerir 40-48 GB o mas.
- Evaluacion de calidad de voz en produccion: el modelo presenta UTMOS de 4,351 en ingles y 2,939 en espanol (frente a 2,909 del original en espanol), util para validar calidad perceptual en un pipeline de TTS.
- Investigacion sobre poda de MoE en cuantizacion NVFP4: sirve como caso practico de poda selectiva de expertos conservando los pesos NVFP4 originales bit a bit.

## Benchmarks y rendimiento

Los resultados disponibles proceden de la evaluacion end-to-end descrita en la model card con `zonos3-small-batch` (`keep2` ZAC-1, `fp16` GDN, mismas semillas):

| Metrica | Zyphra/ZONOS3-Small (61B) | Este modelo (42,5B) |
|---|---:|---:|
| Pesos (`lm_experts` + `lm_dense`) | 34,68 GiB | 24,80 GiB (21,30 + 3,50) |
| Pico de VRAM (`B=64`, `keep2`, `fp16` GDN) | 41,11 GiB | 29,77 GiB |
| Moby-Dick EN (361 pasajes) WER / UTMOS | 5,05% / 4,351 | 4,90% / 4,351 |
| Don Quixote ES (16 pasajes) WER / UTMOS | 0,74% / 2,909 | 0,74% / 2,939 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 24,80 GiB; pico medido de 29,77 GiB con `B=64`, decodificador `keep2` y estado GDN en `fp16`.
- GPU recomendadas: una unica GPU de 32 GB, como la RTX 5090 citada en la model card; no se documentan recomendaciones para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en una RTX 5090 (32 GB) segun el autor; no se confirma su encaje en GPU de 24 GB.
- Opciones de despliegue: la model card referencia la libreria `zonos3` y el repositorio `HectorRguez/zonos3-small-batch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / pesos | Contexto | Idiomas | Licencia | Pico VRAM |
|---|---|---|---|---|---|---|
| Este modelo (42,5B podado, NVFP4) | 42,5B totales / 3,9B activos | safetensors (NVFP4 + BF16) | no disponible | 10 | Apache-2.0 | 29,77 GiB (`B=64`) |
| Zyphra/ZONOS3-Small (61B) | 61B | NVFP4 (expertos) + BF16 (`lm_dense`) | no disponible | no disponible | Apache-2.0 (segun este modelo derivado) | 41,11 GiB (`B=64`) |
| Otros modelos TTS de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo exclusivamente TTS: no realiza chat, razonamiento general ni transcripcion (ASR), porque dichos componentes fueron eliminados en la poda.
- Riesgo de alucinacion: no se documenta informacion especifica sobre errores de pronunciacion o artefactos; los WER medidos (4,90% en ingles y 0,74% en espanol) indican la tasa observada en los corpus de prueba, no una garantia general.
- Limitacion de idiomas: solo se declaran diez idiomas; no se documenta cobertura de otros.
- No se documenta la longitud de contexto maxima del modelo; el rendimiento en textos muy largos no esta verificado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial siempre que se cumplan las condiciones de la licencia; el modelo deriva de Zyphra/ZONOS3-Small, por lo que se recomienda revisar tambien las condiciones del modelo base.
- La evaluacion publicada es limitada (dos corpus, uno de ellos con solo 16 pasajes en espanol), por lo que la robustez en dominios y acentos diversos no esta verificada.
- Creado con 54 descargas y 1 like en el momento de la consulta; el ecosistema de soporte de la libreria `zonos3` no esta documentado ampliamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HectorRguez/ZONOS3-Small-TTS-Pruned-42B-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio de evaluacion y procesado por lotes: https://github.com/HectorRguez/zonos3-small-batch
- Manifiesto de poda (en el repo): `pruning_manifest.json`
