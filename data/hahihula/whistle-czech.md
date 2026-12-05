# hahihula/whistle-czech

## Resumen

Whistle for Czech es un modelo de reconocimiento automatico del habla (ASR) para checo, obtenido mediante fine-tuning con LoRA del modelo base Cactus-Compute/whistle. Lo desarrolla el usuario hahihula como contribucion comunitaria, siguiendo el articulo de fine-tuning publicado por Cactus Compute. El modelo resuelve la transcripcion de audio checo en entornos de computo en el borde (edge), gracias a un formato de pesos cuantizado W4A8 de solo 29 MB que puede ejecutarse en dispositivos con recursos limitados.

El modelo parte de la arquitectura Whistle de Cactus Compute, disenada para inferencia on-device, y anade el checo al vocabulario multilingue del modelo base (que ya cubre en, de, fr, es, it, nl, pl, cs). El entrenamiento se realizo sobre 72.000 clips (108 horas) derivados del dataset chosenek/czech-speech-combined, que agrega Common Voice, VoxPopuli, YODAS y dos colecciones de audiolibros. El resultado es un WER del 19,3% en un conjunto de test de 1.000 clips retenidos.

Es relevante ahora porque demuestra el flujo completo de adaptacion de un modelo ASR compacto a un nuevo idioma con recursos modestos, publicando tanto el adaptador LoRA como el artefacto cuantizado listo para desplegar, y porque documenta con honestidad sus limitaciones: el modelo funciona en habla leida limpia pero comete numerosos errores en habla espontanea o con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whistle (Cactus Compute), transformer para ASR con adaptador LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (clips de audio a 16 kHz mono) |
| Tipos de cuantizacion | W4A8 (artefacto .cact de 29 MB) |
| Idiomas soportados | cs (entrenado); el vocabulario conserva en, de, fr, es, it, nl, pl (no evaluados) |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (Whistle cuantizado), adapter.safetensors (LoRA) |

## Arquitectura y entrenamiento

El modelo base Whistle es un sistema ASR orientado a inferencia en el borde, y esta adaptacion se construye mediante un adaptador LoRA de rango 32 y alpha 64 sobre los pesos compartidos del modelo. El adaptador anade los caracteres checos al vocabulario (tokens.txt) y se fusiona con los pesos base para regenerar el artefacto cuantizado .cact mediante el comando `needle whistle build`. La receta ganadora de la cuarta barrida de experimentos, `v4_r32_robust`, emplea learning rate 2e-3, batch 16, hasta 6 epocas con guardado del mejor checkpoint por perdida de validacion, SpecAugment (2 mascaras de frecuencia de hasta 15 bins mel y 2 mascaras temporales de hasta el 5% del clip), perturbacion de velocidad en la mitad de los clips con hasta ±10%, dropout de rango 0.1 y weight decay 1e-2.

Los datos de entrenamiento provienen de chosenek/czech-speech-combined (revision 8b19d45c): 32.000 clips de Common Voice, 24.500 de YODAS (transcripciones automaticas de YouTube), 11.500 de VoxPopuli y 4.000 de audiolibros. La validacion y el test se separan por grupos (video de YouTube, bloques de clips consecutivos de VoxPopuli) para evitar filtracion de hablantes. Se descartaron transcripciones con digitos o caracteres fuera de ASCII mas las letras checas, por lo que el modelo nunca ha visto numeros. Los clips se remuestrearon a 16 kHz mono.

## Capacidades

- Transcripcion de voz a texto en checo sobre audio de 16 kHz mono.
- Ejecucion on-device y en el borde gracias al artefacto cuantizado W4A8 de 29 MB.
- Integracion con la libreria cactus-needle (`needle.transcribe`) y con `cactus.transcribe` pasando el mismo archivo .cact.
- Reconstruccion del artefacto cuantizado desde el adaptador LoRA mediante CLI (`needle whistle build`).
- Conservacion del vocabulario multilingue del modelo base (en, de, fr, es, it, nl, pl), aunque solo se entreno checo.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de vision o audio mas alla de la transcripcion.
- No soporta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo de 29 MB puede empaquetarse en una app Android o iOS y transcribir audio checo sin conexion, adecuado por su tamano y su formato cuantizado.
- Subtitulado de reuniones y clases grabadas en checo: con habla leida y audio limpio el WER baja al 17,4% en Common Voice, lo que permite generar subtitulos utiles con revision humana posterior.
- Procesamiento de audio de archivo parlamentario: el modelo rinde mejor en VoxPopuli (12,2% WER), por lo que es adecuado para transcribir sesiones y discursos formales en checo.
- Asistentes de voz embebidos en dispositivos IoT: la inferencia local evita enviar audio a la nube y cumple requisitos de privacidad, a costa de asumir el WER en habla espontanea.
- Preprocesado de corpus para investigacion linguistica: permite transcribir grandes volumenes de audio checo de forma economica antes de una revision manual.
- Prototipado rapido de pipelines ASR: al integrarse con cactus-needle y ofrecer un adaptador LoRA reproducible, sirve como base para experimentos de adaptacion a otros idiomas o dominios.
- Indexacion y busqueda de contenido audiovisual en checo: la transcripcion permite generar indices de texto sobre videos de YouTube, asumiendo la tasa de error de YODAS (26,6% WER).

