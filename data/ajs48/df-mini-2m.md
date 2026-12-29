# AJS48/DF-mini-2M

## Resumen

DF-mini-2M es un modelo de decisión muy pequeno (1,8 millones de parámetros) desarrollado por el usuario AJS48 y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es la clasificación de intenciones para comandos de voz y de texto en un PC: traduce una frase del usuario en una de 17 acciones discretas (abrir o cerrar aplicación, controlar reproducción de música, ajustar volumen, escribir texto, buscar en la web, capturar pantalla o ejecutar acciones de ratón y scroll).

La característica técnica más destacable es que opera directamente sobre bytes, sin archivo de vocabulario, lo que reduce la carga de preprocesado y permite procesar comandos con erratas. Según el autor, la inferencia tarda de media 4 ms, aunque la primera ejecución puede superar los 8 segundos por la inicialización.

El modelo se entrena desde cero con comandos en inglés generados sintéticamente, incluyendo variantes mal escritas. Es relevante ahora como ejemplo de un clasificador de intenciones ultraligero que puede ejecutarse en CPU o en hardware muy modesto para automatización de escritorio, sin depender de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión y clasificación de intenciones) |
| Parametros totales | 1.824.788 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (acompañado de config.json) |

## Arquitectura y entrenamiento

El autor describe DF-mini-2M como un modelo de decisión con 1,8 millones de parámetros que consume bytes directamente, por lo que no requiere vocabulario externo. El archivo model.safetensors contiene los pesos y config.json define la forma de la red; el código de la red no se distribuye en el repositorio.

El entrenamiento se realizó desde cero sobre comandos en inglés generados sintéticamente, incluyendo comandos con erratas. No se documentan el número de tokens, la composición exacta del dataset ni el uso de técnicas de alineación como RLHF o DPO. El conjunto de acciones objetivo es de 17 clases (none, open_app, close_app, play_music, pause, next_track, previous_track, volume_up, volume_down, mute, type_text, search_web, screenshot, click, double_click, right_click, scroll_up, scroll_down).

## Capacidades

- Clasificación de intenciones para comandos de voz y de texto en inglés mediante un conjunto cerrado de 17 acciones.
- Robustez frente a erratas en las expresiones del usuario, según el autor.
- Procesamiento directo sobre bytes sin tokenizador ni vocabulario externo.
- Extracción de la acción y de las palabras asociadas al comando (p. ej. nombre de aplicación o consulta de búsqueda).
- Inferencia de baja latencia: media de 4 ms, con hasta 8 segundos de arranque en el primer prompt.
- No se documentan capacidades de generación libre, razonamiento multi-paso, tool calling ni visión.

## Casos de uso

- Control por voz de escritorio: el modelo clasifica la frase transcrita en una de las 17 acciones y el sistema ejecuta la orden (abrir o cerrar aplicaciones, ajustar volumen, capturar pantalla). Su tamaño de 1,8 M parámetros permite ejecutarlo en tiempo real junto al reconocedor de voz.
- Asistentes lightning para PCs sin GPU: la inferencia en 4 ms permite integrar el modelo en un daemon en CPU que escucha continuamente sin impacto en el rendimiento del sistema.
- Automatización de acciones de ratón y scroll: los comandos typed o de voz se convierten en click, double_click, right_click, scroll_up o scroll_down para controlar aplicaciones de escritorio o entornos remotos.
- Búsqueda web por voz: la acción search_web extrae las palabras clave del comando para lanzar una consulta al navegador, incluso con erratas en la transcripción.
- Dictado rápido basado en type_text: el modelo determina cuándo hay que escribir texto y qué palabras escribir, útil como capa de intención en herramientas de accesibilidad.
- Control media centralizado: reproducción, pausa, pista siguiente o anterior y silencio se gestionan a partir de comandos de voz cortos con latencia mínima.
- Clasificador de intención de bajo coste en prototipos: puede servir como baseline para investigar clasificación de comandos por bytes sin vocabulario y comparar contra modelos más grandes.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son sobre comandos de test generados con nombres no vistos en entrenamiento, evaluando acción y palabras correctas simultáneamente:

| Prueba | Resultado |
|---|---|
| Comandos correctamente escritos (acción y palabras correctas) | 99,9% |
| Comandos con erratas (acción y palabras correctas) | 99,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,8 M parámetros, por lo que con safetensors en precisión estándar el peso ronda unos pocos megabytes (inferior a 0,01 GB en fp32); cabe en memoria de CPU sin problema.
- GPU recomendadas: no se especifica ninguna; para inferencia a 4 ms es suficiente una CPU, y cualquier GPU consumer (RTX 3060, RTX 4090) sería sobredimensionada.
- Cabe en cualquier GPU consumer, incluida una integrada, y puede ejecutarse directamente en CPU.
- Opciones de despliegue: no se documentan adaptadores concretos. Al distribuir pesos safetensors y config.json sin código de red, se requiere implementar la arquitectura en el framework de destino.
- Latencia y throughput: el autor indica una media de 4 ms por inferencia, con coste inicial de hasta 8 segundos por arranque; no se detalla el throughput ni el hardware empleado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificación de intenciones para comandos de escritorio con aproximadamente 2 M de parámetros). Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- El modelo solo está entrenado para inglés y no se informa de soporte multilingüe.
- El conjunto de acciones es cerrado a 17 clases; comandos fuera de ese catálogo se resolverán probablemente como `none` o con una acción errónea.
- Al estar entrenado con comandos generados sintéticamente, el rendimiento fuera de esa distribución (acentos, ruido de transcripción, jerga) no está documentado.
- No se incluye el código de la red; solo se publican model.safetensors y config.json, lo que complica la ejecución automática con librerías estándar.
- El primer prompt puede tardar hasta 8 segundos, lo que puede ser relevante en aplicaciones interactivas si el modelo se carga de forma perezosa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta algoritmo, datos ni responsables de sesgo; no hay evaluación de sesgos.
- Al tratarse de un modelo de decisión con extracción de palabras, existe riesgo de interpretar incorrectamente comandos ambiguos, especialmente con nombres de aplicación desconocidos.
- El repositorio se creó el 2026-12-29 y tiene 0 descargas y 1 like, por lo que no hay validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AJS48/DF-mini-2M
