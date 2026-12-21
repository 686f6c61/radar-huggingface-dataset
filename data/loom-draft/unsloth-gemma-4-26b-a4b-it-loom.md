# loom-draft/unsloth-gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/gemma-4-26B-A4B-it-GGUF`, concretamente la cuantizacion `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom y a hardware AMD Strix Halo mediante ROCm/hrx-system.

El modelo subyacente es Gemma 4 26B-A4B en su variante instruct, una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun la nomenclatura del identificador. El paquete no contiene pesos nuevos ni un fine-tuning: es un artefacto de portabilidad cuyo interes radica en ejecutar ese GGUF sobre el runtime Loom en GPU integradas AMD Strix Halo, con una API compatible con OpenAI.

Es relevante ahora porque documenta un runtime alternativo a llama.cpp para modelos MoE de gran tamano en hardware de consumo con memoria unificada, con mediciones publicadas de decode y prefill a 85 W. No obstante, es un borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el identificador del modelo base (Gemma 4 26B-A4B) |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (A4B), segun el identificador |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom; llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic 4-bit); no se documentan otras cuantizaciones en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT (la del paquete Loom; la del modelo base no se detalla en la informacion proporcionada) |
| Formato de pesos | Programas `.loom` y `model.json` generados desde GGUF (`gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

El paquete no redefine la arquitectura: envuelve el checkpoint GGUF de Gemma 4 26B-A4B instruct de Unsloth. Por el identificador, el modelo base es una mezcla de expertos con 26B parametros totales y 4B activos por token, lo que reduce el coste computacional por token frente a un denso de 26B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica del artefacto es el propio port: `loom-port` genera programas `.loom` y kernels a partir del GGUF, compilados contra ROCm/hrx-system (revision `cffb8e5e85`) con backports del runtime. El preset de servicio usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion instruct via API OpenAI-style `/v1/chat/completions`.
- Capacidad multimodal del modelo upstream (imagen y audio) no disponible en Loom: la tarjeta indica explicitamente que Loom no soporta entrada de imagen ni audio.
- Tool calling: no determinado en la tarjeta.
- Razonamiento / modo thinking: no determinado; la tarjeta marca "reasoning effort" como no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens por defecto (preset `max_tokens`).
- Contexto: 40.960 tokens por peticion.
- Idiomas: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el modelo se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para prototipos de chat privado en memoria unificada.
- Evaluacion de runtimes alternativos a llama.cpp: util para comparar decode y prefill del mismo GGUF entre Loom y llama.cpp ROCm/Vulkan en un runner concreto, con metodologia reproducible.
- Procesamiento de documentos largos de hasta ~40k tokens: el preset admite 40.960 tokens por peticion, util para resumen o preguntas sobre documentos extensos en un solo turno.
- Integracion en pipelines con clientes OpenAI: al exponer `/v1/chat/completions`, se puede conectar a librerias y herramientas que ya hablan ese protocolo sin adaptadores propios.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: permite medir el impacto de la cuantizacion dinamica de 4 bits de Unsloth sobre calidad y velocidad en hardware AMD.
- Desarrollo de kernels y ports: el paquete sirve como referencia para generar y validar programas `.loom` a partir de GGUF mediante `loom-port`, incluido el flujo de build con Bazel de `loom-serve`.

## Benchmarks y rendimiento

Mediciones publicadas en la tarjeta, en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `b1413` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 50,6 | +4 % |
| Decode tok/s, contexto 2k | 47,8 | +10 % |
| Decode tok/s, contexto 32k | 37,4 | -1 % |
| Prefill tok/s, documento 1k | 292,2 | -78 % |
| Prefill tok/s, documento 2k | 297,9 | -78 % |
| Prefill tok/s, documento 8k | 280,7 | -80 % |
| Prefill tok/s, documento 16k | 268,8 | -78 % |
| Prefill tok/s, documento 32k | 250,0 | -74 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos motores, margen dentro de +-3 % considerado empate. El roofline no se calculo. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explicita; el GGUF UD-Q4_K_XL de un MoE de 26B requiere del orden de 14-16 GB en pesos mas overhead de contexto y pool, pero es una estimacion no confirmada en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (GPU integrada con memoria unificada), segun los runners DevLab usados.
- Compatibilidad con GPU de consumo: no documentada; el runtime es ROCm/hrx-system y no se mencionan NVIDIA ni otras GPU.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port con Bazel) y Lemonade (`lemonade pull`), aunque las versiones publicadas aun no sirven estos programas.
- Latencia y throughput: decode 50,6 tok/s en prompt corto y 37,4 tok/s a 32k de contexto; prefill 250-298 tok/s segun longitud del documento, a 85 W.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-26B-A4B-it-loom` | 26B totales / 4B activos (MoE) | 40.960 tokens (preset) | Decode 50,6 tok/s y prefill ~292 tok/s en Strix Halo 85 W | MIT (paquete) | Hugging Face, runtime Loom en borrador |
| `unsloth/gemma-4-26B-A4B-it-GGUF` | 26B totales / 4B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face, GGUF para llama.cpp y otros |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 26B totales / 4B activos (MoE) | 65.536 configurado | Decode ~48,7 tok/s y prefill ~1.300 tok/s (inferido de los margenes) | MIT (software) | Disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y requieren un build especifico de `loom-serve`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence"; no hay validacion registrada frente a la referencia de llama.cpp ni frente a la matematica exacta del modelo.
- Prefill muy inferior: entre un 74 % y un 80 % por debajo de llama.cpp en todas las longitudes medidas, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por defecto.
- Multimodalidad no soportada en Loom aunque el modelo upstream la tenga.
- Tool calling, razonamiento y muestreo sin determinar; no apto para produccion sin validar estas funciones.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de calidad, seguridad ni sesgos en la informacion disponible.
- Licencia: el paquete declara MIT, pero no se detallan las condiciones del modelo base Gemma 4; conviene verificar la licencia upstream antes de uso comercial.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- El repositorio ocupa 0,0 GB, coherente con un paquete de programas y metadatos sin pesos incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50661472475