## Benchmarks y rendimiento

Resultados de WER sobre 1.000 clips de test retenidos (400 Common Voice, 200 VoxPopuli, 400 YODAS), decodificacion greedy del .cact publicado, normalizacion BasicTextNormalizer de Whisper (ignora mayusculas y puntuacion). La ultima columna es el WER sobre cuatro grabaciones propias (93 palabras, no publicadas).

| Run | Receta | Test WER | Common Voice | VoxPopuli | YODAS | Mejor val loss | 4 grabaciones |
|---|---|---|---|---|---|---|---|
| v4_r32_robust (este modelo) | rank 32, augmentacion, dropout, weight decay | 19,3% | 17,4% | 12,2% | 26,6% | 0,188 | 36,6% |
| v4_aug | SpecAugment + perturbacion de velocidad | 20,9% | 19,1% | 13,7% | 28,3% | 0,204 | 39,8% |
| v4_lr3e-3_robust | lr 3e-3, augmentacion, dropout, weight decay | 21,0% | 20,1% | 13,2% | 28,5% | 0,203 | 36,6% |
| v3_e5_lr2e-3_b16_r32 | rank 32 | 21,3% | 19,2% | 14,2% | 28,8% | 0,205 | 35,5% |
| v4_robust | augmentacion, dropout, weight decay | 21,5% | 21,2% | 13,2% | 29,0% | 0,213 | 40,9% |
| v3_e5_lr2e-3_b8 | batch 8 | 22,3% | 21,0% | 15,1% | 29,3% | 0,221 | 40,9% |
| v4_ref_seed1 | baseline, semilla 1 | 22,6% | 21,7% | 14,8% | 30,0% | 0,225 | 37,6% |
| v3_e5_lr2e-3_b16 | baseline: rank 16, batch 16, lr 2e-3, 5 epocas | 23,0% | 21,4% | 15,4% | 30,8% | 0,229 | 35,5% |
| v4_reg | solo dropout + weight decay | 23,8% | 23,2% | 16,5% | 30,7% | 0,228 | 37,6% |

El propio autor advierte que en las cuatro grabaciones reales los nueve runs caen entre 35,5% y 40,9%, una diferencia de cinco palabras dentro del ruido, por lo que no hay evidencia de mejora en habla real. La conversacion de pub domina esas grabaciones, donde todos los modelos fallan entre 16 y 20 de 25 palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, el artefacto .cact ocupa 29 MB en disco y esta disenado para ejecucion en CPU y dispositivos de borde.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se han publicado requisitos de GPU en la informacion disponible.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores y telefonos, dado el tamano del artefacto cuantizado.
- Opciones de despliegue: cactus-needle (Python, `pip install cactus-needle`), `needle.transcribe`, `cactus.transcribe` y la CLI `needle whistle build` para reconstruir el .cact desde el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER checo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whistle-czech (este modelo) | no disponible (artefacto 29 MB W4A8) | no disponible | 19,3% test interno | Apache-2.0 | Hugging Face |
| Cactus-Compute/whistle (base) | no disponible | no disponible | no disponible para checo | Apache-2.0 | Hugging Face |
| Whisper large-v3 | 1.550 M (aproximado) | 30 s de audio | no disponible en esta ficha | MIT | OpenAI / Hugging Face |

No se dispone de resultados de benchmarks comparativos directos con otros modelos ASR checo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo comunitario temprano: el autor reconoce que funciona en habla leida limpia pero comete muchos errores en habla ruidosa o espontanea (36,6% WER en sus cuatro grabaciones reales).
- No hay evidencia de mejora sobre habla real: las nueve variantes del barrido caen dentro del ruido en las grabaciones propias.
- El modelo nunca ha visto digitos: los numeros se deletrearan o seran incorrectos.
- Las transcripciones de YODAS son automaticas (Whisper large-v3 con filtro de confianza), por lo que parte del error en ese dominio es ruido de etiquetas.
- El adaptador LoRA toca pesos compartidos, por lo que los demas idiomas del vocabulario (en, de, fr, es, it, nl, pl) pueden haberse degradado; no se probaron.
- Los audiolibros estan en minusculas y solo se usaron para entrenamiento (aproximadamente el 5% del total), nunca para validacion o test.
- Common Voice no tiene identificador de hablante y se muestreo aleatoriamente, lo que puede introducir cierta filtracion.
- Licencia Apache-2.0 permite uso comercial, pero el rendimiento en produccion sobre habla espontanea es insuficiente sin revision humana.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hahihula/whistle-czech
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Articulo de fine-tuning de Whistle: https://cactuscompute.com/blog/finetuning-whistle
- Dataset de entrenamiento: https://huggingface.co/datasets/chosenek/czech-speech-combined
- Libreria cactus-needle: `pip install cactus-needle` (cactus-needle 3.2.8, Apache-2.0)
