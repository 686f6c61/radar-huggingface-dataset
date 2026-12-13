# Harsha001/Ergo-pruned-StrixSpark-v1

## Resumen

Ergo-pruned-StrixSpark-v1 es una poda del modelo Ergo de Amazon, un transformer de mezcla de expertos (MoE) con 1,1 billones de parametros totales, realizada por el usuario independiente Harsha001. El objetivo concreto es reducir el modelo desde los 626 GB del checkpoint original en MXFP4 hasta unos 106 GB, de modo que quepa en una sola maquina con 128 GB de memoria unificada, como un AMD Strix Halo o un DGX Spark. Para lograrlo se conservan 100 de los 256 expertos enrutados de cada capa MoE y se cuantizan a aproximadamente 1,56 bits por peso.

La poda no es generica: los expertos se seleccionaron unicamente con datos de codigo, tool calling y agentes, por lo que el modelo conserva buena parte de su comportamiento en esas tareas pero pierde de forma severa el conocimiento general. El propio autor lo advierte: la perplejidad en texto de Wikipedia pasa de 2,06 en el modelo completo a unos 16 en esta version, y las pruebas de hechos simples fallan de forma clara.

Se trata de una version de prueba temprana (V1) publicada para que la comunidad la evalue en hardware de 128 GB y reporte resultados, que alimentaran una futura V2. No es una release oficial de Amazon ni ha recibido fine-tuning ni entrenamiento de seguridad tras la poda. La licencia es la Amazon Ergo Open-Weights License, con su correspondiente politica de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con experto compartido; poda de expertos enrutados |
| Parametros totales | 445.843.999.188 (segun safetensors del modelo base); el modelo original completo tiene 1,1 billones |
| Parametros activos | no disponible (enrutamiento top-8 sobre los expertos conservados) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | IQ1_S (unos 1,56 bits por peso) para expertos; Q8_0 para atencion y experto compartido; Q6_K para embeddings y salida; variante ROCmIQ1_S para AMD |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (con politica de uso aceptable) |
| Formato de pesos | GGUF (tres partes por variante) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 1,1 billones de parametros con enrutamiento top-8 y experto compartido. Esta version mantiene intactas la atencion, el experto compartido y el tokenizer, y modifica solo las capas MoE: de los 256 expertos enrutados por capa se conservan 100, elegidos por su contribucion acumulada (llamadas ponderadas por el tamano de salida de la compuerta) sobre datos de codigo, tool calling y agentes. El autor indica que seleccionar por numero de llamadas en lugar de por contribucion ponderada era ligeramente peor (KL 0,136 frente a 0,130 antes de cuantizar).

El proceso de construccion fue: conversion del checkpoint MXFP4 a GGUF, recogida de estadisticas de expertos sobre datos de codigo y agentes, poda a 100 expertos por capa y cuantizacion con una matriz de importancia derivada de esos mismos datos. No hubo fine-tuning ni entrenamiento de seguridad posterior a la poda. La cuantizacion de expertos es muy agresiva (IQ1_S, aproximadamente 1,56 bits por peso), mas dura que otras podas de Ergo que conservan entre 168 y 192 expertos y requieren 200 GB o mas.

## Capacidades

- Generacion de codigo: es el caso de uso principal para el que se seleccionaron los expertos.
- Tool calling y function calling: los expertos conservados se eligieron con datos de llamadas a herramientas.
- Flujos agenticos y razonamiento multi-paso: soporta bucles de agente segun el diseno de la poda.
- Conversacion multi-turno: la atencion y el tokenizer originales se mantienen sin cambios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Conocimiento general y respuesta a hechos: muy degradados de forma deliberada; no es una capacidad fiable en esta version.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de codigo en local: el modelo esta disenado para escribir y completar codigo en una maquina de 128 GB de memoria unificada, sin depender de la nube, gracias a la seleccion de expertos orientada a codigo.
- Agente de tool calling en pipelines de CI/CD: puede invocar herramientas y encadenar pasos en flujos de automatizacion, ya que los expertos conservados se eligieron con datos de llamadas a herramientas.
- Automatizacion de tareas de desarrollo en Strix Halo o DGX Spark: cabe en un solo equipo con 128 GB, lo que permite desplegar un agente de codigo en hardware de escritorio o de borde.
- Prototipado de agentes multi-paso: util para experimentar con bucles de razonamiento y uso de herramientas en local antes de pasar a modelos mayores.
- Evaluacion de tecnicas de poda de MoE: sirve como banco de pruebas para estudiar el impacto de conservar 100 de 256 expertos y cuantizar a 1,56 bits.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp, los datos no salen de la maquina.
- No es adecuado para atencion al cliente general, respuesta a preguntas factuales ni tareas que dependan de conocimiento enciclopedico.

