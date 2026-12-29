# 1bit-MONSTER/Qwen2.5-Coder-14B-Instruct-GGUF

## Resumen

Repositorio GGUF de Qwen2.5-Coder-14B-Instruct, un modelo de lenguaje especializado en programacion desarrollado por Qwen (Alibaba). El propietario de este repositorio, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: se limita a re-alojar el fichero Q4_K_M publicado por Qwen y a anadir mediciones propias de rendimiento para su motor de inferencia (1bit engine) sobre AMD Strix Halo.

El modelo base tiene 14.770.033.664 parametros (unos 14,8 mil millones) y una ventana de contexto de 32.768 tokens segun la documentacion de Qwen, aunque los metadatos de este repositorio no la recogen de forma explicita. Su relevancia practica radica en que permite ejecutar un modelo de codigo de ~14B en hardware de consumo mediante cuantizacion GGUF Q4_K_M (unos 9,0 GB de repo), con soporte para inferencia conversacional y despliegue en endpoints compatibles.

El autor advierte explicitamente de que esta cuantizacion queda por debajo de su umbral de calidad interno: mide un 94,7 % de coincidencia en top-1 y una divergencia KL media de 0,0129 frente al fichero FP16 de referencia de Qwen, cuando su criterio exige un 95 %. Para usos que prioricen fidelidad recomienda un GGUF Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-14B-Instruct; detalles finos de capas y cabezas no disponibles en la informacion proporcionada) |
| Parametros totales | 14.770.033.664 (aprox. 14,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en los metadatos del repositorio; la documentacion de Qwen2.5-Coder indica 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | no disponible en los metadatos; el modelo base de Qwen2.5-Coder es multilingue (mas de 10 lenguajes de programacion y varios idiomas naturales) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de un re-alojamiento del fichero GGUF Q4_K_M de Qwen/Qwen2.5-Coder-14B-Instruct, referenciado en la model card con la revision `d0a692ef765eefbf2fabb130b3cb2e8917e3d225`. Los bytes son los publicados por Qwen: el autor declara no haber cuantizado, convertido ni reescrito la ficha original. La arquitectura subyacente es la de Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso con normalizacion RMSNorm, atencion con RoPE y GQA (segun la documentacion general de la familia Qwen2.5), orientado a generacion y comprension de codigo.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT o RLHF/DPO). La model card de este repositorio se centra unicamente en la medicion de degradacion de la cuantizacion y en los resultados de inferencia del motor 1bit.

## Capacidades

- Generacion y completado de codigo en multiples lenguajes de programacion (heredado de Qwen2.5-Coder).
- Razonamiento sobre codigo: explicacion, depuracion, refactorizacion y generacion de pruebas.
- Formato conversacional (tag `conversational`) apto para chat multi-turno.
- Compatibilidad con endpoints (`endpoints_compatible`), pensada para despliegue como servicio.
- Cuantizacion GGUF orientada a inferencia local en CPU/GPU mediante llama.cpp y motores compatibles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido para este repositorio concreto.

## Casos de uso

- Asistente de programacion local en estaciones de desarrollo: el fichero Q4_K_M ocupa unos 9,0 GB, por lo que cabe en GPUs de consumo con 12-16 GB de VRAM y permite autocompletado y chat sobre codigo sin enviar datos a la nube.
- Generacion de codigo en produccion con despliegue self-hosted: la marca `endpoints_compatible` facilita servir el modelo tras una API compatible con OpenAI mediante llama.cpp, vLLM o un contenedor equivalente.
- Revision y refactorizacion de codigo en pipelines internos: el modelo base esta especializado en codigo y puede analizar funciones completas dentro de una ventana de contexto de 32K tokens (segun la familia Qwen2.5).
- Generacion de pruebas unitarias y documentacion tecnica automatica: el modelo base produce explicaciones y tests a partir del codigo fuente con calidad razonable para tareas repetitivas.
- Inferencia en hardware de consumo con motor 1bit: el autor ha medido 499 tok/s de prefill (pp512) y 21,4 tok/s de generacion (tg128) en un Ryzen AI MAX+ 395 con GPU Radeon 8060S, lo que lo hace viable en portatiles y mini-PCs de gama alta.
- Evaluacion comparativa de cuantizaciones: la ficha incluye un protocolo reproducible de KLD sobre wikitext-2 (8 x 512, CPU) que permite a investigadores medir la fidelidad de Q4_K_M frente a FP16 antes de adoptar una cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de degradacion de la cuantizacion y rendimiento de inferencia del motor 1bit.

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a FP16 | 94,7 % | wikitext-2, 8 x 512, CPU, 2026-12-16 |
| KLD media frente a FP16 | 0,0129 | mismo protocolo |
| Prefill (pp512) | 499 tok/s | Strix Halo, Vulkan (backend eliminado) |
| Generacion (tg128) | 21,4 tok/s | Strix Halo, Vulkan (backend eliminado) |

El autor indica que las cifras de rendimiento se midieron con un backend Vulkan ya retirado del motor, y que las mediciones con la ruta HRX estan pendientes de repetirse.

## Requisitos de hardware

- VRAM estimada para inferencia Q4_K_M: en torno a 8-9 GB de pesos efectivos, con overhead adicional de contexto y KV cache (no disponible de forma explicita).
- Cabe en GPUs de consumo con 12 GB o mas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB.
- En hardware integrado, el autor lo ejecuta en un Ryzen AI MAX+ 395 (Radeon 8060S) con el motor 1bit.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para archivos sin cuantizar y equivalentes), y el 1bit engine con el comando `1bit serve -m qwen2.5-coder-14b-instruct-q4_k_m.gguf --device hrx`.
- Latencia y throughput conocidos: 499 tok/s de prefill y 21,4 tok/s de generacion en Strix Halo con el backend Vulkan retirado; los datos con HRX estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-Coder-14B-Instruct-GGUF (este repo) | 14,8B | no disponible en el repo (32K en el base) | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct-GGUF | 14,8B | 32K (segun Qwen) | Apache-2.0 | GGUF oficial en Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct (original) | 14,8B | 32K (segun Qwen) | Apache-2.0 | Safetensors en Hugging Face |
| Otros modelos de codigo de ~14B (p. ej. DeepSeek-Coder) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La diferencia frente al GGUF oficial de Qwen es que este repositorio anade pruebas de degradacion respecto a FP16 y mediciones en hardware Strix Halo, pero no modifica los pesos.

## Limitaciones y advertencias

- Calidad por debajo del umbral declarado por el propio autor: 94,7 % de coincidencia top-1 frente al 95 % que exige su barra interna; recomienda Q8_0 o mayor para usos que requieran fidelidad.
- La cuantizacion Q4_K_M introduce una divergencia KL media de 0,0129 frente a FP16 en wikitext-2, lo que puede acumularse en generaciones largas de codigo.
- Riesgo de alucinacion en APIs inexistentes o librerias poco frecuentes, comun a los modelos de codigo de esta talla.
- No se documentan en el repo los idiomas soportados ni las rutas de razonamiento; la evaluacion en idioma espanol o idiomas minoritarios no esta verificada en esta informacion.
- El repositorio no incluye datos oficiales de tool calling ni de agentes; no debe asumirse su disponibilidad sin comprobar el modelo base.
- Las metricas de rendimiento proceden de un backend Vulkan que el propio autor ha retirado del motor 1bit; las cifras con la ruta HRX todavia no se han publicado.
- La licencia Apache-2.0 no impone restricciones adicionales al uso comercial, pero la responsabilidad sobre la cuantizacion y su fidelidad recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-14B-Instruct-GGUF
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Motor 1bit en GitHub (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia para Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
