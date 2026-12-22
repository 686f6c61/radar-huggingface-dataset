# muyleanging/VoxPocket-v6

## Resumen

VoxPocket-v6 es un modelo de síntesis de voz (text-to-speech) con capacidades de clonación de voz, desarrollado por el usuario muyleanging como un ajuste fino (finetune) del modelo base openbmb/VoxCPM1.5. Está orientado específicamente al jemer (khmer) y al inglés, con soporte declarado para mezcla de idiomas (code-mixing), emoción y texto largo. El modelo se distribuye en formato safetensors a través de la librería voxcpm y cuenta con aproximadamente 801,7 millones de parámetros totales.

Su relevancia radica en que cubre un nicho poco atendido: la síntesis de voz de alta calidad para jemer, un idioma con escasos recursos en el ecosistema TTS open source, combinado con capacidades de clonación de voz y procesamiento de textos extensos. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en VoxCPM1.5; detalles internos no disponibles) |
| Parametros totales | 801.729.856 (~802 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta texto largo segun tags) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/VoxCPM1.5 |
| Libreria | voxcpm |
| Tamano del repositorio | 3,6 GB |
| Acceso | restringido (gated) |
| Descargas | 1059 |
| Likes | 10 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se trata de un ajuste fino del modelo openbmb/VoxCPM1.5, un sistema de text-to-speech de la familia VoxCPM. Los metadatos indican que el modelo incorpora capacidades de clonacion de voz, mezcla de codigos (code-mixing) entre jemer e ingles, control de emocion y sintesis de texto largo.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste fino mas alla de las capacidades declaradas en los tags del repositorio.

## Capacidades

- Sintesis de voz (text-to-speech) en jemer e ingles.
- Clonacion de voz a partir de muestras de referencia.
- Mezcla de codigos (code-mixing) jemer-ingles dentro de una misma locucion.
- Control de emocion en la voz generada.
- Procesamiento de texto largo para sintesis de locuciones extensas.
- Generacion de audio a partir de texto mediante la libreria voxcpm.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes (no aplica a un modelo TTS).
- No se documenta soporte de vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion de contenido largo en jemer: el modelo soporta texto largo, lo que permite sintetizar capitulos completos sin fragmentar excesivamente el texto, manteniendo coherencia prosodica.
- Localizacion de contenido audiovisual al jemer: doblaje de videos educativos o institucionales mediante clonacion de voz para preservar la identidad del locutor original.
- Asistentes de voz para aplicaciones en Camboya: integracion en interfaces conversacionales que requieran respuestas habladas en jemer con mezcla natural de terminos en ingles (code-mixing frecuente en el pais).
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en entornos donde el jemer es el idioma principal.
- Generacion de voces para videojuegos y animacion: creacion de dialogos con control de emocion y multiples voces clonadas.
- Prototipado de agentes conversacionales multilingues: combinacion de jemer e ingles en un mismo flujo de atencion al cliente para usuarios bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~802 M de parametros, en precision FP16 el peso del modelo ronda los 1,6 GB, y en FP32 unos 3,2 GB, a lo que hay que sumar el overhead de inferencia TTS (vocoder, buffers de audio).
- GPU recomendadas: no disponible; por tamano, el modelo deberia caber en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de ~802 M de parametros, aunque no hay confirmacion oficial en la informacion proporcionada.
- Opciones de despliegue: libreria voxcpm (segun metadatos); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| VoxPocket-v6 | ~802 M | km, en | Apache 2.0 | Gated | Finetune de VoxCPM1.5; clonacion, emocion, code-mixing |
| VoxCPM1.5 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base de openbmb |
| Otros TTS open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Idiomas limitados a jemer e ingles; no se documenta soporte para otros idiomas.
- No se dispone de informacion sobre sesgos, calidad de la clonacion de voz ni robustez ante entradas adversas.
- Riesgo de alucinacion o artefactos de audio no documentado; en modelos TTS puede manifestarse como prosodia incorrecta o pronunciacion defectuosa.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion de identidad); se recomienda verificar consentimiento y cumplimiento normativo antes de desplegar en produccion.
- No hay datos publicados de benchmarks que permitan validar el rendimiento frente a alternativas.
- Aunque la licencia Apache 2.0 permite uso comercial, el acceso gated y la dependencia del modelo base VoxCPM1.5 pueden implicar condiciones adicionales no detalladas en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/VoxPocket-v6
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
