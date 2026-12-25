# mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb

## Resumen

Llama-3.2-3B-Instruct-Batch16-aries-rb es una compilacion del modelo Llama-3.2-3B-Instruct de Meta, realizada por Mobilint para su unidad de procesamiento neuronal (NPU) aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos del modelo original se han cuantizado y compilado para ejecutarse de forma eficiente en hardware especifico de Mobilint, con un batch de inferencia de 16.

El paquete incluye tanto el binario compilado (`decoder.mxq`) como el checkpoint en safetensors, junto con el runtime necesario para cargarlo via `transformers-mblt` o `vllm-mblt`. La variante compilada es `llm-b16-s1024-c4k-cut3-global8`, que fija una longitud maxima de secuencia de 1024 tokens durante la ejecucion en NPU, cache maxima de 4096 y chunk de prefill de 256.

Su relevancia actual radica en que permite ejecutar Llama 3.2 3B en aceleradores de borde (edge) con cuantizacion mixta por proyeccion (pesos en 4 o 8 bits y activaciones en 8 o 16 bits) manteniendo un 94,28 % de retencion de precision frente al modelo en coma flotante en MMLU validation. La ficha se centra en las caracteristicas del modelo compilado y en sus implicaciones para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 (transformer decoder-only con GQA) |
| Parametros totales | 3B (metadatos Hub: 394.002.432 tensores de pesos efectivos del paquete) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima en NPU; cache maxima 4096 |
| Tipos de cuantizacion | Mixta por proyeccion: pesos 4/8 bits, activaciones 8/16 bits |
| Idiomas soportados | no disponible (heredados de Llama-3.2, no declarados en el repo) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, mxq (binario compilado NPU), runtime manifest |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-3B-Instruct de Meta, un transformer decoder-only con atencion por grupos (GQA) y contexto nativo de 128K en su version original. Sobre el checkpoint `0cb88a4f764b7a12671c53f0838cd831a0843b95` se ha realizado una cuantizacion calibrada y una compilacion especifica para la NPU aries-rb de Mobilint. La calibracion usa un dataset propio (`mobilint/Llama-3.2-3B-Instruct_CalibrationDataset`), y el artefacto resultante define anchos de bits distintos por proyeccion.

Los anchos de bits efectivos son: proyecciones FFN (`ffn.down`, `ffn.gate`, `ffn.up`) y `output` con 4 bits de peso y 16 de activacion; `head`, `key` y `query` con 4 bits de peso y 8 de activacion; `router` y `value` con 8 bits de peso y 8 de activacion (el termino router no corresponde a MoE, sino a una proyeccion interna del grafo compilado). No hay overrides por capa. La esquema de inferencia se denomina `global8`, con batch fijo 16 y prefill en particiones de 256 tokens.

No se documenta en la informacion disponible reel entrenamiento adicional, ajuste fino, RLHF o DPO por parte de Mobilint sobre este artefacto: las capacidades derivan integramente del modelo base de Meta.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue (heredado de Llama 3.2).
- Razonamiento multi-turno dentro de una ventana efectiva de 1024 tokens por iteracion en NPU; contextos mayores se truncan o requieren el checkpoint en coma flotante.
- Soporte de etiquetas think de razonamiento (heredado de la familia Llama 3.2 Instruct), si bien el compilado no anade capacidad nueva al respecto.
- Generacion de codigo y matematicas dentro de los limites del modelo base de 3B.
- Inferencia en batch de 16 peticiones simultaneas, pensado para throughput en el NPU aries-rb.
- Compatibilidad con los pipelines de `transformers-mblt` (0.8.0) y `vllm-mblt` (0.11.0) documentados en el repo.
- No se declara vision, audio ni tool calling especifico en la model card; cualquier capacidad de ese tipo existente en el modelo original no esta revalidada en el compilado.

## Casos de uso

