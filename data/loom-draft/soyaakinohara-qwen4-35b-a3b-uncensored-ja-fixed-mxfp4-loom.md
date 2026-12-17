# loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom

## Resumen

`loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF`. Lo publica el usuario `loom-draft` y no contiene pesos nuevos: es una reempaquetacion del GGUF original para el runtime Loom sobre GPUs AMD (en concreto, el APU AMD Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El modelo subyacente es un Qwen4 de 35 000 millones de parametros totales con 3 000 millones activos por token (arquitectura MoE, segun la nomenclatura A3B), en una variante "Uncensored" y "ja-fixed" (orientada a japones) y cuantizada en MXFP4. El paquete es relevante porque demuestra la portabilidad de checkpoints GGUF a Loom, un stack de inferencia alternativo a llama.cpp para hardware AMD, con API compatible con OpenAI.

El estado del paquete es de borrador: la propia model card advierte de que los programas se generaron con un commit concreto de `loom-port` y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos; ademas, las mediciones de rendimiento y las puertas de correccion en Strix Halo estan pendientes de re-medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura Qwen4-35B-A3B del modelo base |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | 40 960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | MXFP4 (formato del checkpoint GGUF de origen) |
| Idiomas soportados | No disponible (la variante "ja-fixed" sugiere enfasis en japones, sin confirmacion en la informacion) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Decodificacion especulativa | No aplicable en este paquete |
| Entrada de imagen | No soportada por Loom (el modelo original si la soporta) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4 con arquitectura de mezcla de expertos: 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El checkpoint de origen esta cuantizado en MXFP4, un formato de punto flotante de 4 bits con escalas compartidas por bloques, pensado para inferencia en hardware con soporte nativo o emulado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. La variante "Uncensored" indica que se ha retirado o reducido el filtrado de contenido del modelo original; "ja-fixed" sugiere correcciones especificas para japones. El paquete Loom en si no modifica los pesos: solo genera programas de kernel y una configuracion (`llm_config.json`) a partir del GGUF, mediante la herramienta `loom-port` sin intervencion de un LLM en el bucle.

## Capacidades

- Generacion de texto en formato conversacional a traves de una API compatible con OpenAI.
- Razonamiento y modo "thinking": estado no determinado en la model card (existen puertas `agent_think_off` y `reasoning` sin resultados registrados).
- Tool calling / function calling: no determinado; hay una puerta de correccion `agent` para bucles multi-turno de llamadas a herramientas, pero sin evidencia registrada.
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingues: no disponibles; la variante "ja-fixed" apunta a japones, sin datos confirmados.
- Entrada de imagen: el modelo original la soporta, pero Loom no la implementa en este paquete.
- Entrada y salida de audio: no determinado.
- Muestreo configurable (temperature, top_k, seed, y penalizaciones): no determinado; existe una puerta `sampling` sin resultados.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado para ejecutarse en el Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite servir un MoE de 35B en un equipo de escritorio con memoria unificada.
- Sustitucion de llama.cpp en flujos existentes: al exponer una API compatible con OpenAI en el puerto 8080, puede colocarse detras de aplicaciones que ya consumen `/v1/chat/completions` sin cambios en el cliente.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/...` como via de despliegue, util para entornos que ya gestionan modelos con ese servidor.
- Evaluacion de la portabilidad GGUF a Loom: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`) que permiten comparar token a token frente a llama.cpp sobre el mismo GGUF, util para validar el runtime antes de adoptarlo.
- Experimentacion con modelos sin censura en japones: la variante "Uncensored-ja-fixed" es adecuada para investigacion linguistica o generacion creativa donde el filtrado del modelo base resulta limitante, siempre que se asuma el riesgo de contenido no moderado.
- Prototipado de chat multi-turno con contexto largo: el preset admite hasta 40 960 tokens por peticion, suficiente para conversaciones extensas o documentos de decenas de miles de tokens, aunque con una sola peticion concurrente.
- Banco de pruebas de cuantizacion MXFP4 en hardware AMD: permite medir el comportamiento de MXFP4 en gfx1151 y comparar precision y velocidad frente a otras cuantizaciones del mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion. Un MoE de 35B en MXFP4 requiere del orden de 17-20 GB solo para pesos, pero la cifra exacta no esta publicada en la ficha.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante `--device=amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que genera programas para el backend AMD de Loom.
- Cabe en GPU de consumo: si, en el APU Strix Halo con memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) y Lemonade (`lemonade pull`). La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Parametros de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (pendientes de re-medicion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom | 35B totales / 3B activos | 40 960 tokens | Loom (`.loom`), backend AMD | MIT | Borrador, gates sin medir |
| soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF | 35B totales / 3B activos | No disponible | GGUF (llama.cpp) | MIT | Checkpoint de origen |
| Qwen4-35B-A3B (modelo base oficial) | 35B totales / 3B activos | No disponible | Safetensors / GGUF | No disponible | Referencia de la familia |

La comparativa se limita al propio linaje del modelo: el paquete Loom es una reempaquetacion del GGUF de `soyaakinohara`, que a su vez deriva de la familia Qwen4-35B-A3B. No hay datos de rendimiento que permitan comparar calidad frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` (`c78994a957`) y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Sin evidencia de correccion: ninguna puerta (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada en Strix Halo; no hay garantia documentada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Limite de 4 096 tokens de salida por peticion (preset `max_tokens`), aunque el contexto de entrada llegue a 40 960 tokens.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo original la soporta.
- Variante "Uncensored": el filtrado de contenido del modelo base se ha reducido o eliminado, por lo que puede generar contenido inapropiado; no es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fidelidad ni de tasas de alucinacion.
- Idiomas: no disponibles; la orientacion a japones ("ja-fixed") no esta cuantificada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen y de los pesos del modelo base Qwen4.
- Hardware restringido: el paquete solo apunta a AMD gfx1151; no es portable a NVIDIA sin regenerar los programas con `loom-port`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom
- Modelo base (GGUF): https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
