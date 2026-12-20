# FastFlowLM/Flint-v1.1-NPU2

## Resumen

Flint-v1.1-NPU2 es una cuantización del modelo Flint 1.1 de Recursive, adaptada específicamente para ejecutarse en la NPU AMD Ryzen AI (XDNA 2) mediante el runtime FastFlowLM (`flm`). Se trata de un modelo de mezcla de expertos (MoE) de 39.800 millones de parámetros totales con aproximadamente 2.500 millones activos por token, diseñado para agentes de código: investiga repositorios, corrige errores, implementa funcionalidades y escribe pruebas, con razonamiento explícito y uso de herramientas en múltiples turnos.

La relevancia de esta ficha radica en que demuestra que un MoE de casi 40B puede ejecutarse íntegramente en hardware de consumo con NPU integrada (Ryzen AI MAX+ PRO 395, 128 GB de DRAM), sin GPU dedicada, manteniendo una fidelidad respecto al modelo BF16 original del 95,9 % en coincidencia top-1 y una divergencia KL media de 0,0202. Los archivos están en el formato propietario `q4nx` de FLM y no son cargables por otros runtimes.

El modelo base es `RecursiveSI/flint-v1.1` (revisión `db1fdc0f`), publicado bajo licencia Apache 2.0, y esta cuantización conserva la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 capas: 2 densas + 47 MoE con 256 expertos enrutados, top-6, más un experto compartido; 35 capas de atención de ventana deslizante de 513 tokens y 14 capas de atención completa sin codificación posicional; 32 cabezas de consulta / 4 de clave-valor con attention sinks por cabeza) |
| Parametros totales | 39,8B (modelo base) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 32.768 tokens por defecto; hasta 262.144 mediante `--ctx-len` |
| Tipos de cuantizacion | Q4_K (atención q/k/v/o, MLP densos, expertos compartidos y enrutados), Q8_0 (cabeza de salida), BF16 (embeddings de tokens, routers, normas), FP32 (attention sinks) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM; no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo base Flint 1.1 es un transformer de mezcla de expertos con 49 capas, de las cuales 2 son densas y 47 son MoE. Cada capa MoE dispone de 256 expertos enrutados con selección top-6 más un experto compartido. La atención combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atención completa sin codificación posicional, y emplea 32 cabezas de consulta frente a 4 de clave-valor, con attention sinks por cabeza. El vocabulario es de 150.144 tokens.

Esta variante NPU2 no es un reentrenamiento, sino una cuantización post-entrenamiento del modelo base en BF16. Se aplicó Q4_K con la matriz de importancia publicada por unsloth mediante `llama-quantize --imatrix` de llama.cpp; según la model card, la matriz de unsloth se eligió frente a la de bartowski por obtener una KL de 0,0178 frente a 0,0186 y una coincidencia top-1 del 96,1 % frente al 95,9 % en la compilación CPU de llama.cpp con la misma receta. La cabeza de salida se mantiene en Q8_0, los embeddings en BF16, los routers y normas en BF16 y los attention sinks en FP32. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo decide cuándo razonar mediante etiquetas think, devueltas como `reasoning_content` por `flm serve`; no existe un interruptor para activar o desactivar el razonamiento.
- Agentes de código: investiga repositorios, localiza y corrige errores, implementa funcionalidades y redacta pruebas.
- Uso de herramientas: llamadas a funciones con argumentos al estilo GLM (`<arg_key>` / `<arg_value>`), devueltas como `tool_calls` en formato OpenAI.
- Razonamiento multi-turno y multi-paso con uso de herramientas encadenado.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en la ficha).
- Modalidad: solo texto de entrada y texto de salida; sin visión ni audio.
- Ejecución completa en NPU: todas las capas, incluidos expertos, atención y cabeza de salida, se ejecutan en el motor `flint_npu` de FLM.

## Casos de uso

- Agentes de código autónomos en estaciones de trabajo con Ryzen AI: el modelo puede investigar un repositorio, localizar la causa de un fallo y proponer un parche ejecutando todas las capas en la NPU local, con 21,7 tokens/s de decodificación a 1k de contexto y hasta 32k por defecto (262k ampliable), lo que permite trabajar sobre archivos y contextos extensos sin GPU dedicada.
- Asistente de desarrollo integrado en el IDE: con soporte de tool calling y razonamiento explícito, el modelo puede invocar herramientas de búsqueda, ejecución de pruebas y edición de archivos en flujos multi-paso, devolviendo las llamadas como `tool_calls` compatibles con clientes OpenAI.
- Generación y reparación de pruebas unitarias: el modelo está entrenado para escribir pruebas; en un pipeline de CI puede recibir el código fuente y los fallos de ejecución y generar casos de prueba o correcciones, aprovechando la ventana de 32k para incluir varios módulos.
- Revisión de código y explicación de cambios: con la ventana ampliable a 262.144 tokens, puede analizar diffs grandes o repositorios completos y producir explicaciones y sugerencias de refactorización en local, sin enviar código a servicios externos.
- Despliegue de agentes conversacionales con herramientas en entornos con privacidad estricta: al ejecutarse íntegramente en el equipo del usuario mediante `flm serve`, es adecuado para organizaciones que no pueden enviar datos a la nube y necesitan conversaciones multi-turno con invocación de funciones.
- Prototipado y evaluación de modelos MoE en hardware de consumo: investigadores pueden medir el comportamiento de un MoE de 39,8B con 2,5B activos en una NPU XDNA 2 y comparar fidelidad y velocidad frente a ejecuciones en GPU o CPU.
- Automatización de tareas de mantenimiento de código en lote: con 15,1 tokens/s de decodificación a 32k de contexto y 693 tokens/s de prefill, puede procesar secuencialmente incidencias o solicitudes de cambio en segundo plano en un equipo de escritorio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son la fidelidad de la cuantización frente al modelo BF16 y las mediciones de velocidad en NPU.