- Despliegue en appliance de borde con NPU aries-rb: el paquete esta compilado para ejecutarse directamente en ese acelerador sin GPU, con batch 16, adecuado para servir peticiones concurrentes en un dispositivo fisico.
- Atencion al cliente en tiempo real con peticiones cortas: con secuencia maxima de 1024 tokens, sirve para dialogos de varias rondas cuyo historial cabe en ese presupuesto, aprovechando el batch de 16 para paralelismo.
- Clasificacion y extraccion en pipelines de documentos breves: con ventanas de hasta 1024 tokens y pesos en 4 bits, encaja en tareas de extraccion de entidades o resumen corto sobre formularios y correos.
- Sistema de autocompletado o generacion asistida dentro de IDEs o editores en dispositivo: el modelo de 3B cuantizado a 4 bits ocupa poco espacio y responde con baja latencia en NPU.
- Prototipado de agentes conversacionales locales: sirve como motor de dialogo para asistentes que corren en equipos sin GPU, usando `transformers-mblt` y el conector de `vllm-mblt`.
- Evaluacion de calidad post-cuantizacion: este repositorio sirve como referencia reproducible de retencion (94,28 % en MMLU) frente al modelo float, util para decidir si la precision es suficiente en una aplicacion antes de portarla a hardware.
- Despliegue contenido en un runtime vLLM modificado: los usuarios que ya trabajan con `vllm-mblt` 0.11.0 pueden cargar el modelo con `trust_remote_code=True` y mantener el mismo flujo de servicio que usan para otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card del repositorio (metrica Accuracy, protocolo 5-shot, evaluacion completa):

| Benchmark | Protocolo | Conjunto | Muestras | NPU | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | 0.5598 | 0.5937 | 94,28% |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint aries-rb. El paquete `decoder.mxq` (aprox. 1,87 GB) y el checkpoint safetensors (aprox. 1,58 GB) estan disenados para ejecutarse en ese acelerador.
- VRAM estimada: no disponible como cifra explicita; el peso compilado ocupa menos de 2 GB en disco para los pesos del decoder. La memoria de activacion dependera del batch 16, secuencia 1024 y cache 4096, y no se especifica.
- GPU recomendadas: no aplica como objetivo principal; el artefacto esta compilado para NPU. Para ejecutar el checkpoint safetensors equivalente en GPU se requieren al menos 6-8 GB de VRAM por el modelo de 3B en 4 bits, aunque no es el uso previsto de este repositorio.
- Consumer GPU: no esta soportado el binario mxq en GPUs domesticas; para uso con GPU habria que emplear el modelo base Llama-3.2-3B-Instruct o una cuantizacion GGUF publicada por terceros.
- Opciones de despliegue documentadas: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM`, y `vllm-mblt` 0.11.0 como motor de servicio.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo para la NPU aries-rb.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb | 3B | 1024 en NPU (4096 cache) | llama3.2 | Hub, runtime `mblt` | Compilado para NPU aries-rb, batch 16 |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K | llama3.2 | Hub, transformers/vLLM estandar | Modelo original en coma flotante |
| Cuantizaciones GGUF de Llama-3.2-3B-Instruct (terceros) | 3B | 128K | llama3.2 | Hub, llama.cpp/Ollama | Pensadas para CPU y GPU consumer |

No hay otros compilados publicos equivalentes para NPU aries-rb en la informacion disponible.

## Limitaciones y advertencias

- Contexto efectivo reducido a 1024 tokens en inferencia NPU: se pierde gran parte de la ventana nativa de 128K del Llama 3.2 original. Tareas que requieran contexto largo no son viables con este artefacto tal cual.
- Batch fijo de 16: la variante compilada (`llm-b16-s1024-c4k-cut3-global8`) asume ese tamano de batch en tiempo de compilacion; escenarios de batch 1 pueden no ser el modo optimo o incluso no estar soportados por el binario.
- Perdida de precision por cuantizacion mixta: la retencion medida es del 94,28 % en MMLU, por lo que hay una degradacion esperable en tareas sensibles a la precision numerica (matematicas, codigo).
- Requiere confianza en codigo remoto: `trust_remote_code=True` es obligatorio; el paquete incluye `proxy_llama.py` y un manifiesto de runtime que conviene auditar antes de usar en produccion.
- Licencia Llama 3.2: uso comercial sujeto a los terminos de Meta; el repositorio no otorga derechos adicionales y mantiene la atribucion original. Conteos de usuarios mensuales por encima del umbral de la licencia requieren permisos adicionales de Meta.
- Idiomas: no se declara la lista de idiomas soportados por este compilado; la cobertura multilingue heredada del base puede verse afectada por la calibracion.
- Riesgo de alucinacion: no hay reporte especifico de mitigacion en la model card; el modelo base de 3B presenta alucinaciones habituales que el compilado no elimina.
- Sesgos: no se reportan evaluaciones de sesgo o toxicidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Llama-3.2-3B-Instruct_CalibrationDataset/tree/86dc5c7fd2940edd46f2045b0ba8f3f2a77ce753
- Licencia: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
