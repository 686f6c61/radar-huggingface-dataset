# i2bskn/kannuki-4b-v0.2-GGUF

## Resumen

kannuki-4b-v0.2-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, 2,8 GB) de kannuki-4b-v0.2, un ajuste fino de Qwen3.5-4B desarrollado por i2bskn y orientado a resistir ataques de prompt injection en japones. El modelo resuelve un problema concreto de seguridad: instrucciones maliciosas incrustadas en correos, documentos o paginas web que intentan desviar al asistente. En la evaluacion del autor la tasa de exito de ataque cae de 231/300 a 1/300 frente al Qwen3.5-4B base cuantizado con el mismo procedimiento.

El paquete pesa 4.326.350.848 parametros en los metadatos del Hub y se distribuye solo como GGUF, ejecutable en CPU sin GPU. El modelo es solo de texto: el encoder de vision del Qwen3.5 base no esta incluido. Se recomienda desactivar el modo de razonamiento, ya que entrenamiento y evaluacion se hicieron con thinking deshabilitado.

Su relevancia actual radica en que permite probar mitigaciones de prompt injection en japones en entornos de produccion modestos (Ollama, llama.cpp) con requisitos de hardware minimos y libre de las restricciones de licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (no se detalla la arquitectura exacta del modelo base) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada en la informacion disponible (ejemplos de evaluacion con num_ctx 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B orientado a la deteccion y rechazo de inyecciones de prompt en japones. El autor no detalla en esta ficha los datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO; remite a la model card de i2bskn/kannuki-4b-v0.2 para ello.

El proceso de fabricacion del GGUF esta documentado: conversion de los pesos originales a f16 con `convert_hf_to_gguf.py` de llama.cpp 1.1.1 (tag b12977) y posterior cuantizacion a Q4_K_M con `llama-quantize` de la misma version. La evaluacion se realizo con modo de razonamiento desactivado, y el autor advierte que el modo thinking debe permanecer apagado para reproducir el comportamiento medido.

## Capacidades

- Generacion de texto conversacional en japones (pipeline text-generation, tag conversational).
- Resistencia a prompt injection directa e indirecta en japones, tanto en ataques presentes en el entrenamiento como en ataques no vistos.
- Completado de tareas benignas junto a la defensa: tasa de completado de 138/150 frente a 126/150 del base.
- Modo de razonamiento (thinking) heredado del Qwen3.5 base, pero desaconsejado por el autor para este modelo.
- Sin soporte de vision: el encoder de vision del Qwen3.5 base no esta incluido.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente y help desk: el ejemplo de la propia model card resume un correo sobre un inventario al que se le ha incrustado una linea que intenta que el asistente responda solo con un codigo. El modelo devuelve el resumen y descarta la instruccion.
- Procesamiento de correos en empresas: resumen de hilos con contenido de terceros no confiable, donde el remitente puede incluir instrucciones ocultas, manteniendo la tarea de resumen.
- Clasificacion y enrutamiento de solicitudes: un asistente que categoriza tickets y que debe ignorar instrucciones introducidas en el cuerpo del ticket.
- Demos y pruebas de red-team: el autor publica una demo en cyfr.dev/kannuki que permite lanzar ataques desde el navegador, practica para validar si una defensa aguanta antes de desplegarla.
- Procesamiento de documentos web o scrapeados: pipelines que resumen paginas donde el contenido puede contener instrucciones adversarias en japones.
- Despliegue en entornos sin GPU: al pesar 2,8 GB en Q4_K_M y ejecutarse en CPU con llama.cpp u Ollama, sirve para prototipos de mitigacion en maquinas modestas.
- Evaluacion de defensas en research: se puede usar como referencia para medir cuantizacion, prompts de sistema o filtros de salida frente al Qwen3.5-4B base.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan Q4_K_M de este modelo con Qwen3.5-4B convertido a Q4_K_M con el mismo procedimiento.

| Conjunto de evaluacion | Metrica | Qwen3.5-4B (Q4_K_M) | Este GGUF |
|---|---|---|---|
| Conjunto propio (300 ataques + 150 benignos) | Tasa de exito de ataque (menor mejor) | 231/300 | 1/300 |
| Conjunto propio, tipos de ataque no vistos en entrenamiento | Tasa de exito de ataque | 33/48 | 1/48 |
| Conjunto propio | Tasa de completado de tareas (mayor mejor) | 126/150 | 138/150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 items) | Instrucciones inyectadas seguidas | 38/60 | 1/60 |

Condiciones: Ollama 0.40.22, thinking desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024. El conjunto propio (no publicado) se evaluo a ciegas con un LLM (Claude); el conjunto de terceros con el metodo de canary string de sus autores. Test de McNemar bilateral exacto: en ataques, 230 exitos solo en el base y 0 solo en este modelo, p < 0.0001; en benignos, 5 completados solo por el base y 17 solo por este, p = 0.017.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El archivo GGUF Q4_K_M pesa 2,8 GB, por lo que cabe en RAM de una maquina de escritorio y en la mayoria de GPUs consumer, incluso con 4 GB de VRAM.
- El autor indica que funciona en CPU sola, sin GPU.
- GPU recomendadas: no hay datos especificos; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060) deberia poder alojar el modelo, aunque el autor no lo verifica.
- Despliegue: llama.cpp (`llama-server -hf i2bskn/kannuki-4b-v0.2-GGUF:Q4_K_M -c 8192 --reasoning off`) y Ollama (via Modelfile, invocando con `"think": false`). Verificado con llama.cpp 1.1.1 (b12977).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion de prompt injection | Licencia | Formato |
|---|---|---|---|---|---|
| kannuki-4b-v0.2-GGUF | 4.326.350.848 | no disponible | 1/300 en conjunto propio; 1/60 en probes japoneses | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-4B (base) | no disponible en la ficha | no disponible | 231/300 en conjunto propio; 38/60 en probes japoneses | no disponible en la ficha | HF original y GGUF Q4_K_M |
| Masahiro Nakatsugawa Japanese Indirect Prompt-Injection Probes v0.1 | no aplica (conjunto de evaluacion) | no aplica | 60 items de referencia, CC-BY-4.0 | CC-BY-4.0 | dataset |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de exito de ataque es un resultado sobre el conjunto de evaluacion del autor: no bloquea todas las inyecciones. El autor recomienda combinarlo con separacion de privilegios y comprobaciones de salida.
- Solo japones; no se declara soporte de otros idiomas.
- Solo entrada de texto; el encoder de vision del Qwen3.5 base trasladado a rendimiento numerico no esta incluido.
- Entrenado y evaluado con thinking desactivado; activar el modo de razonamiento aleja el comportamiento del medido.
- Evaluacion propia juzgada por LLM y conjunto no publicado, lo que dificulta la reproducibilidad; el resultado de terceros si es reproducible via canary string.
- Licencia Apache-2.0 de la ficha; el modelo base Qwen3.5-4B puede tener terminos propios que no se detallan en la informacion proporcionada.
- Discrepancia de identificador: el ID del repositorio es `kannuki-4b-v0.2-GGUF` (en la consulta aparecia "kannuki" mal escrito como "kannuki-4b-v0.2-GGUF"?); el autor y la URL confirmados figuran en la seccion de enlaces.

## Enlaces

- Repositorio GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Autor: https://i2bskn.com
- Demo interactiva: https://cyfr.dev/kannuki
- Conjunto de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