Fidelidad de la cuantización frente a BF16 (NPU, teacher-forced, top-20 logprobs, 3.959 posiciones en 7 familias de tareas):

| Familia de tarea | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 512 | 0,0187 | 95,5 % |
| chat | 347 | 0,0235 | 95,1 % |
| reason | 1.958 | 0,0201 | 96,5 % |
| code | 384 | 0,0176 | 94,8 % |
| tools | 310 | 0,0263 | 94,2 % |
| long | 192 | 0,0108 | 98,4 % |
| multi | 256 | 0,0223 | 94,5 % |
| **total** | **3.959** | **0,0202** | **95,9 %** |

Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB de DRAM), Ubuntu 24.04, FLM v1.0.17, modo de energía NPU por defecto (Performance), `flm bench` (media de 3 ejecuciones), una petición a la vez:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Decodificación (tokens/s) | 21,7 | 21,4 | 20,8 | 19,8 | 18,0 | 15,1 |
| Prefill (tokens/s) | 550 | 795 | 1.025 | 955 | 851 | 693 |

## Requisitos de hardware

- VRAM/RAM: el archivo `model.q4nx` ocupa 23.622.469.392 bytes (aproximadamente 22 GiB); se requiere memoria accesible por la NPU, no VRAM de GPU.
- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2). Las mediciones se realizaron en un Ryzen AI MAX+ PRO 395 con 128 GB de DRAM.
- GPU dedicada: no es necesaria; el modelo está pensado para ejecutarse en la NPU integrada. No se dispone de datos sobre ejecución en GPU.
- Despliegue: exclusivamente mediante FastFlowLM (`flm`) en versión 1.0.17 o superior, con los comandos `flm run flint1.1:40b-a2.5b` o `flm serve flint1.1:40b-a2.5b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `q4nx` es propietario.
- Latencia y throughput: 21,7 tokens/s de decodificación a 1k de contexto y 15,1 tokens/s a 32k; prefill entre 550 y 1.025 tokens/s según el contexto. No hay datos para contextos superiores a 32k ni para concurrencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para esta cuantización frente a alternativas de la misma categoría. Como referencia estructural del modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Flint-v1.1-NPU2 (esta ficha) | 39,8B totales / ~2,5B activos | 32.768 por defecto, hasta 262.144 | Apache 2.0 | `q4nx` / FastFlowLM en NPU AMD |
| RecursiveSI/flint-v1.1 (base) | 39,8B totales / ~2,5B activos | no disponible en la información proporcionada | Apache 2.0 | pesos del modelo base / no disponible |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE para agentes de código ejecutado en NPU) con datos de rendimiento verificables.

## Limitaciones y advertencias

- Formato propietario: los archivos `q4nx` solo se cargan con FastFlowLM; no hay portabilidad a llama.cpp, vLLM, Ollama ni otros runtimes.
- Dependencia de versión: requiere FLM >= v1.0.17; versiones anteriores no soportan este modelo.
- Hardware restringido: solo funciona en NPU AMD Ryzen AI (XDNA 2); no hay información sobre compatibilidad con otras NPU o con GPU.
- Idiomas no declarados: la ficha no especifica qué idiomas soporta el modelo, por lo que el rendimiento multilingüe no está verificado.
- Sin benchmarks estándar publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares, solo métricas de fidelidad de cuantización y velocidad.
- Riesgo de alucinación: no se documenta en la información disponible; como modelo de generación de código y texto, debe validarse la salida en producción.
- Sesgos conocidos: no disponible.
- Razonamiento no desactivable: el modelo decide cuándo razonar y no existe interruptor; esto puede incrementar la latencia y el consumo de tokens en tareas simples.
- Cuantización Q4_K: la pérdida de fidelidad frente a BF16 es de aproximadamente 4,1 puntos porcentuales en coincidencia top-1 y KL media de 0,0202; en tareas de herramientas la coincidencia baja al 94,2 %, la más baja de las familias evaluadas.
- Concurrencia: las mediciones de velocidad son con una sola petición a la vez; no hay datos sobre rendimiento con cargas concurrentes.
- Licencia: Apache 2.0 sin restricciones adicionales según la model card, lo que permite uso comercial; no obstante, conviene revisar el archivo `LICENSE` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/Flint-v1.1-NPU2
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía del modelo: https://fastflowlm.com/docs/models/flint/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/flint_results/
- Organización Recursive: https://huggingface.co/RecursiveSI
- Matriz de importancia de unsloth: https://huggingface.co/unsloth
- Herramientas de cuantización llama.cpp: https://github.com/ggml-org/llama.cpp
