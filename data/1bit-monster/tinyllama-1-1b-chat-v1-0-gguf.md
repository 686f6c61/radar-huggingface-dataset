# 1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF

## Resumen

Repositorio GGUF de TinyLlama-1.1B-Chat-v1.0, un modelo conversacional de 1.100.048.384 parametros desarrollado originalmente por el proyecto TinyLlama a partir de la arquitectura Llama. El usuario 1bit-MONSTER lo publica como espejo del fichero Q4_K_M cuantizado por TheBloke, sin reconvertir ni recuantizar los bytes originales, y anade mediciones de rendimiento sobre AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) con su motor llama.cpp.

Su relevancia es practica: ofrece un GGUF compacto (repo de 0,7 GB) para ejecutar un chat de 1,1B parametros en GPU integradas y hardware de gama baja, con cifras de decode medidas (275 ± 0,2 tok/s en tg128). La propia model card advierte de que la calidad del Q4_K_M queda por debajo del umbral interno del publicador (90,4 % de mismo top-1 y KLD medio de 0,0402 frente al BF16, medido sobre 16 × 512 de wikitext-2), y recomienda Q8_0 o superior si prima la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), segun el modelo base TinyLlama-1.1B-Chat-v1.0 |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (fichero `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | TinyLlama/TinyLlama-1.1B-Chat-v1.0 |
| Tamano del repo | 0,7 GB |
| Descargas / likes | 396 / 1 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El repositorio no incluye informacion sobre el entrenamiento original: solo identifica el modelo base como TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer de 1.100.048.384 parametros de la familia Llama, y describe el fichero como una cuantizacion Q4_K_M producida por TheBloke y rehospedada sin modificaciones. No consta en la informacion proporcionada nada sobre datos de entrenamiento, composicion del dataset, alineamiento (RLHF/DPO) ni innovaciones tecnicas del modelo original.

La contribucion tecnica del repositorio es la medicion del fichero cuantizado: se compara contra el BF16 del modelo base con 16 ventanas de 512 tokens de wikitext-2 en CPU (2026-11-29), obteniendo 90,4 % de mismo top-1 y un KLD medio de 0,0402, y se registran cifras de `llama-bench` sobre Strix Halo (`-p 512 -n 128 -r 3`, build `5776842df`, `--device HRX0 -ngl 99`): pp512 de 10.029 ± 193 tok/s y tg128 de 275 ± 0,2 tok/s. Una ejecucion anterior con backend Vulkan, ya eliminado, dio pp512 de 8.252 tok/s y tg128 de 250 tok/s.

## Capacidades

- Generacion de texto conversacional en formato chat (modelo base -Chat).
- Razonamiento y respuesta a preguntas basicas, segun el modelo base de 1,1B parametros.
- Ejecucion en un solo fichero GGUF mediante `llama.cpp` y el motor 1bit.
- Integracion con endpoints compatibles (tag `endpoints_compatible` en el Hub).
- Idiomas: no disponible en la informacion proporcionada.
- Tool calling, agentes multi-paso, vision o audio: no disponible; la informacion no documenta capacidades adicionales.

## Casos de uso

- Chat local en equipos compactos con GPU integrada: el Q4_K_M (0,7 GB de repo) permite servir un asistente conversacional en AMD Strix Halo con 275 tok/s de decodificacion medidos, util para pruebas de producto en portatiles.
- Prototipado rapido de interfaces conversacionales: un modelo de 1,1B parametros arranca en segundos con `1bit serve -m tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf --device hrx` y sirve para validar prompts y flujos antes de escalar a modelos mayores.
- Evaluacion de cuantizaciones en pipelines de CI: los datos de same top-1 y KLD frente a BF16 permiten fijar umbrales de calidad automaticos al publicar ficheros GGUF derivados.
- Generacion de texto sometida a restricciones de memoria: con menos de 1 GB en disco, cabe en entornos sin GPU dedicada y puede empaquetarse en contenedores ligeros.
- Comparativa de motores de inferencia: las cifras pp512/tg128 publicadas (incluida la anterior con Vulkan) sirven de referencia para medir regresiones de rendimiento en `llama.cpp` sobre Strix Halo.
- Docencia y laboratorios de LLM: un modelo Apache 2.0 de 1,1B con GGUF listo para ejecutar permite ilustrar cuantizacion, tokens por segundo y degradacion de calidad sin infraestructura externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de fidelidad de cuantizacion y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Same top-1 vs BF16 | 90,4 % | 16 × 512 tokens, wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0402 | Mismas condiciones |
| pp512 | 10.029 ± 193 tok/s | Strix Halo, llama.cpp build 5776842df, HRX0, ngl 99 |
| tg128 | 275 ± 0,2 tok/s | Mismas condiciones |
| pp512 (backend Vulkan, retirado) | 8.252 tok/s | 2026-09 |
| tg128 (backend Vulkan, retirado) | 250 tok/s | 2026-09 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el fichero Q4_K_M ocupa una fraccion del repo de 0,7 GB.
- GPU recomendadas: la model card solo documenta ejecucion en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) y XDNA 2 NPU, via HRX0; no se citan NVIDIA ni otras GPU.
- Consumer GPU: por tamano, es ejecutable en GPU integradas y de gama baja, aunque la informacion solo aporta mediciones de Strix Halo.
- Opciones de despliegue: llama.cpp (ruta GGUF del motor 1bit), `1bit serve --device hrx`, y endpoints compatibles segun el tag del Hub. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: 10.029 ± 193 tok/s de prefill (pp512) y 275 ± 0,2 tok/s de generacion (tg128) en Strix Halo; sin datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF (Q4_K_M) | 1,1B | no disponible | same top-1 90,4 %, KLD 0,0402 vs BF16; pp512 10.029 tok/s, tg128 275 tok/s | Apache 2.0 | Hugging Face (396 descargas) |
| TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF | 1,1B | no disponible | no disponible (origen de los mismos bytes) | Apache 2.0 | Hugging Face |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 (BF16) | 1,1B | no disponible | referencia BF16 de la comparacion de cuantizacion | Apache 2.0 | Hugging Face |

No hay mas modelos comparables documentados en la informacion proporcionada; el repositorio es un espejo del GGUF de TheBloke, por lo que a efectos practicos equivale a el salvo por las mediciones anadidas.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del publicador: 90,4 % de same top-1 frente a un umbral declarado del 95 %; la propia model card recomienda Q8_0 o superior para uso donde importe la calidad.
- Sesgos: no disponible; la informacion no detalla sesgos del modelo base.
- Alucinacion: no disponible como dato medido, aunque el tamano de 1,1B y un KLD de 0,0402 frente a BF16 implican riesgo de degradacion adicional en el fichero Q4_K_M.
- Contexto e idiomas: no disponibles; la ventana de contexto y los idiomas soportados no se documentan en la informacion proporcionada.
- Licencia: Apache 2.0 heredada del modelo base, sin restricciones comerciales declaradas en la model card.
- Caveat de produccion: los datos de rendimiento provienen de una unica ventana en una maquina compartida, por lo que no garantizan throughput sostenido bajo carga concurrente.
- El backend Vulkan del motor 1bit fue retirado; solo la ruta HRX/llama.cpp es la vigente segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Cuantizacion original: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF
- Revision citada de TheBloke: 52e7645ba7c309695bec7ac98f4f005b139cf465
- Motor 1bit (codigo fuente, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia para Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales con CSV: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
