# heyanzhuo/qwen3-tts-0.6b-lyra-march7-emotion

## Resumen

Qwen3-TTS-12Hz-0.6B Lyra & March 7th Dual-Speaker Emotion-Instructed es un ajuste fino conjunto del modelo Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice desarrollado por el usuario heyanzhuo. Se trata de un modelo text-to-speech (TTS) de 0,6B de parametros que integra dos voces distintas en un unico checkpoint: Lyra (voz femenina britanica surena, calida y juguetona) y March 7th (voz energetica en ingles y chino). El modelo anade control de emociones mediante instrucciones textuales y soporta transferencia zero-shot entre idiomas.

El ajuste fino se destila de 94,09 horas de audio multiemocion repartidas en dos datasets: lyra-drama3-tts-clean (42,00 h, 25.212 clips en ingles) y march7-drama3-tts-clean (52,09 h, 29.463 clips en ingles y chino). El modelo esta disenado para despliegue en tiempo real en hardware edge, concretamente en Snapdragon 8 Gen 3 con Hexagon HTP v75, con conmutacion de hablante de 0 ms y sin consumo extra de RAM.

La relevancia de este modelo reside en su capacidad de ofrecer dos voces diferenciadas con control emocional (12 estados de animo) en un unico modelo de solo 0,6B de parametros, cuantizado a GGUF (hasta 655 MB), lo que permite inferencia en dispositivos moviles con latencias de tiempo hasta el primer audio (TTFA) de 192-363 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo TTS de codificador/decodificador con talker y sub-talker, basado en el modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice) |
| Parametros totales | 905.788.672 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ4_NL_M (recomendado para Hexagon HTP), IQ4_NL_H, Q8_0; pesos PyTorch en bfloat16 |
| Idiomas soportados | Ingles (en), chino mandarin (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS-12Hz-0.6B-CustomVoice, un sistema TTS que emplea un modulo talker y un sub-talker para la generacion de codigos de audio a 12 Hz. El ajuste fino incorpora dos embeddings de hablante (spk_id 3001 para lyra y spk_id 3000 para march7) normalizados al manifold de hablantes del modelo CustomVoice. El entrenamiento se realizo durante 3 epocas en 3x NVIDIA A100 80GB con DDP (eff_batch=48, lr=5e-6, schedule coseno con 5% de warmup, sub_talker_weight=0,3, instruct_dropout=0,10, auto_lang_prob=0,15, ~36 minutos). Se uso entropia cruzada multi-codebook no desplazada sobre el code_predictor y alineacion exacta de prefijo con non_streaming_mode=True coincidente con qwentts.cpp.

El dataset de entrenamiento consta de 57.831 clips (con sobremuestreo 2x de emociones raras como angry, tender y fearful, y sobremuestreo de chino) y 2.943 clips de validacion distribuidos en 12 estados de animo. La progresion de validacion muestra que la epoca 2 es la mejor (val_total=1,5273 general; 1,5281 para lyra y 1,5265 para march7). Aunque el corpus de entrenamiento de Lyra es exclusivamente en ingles, el entrenamiento conjunto con March 7th transfiere sintesis fluida en mandarin al hablante lyra preservando su timbre, gracias a la transferencia cross-lingual. Ademas, se proporcionan artefactos GGUF pre-cuantizados calibrados con 1.372 clips balanceados de doble hablante y multiemocion (`dual_emotions.qimx`), verificados en Snapdragon 8 Gen 3 (VmRSS ~978 MiB, DMA-BUF ~1417 MiB, TTFA en caliente de 192-363 ms, RTF 0,48-0,60).

## Capacidades

- Generacion de voz text-to-speech con control de emociones mediante instrucciones textuales (12 estados de animo).
- Soporte de dos hablantes diferenciados en un unico checkpoint: lyra y march7.
- Conmutacion de hablante con 0 ms de latencia y 0 RAM adicional.
- Transferencia cross-lingual: lyra (entrenada solo en ingles) sintetiza mandarin fluido manteniendo su timbre.
- Capacidades multilingues: ingles y chino mandarin.
- Modo no streaming con alineacion de prefijo exacta (non_streaming_mode=True).
- Despliegue en hardware edge mediante cuantizacion GGUF y ejecucion en Hexagon NPU (qwentts.cpp).
- Generacion de audio a 12 Hz de forma eficiente en cuanto a parametros (0,6B).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con voces diferenciadas (por ejemplo, un agente con voz calida y otro con voz energetica) y control emocional para adaptar el tono segun el contexto, todo en un unico checkpoint ligero desplegable en dispositivos edge.
- Doctores y audiolibros multi-personaje: con dos voces integradas y 12 estados de animo, se pueden narrar dialogos de ficcion con cambios de hablante sin recargar modelos, manteniendo la coherencia timbrica entre capitulos.
- Asistentes de voz en dispositivos moviles: gracias a los artefactos GGUF (655 MB en IQ4_NL_M) y la verificacion en Snapdragon 8 Gen 3 con TTFA de 192-363 ms, es adecuado para asistentes offline en smartphones de gama alta.
- Sintesis de voz para videojuegos independientes: permite generar dialogos de dos personajes con emociones variables en tiempo real o en preproduccion sin necesidad de grabaciones adicionales, aprovechando la licencia Apache 2.0 para uso comercial.
- Accesibilidad y lectura de textos: conversion de texto a voz en ingles y chino con control de emociones para mejorar la experiencia de usuarios con discapacidad visual o en aplicaciones de lectura.
- Generacion de contenido para redes sociales y podcasts: produccion de clips de audio con dos voces y estados de animo ajustables mediante instrucciones simples, integrable en pipelines de creacion de contenido.
- Prototipado rapido de interfaces conversacionales: los desarrolladores pueden integrar el modelo via PyTorch (qwen-tts) o via qwentts.cpp para validar experiencias de voz antes de invertir en soluciones propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en PyTorch con bfloat16, el checkpoint completo (905M parametros) requiere aproximadamente 1,8-2,2 GB de VRAM para pesos, mas overhead de activaciones y cache; en GGUF cuantizado, los requisitos se reducen a ~655 MB (IQ4_NL_M) o 924 MB (Q8_0) en memoria.
- GPU recomendadas: para inferencia en servidor, NVIDIA A100 80GB (usada en entrenamiento) o GPU con >=4 GB de VRAM para bfloat16; para edge, Snapdragon 8 Gen 3 con Hexagon HTP v75.
- Cabe en GPU de consumo: si, en GPUs con >=2-3 GB de VRAM (por ejemplo, RTX 3060 o superiores) usando cuantizacion GGUF o bfloat16 con gestion de memoria ajustada.
- Opciones de despliegue: qwen-tts (PyTorch, version 0.1.1 con la salvedad de llamar directamente a `tts.model.generate` para habilitar instrucciones en 0.6B), qwentts.cpp para Hexagon NPU, y formatos GGUF compatibles con llama.cpp (no se mencionan otras opciones en la informacion disponible).
- Latencia y throughput estimados: en Snapdragon 8 Gen 3 con IQ4_NL_M, TTFA en caliente de 192-363 ms y RTF de 0,48-0,60; en GPU no se proporcionan datos especificos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| heyanzhuo/qwen3-tts-0.6b-lyra-march7-emotion | ~0,6B (905.788.672) | No disponible | en, zh | Apache 2.0 | safetensors, GGUF | Dos hablantes, control emocional, optimizado para edge |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | ~0,6B | No disponible | No disponible | Apache 2.0 (segun modelo base) | safetensors | Modelo base sin los hablantes ni emociones especificas |
| Otros modelos TTS de ~0,6B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al estar entrenado con audiolibros y porciones de Drama-3, puede heredar sesgos de los corpus originales.
- Riesgo de alucinacion: como modelo TTS, el riesgo se manifiesta en artefactos de audio o prosodia inadecuada en textos fuera de dominio; la validacion reporta WER 0,31% y WavLM-SV 0,966-0,971 para lyra, pero no se detallan metricas de robustez en produccion.
- Limitaciones de contexto o idioma: solo se soportan ingles y chino mandarin; no hay datos sobre longitud maxima de texto ni de contexto. La transferencia de Lyra al mandarin es zero-shot y puede presentar degradacion en frases largas o poco frecuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base (Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice) y de los datasets utilizados (heyanzhuo/lyra-drama3-tts-clean y heyanzhuo/march7-drama3-tts-clean) por si imponen condiciones adicionales.
- Caveats para produccion: en qwen-tts==0.1.1, `generate_custom_voice()` desactiva las instrucciones para modelos 0.6B (hardcodea `instruct = None`), por lo que es necesario llamar directamente a `tts.model.generate` para usar el control emocional. Ademas, el despliegue en Hexagon NPU depende de qwentts.cpp y de los artefactos GGUF calibrados; no se garantiza el mismo rendimiento en otras plataformas sin validacion previa. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/qwen3-tts-0.6b-lyra-march7-emotion
- Dataset Lyra: https://huggingface.co/datasets/heyanzhuo/lyra-drama3-tts-clean
- Dataset March 7th: https://huggingface.co/datasets/heyanzhuo/march7-drama3-tts-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio qwentts.cpp: no disponible como enlace directo en la informacion proporcionada (se menciona el binario `qwen-tts` y el archivo `qwen-tokenizer-12hz-BF16.gguf`)
- Paper: no disponible
- Blog o demo: no disponible
