# Lucasgitguy-co/Rumble-2.2

## Resumen

Rumble-2.2 es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario Lucasgitguy-co en Hugging Face. Se trata de un ajuste fino del modelo Reson8/Rumble-2-Flash, al que se le ha fusionado un unico adaptador LoRA multilingue entrenado sobre galés y suajili (FLEURS y Common Voice) y sobre audio de YouTube en 13 idiomas etiquetado con Cohere Transcribe 2.0. El resultado es un modelo unico y plano, sin enrutamiento de adaptadores, lo que facilita su conversion a distintos runtimes.

La relevancia de esta ficha es doble: por un lado, documenta un modelo ASR de aproximadamente 508 millones de parametros con licencia Apache 2.0 y soporte para 17 idiomas; por otro, es un caso ejemplar de publicacion transparente de un resultado negativo. La propia model card declara que la puerta de calidad (gate) fijada antes del entrenamiento ha fallado: el modelo solo mejora de forma consistente en galés, y en suajili solo sobre Common Voice, mientras que en el resto de idiomas empata o empeora respecto a sus referencias.

El autor recomienda explicitamente usar Rumble-2.2 unicamente para galés, Rumble-2.1 para suajili en habla leida de FLEURS y Rumble-2-Flash para cualquier otro idioma. Esta honestidad en la evaluacion, con intervalos de confianza por bootstrap pareado y transcripciones por clip publicadas, convierte al modelo en un objeto de estudio interesante sobre los limites de la destilacion con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3_asr en los tags; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 508.631.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen conversiones a GGUF, ONNX y OpenVINO publicadas por el autor |
| Idiomas soportados | cy, sw, ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (17 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Reson8/Rumble-2-Flash, un modelo ASR de unos 508 millones de parametros. Sobre esa base se entreno un unico adaptador LoRA multilingue que posteriormente se fusiono en los pesos, dando lugar a un modelo plano sin necesidad de enrutar adaptadores en tiempo de inferencia. Los tags del repositorio incluyen "qwen3-asr", "distillation" y "cohere-transcribe", lo que sugiere una base derivada de la familia Qwen3-ASR, aunque la model card no detalla la arquitectura interna (transformer encoder-decoder, atencion, etc.).

Los datos de entrenamiento del LoRA combinaron galés y suajili de FLEURS y Common Voice 17, junto con audio de YouTube en 13 idiomas etiquetado por Cohere Transcribe 2.0. El volumen fue reducido: alrededor de 1.000 clips por idioma destilado, con casos extremos como 178 clips para arabe y 349 para vietnamita. El autor senala tres causas probables del fracaso de la destilacion: el escaso volumen de datos, la diferencia de dominio entre el habla de YouTube (estilo "limpio" de Cohere) y las frases leidas de FLEURS, y el hecho de compartir un unico adaptador con los conjuntos mucho mayores de galés y suajili. No se menciona uso de RLHF ni DPO, al tratarse de una tarea ASR.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 17 idiomas: galés, suajili, arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Evaluacion con metrica WER (word error rate) para la mayoria de idiomas y CER (character error rate) para japones, coreano, chino y tailandes.
- Decodificacion greedy con idioma especificado como entrada (segun la configuracion de evaluacion descrita).
- Conversion a multiples runtimes: GGUF, ONNX y OpenVINO, al ser un modelo plano sin adaptadores.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de audio en galés: es el unico idioma donde Rumble-2.2 mejora de forma consistente a sus predecesores (36,39 de WER en FLEURS frente a 38,23 de Rumble-2.1 y 44,09 de Rumble-2-Flash; 38,34 en Common Voice frente a 56,03 y 47,30). Adecuado para subtitulado y archivado de contenido en galés.
- Transcripcion de suajili en audio conversacional o espontaneo: sobre Common Voice 17 obtiene 42,56 de WER frente a 47,46 de Rumble-2.1 y 77,72 de Rumble-2-Flash, por lo que es la mejor opcion medida para ese dominio.
- Procesamiento por lotes en CPU o dispositivos de borde: con 508 millones de parametros y conversiones a GGUF, ONNX y OpenVINO, puede desplegarse en entornos sin GPU para transcripcion de volumen moderado.
- Integracion en pipelines de transformers: al usar la libreria transformers y pesos safetensors, se integra directamente en flujos Python existentes de ASR.
- Evaluacion comparativa de tecnicas de destilacion: el modelo y sus artefactos de evaluacion (transcripciones por clip, metrics.json) sirven como referencia para estudiar cuando la destilacion ASR no aporta ganancias.
- Prototipado multilingue con licencia permisiva: al ser Apache 2.0, puede usarse como base para experimentos internos en los 17 idiomas soportados, asumiendo que en la mayoria de ellos el rendimiento no supera a Rumble-2-Flash.

## Benchmarks y rendimiento

Resultados de WER/CER en FLEURS test (porcentaje, menor es mejor). La mayoria de filas son WER; japones, coreano y chino son CER. Gales y suajili usan las particiones completas; el resto, una muestra fija de 300 clips (semilla 2101). Evaluacion en un Mac con MPS, float16, decodificacion greedy e idioma indicado.

| Idioma | Clips | Entrenado | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | IC 95% de 2.2 menos referencia |
|---|---:|---|---:|---:|---:|---|
| Gales | 1021 | si | 44,09 | 38,23 | 36,39 | -2,71 a -0,91 vs 2.1 |
| Suajili | 487 | si | 65,84 | 26,63 | 28,39 | +0,77 a +2,75 vs 2.1 |
| Arabe | 300 | si | 18,68 | n/a | 20,42 | +0,93 a +2,59 vs base |
| Aleman | 300 | si | 5,22 | n/a | 5,57 | -0,03 a +0,73 vs base |
| Griego | 300 | si | 11,28 | n/a | 12,78 | +0,79 a +2,20 vs base |
| Ingles | 300 | no | 5,51 | n/a | 5,07 | -1,12 a +0,06 vs base |
| Espanol | 300 | si | 4,29 | n/a | 4,37 | -0,30 a +0,44 vs base |
| Frances | 300 | si | 6,39 | n/a | 6,42 | -0,36 a +0,41 vs base |
| Italiano | 300 | si | 3,44 | n/a | 3,76 | -0,06 a +0,68 vs base |
| Japones (CER) | 300 | si | 7,81 | n/a | 8,35 | +0,01 a +1,06 vs base |
| Coreano (CER) | 300 | si | 6,21 | n/a | 6,61 | +0,16 a +0,67 vs base |
| Neerlandes | 300 | si | 7,89 | n/a | 7,93 | -0,51 a +0,62 vs base |
| Polaco | 300 | si | 7,55 | n/a | 8,32 | +0,19 a +1,37 vs base |
| Portugues | 300 | si | 5,18 | n/a | 5,23 | -0,27 a +0,37 vs base |
| Vietnamita | 300 | si | 6,97 | n/a | 7,32 | -0,04 a +0,76 vs base |
| Chino (CER) | 300 | si | 9,04 | n/a | 9,25 | -0,26 a +0,75 vs base |
| Ruso | 300 | no | 7,46 | n/a | 7,69 | -0,20 a +0,70 vs base |
| Hindi | 300 | no | 13,47 | n/a | 15,24 | +1,15 a +2,42 vs base |
| Turco | 300 | no | 7,40 | n/a | 8,25 | +0,29 a +1,36 vs base |
| Sueco | 300 | no | 11,37 | n/a | 12,32 | +0,20 a +1,67 vs base |
| Indonesio | 300 | no | 6,17 | n/a | 6,86 | +0,21 a +1,18 vs base |
| Tailandes (CER, re-puntuado) | 300 | no | 8,81 | n/a | 9,31 | -0,05 a +1,13 vs base |

Resultados en Common Voice 17 test:

| Idioma | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 |
|---|---:|---:|---:|---:|
| Gales | 500 | 47,30 | 56,03 | 38,34 |
| Suajili | 500 | 77,72 | 47,46 | 42,56 |

Comparacion de referencia en validacion de FLEURS (60 clips por idioma) frente a Cohere Transcribe 2.0:

| Idioma | Rumble-2-Flash | Cohere 2.0 Nano | Cohere 2.0 |
|---|---:|---:|---:|
| Arabe | 18,08 | 10,81 | 9,00 |
| Aleman | 6,12 | 4,40 | 2,98 |
| Griego | 12,17 | 7,66 | 4,xx (dato truncado en la informacion disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 508 millones de parametros, en float16 los pesos ocupan aproximadamente 1 GB; en cuantizaciones de 8 y 4 bits, alrededor de 0,5 GB y 0,25 GB respectivamente.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia en float16.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del modelo.
- Opciones de despliegue: transformers (libreria nativa), GGUF (llama.cpp, Ollama), ONNX Runtime y OpenVINO. Existen repositorios publicados por el autor para las tres ultimas.
- Latencia y throughput estimados: no disponibles. La evaluacion se realizo en un Mac con MPS y float16, lo que indica viabilidad en hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER gales (FLEURS) | WER suajili (FLEURS) | Licencia |
|---|---|---:|---:|---:|---|
| Rumble-2.2 | 508,6 M | 17 | 36,39 | 28,39 | Apache 2.0 |
| Rumble-2.1 | no disponible | no disponible | 38,23 | 26,63 | no disponible |
| Rumble-2-Flash | no disponible | no disponible | 44,09 | 65,84 | no disponible |
| Cohere Transcribe 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye parametros, contexto ni licencia de Rumble-2.1, Rumble-2-Flash ni Cohere Transcribe 2.0, por lo que la comparativa se limita a los datos de error disponibles. No se dispone de comparaciones con otras familias ASR (Whisper, etc.) en la informacion consultada.

## Limitaciones y advertencias

- La puerta de calidad fijada antes del entrenamiento fallo: el modelo no supera a Rumble-2.1 en suajili sobre FLEURS y no mejora a Rumble-2-Flash en ninguno de los 13 idiomas destilados.
- Cuatro idiomas no entrenados empeoran de forma medible con el intervalo de confianza por encima de cero: hindi (+1,15 a +2,42), turco (+0,29 a +1,36), sueco (+0,20 a +1,67) e indonesio (+0,21 a +1,18).
- En aleman, espanol, frances, italiano, neerlandes, portugues, vietnamita y chino las diferencias frente a la base estan dentro del ruido estadistico.
- El volumen de datos de destilacion fue muy bajo (aproximadamente 1.000 clips por idioma, con minimos de 178 en arabe y 349 en vietnamita), lo que limita la generalizacion.
- Desajuste de dominio: el entrenamiento uso habla de YouTube etiquetada por Cohere, mientras que la evaluacion principal es habla leida de FLEURS; el rendimiento en dominios espontaneos puede diferir.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos poco representados.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda explicitamente no usar Rumble-2.2 fuera de gales y, con matices, suajili.
- Las cifras de la model card se obtuvieron en MPS float16 y difieren ligeramente de las mediciones en CUDA BF16 de la ficha de Rumble-2.1 (por ejemplo, gales 44,09 aqui frente a 44,66 alli para la base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-GGUF
- Version ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS 2.1: https://huggingface.co/datasets/espnet/yodas2.1
- Dataset Common Voice 17: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
