# awepo/Irodori-TTS-v5-Small-MF-Quantized

## Resumen

Irodori-TTS-v5-Small-MF-Quantized es un checkpoint no oficial del modelo de sintesis de voz Irodori-TTS v5-Small en su variante MeanFlow, cuantizado a INT8 por el usuario awepo. El modelo original lo desarrolla Aratako y genera voz en japones en tan solo cuatro pasos de muestreo gracias a la destilacion MeanFlow. Este repositorio existe porque la publicacion oficial cuantizada de Irodori-TTS solo cubria la variante RF (flow matching clasico), no la variante MeanFlow.

La relevancia de esta ficha es practica: ofrece una version de 1,44 GB que reduce el peso del checkpoint original de aproximadamente 4,78 GB, manteniendo el computo en BF16 y dejando intactas las capas mas sensibles a la cuantizacion (proyectores, AdaLN, embedding de timestep y el Duration Predictor). Esta pensado para despliegues con recursos limitados que necesiten sintesis de voz japonesa de baja latencia.

El modelo es un sistema TTS con arquitectura de difusion sobre backbones de texto y caption, dos codificadores latentes y bloques de difusion, con soporte de referencia de voz y embeddings de Speaker Inversion. La licencia es MIT y el unico idioma declarado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de difusion con destilacion MeanFlow, backbones de texto y caption, dos codificadores latentes y bloques de difusion |
| Parametros totales | no disponible (checkpoint origen de 4.776.804.970 bytes; cuantizado de 1.435.877.580 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (torchao), computo BF16, perfil `core` |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de sintesis de voz por difusion con destilacion MeanFlow, que permite generar audio en cuatro pasos de muestreo en lugar de los muchos pasos tipicos de los modelos de difusion convencionales. La cuantizacion afecta a 544 modulos Linear: los pesos de atencion y MLP de los backbones de texto y caption, los dos codificadores latentes y los bloques de difusion. Permanecen en BF16 los proyectores, AdaLN, el embedding de timestep y el Duration Predictor, que son las partes mas sensibles a la perdida de precision.

El proceso de cuantizacion se realizo con el script `quantize_checkpoint.py` del repositorio upstream de Irodori-TTS, usando la misma receta que la publicacion oficial cuantizada (`--quantization int8-weight-only --profile core`). El checkpoint fuente es `Aratako/Irodori-TTS-v5-Small-MF` en la revision `add78d8687cf8b99808ca79adf2212e1c3ee2aa6`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz en japones a partir de texto, con soporte de etiquetas en el texto de entrada.
- Generacion en cuatro pasos de muestreo por defecto gracias a la destilacion MeanFlow.
- Clonacion o condicionamiento por voz de referencia mediante fichero WAV de referencia.
- Condicionamiento por embedding de Speaker Inversion.
- Control de estilo mediante Style caption.
- Soporte de audio precedente opcional como contexto.
- No soporta diseno de voz a partir de Voice caption (limitacion heredada del modelo MeanFlow original).
- No se declaran capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia.

## Casos de uso

- Sintesis de voz para asistentes en japones: el modelo genera audio en cuatro pasos, lo que reduce la latencia en comparacion con samplers de difusion de muchos pasos, adecuado para respuestas conversacionales.
- Doblaje y locucion automatizada: con Style caption y audio de referencia se puede ajustar el tono y el estilo de la locucion para contenido en japones.
- Accesibilidad y lectura de texto: conversion de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en japones, con un checkpoint de 1,44 GB que cabe en entornos con poca VRAM.
- Prototipado rapido en local: al ocupar 1,44 GB en INT8, es viable en GPUs de consumo para pruebas de integracion antes de pasar a produccion.
- Generacion de voces para videojuegos y contenido interactivo: el condicionamiento por Speaker Inversion permite mantener una identidad de voz consistente entre lineas de dialogo.
- Investigacion en TTS cuantizado: sirve como referencia para comparar la calidad de la variante MeanFlow INT8 frente a la RF oficial cuantizada en experimentos de compresion.
- Pipelines de sintesis por lotes: el menor peso del checkpoint reduce los requisitos de memoria y facilita el despliegue en multiples instancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo origen para benchmarks y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint cuantizado ocupa 1,44 GB en disco y el computo se realiza en BF16, por lo que se requiere memoria adicional para activaciones y codec.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint INT8, aunque no se confirma en la documentacion.
- Opciones de despliegue: codigo de inferencia upstream de Irodori-TTS (`infer.py`) y su interfaz Gradio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el sampler por defecto usa cuatro pasos MeanFlow.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF-Quantized (este) | no disponible | no disponible | INT8 weight-only | MIT | Hugging Face |
| Irodori-TTS-v5-Small-MF (origen) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| Irodori-TTS-v5-Small-Quantized (oficial) | no disponible | no disponible | INT8 weight-only | MIT | Hugging Face |

La diferencia principal frente a la version oficial cuantizada es que esta cubre la variante MeanFlow (cuatro pasos), mientras que la oficial solo cubre la variante RF. No se dispone de datos de rendimiento comparativo entre ambas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se declaran otros idiomas.
- No soporta diseno de voz a partir de Voice caption, a diferencia de otras variantes.
- Al ser una cuantizacion INT8 no oficial, puede haber degradacion de calidad respecto al checkpoint BF16 original; no se aportan metricas de dicha degradacion.
- Riesgo de alucinacion y artefactos en la sintesis ante textos fuera de dominio o etiquetas mal formadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT, por lo que el uso comercial esta permitido, pero se recomienda verificar la licencia del modelo origen y del codec asociado.
- El autor original del modelo y de las herramientas de cuantizacion es Aratako; este repositorio solo reempaqueta los pesos.
- No se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/awepo/Irodori-TTS-v5-Small-MF-Quantized
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Version oficial cuantizada: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-Quantized
- Repositorio de codigo upstream: https://github.com/Aratako/Irodori-TTS
- Perfil del autor original: https://huggingface.co/Aratako
