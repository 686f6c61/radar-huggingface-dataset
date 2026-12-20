# loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `ukisai/Swift-Qwen4-35B-A3B-GGUF`, en su variante `Q4_K_XL`. No es un modelo entrenado desde cero: se trata de una portabilidad del checkpoint a un runtime especifico, orientado a GPUs AMD Strix Halo con el stack ROCm/hrx-system.

El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos, lo que indica una arquitectura Mixture-of-Experts (MoE) con un subconjunto pequeno de expertos activados por token. El paquete Loom anade un servidor compatible con la API OpenAI (`/v1/chat/completions`), con un contexto maximo de 40.960 tokens por peticion y 4.096 tokens de salida maxima.

Su relevancia es acotada pero tecnica: sirve para ejecutar un MoE de 35B en hardware AMD Strix Halo (APUs con memoria unificada) sin depender de llama.cpp, con una mejora medida de entorno al 10-17 % en velocidad de decodificacion frente a la mejor configuracion de llama.cpp ROCm/Vulkan, a costa de una penalizacion fuerte en prefill (entorno al 75-78 % peor). El estado del proyecto es de borrador (runtime draft): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun la nomenclatura del modelo base Qwen4 |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF, archivo dividido en 2 partes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base `ukisai/Swift-Qwen4-35B-A3B-GGUF` es un Qwen4 de 35B de parametros totales con 3B activos, lo que corresponde a una arquitectura Mixture-of-Experts con enrutamiento disperso. El paquete publicado no entrena ni modifica los pesos: `loom-port` genera a partir del GGUF `Q4_K_XL` (dividido en dos shards) un conjunto de programas `.loom` y una tarjeta `model.json` que describen el grafo de ejecucion para el runtime hrx-loom. La generacion se hizo con la herramienta sola, sin un LLM en el bucle.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens vistos, si hubo RLHF o DPO, ni sobre innovaciones tecnicas del modelo base (decodificacion especulativa, atencion lineal, etc.). El paquete Loom indica explicitamente que la decodificacion especulativa no aplica para este checkpoint: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto. El runtime Loom soporta espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Modo de razonamiento o thinking: no determinado en la model card.
- Nivel de esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en APUs AMD Strix Halo: el paquete esta disenado para ejecutarse en GPUs AMD Strix Halo con el runtime hrx-loom, con un rendimiento de decodificacion de 47-48,5 tok/s en un solo flujo. Es adecuado para entornos de desarrollo y pruebas en hardware AMD sin GPU discreta de gran VRAM.
- Servidor de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir un servicio en la nube por uno local sin cambiar el codigo cliente, util para prototipos y pruebas de integracion.
- Procesamiento de documentos largos: con 40.960 tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion, siempre que la latencia de prefill (entorno a 250 tok/s) sea aceptable.
- Evaluacion y benchmarking de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar motores de inferencia en Strix Halo.
- Investigacion sobre MoE en hardware AMD: al ejecutar un MoE de 35B con 3B activos en memoria unificada, es un caso de estudio para medir el impacto del enrutamiento disperso en ancho de banda de memoria y latencia.
- Integracion en pipelines de desarrollo con Lemonade: el comando `lemonade pull loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom` permite incorporar el modelo a un entorno gestionado por Lemonade, una vez que la version publicada soporte el runtime draft.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo a 85 W. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 48,5 | +10 % |
| Decodificacion, contexto 2k | 47,8 | +10 % |
| Decodificacion, contexto 32k | 47,2 | +17 % |
| Prefill, documento 1k | 253,2 | -75 % |
| Prefill, documento 2k | 254,1 | -76 % |
| Prefill, documento 8k | 251,4 | -78 % |
| Prefill, documento 16k | 256,9 | -77 % |
| Prefill, documento 32k | 256,7 | -76 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (mediana de 4 muestras para decode_2k, una muestra para el resto); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajustes en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100`. Medido el 2026-12-20 en un runner X2-LA03-S01-D06 con hrx-loom `loom-serve` de loom-port `85a695125d` y hrx-system `cffb8e5`. El techo roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_XL de un modelo de 35B ocupa del orden de 18-20 GB, pero la model card no publica cifras de memoria; en Strix Halo la memoria es unificada (compartida entre CPU y GPU).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los runners DevLab usados en las mediciones.
- GPU recomendadas: no disponibles; el paquete esta orientado exclusivamente a AMD Strix Halo con el stack ROCm/hrx-system.
- Cabida en GPU de consumo: no disponible; no se mencionan RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, con compilacion manual desde el commit de loom-port `85a695125d` mientras no haya release que incluya esa revision) y Lemonade (aun no soporta el runtime draft). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 47-48,5 tok/s en un flujo; prefill de 251-257 tok/s. Con `completion_spin_ns=4294967295` se usa CPU durante la espera activa de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom | 35B totales / 3B activos (MoE) | 40.960 tokens | 48,5 tok/s decode, 253 tok/s prefill (Strix Halo) | MIT | Paquete Loom en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm (b1413) sobre el mismo GGUF | 35B totales / 3B activos (MoE) | 65.536 tokens configurados (`-c 65536`) | 44 tok/s decode aprox., ~1.000 tok/s prefill | MIT (llama.cpp) | Binario ROCm |

La comparativa se limita al mismo checkpoint: no hay datos publicados de otros modelos de 35B MoE con los que contrastar en la informacion disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y requieren compilar `loom-serve` manualmente; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Rendimiento de prefill muy inferior a llama.cpp (entorno al 75-78 % peor), lo que penaliza tareas con prompts largos pese al buen rendimiento de decodificacion.
- Concurrencia limitada a 1 peticion simultanea; no hay medicion de 4 flujos agregados.
- Tool calling, razonamiento y muestreo figuran como "no determinado" en la model card; no se puede asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la soporta.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion publicada frente a la implementacion de referencia.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; aplican los del modelo base Qwen4, no evaluados aqui.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el paquete depende de hrx-loom y ROCm, cuyas condiciones deben revisarse por separado.
- Mediciones realizadas en runners DevLab con hardware variable entre sesiones; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50656568453
