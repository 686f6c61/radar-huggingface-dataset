# muyleanging/VoxPocket-TTS-Khmer

## Resumen
VoxPocket-TTS-Khmer es un modelo de sintesis de voz (text-to-speech) especializado en jemer (khmer), desarrollado por el usuario muyleanging y publicado en Hugging Face. Es un fine-tuning de openbmb/VoxCPM1.5 con 801 millones de parametros (aproximadamente 0,89B) que genera audio a 44,1 kHz y esta disenado para leer jemer, jemer con palabras en ingles (code-mixing) e ingles estandar.

El modelo resuelve un problema concreto: la calidad de la sintesis de voz en jemer es tradicionalmente baja en los modelos multilingues genericos. VoxPocket logra un 3,7% de error mediano de letras en frases no vistas durante el entrenamiento, mejor que su propio profesor VoxCPM2 (2,38B, 4,8% de error) siendo 2,7 veces mas pequeno, un 33% mas rapido y consumiendo un 38% menos de energia. Ademas soporta clonacion de voz a partir de un clip corto, control de estilo emocional y descripcion de voz sin referencia.

Su relevancia actual radica en que demuestra que un modelo de menos de 1B de parametros puede superar a uno casi tres veces mayor en una tarea especializada, con requisitos de hardware moderados (3,8-6,3 GB de VRAM) y licencia Apache 2.0, lo que facilita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM (fine-tuning de openbmb/VoxCPM1.5); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 801.729.856 (aproximadamente 0,89B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en), y jemer con palabras en ingles (code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 44.100 Hz |
| Libreria | voxcpm |
| Tamano del repositorio | 13,2 GB |
| Modelo base | openbmb/VoxCPM1.5 |
| Dataset de entrenamiento | muyleanging/VoxPocket-TTS-Khmer-Data-Preview |

## Arquitectura y entrenamiento
El modelo parte de openbmb/VoxCPM1.5, un modelo TTS preentrenado, y se ha sometido a un fine-tuning adicional sobre datos de voz en jemer. La model card no detalla la arquitectura interna (transformer, difusion, codec neural, etc.), por lo que ese dato no esta disponible. Lo que si se describe es el proceso de entrenamiento: se partio de la release anterior de VoxPocket (VoxCPM 1.5 ajustado en jemer) y se realizo una pasada completa adicional de entrenamiento con 43.200 pasos, learning rate de 2e-5 con warm-up y batch efectivo de 18 clips.

Los datos de entrenamiento suman 778.028 clips y aproximadamente 1.010 horas de audio unico (1.247 horas contando la voz real dos veces). La composicion es: 237 horas de voz real en jemer con doble peso para preservar la naturalidad; unas 600 horas de voz sintetica generada por VoxCPM2, filtrada con un reconocedor de voz (solo se conservan clips con error de letras inferior al 15%), de las cuales 340 horas son datos nuevos con estilo y emocion (susurro, enfado, alegria, sorpresa, tristeza), lectura larga de multiples frases y frases en jemer con palabras en ingles; y 157 horas de pares clip de voz + estilo para permitir que una voz clonada cambie de tono. El checkpoint principal corresponde al paso 30.000, que fue el de mejor lectura en jemer; hay checkpoints adicionales en la carpeta `checkpoints/` (pasos 35.000, 40.000 y final 43.200).

## Capacidades
- Sintesis de voz en jemer con alta fidelidad (44,1 kHz) y error mediano de letras del 3,7% en frases no vistas.
- Code-mixing: lectura natural de frases en jemer que contienen palabras en ingles.
- Lectura de texto en ingles estandar.
- Clonacion de voz a partir de un clip de referencia limpio de 4 a 9 segundos, junto con la transcripcion exacta de lo que se dice en el clip.
- Control de estilo emocional mediante etiquetas entre parentesis antes del texto: susurro, enfado, alegria, sorpresa, tristeza, entusiasmo, calma, tono de locutor de noticias, etc.
- Diseno de voz sin clip de referencia: se describe la voz en parentesis (por ejemplo, "mujer joven, voz clara y brillante, tono alegre").
- Generacion en streaming con un tiempo hasta el primer sonido de 64 ms.
- Procesamiento de texto largo (aunque con degradacion en parrafos muy largos, ver limitaciones).
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente text-to-speech.

## Casos de uso
- Atencion al cliente en jemer: el modelo puede generar respuestas habladas naturales en jemer para sistemas de atencion telefonica o chatbots de voz, con capacidad de cambiar el tono segun la situacion (calma para quejas, alegria para confirmaciones) gracias al control de estilo por etiquetas.
- Audiolibros y narracion de contenido: con 44,1 kHz de frecuencia de muestreo y soporte de clonacion de voz, se puede narrar texto largo en jemer con una voz consistente; se recomienda dividir el texto en frases y unir el audio para evitar errores en parrafos de mas de 450 caracteres.
- Localizacion de contenido con code-mixing: en jemer es habitual mezclar palabras en ingles (tecnologia, marcas, terminos financieros); el modelo lee esas frases de forma natural, lo que lo hace adecuado para tutoriales, noticias y contenido educativo en jemer.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en jemer, con despliegue en GPU de consumo (3,8 GB de VRAM en texto corto) o incluso en entornos con recursos limitados.
- Generacion de voz para videojuegos y animacion: el diseno de voz sin clip de referencia permite crear voces de personajes descritas por texto, y el control emocional permite variar las interpretaciones sin regrabar.
- Prototipado rapido de asistentes de voz: con 64 ms hasta el primer sonido en streaming y 3,6 veces tiempo real en una RTX 5090, el modelo es adecuado para iterar rapidamente en demos y prototipos de asistentes conversacionales en jemer.
- Doctaje y postproduccion: clonacion de la voz de un locutor a partir de un clip corto para generar correcciones o nuevas locuciones manteniendo la identidad vocal, con control de estilo para igualar el tono de la grabacion original.

## Benchmarks y rendimiento
Los resultados publicados se basan en 40 frases jemer no vistas durante el entrenamiento, con el mismo clip de voz, cfg 2.0, 10 pasos y semilla 0. La evaluacion usa un reconocedor de voz en jemer (seanghay/Qwen3-ASR-0.6B-Khmer) y cuenta errores de letras (menor es mejor).

| 40 frases no vistas | Error mediano | Error medio | Frases con >10% de errores |
|---|---|---|---|
| VoxPocket (esta release) | 4,3% | 6,1% | 8 / 40 |
| VoxPocket (release anterior) | 6,6% | 7,2% | 10 / 40 |
| VoxCPM2 (2,38B) | 4,8% | 7,0% | 12 / 40 |

La model card indica que en una segunda maquina el resultado es 3,7% (paso 30.000) frente a 5,1% de la release anterior. Comparativa de velocidad, memoria y consumo en una NVIDIA GeForce RTX 5090:

| Metrica | VoxPocket | VoxCPM2 |
|---|---|---|
| Parametros | 0,89B | 2,38B |
| Velocidad | 3,6x tiempo real | 2,7x |
| Tiempo hasta el primer sonido (streaming) | 64 ms | 77 ms |
| Memoria GPU pico (texto corto / largo) | 3,8 / 6,3 GB | 6,5 / 8,9 GB |
| Potencia GPU hablando | 173 W | 205 W |
| Energia por minuto de habla | 0,80 Wh | 1,29 Wh |
| RAM de CPU | 1,9 GB | 3,1 GB |

Checkpoints disponibles y su error mediano de letras:

| Carpeta | Paso de entrenamiento | Error mediano de letras |
|---|---|---|
| (principal) | 30.000 | 3,7% |
| checkpoints/step-35000 | 35.000 | 4,0% |
| checkpoints/step-40000 | 40.000 | 4,0% |
| checkpoints/final-43200 | 43.200 (final) | 4,0% |

## Requisitos de hardware
- VRAM estimada para inferencia: 3,8 GB en texto corto y 6,3 GB en texto largo (medido en una RTX 5090).
- RAM de CPU: 1,9 GB.
- GPU recomendadas: el benchmark se realizo en una NVIDIA GeForce RTX 5090. No se publican mediciones en otras GPU, pero por el uso de memoria (3,8-6,3 GB) el modelo cabe en GPU de consumo con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores. Para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM para texto corto; para texto largo conviene disponer de 8-12 GB.
- Opciones de despliegue: la libreria oficial es `voxcpm` (Python), con carga mediante `VoxCPM.from_pretrained`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible. Hay una demo en Hugging Face Spaces.
- Latencia y throughput: 64 ms hasta el primer sonido en streaming, 3,6 veces tiempo real en una RTX 5090, 173 W de consumo durante la sintesis y 0,80 Wh por minuto de habla.
- Nota sobre cuantizacion: no se documentan formatos cuantizados (GGUF, int8, int4) en la informacion disponible; el repo usa safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Error mediano en jemer | Velocidad (RTX 5090) | VRAM pico (texto corto) | Licencia |
|---|---|---|---|---|---|---|
| VoxPocket-TTS-Khmer | 0,89B | km, en | 4,3% (3,7% en 2a maquina) | 3,6x tiempo real | 3,8 GB | Apache 2.0 |
| VoxCPM2 | 2,38B | no disponible | 4,8% | 2,7x tiempo real | 6,5 GB | no disponible |
| VoxCPM1.5 (base) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

VoxPocket es la alternativa mas ligera y con mejor lectura en jemer de las tres, con licencia permisiva. VoxCPM2 es el modelo profesor, mas grande y con mejor rendimiento en parrafos muy largos (mas de 450 caracteres), pero peor en frases cortas y con mayores requisitos de memoria y energia. No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias
- En parrafos muy largos (450+ caracteres) el modelo comete muchos errores y VoxCPM2 es mejor en ese escenario; se recomienda dividir el texto en frases y unir el audio.
- La clonacion de voz requiere un clip de referencia limpio de 4 a 9 segundos y la transcripcion exacta de lo que se dice en el clip; clips ruidosos o transcripciones incorrectas degradan el resultado.
- Las palabras duplicadas con el simbolo jemer `ៗ` deben escribirse completas (por ejemplo, `ភ្លាមភ្លាម`) o dejar que el paso de texto las expanda.
- El modelo esta especializado en jemer e ingles; no se documenta soporte para otros idiomas.
- No se documentan sesgos especificos, pero al entrenarse con voz real y sintetica en jemer puede heredar sesgos de los datos de origen (no detallados en la informacion disponible).
- Riesgo de alucinacion en TTS: en textos largos o mal formateados puede omitir o repetir palabras; el filtrado con reconocedor de voz en entrenamiento reduce pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/VoxCPM1.5, cuya licencia no se detalla en la informacion disponible.
- El checkpoint principal (paso 30.000) fue elegido por mejor lectura en jemer, no necesariamente por mejor rendimiento en otros aspectos; los checkpoints posteriores puntuan cerca (4,0%).
- No hay datos publicados sobre cuantizacion, por lo que el despliegue en CPU o en GPU con menos de 8 GB de VRAM no esta validado en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-TTS-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data-Preview
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Reconocedor de voz usado en la evaluacion: https://huggingface.co/seanghay/Qwen3-ASR-0.6B-Khmer
