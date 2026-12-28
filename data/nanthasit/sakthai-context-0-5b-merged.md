# Nanthasit/sakthai-context-0.5b-merged

## Resumen

SakThai Context 0.5B Merged es un modelo de generacion de texto de 494 millones de parametros derivado de Qwen/Qwen2.5-0.5B-Instruct mediante un ajuste fino con LoRA y posterior fusion de pesos (merge) en un checkpoint completo. Lo desarrolla el autor de Hugging Face Nanthasit dentro de la familia de modelos "SakThai", orientada especificamente a tool calling y function calling en entornos de bajos recursos.

El modelo resuelve el problema de ejecutar agentes con llamada a herramientas en dispositivos con memoria muy limitada (Raspberry Pi, CPU-only, moviles), donde un modelo de 3B o 7B no cabe. Con 0.5B de parametros y pesos completos en safetensors, el checkpoint ocupa unos 2.4 GB en el repositorio y puede ejecutarse con llama.cpp u Ollama.

Es relevante ahora porque el autor publica puntuaciones comparativas de toda la familia (BFCL v3 AST, bench-v2 selection y strict), lo que permite elegir el tamano adecuado segun el presupuesto de computo. Este checkpoint concreto es una version "merged" de la variante 0.5B y comparte la puntuacion del adaptador del que se fusiono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), derivada de Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no especificados por el autor; compatible con llama.cpp y Ollama (cuantizaciones GGUF habituales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct (referencia arXiv:2412.15115), un transformer causal decoder-only de 0.5B parametros. Sobre esa base se aplico un ajuste fino con LoRA orientado a tool calling y function calling, y posteriormente se fusionaron los pesos del adaptador en el modelo base para producir este checkpoint "merged" con pesos completos.

El autor publica los datasets utilizados en el proceso: `Nanthasit/sakthai-combined-v7` para el entrenamiento y `Nanthasit/sakthai-bench-v2` como conjunto de evaluacion interno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card forma parte de una familia de variantes (0.5B, 1.5B y 3B, tanto adaptadores LoRA como versiones fusionadas) con una tabla comparativa de puntuaciones publicada por el autor.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: es la capacidad central del ajuste; el autor reporta un 91.2% de precision de seleccion de herramienta en su benchmark interno.
- Integracion en agentes y flujos con llamadas a herramientas, segun los tags del modelo (agent, function-calling, tool-calling).
- Inferencia en dispositivo (on-device) y en CPU, gracias al tamano reducido.
- Compatibilidad declarada con llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documentan capacidades de vision, audio, ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de herramientas en asistentes locales: usar el modelo para decidir que funcion invocar en un asistente ejecutado en Raspberry Pi o en un portatil sin GPU, dado su tamano de 0.5B y su ajuste especifico para seleccion de herramientas.
- Automatizacion del hogar con voz y baja latencia: integrar el modelo en un pipeline de reconocimiento de voz y ejecucion local de comandos (luces, termostatos, rutinas) donde la memoria disponible es de pocos cientos de MB.
- Agentes de borde en dispositivos IoT: desplegar en pasarelas o gateways con CPU ARM para interpretar peticiones en lenguaje natural y traducirlas a llamadas HTTP o MQTT.
- Prototipado rapido de agentes: servir el modelo con Ollama en una estacion de desarrollo para iterar sobre esquemas de herramientas sin necesitar GPU.
- Clasificacion y extraccion estructurada en pipelines de datos: usar el modelo para decidir si una consulta requiere una herramienta o puede responderse directamente (el autor reporta puntuaciones sobre preguntas "no-call" en la familia 3B, aunque no para este checkpoint concreto).
- Filtrado previo en arquitecturas multi-modelo: emplear el 0.5B como "router" que clasifica la peticion y la deriva a un modelo mayor solo cuando es necesario, reduciendo coste de inferencia.
- Educacion y demos offline: ejecutar el modelo en entornos sin conectividad para ilustrar el funcionamiento de function calling en talleres o pruebas de concepto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (conjunto `Nanthasit/sakthai-bench-v2`):

| Metrica | Valor | Verificado |
|---|---|---|
| Tool Selection Accuracy | 0.912 | no (el model-index lo marca como `false`; la cabecera de la model card lo marca como `true`) |

Adicionalmente, la tabla comparativa de la familia publicada en la model card incluye puntuaciones BFCL v3 AST externas para otros miembros de la familia, no para este checkpoint concreto:

| Modelo de la familia | Tamano | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | 86.5% | 86.0% | 30.3% |
| 1.5b-tools-sft-v7 | 1.5B | 65.6% | 90.6% | 32.3% |
| 0.5b-merged-v8 | 0.5B | 47.6% | 84.4% | 32.0% |
| 0.5b-merged-v9 | 0.5B | 44.2% | 83.8% | 30.7% |
| 0.5b-merged-v4 | 0.5B | 48.1% | 83.2% | 29.3% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas para este checkpoint.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 1 GB para los pesos (494M parametros a 2 bytes); en cuantizacion de 8 bits, en torno a 0.5 GB; en 4 bits, unos 0.3 GB. La referencia del autor para el 0.5B mas reciente de la familia es que "funciona en aproximadamente 1 GB".
- GPU recomendadas: no requiere GPU; el autor promueve explicitamente inferencia en CPU y en Raspberry Pi. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, y tambien en CPU.
- Opciones de despliegue: transformers, llama.cpp y Ollama (declarados en los tags); compatible con text-generation-inference y endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged (este) | 494M | no disponible | Tool Selection Accuracy 0.912 en bench-v2 | Apache 2.0 | Hugging Face, pesos safetensors |
| SakThai Context 0.5B Merged v8 | 0.5B | no disponible | BFCL v3 AST 47.6%, bench-v2 84.4% | Apache 2.0 (no confirmado en la info) | Hugging Face, recomedado como "best 0.5B merged" |
| SakThai Context 1.5B Tools SFT v7 | 1.5B | no disponible | BFCL v3 AST 65.6%, bench-v2 90.6% | no disponible | Hugging Face, adaptador LoRA |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0.5B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El campo `language` de la model card solo declara ingles; no hay soporte multilingue documentado.
- Las puntuaciones de bench-v2 son internas del autor y no verificadas de forma independiente; el `model-index` tiene la metrica marcada como `verified: false` y `true` en la misma cabecera, lo que supone una inconsistencia a considerar.
- No se dispone de puntuacion BFCL externa para este checkpoint concreto; las de la tabla familia comparan otras versiones.
- Riesgo de alucinacion y de seleccion incorrecta de herramientas en consultas ambiguas, esperable en un modelo de 0.5B; el autor ha rechazado variantes adicionales en este tamano (v10) por no mejorar.
- Al ser una version "merged", el autor espera que herede el rendimiento del adaptador, pero la trazabilidad exacta de que adaptador concreto se fusiono no esta detallada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-0.5B-Instruct antes de distribuirlo en producto.
- No se documentan longitudes maximas de contexto ni limites de tokens en la model card; debe validarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version recomendada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
