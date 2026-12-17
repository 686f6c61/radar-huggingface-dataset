# loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-distill-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir de un checkpoint GGUF ya existente: `mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF`, en concreto la cuantización `Qwen3.5-122B-A10B-Claude-distill.i1-IQ2_S.gguf`. El autor del paquete es `loom-draft`, y la generación se ha realizado con la herramienta `loom-port` (commit `c78994a957`) sobre ROCm/hrx-system, sin intervención de un LLM en el proceso. El modelo subyacente es, por tanto, un Qwen3.5 de 122B parámetros totales y 10B activos (arquitectura MoE, a juzgar por la nomenclatura A10B), destilado con datos de Claude según el nombre del checkpoint.

La relevancia de este repositorio es de infraestructura, no de modelado: empaqueta el GGUF para ejecutarlo en GPUs AMD mediante el runtime Loom, orientado a APUs Strix Halo (gfx1151, Ryzen AI Max+ 395). Es un borrador (draft) cuyo runtime requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A10B; no confirmada en la informacion disponible) |
| Parametros totales | 122B (segun nombre del checkpoint) |
| Parametros activos | 10B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ2_S (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) + programas `.loom` y `weights.loom` (formato Loom) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5-122B-A10B, es decir, un transformer con mezcla de expertos (MoE) de 122.000 millones de parametros totales y 10.000 millones activos por token, segun la convencion de nombres de la familia Qwen. El sufijo `Claude-distill` indica que el checkpoint ha sido destilado a partir de salidas de Claude, aunque no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO. El sufijo `i1` corresponde a la convencion de cuantizaciones de mradermacher (imatrix de primer nivel).

El paquete Loom en si no modifica los pesos: `loom-port` genera programas `.loom` y un `weights.loom` a partir del GGUF original, junto con `tokenizer.json` y `llm_config.json`. Las innovaciones tecnicas del paquete son de runtime: backend ROCm para gfx1151, pool de memoria con `--pool_backing=fixed` (reserva fija en lugar de crecimiento elastico) y espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`. No se aplica decodificacion especulativa ni ajuste de esfuerzo de razonamiento (marcados como "not applicable"). Las puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined"; el modelo base probablemente lo soporta, pero el paquete no lo confirma.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio: no aplicable.
- Multilingue: no disponible (el checkpoint base Qwen3.5 es multilingue, pero no hay datos en este repositorio).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: ejecutar un MoE de 122B en un Ryzen AI Max+ 395 con memoria unificada, usando la cuantizacion IQ2_S para reducir la huella a un tamano manejable en ~128 GB de RAM/VRAM compartida.
- Servidor de chat compatible con OpenAI en estacion de trabajo: exponer `/v1/chat/completions` en `127.0.0.1:8080` para integrarlo con clientes existentes (SDKs de OpenAI, interfaces web) sin cambiar el codigo de aplicacion.
- Evaluacion de la ruta ROCm/Loom frente a llama.cpp: el paquete incluye `REPORT.md` e `info.json` con el procedimiento de medicion y las puertas de correccion, util para comparar precision y rendimiento en gfx1151.
- Prototipado de agentes con contexto largo: los 40.960 tokens por peticion permiten procesar documentos extensos o historiales de conversacion largos, aunque el tool calling aun no esta verificado.
- Desarrollo de kernels y runtime: servir como caso de prueba para `loom-port` y `hrx-loom`, validando la generacion automatica de programas `.loom` a partir de un GGUF MoE.
- Despliegue experimental en Lemonade: una vez que una version de hrx-loom incluya el commit necesario, el paquete se puede instalar con `lemonade pull` para pruebas de integracion en el ecosistema Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; por el tamano del checkpoint (122B en IQ2_S, aproximadamente 2 bits por peso) se situaria en el orden de decenas de GB, pero no hay cifra confirmada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU compatibles.
- GPU consumer: el paquete esta orientado a APUs Strix Halo con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de `loom-port`) y Lemonade. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3.5-122B-A10B-Claude-distill IQ2_S, Loom) | 122B totales / 10B activos | 40.960 tokens (preset Loom) | MIT | Paquete Loom para Strix Halo, runtime en borrador |
| mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF | 122B totales / 10B activos | no disponible | MIT | GGUF estandar, ejecutable con llama.cpp |
| Qwen3.5-122B-A10B (modelo base, sin destilar) | 122B totales / 10B activos | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparativa se limita al checkpoint de origen y a su version sin destilar; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) estan sin medir en Strix Halo.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda su uso en produccion para flujos de agentes o function calling hasta verificarlo.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Contexto efectivo limitado a 40.960 tokens por el preset, no necesariamente el contexto nativo del modelo.
- Cuantizacion IQ2_S: perdida de calidad esperable frente a cuantizaciones mayores; no hay mediciones que la cuantifiquen.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; el checkpoint es una destilacion de Claude, con los sesgos heredados del modelo profesor y del modelo base.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint de origen y del modelo Qwen3.5 subyacente antes de uso comercial.
- Repositorio sin descargas ni likes (0/0) y con tamano de repo 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que el paquete es meramente de borrador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-distill-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-Claude-distill-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
