# loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-Distill-v2-i1-loom

## Resumen

Este paquete, publicado por el usuario loom-draft, no es un modelo entrenado desde cero sino un artefacto de despliegue: una conversión del checkpoint GGUF `Qwen3.5-122B-A10B-Claude-Distill-v2.i1-IQ2_S.gguf` de mradermacher a un formato propio de Loom (programas `.loom`, `weights.loom` y una tarjeta `model.json`) generado con la herramienta loom-port. El modelo subyacente es un Qwen3.5 de 122.000 millones de parámetros totales con 10.000 millones activos (arquitectura MoE), destilado con datos de Claude en su variante v2 e cuantizado en IQ2_S.

La relevancia de este repositorio es acotada pero técnica: Loom es un runtime de inferencia orientado a GPUs AMD (en concreto Strix Halo, gfx1151, con ROCm/hrx-system) que compila kernels específicos para el modelo, y este paquete es un borrador (`loom-draft`) cuya funcionalidad aún no está re-medida. El tamaño del repositorio es de 0,1 GB, lo que confirma que solo contiene los programas generados y la configuración, no los pesos completos del modelo.

El paquete está marcado como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía, y requiere compilar `loom-serve` desde un commit concreto de loom-port. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base: 122B totales, A10B activos); detalles internos no disponibles |
| Parametros totales | 122.000 millones (según nombre del modelo base) |
| Parametros activos | 10.000 millones (según nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ2_S (GGUF de origen); el paquete Loom usa pesos `weights.loom` derivados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`, `weights.loom`) a partir de GGUF IQ2_S |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5-122B-A10B, es decir, un transformer de mezcla de expertos con 122.000 millones de parámetros totales y 10.000 millones activos por token. La variante "Claude-Distill-v2" indica un proceso de destilación a partir de salidas de Claude, aunque no se dispone de detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La cuantización aplicada por mradermacher es IQ2_S, una cuantización de 2 bits con calibración de importancia, lo que reduce drásticamente el tamaño del checkpoint a costa de precisión numérica.

El paquete Loom en sí no modifica el checkpoint: genera programas `.loom` y kernels específicos para la GPU AMD Strix Halo (gfx1151) mediante loom-port, que según la model card se ejecutó "sin LLM en el bucle". El runtime expone una API compatible con OpenAI (`/v1/chat/completions`), admite una sola petición concurrente y un máximo de 4.096 tokens de salida por preset. No hay decodificación especulativa (marcada como no aplicable) ni control de esfuerzo de razonamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen3.5 soporta razonamiento, pero en este paquete el estado de "reasoning / thinking" figura como "not determined".
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada de que funcione en Loom.
- Agentes y razonamiento multi-paso: no determinado; las puertas de corrección `agent` y `agent_think_off` no tienen ejecución registrada.
- Capacidades multilingües: no disponible.
- Visión: el modelo base tiene entrada de imagen, pero Loom no la soporta (marcado explícitamente como no soportado).
- Audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Contexto de 40.960 tokens por petición y 1 petición concurrente.
- Salida máxima de 4.096 tokens (preset `max_tokens`).

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete está diseñado específicamente para GPUs gfx1151 (Ryzen AI Max+ 395) con ROCm/hrx-system. Se usaría con `loom-serve` o Lemonade para ejecutar un modelo MoE de 122B en un APU con memoria unificada, aprovechando la cuantización IQ2_S para que quepa en memoria.
- Experimentación con el runtime Loom: desarrolladores que quieran probar la generación de kernels de loom-port y comparar su corrección frente a llama.cpp mediante las puertas `golden`, `compare` y `kl`.
- Servicio de chat local con API OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en clientes que hablen el protocolo OpenAI, con una concurrencia de una petición y contexto de 40k tokens.
- Evaluación de cuantizaciones agresivas: IQ2_S sobre un MoE de 122B permite estudiar la degradación de calidad a 2 bits en tareas de razonamiento y generación de texto.
- Pruebas de rendimiento comparativas: la model card incluye una sección "Performance vs llama.cpp" (aunque sin mediciones re-medidas para Strix Halo), pensada para comparar throughput y latencia entre ambos runtimes.
- Investigación sobre destilación de Claude: útil para quien quiera evaluar la calidad de la variante "Claude-Distill-v2" de Qwen3.5 antes de adoptarla en producción.
- No es adecuado para producción con tool calling o agentes hasta que las puertas `agent` y `tool calling` tengan evidencia registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento para Strix Halo "no se han re-medido todavía" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) carecen de ejecución registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada. El modelo base tiene 122B parámetros en IQ2_S, lo que sugiere un peso en disco del orden de decenas de GB, pero no se da cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system. No hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Cabe en GPU consumer: no hay datos; el paquete está orientado a un APU con memoria unificada, no a GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con Bazel) o Lemonade (`lemonade pull ...`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavía.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo están pendientes de re-medir.
- Configuración recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.5-122B-A10B-Claude-Distill-v2 IQ2_S) | 122B totales / 10B activos | 40.960 tokens (preset Loom) | MIT | Solo AMD Strix Halo, runtime en borrador | Sin benchmarks re-medidos |
| mradermacher/Qwen3.5-122B-A10B-Claude-Distill-v2-i1-GGUF | 122B / 10B | no disponible | no disponible | GGUF, ejecutable con llama.cpp | Checkpoint de origen del paquete Loom |
| Qwen3.5-122B-A10B (base) | 122B / 10B | no disponible | no disponible | no disponible | Modelo original sin destilar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de corrección: todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay garantía de que la salida coincida con llama.cpp.
- Tool calling y razonamiento sin determinar: no hay confirmación de que funcionen en Loom.
- Visión no soportada: el modelo base tiene entrada de imagen, pero Loom no la implementa.
- Concurrencia limitada a una petición simultánea y salida máxima de 4.096 tokens por preset.
- Cuantización IQ2_S: 2 bits es una cuantización muy agresiva que puede degradar la calidad en razonamiento y matemáticas; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinación: inherente a modelos destilados y a cuantizaciones de baja precisión; no hay evaluación publicada.
- Sesgos: no disponibles.
- Idiomas: no disponibles; no se confirma soporte multilingüe.
- Licencia MIT declarada, pero la licencia del modelo base Qwen3.5 y del checkpoint de mradermacher no se detalla en la información proporcionada; conviene verificar antes de uso comercial.
- El repositorio solo contiene los programas Loom y la configuración (0,1 GB), no los pesos; hay que descargar el GGUF de origen por separado con `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-Distill-v2-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-Claude-Distill-v2-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
