# 1bit-MONSTER/granite-4.1-30b-GGUF

## Resumen

`1bit-MONSTER/granite-4.1-30b-GGUF` es un repositorio de cuantización GGUF Q4_K_M del modelo `granite-4.1-30b` de IBM, publicado por el usuario 1bit-MONSTER. No se trata de un modelo propio ni de una cuantización nueva: la model card indica explícitamente que los bytes de `ibm-granite/granite-4.1-30b-GGUF` se re-hostean sin modificar en la revisión `26a44ffe9923eea39af3ad811b56c9b0071e4347`. El valor del repositorio está en las mediciones de rendimiento que aporta para el motor 1bit sobre AMD Strix Halo y en su integración con el flujo de despliegue de ese ecosistema.

El modelo subyacente es un transformer denso de aproximadamente 28.865.728.512 parámetros según los metadatos del Hub, publicado bajo licencia Apache 2.0 y etiquetado como conversacional. El repositorio ocupa 17,5 GB y acumula 725 descargas en el momento de la consulta, con la última actualización el 28 de diciembre de 2026.

Su relevancia práctica es doble: permite ejecutar un modelo de 30B en hardware de consumo o semi-profesional (Strix Halo) mediante llama.cpp, y advierte con transparencia de una pérdida de calidad medible en 4 bits (87,4 % de coincidencia top-1 frente a BF16, KLD medio de 0,1424), por debajo del umbral del 95 % que el propio autor considera aceptable para una cuantización anunciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-4.1-30b`); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 28.865.728.512 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido: `granite-4.1-30b-Q4_K_M.gguf`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base más allá de su identificación como `granite-4.1-30b` de IBM. No hay datos sobre número de capas, dimensión de atención, tipo de atención, datos de entrenamiento, número de tokens procesados, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas.

Lo que sí está documentado es el proceso de cuantización: se trata de un GGUF Q4_K_M generado por IBM y re-hostado sin conversión adicional por 1bit-MONSTER. El autor reporta una evaluación de fidelidad frente al BF16 del modelo base usando 16 particiones de 512 tokens de wikitext-2 en CPU (fecha 2026-11-29), con un resultado de 87,4 % de coincidencia top-1 y un KLD medio de 0,1424. El propio autor califica este resultado como por debajo de su estándar de calidad del 95 % y recomienda usar Q8_0 o superior si se prioriza la fidelidad.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp y mediante el motor 1bit (`1bit serve -m granite-4.1-30b-Q4_K_M.gguf --device hrx`).
- No hay información disponible sobre razonamiento avanzado, generación de código, matemáticas, visión, tool calling, uso de agentes, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Despliegue local en AMD Strix Halo (Ryzen AI MAX+ 395 con GPU Radeon 8060S): el repositorio incluye el comando exacto para ejecutar el modelo con el motor 1bit en la ruta HRX, lo que permite servir un modelo de 30B en un equipo de escritorio sin GPU dedicada de gran formato.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de fidelidad (top-1 y KLD frente a BF16) que permiten a un equipo decidir si Q4_K_M es suficiente para su caso o si conviene subir a Q8_0.
- Prototipado de asistentes conversacionales con llama.cpp: al ser un GGUF estándar, puede cargarse en cualquier runtime compatible con llama.cpp para pruebas de concepto de chat multi-turno.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` indica que el formato es utilizable en servidores de inferencia que aceptan GGUF.
- Benchmarking de hardware: las cifras medidas (pp512 a 264 tok/s y tg128 a 11,0 tok/s en Vulkan) sirven como referencia para calibrar expectativas de rendimiento en Strix Halo antes de adquirir o configurar hardware.
- Reproducibilidad de experimentos: al ser un re-host exacto de los bytes de IBM en una revisión concreta, permite fijar una versión inmutable para experimentos que requieran resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de fidelidad de cuantización y throughput:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,4 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,1424 | Mismo experimento |
| Umbral de calidad del autor | 95 % | El resultado queda por debajo |
| pp512 | 264 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| tg128 | 11,0 tok/s | Strix Halo, backend Vulkan, 2026-09 |

Nota: el autor indica que el backend Vulkan fue retirado del motor y que las cifras en la ruta HRX están pendientes de re-medición.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 17,5 GB (tamaño del repositorio), por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de contexto KV.
- Hardware de referencia medido: AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2) ejecutando el motor 1bit en Linux.
- GPU consumer: no hay datos sobre compatibilidad con RTX 4090 u otras GPU consumer; un modelo de 30B en Q4_K_M de 17,5 GB no cabe en GPU de 16 GB sin offloading.
- Opciones de despliegue: llama.cpp (formato GGUF estándar) y el motor 1bit (`1bit serve --device hrx`). No hay información sobre vLLM, Ollama o TGI en la documentación proporcionada.
- Latencia y throughput: 264 tok/s en prefill (pp512) y 11,0 tok/s en generación (tg128) en Strix Halo con Vulkan; cifras HRX pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/granite-4.1-30b-GGUF (Q4_K_M) | ~28,9B | No disponible | GGUF | Apache 2.0 | Re-host de IBM; fidelidad top-1 87,4 % vs BF16 |
| ibm-granite/granite-4.1-30b-GGUF | ~28,9B | No disponible | GGUF (varias cuantizaciones, incluida Q4_K_M y presumiblemente Q8_0) | Apache 2.0 | Fuente original de los bytes; el autor recomienda Q8_0 o superior para calidad |
| ibm-granite/granite-4.1-30b (BF16) | ~28,9B | No disponible | Safetensors (según referencia a BF16 en la model card) | Apache 2.0 | Referencia de fidelidad frente a la que se mide la cuantización |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: 87,4 % de coincidencia top-1 y KLD de 0,1424 frente al BF16, por debajo del umbral del 95 % que el autor exige a una cuantización anunciada. Para uso sensible a calidad, usar Q8_0 o superior del repositorio de IBM.
- El repositorio no es un modelo propio ni una cuantización nueva; es un espejo de bytes de IBM. Cualquier actualización del modelo base no se refleja automáticamente.
- Las mediciones de rendimiento se realizaron con un backend Vulkan ya retirado del motor; las cifras HRX están pendientes de re-medición, por lo que los números actuales pueden no ser representativos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados, longitud de contexto ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la model card del modelo base de IBM por si impone condiciones adicionales no reflejadas en este repositorio.
- El modelo está etiquetado como conversacional y su uso previsto es chat; no hay evidencia de capacidades de tool calling, agentes o visión en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/granite-4.1-30b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- GGUF original de IBM: https://huggingface.co/ibm-granite/granite-4.1-30b-GGUF
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
