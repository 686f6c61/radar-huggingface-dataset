# Cyronius/Qwen4-35B-A3B-Drop3080-PLE25-BF16

## Resumen

Qwen4-35B-A3B-Drop3080-PLE25-BF16 es un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Qwen, publicado en Hugging Face por el usuario Cyronius. Se trata de una variante podada: se han eliminado expertos de forma adaptativa capa a capa hasta dejar 26.207.389.568 parametros (excluyendo PLE, incluyendo MTP) y se ha reducido la tabla de PLE a 40.000.550 filas. Frente a la variante Drop1416 del mismo autor, se retiran 1.664 expertos adicionales.

El modelo se distribuye como GGUF en dos shards (62,7 GB en total) y requiere un runtime de llama.cpp parcheado: `patch_runtime.py` anade la busqueda compacta de PLE y `patch_experts.py` soporta el layout de expertos podado. La mascara aceptada supero 18 de 21 pruebas de humo, incluyendo los ocho flujos de herramientas y ambos casos paralelos, con cero escrituras no solicitadas; los fallos se dieron en run-length coding, ML precision y stable sorting.

Su relevancia reside en que permite ejecutar un MoE de gran tamano con una huella reducida en hardware de consumo, a costa de un proceso de podado agresivo y de un runtime modificado que no es estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) podada; incluye MTP y PLE (embedding posicional/lexico compacto) |
| Parametros totales | 31.327.462.016 (metadatos del Hub); 26.207.389.568 excluyendo PLE, incluyendo MTP |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `--ctx-size 4096`) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el runtime GGUF admite las cuantizaciones de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002.gguf`, `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre ese checkpoint se aplica un podado de filas/expertos con mascara adaptativa por capa: la variante Drop3080 retira 1.664 expertos mas que Drop1416, y la tabla PLE se reduce a 40.000.550 filas (PLE25). El checkpoint resultante conserva MTP (multi-token prediction) y se publica en BF16 "unhealed", es decir, sin un reentrenamiento posterior de recuperacion tras el podado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La innovacion tecnica principal de esta variante es el runtime: el `donor-tool-prompts-25.bits` actua como mascara de filas PLE y los parches `patch_runtime.py` y `patch_experts.py` habilitan la busqueda compacta de PLE y el layout de expertos podado en llama.cpp. El archivo `packed.json` documenta la paridad numerica con el GGUF empaquetado.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Soporte de tool calling: los ocho flujos de herramientas de las pruebas de humo pasaron, incluidos dos casos en paralelo.
- Ejecucion multi-paso con llamadas a herramientas, verificada con cero escrituras no solicitadas en las pruebas.
- Razonamiento y codigo: no hay datos especificos en la informacion disponible; los fallos de run-length coding, ML precision y stable sorting sugieren capacidad limitada en tareas de programacion precisas.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agentes con llamadas a herramientas en local: el modelo supera los ocho flujos de herramientas de las pruebas de humo y los casos paralelos, por lo que puede orquestar funciones encadenadas en un servidor llama.cpp con `--jinja` para plantillas de chat.
- Asistente conversacional autoalojado: con 26,2 B de parametros efectivos (excluyendo PLE) y un GGUF de 62,7 GB, es viable en estaciones de trabajo con 64-80 GB de VRAM o en configuraciones con descarga a CPU.
- Experimentacion con podado de MoE: el repo incluye los parches, la mascara PLE y `smoke-results.json`, lo que permite reproducir el pipeline de podado y evaluar el impacto de retirar expertos.
- Evaluacion de runtimes modificados: util para validar llama.cpp con layout de expertos disperso y busqueda compacta de PLE antes de adoptar el formato en produccion.
- Servidor de inferencia con contexto corto: el ejemplo oficial usa `--ctx-size 4096 --parallel 1`, adecuado para tareas de una sola peticion y prompts de hasta 4.096 tokens.
- Investigacion sobre paridad numerica: `packed.json` permite comparar el checkpoint empaquetado con el GGUF y detectar perdidas introducidas por el empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada son las pruebas de humo: 18 de 21 superadas, incluyendo todos los flujos de herramientas y ambos casos paralelos; fallos en run-length coding, ML precision y stable sorting. El hito de 56 casos sobre el modelo de 28B se midio en un checkpoint anterior, no en esta mascara.

## Requisitos de hardware

- VRAM estimada: 62,7 GB para el checkpoint BF16 completo en dos shards; en cuantizaciones GGUF de 4-8 bits el peso se reduce aproximadamente a 15-32 GB segun el esquema.
- GPU recomendadas: A100 80 GB, H100 80 GB o estaciones con 2x RTX 4090 (48 GB) para cuantizaciones bajas con descarga parcial a CPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion agresiva y offload; no cabe en BF16.
- Opciones de despliegue: llama.cpp parcheado (obligatorio: `patch_runtime.py` y `patch_experts.py`), con `llama-server` y `--jinja`; vLLM, TGI y Ollama no estan documentados para este layout podado.
- Latencia y throughput: no disponibles. El ejemplo oficial fija `--parallel 1` y `--spec-type none`, lo que sugiere inferencia secuencial sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Drop3080-PLE25-BF16 | 31,3 B totales (26,2 B excl. PLE) | no disponible | Apache-2.0 | GGUF en 2 shards, runtime parcheado |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Drop1416 (misma familia) | no disponible (1.664 expertos mas que Drop3080) | no disponible | Apache-2.0 | no disponible |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Apache-2.0 | GGUF estandar en llama.cpp |

La ventaja de Drop3080 es el menor numero de expertos y de filas PLE, lo que reduce el peso; la contrapartida es que exige un runtime parcheado y pierde capacidades en tareas de codificacion precisa.

## Limitaciones y advertencias

- El checkpoint es "unhealed": no ha pasado por un reentrenamiento de recuperacion tras el podado, por lo que la calidad puede degradarse respecto al modelo base.
- Fallos confirmados en run-length coding, ML precision y stable sorting; no es fiable para tareas de programacion que dependan de precision numerica o de ordenacion estable.
- El hito de 56 casos se midio en un checkpoint anterior, no en esta mascara.
- Requiere llama.cpp parcheado con dos scripts; no funciona en runtimes estandar como vLLM, TGI u Ollama sin adaptaciones.
- Longitud de contexto e idiomas soportados no estan documentados; el ejemplo usa 4.096 tokens.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivados deben mantener la atribucion y el aviso de licencia.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cyronius/Qwen4-35B-A3B-Drop3080-PLE25-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fuente de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/00b08184c5b2e4e98cb4c306ac95f86375950aa4
- Instrucciones de runtime y build: https://github.com/Cyronius/model-experiments/blob/main/qwen4-row-pruning/MODEL_CARD.md#running-the-split-checkpoint
