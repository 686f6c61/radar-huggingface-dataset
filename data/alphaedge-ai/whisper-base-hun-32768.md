# alphaedge-ai/whisper-base-hun-32768

## Resumen

whisper-base-hun-32768 es una version recortada (trimmed) de openai/whisper-base, publicada por alphaedge-ai y optimizada para hungaro mediante reduccion del vocabulario. El modelo conserva la arquitectura encoder-decoder transformer de Whisper original (Radford et al., 2022) y reduce el vocabulario de 51.865 a 32.768 tokens, lo que elimina el 36,82% de las entradas del vocabulario y reduce el numero total de parametros de 72.593.920 a 62.816.256 (un 13,47% menos). El resultado es un checkpoint mas ligero en memoria y disco (repo de 0,1 GB) pensado para transcripcion automatica del habla en hungaro.

La relevancia de este modelo radica en la tecnica de trimming: al eliminar los tokens del vocabulario que no se usan en el idioma objetivo, se reduce el tamano del modelo sin reentrenar desde cero, manteniendo un comportamiento esperado similar al original en ese idioma. El modelo se distribuye en formato safetensors para la libreria transformers, con licencia Apache 2.0, y esta etiquetado como compatible con endpoints y con region EU.

Es importante senalar que el recorte se hizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming para el hungaro, por lo que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en la seleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hungaro (hu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un transformer encoder-decoder disenado para reconocimiento automatico del habla, entrenado originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). La modificacion introducida por alphaedge-ai es exclusivamente de vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para el hungaro y se recortaron los tokens del vocabulario de 51.865 a 32.768, eliminando los menos relevantes para ese idioma. Esto reduce el tamano del modelo un 13,47% y el vocabulario un 36,82%.

No se especifica en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o ajuste de pesos tras el recorte, ni detalles sobre datos de entrenamiento adicionales, RLHF o DPO. El modelo base es openai/whisper-base y la relacion declarada en los metadatos es "quantized" (recorte de vocabulario).

## Capacidades

- Transcripcion automatica del habla (ASR) en hungaro, con entrada de audio remuestreada a 16 kHz.
- Generacion de texto a partir de audio mediante el pipeline automatic-speech-recognition de transformers.
- Soporte de tareas de transcripcion y traduccion segun los parametros generate_kwargs del pipeline (la model card muestra task="transcribe").
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en hungaro: el modelo puede convertir grabaciones de audio de hasta 30 segundos por ventana en texto, adecuado para actas y notas de reunion en entornos donde el hungaro es el idioma principal.
- Subtitulado de contenido audiovisual en hungaro: integrado en un pipeline de ASR con transformers, permite generar subtitulos automaticos para videos, con un footprint de memoria reducido frente al whisper-base original.
- Atencion al cliente por voz en hungaro: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, aprovechando el menor consumo de memoria del checkpoint recortado.
- Dictado y accesibilidad: conversion de voz a texto en aplicaciones de accesibilidad para usuarios hungaro-parlantes, con despliegue en entornos con recursos limitados.
- Analisis de grabaciones de investigacion: transcripcion de entrevistas o corpus orales en hungaro para estudios cualitativos, con la ventaja de un modelo mas ligero que el original.
- Prototipado rapido de ASR en hungaro: el checkpoint cabe en repos de 0,1 GB y facilita pruebas en local con transformers sin requerir infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 62,8 millones de parametros y un repo de 0,1 GB, por lo que es apto para GPU consumer.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, por el tamano reducido del checkpoint (0,1 GB en disco).
- Opciones de despliegue: pipeline automatic-speech-recognition de transformers (documentado en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-hun-32768 | 62.816.256 | 32.768 | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-base | 72.593.920 | 51.865 | no disponible | apache-2.0 | Hugging Face |
| whisper-base-hun (u otros recortes para hungaro) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con openai/whisper-base, del que deriva: el modelo recortado reduce parametros un 13,47% y vocabulario un 36,82%, a costa de un posible peor rendimiento fuera del hungaro.

## Limitaciones y advertencias

- El recorte de vocabulario se hizo para hungaro; el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en la seleccion.
- No se han publicado benchmarks que confirmen el rendimiento del modelo recortado frente al original.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de audio con ruido o silencios.
- La ventana de audio de Whisper es de 30 segundos por segmento; audios mas largos requieren segmentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base openai/whisper-base.
- El modelo esta etiquetado con region EU y compatibilidad con endpoints; verificar requisitos de despliegue en produccion.
- No se documentan cuantizaciones disponibles ni requisitos de hardware especificos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hun-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