## Benchmarks y rendimiento

El autor publica metricas de calidad frente al modelo completo sin podar, sobre el mismo texto:

| Modelo | KL en codigo y tool use | Mismo token top (codigo y tool use) | Perplejidad en Wikipedia |
|---|---:|---:|---:|
| Modelo completo | 0 | 100% | 2,06 |
| Ergo-E100-IQ1_S_ROCMIQ | 0,203 | 89,6% | 17,6 |
| Ergo-E100-IQ1_S | 0,200 | 89,6% | 15,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas de divergencia respecto al modelo original, no puntuaciones absolutas de tareas.

## Requisitos de hardware

- Memoria: unos 106 GB de pesos, pensados para equipos con 128 GB de memoria unificada.
- AMD Strix Halo: requiere la rama `ergo` de ROCmFPX y elevar el limite de memoria GPU por encima de los 96 GB por defecto (por ejemplo, `amdgpu.gttsize` o `ttm.pages_limit` en Linux); de lo contrario el modelo no cabe.
- DGX Spark, NVIDIA, Apple u otros equipos con 128 GB de memoria unificada: usar el archivo IQ1_S estandar con llama.cpp con soporte de Ergo (integrado en upstream el 2 de diciembre de 2026).
- GPU discretas: no se documenta soporte ni VRAM recomendada para A100, H100 o RTX 4090; el modelo no cabe en GPUs de consumo convencionales por su tamano.
- Despliegue: llama.cpp (llama-server), con los tres archivos GGUF; se apunta al primero y carga los demas automaticamente. Ejemplo: `llama-server -m Ergo-E100-IQ1_S-00001-of-00003.gguf -c 16384 -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-pruned-StrixSpark-v1 | 445.844 M (base); 100 de 256 expertos por capa | no disponible | 106 GB | Amazon Ergo Open-Weights | Hugging Face (repo no oficial) |
| Ergo completo (Amazon-FMR/Ergo) | 1,1 billones | no disponible | 626 GB en MXFP4 | Amazon Ergo Open-Weights | Hugging Face (oficial) |
| Otras podas de Ergo (168-192 expertos) | no disponible | no disponible | 200 GB o mas | Amazon Ergo Open-Weights | Hugging Face |

La comparativa se limita a las variantes de Ergo mencionadas en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida severa de conocimiento general: la perplejidad en Wikipedia sube de 2,06 a cerca de 16 y las pruebas factuales fallan (el modelo respondio que las tres ciudades mas grandes de Alemania son Berlin, Hamburgo y Londres).
- Version de prueba temprana (V1): el propio autor advierte de que la calidad sera mala en algunos puntos y que se espera.
- Sin fine-tuning ni entrenamiento de seguridad tras la poda, lo que implica mayor riesgo de respuestas inapropiadas o daninas.
- Cuantizacion extrema (unos 1,56 bits por peso) que agrava la perdida de calidad frente a podas menos agresivas.
- No apta como asistente general ni para tareas dependientes de hechos; su uso previsto es codigo y agentes.
- Licencia Amazon Ergo Open-Weights con politica de uso aceptable: es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Repositorio no oficial: no es una release de Amazon y no cuenta con el respaldo del fabricante.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.
- En Strix Halo requiere ajustar limites de memoria del sistema; sin esa configuracion el modelo no carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1
- Modelo base Ergo de Amazon: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio ROCmFPX (rama `ergo`): https://github.com/HarshaVardhan3002/ROCmFPX
- Licencia del modelo: LICENSE.md incluido en el repositorio de Hugging Face
