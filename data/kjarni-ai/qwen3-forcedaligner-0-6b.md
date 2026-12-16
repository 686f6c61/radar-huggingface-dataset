# kjarni-ai/Qwen3-ForcedAligner-0.6B

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineamiento forzado (forced alignment) desarrollado originalmente por el equipo Qwen y redistribuido sin modificaciones por kjarni-ai bajo el identificador `kjarni-ai/Qwen3-ForcedAligner-0.6B`. Su funcion es recibir un audio junto con su transcripcion y devolver las marcas temporales de inicio y fin de cada palabra, con una resolucion de 80 ms. Se trata de un modelo de clasificacion de tokens (`token-classification`) construido sobre la arquitectura Qwen3, con aproximadamente 917 millones de parametros totales segun los metadatos del Hub.

El modelo resuelve un problema concreto en pipelines de reconocimiento automatico del habla: los transcriptores ASR generan texto pero no siempre proporcionan timestamps por palabra, algo imprescindible para subtitulado, diarizacion, edicion de audio y sincronizacion de transcripciones. Qwen3-ForcedAligner se integra en Kjarni como componente auxiliar de Qwen3-ASR: se carga bajo demanda cuando el transcriptor solicita marcas temporales por palabra o identificacion de hablantes, se ejecuta en CPU y se descarga en el primer uso (unos 1,8 GB).

Su relevancia actual radica en que ofrece alineamiento forzado multilingue (11 idiomas, incluido espanol) con un modelo compacto de 0,6B que puede correr en local sin GPU dedicada, bajo licencia Apache 2.0 y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, base Qwen3-ForcedAligner-0.6B) |
| Parametros totales | 917.728.896 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ForcedAligner-0.6B-hf de Qwen, una variante de 0,6B de la familia Qwen3 adaptada a la tarea de alineamiento forzado y clasificacion de tokens. La model card de kjarni-ai no detalla la arquitectura interna ni los datos de entrenamiento; se limita a indicar que es una redistribucion sin cambios del modelo original de Qwen y que su pipeline es `token-classification`.

La innovacion practica del modelo es su resolucion temporal de 80 ms por paso, lo que permite generar marcas de inicio y fin por palabra a partir de audio y transcripcion. Segun la model card, los tiempos producidos por Kjarni coinciden con los del aligner de transformers en los clips de prueba. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Alineamiento forzado de audio con transcripcion: devuelve inicio y fin de cada palabra con pasos de 80 ms.
- Generacion de marcas temporales por palabra (`word-timestamps`).
- Clasificacion de tokens aplicada a la tarea de alineamiento.
- Soporte multilingue en 11 idiomas: chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol.
- Ejecucion offline y en CPU dentro del ecosistema Kjarni.
- Integracion con Qwen3-ASR para anadir timestamps y soporte de hablantes a transcripciones.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, tool calling ni agentes; el modelo esta especializado en alineamiento.

## Casos de uso

- Subtitulado automatico: a partir de un audio y su transcripcion, el modelo genera marcas de inicio y fin por palabra con pasos de 80 ms, suficientes para construir subtitulos sincronizados o karaoke sin necesidad de un segundo modelo ASR.
- Diarizacion y etiquetado de hablantes en transcripciones: integrado en Kjarni junto a Qwen3-ASR, permite asociar segmentos temporales a hablantes cuando el transcriptor solicita esa informacion.
- Edicion de audio basada en texto: con los timestamps por palabra se pueden cortar, reordenar o silenciar fragmentos concretos de una grabacion seleccionando palabras en la transcripcion.
- Analisis de llamadas y reuniones: alinear la transcripcion con el audio permite medir tiempos de intervencion, pausas y latencia de respuesta por participante en entornos de atencion al cliente.
- Busqueda y recuperacion sobre audio: indexar palabras con sus marcas temporales facilita saltar al instante exacto de una grabacion donde se pronuncia un termino, util en archivos de podcast o formacion.
- Verificacion de calidad de ASR: comparar los timestamps del aligner con los del transcriptor ayuda a detectar desalineaciones, palabras omitidas o errores de segmentacion en pipelines de produccion.
- Procesamiento local y offline: al ejecutarse en CPU dentro de Kjarni y descargarse bajo demanda (unos 1,8 GB), es adecuado para entornos sin GPU o con requisitos de privacidad donde el audio no puede salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento de la model card es cualitativa: los tiempos de Kjarni coinciden con los del aligner de transformers en sus clips de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 917.728.896 parametros, en precision completa (fp32) rondaria los 3,7 GB y en fp16/bf16 unos 1,8 GB. La model card indica que el modelo corre en CPU dentro de Kjarni.
- GPU recomendadas: no disponibles; el caso de uso documentado es ejecucion en CPU.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con al menos 4 GB de VRAM en fp16, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: libreria Kjarni (integracion con Qwen3-ASR); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.
- Tamano de descarga: aproximadamente 1,8 GB en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Qwen3-ForcedAligner-0.6B | 917.728.896 | no disponible | Alineamiento forzado / timestamps por palabra | Apache 2.0 | Hugging Face (redistribucion de Qwen) |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | 0,6B (familia) | no disponible | Alineamiento forzado / timestamps por palabra | Apache 2.0 | Hugging Face (modelo original) |
| Alineadores clasicos tipo Montreal Forced Aligner | no disponible | no aplica | Alineamiento forzado | no disponible | Herramienta externa, no modelo en HF |

La alternativa mas directa es el modelo original de Qwen, del que esta ficha es una copia sin cambios; la diferencia practica es el empaquetado para Kjarni. No se dispone de datos de benchmarks para comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en alineamiento forzado: no genera texto ni responde preguntas.
- Requiere disponer de la transcripcion correcta del audio; errores u omisiones en el texto degradaran el alineamiento.
- La resolucion temporal es de 80 ms, suficiente para subtitulado pero no para aplicaciones que exijan precision de milisegundos.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser una redistribucion de un modelo Qwen3 hereda las caracteristicas del modelo base.
- La model card no detalla la longitud de contexto soportada ni los tipos de cuantizacion disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La integracion documentada es con Kjarni 0.9.3 o superior; fuera de ese ecosistema no se describen ejemplos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Kjarni: https://kjarni.ai
