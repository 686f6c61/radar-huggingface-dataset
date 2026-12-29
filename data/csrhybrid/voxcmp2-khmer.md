# CSRHybrid/VoxCMP2-khmer

## Resumen

VoxCMP2-khmer es un modelo de texto a voz (TTS) multilingüe publicado por el usuario CSRHybrid en Hugging Face, derivado mediante duplicación o ajuste fino del modelo base openbmb/VoxCPM2. Está orientado a la síntesis de voz con capacidades de clonación de voz a partir de audio de referencia y diseño de voz a partir de una descripción textual, con salida de audio a 48 kHz.

El repositorio tiene un tamaño de 5,0 GB y un total de 2.290.004.544 parámetros según los metadatos del Hub. Soporta 30 idiomas declarados, entre ellos el jemer (km), además de español, inglés, chino, árabe, hindi y otros. La licencia es Apache 2.0, lo que permite uso comercial sujeto a las restricciones de uso responsable del modelo base.

Su relevancia radica en que amplía la cobertura idiomática del modelo base hacia el jemer y otros idiomas de bajos recursos, y en que se publica con pesos en formato safetensors bajo una licencia permisiva, lo que facilita su integración en servicios TTS propios. El repositorio es reciente (creado el 16 de diciembre de 2026) y cuenta con 30 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a voz (según etiquetas del repositorio) |
| Parámetros totales | 2.290.004.544 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 30: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en openbmb/VoxCPM2 y que emplea un enfoque de difusión para la síntesis de voz, según las etiquetas del repositorio. La model card menciona parámetros de inferencia como `cfg_value` (valor de guiado sin clasificador) y `inference_timesteps` (número de pasos de difusión, con 10 como valor de ejemplo), lo que confirma un proceso de generación iterativo por difusión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si el ajuste fino se realizó específicamente sobre el jemer o si el repositorio es una duplicación del modelo base. La salida de audio es a 48 kHz y el modelo admite desactivar el denoiser mediante el parámetro `load_denoiser=False`.

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas, incluido el jemer (km).
- Clonación de voz a partir de audio de referencia.
- Diseño de voz a partir de una descripción textual.
- Salida de audio a 48 kHz.
- Control de la generación mediante `cfg_value` e `inference_timesteps`.
- Posibilidad de desactivar el denoiser en la carga del modelo.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente en jemer: el modelo puede generar respuestas habladas en jemer y otros idiomas para sistemas de respuesta de voz interactiva (IVR), aprovechando su cobertura multilingüe.
- Locución de contenidos audiovisuales: generación de narraciones en 30 idiomas con voz consistente mediante clonación a partir de una muestra de referencia del locutor.
- Audiolibros y accesibilidad: conversión de texto a voz a 48 kHz para lectores de pantalla y contenidos accesibles en idiomas de bajos recursos como el jemer, el lao o el birmano.
- Doblaje y localización: clonación de voz de un actor para generar versiones dobladas en varios idiomas manteniendo el timbre de referencia.
- Asistentes de voz para aplicaciones móviles: integración del modelo en un servicio TTS propio sobre pesos safetensors con licencia Apache 2.0, configurando pasos de difusión y guiado según la latencia requerida.
- Generación de voces personalizadas: diseño de voz desde descripción textual para prototipado de personajes en videojuegos o contenido interactivo.
- Investigación en TTS multilingüe: evaluación y ajuste fino del modelo sobre idiomas poco representados, dado que el repositorio está publicado como base para servicios personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2.290.004.544 parámetros, una inferencia en fp16 requeriría aproximadamente 4,6 GB solo para pesos, más memoria para el proceso de difusión; esta cifra es una estimación derivada del número de parámetros y no un dato publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos en fp16 (unos 4,6 GB) sugiere que podría caber en GPU de consumo con 8 GB o más de VRAM, pero no se confirma en la información.
- Opciones de despliegue: la model card muestra uso mediante la librería `voxcpm` con `VoxCPM.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VoxCMP2-khmer (CSRHybrid) | 2.290.004.544 | 30 | Apache 2.0 | safetensors | Hugging Face, 30 descargas |
| openbmb/VoxCPM2 (modelo base) | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face (referenciado en la model card) |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos TTS de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks que respalden la calidad de la síntesis ni la fidelidad de la clonación de voz.
- La model card no detalla sesgos conocidos ni el riesgo de artefactos o alucinaciones en el audio generado.
- El repositorio se presenta como una duplicación o ajuste fino del modelo base; no se especifica qué cambios concretos se han introducido ni si el ajuste se centró en el jemer.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a las restricciones de uso responsable del modelo base openbmb/VoxCPM2, que no se detallan en la información disponible.
- La clonación de voz plantea riesgos de suplantación de identidad; no se mencionan salvaguardas en la model card.
- El ejemplo de uso de la model card referencia el identificador "123/VoxCPM2-khmer", distinto del identificador del repositorio, lo que puede causar confusión al reproducir el código.
- El modelo es reciente (creado el 16 de diciembre de 2026) y tiene muy poca adopción (30 descargas, 0 me gusta), por lo que su estabilidad y soporte son inciertos.
- No se indica la longitud de contexto ni límites de longitud de texto para la síntesis.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CSRHybrid/VoxCMP2-khmer
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Librería de inferencia referenciada: `voxcpm` (import `from voxcpm import VoxCPM`), sin enlace proporcionado.
