# loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `hletrd/Qwen4-35B-A3B-Uncensored-GGUF`, en su variante `Q4_K_M`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm `hrx-system`. No es un modelo entrenado desde cero: es una reempaquetadura de un GGUF ya existente para su ejecucion sobre GPUs AMD mediante el stack Loom.

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos (segun la nomenclatura `35B-A3B`), afinado para retirar los filtros de rechazo ("uncensored"). El paquete esta orientado a hardware AMD Strix Halo y expone una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada y experimental: el propio autor lo marca como "draft runtime", con un commit concreto de `loom-port` y sin evidencia de validacion de correctitud (las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"). Es util para quien quiera evaluar el rendimiento del stack Loom frente a llama.cpp ROCm en Strix Halo, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun nomenclatura `35B-A3B`; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF soporta hasta 65.536 en la configuracion de llama.cpp (`-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos (MoE) de 35B parametros totales con 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Uncensored" indica un afinado posterior orientado a eliminar comportamientos de rechazo, pero no se documentan los datos ni el metodo de ese afinado.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila programas especificos para el GGUF y los sirve con `loom-serve` sobre ROCm. Segun las mediciones del autor en Strix Halo a 85 W, Loom supera a llama.cpp ROCm en decodificacion (+8 % en prompt corto y 2k de contexto, +14 % en 32k) pero es mucho mas lento en prefill (-76 % a -78 % en documentos de 1k a 32k tokens). No se usa decodificacion especulativa en ninguna de las dos partes.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4, aunque no verificadas en este paquete (el campo `reasoning / thinking` figura como "not determined").
- Tool calling / function calling: no determinado.
- Soporte de agentes y razonamiento multi-paso: no determinado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Modo de razonamiento con etiquetas think: no determinado.
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD Strix Halo: usar el paquete para medir decodificacion y prefill de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, tal como documenta el autor.
- Generacion de texto en local sobre APUs Strix Halo: el modelo de 35B con 3B activos en Q4_K_M cabe en la memoria unificada de estas APUs y ofrece decodificacion de ~46-47 tok/s en el preset de Loom.
- Prototipado de asistentes conversacionales sin filtros de rechazo: para experimentos de investigacion donde se necesite un modelo que no aplique politicas de rechazo por defecto, siempre con supervision humana.
- Procesamiento de documentos largos de hasta ~40k tokens en una sola peticion: util para resumen o extraccion sobre textos extensos, aunque el prefill lento (~250 tok/s) penaliza la latencia inicial.
- Integracion en pipelines internos via API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptadores, con la limitacion de una sola peticion concurrente.
- Banco de pruebas para desarrollo de kernels y compiladores: el paquete sirve como caso de prueba para validar la generacion de kernels de `loom-port` sobre un MoE cuantizado en Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son de rendimiento del runtime en AMD Strix Halo (DevLab Dispatch, limite de 85 W, mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto (tok/s) | 47,0 | +8 % |
| Decodificacion, contexto 2k (tok/s) | 46,3 | +8 % |
| Decodificacion, contexto 32k (tok/s) | 45,9 | +14 % |
| Prefill, documento 1k (tok/s) | 247,3 | -76 % |
| Prefill, documento 2k (tok/s) | 248,4 | -77 % |
| Prefill, documento 8k (tok/s) | 246,4 | -78 % |
| Prefill, documento 16k (tok/s) | 251,4 | -77 % |
| Prefill, documento 32k (tok/s) | 251,2 | -77 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

La comparacion se hizo contra llama.cpp ROCm `llamacpp-rocm/b1412` con los argumentos `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos motores. Medicion del 2026-12-20 en un runner X2-LA03-S02-D04.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB de pesos, mas el overhead de contexto (hasta 65.536 tokens en llama.cpp, 40.960 en Loom).
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado; el runtime es ROCm (`amdgpu://`), por lo que no hay soporte documentado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no se documenta compatibilidad con GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (aunque el GGUF subyacente si es compatible con llama.cpp).
- Latencia y throughput: ~47 tok/s de decodificacion y ~250 tok/s de prefill en Strix Halo a 85 W con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd-Qwen4-35B-A3B-Uncensored-loom (este) | 35B MoE, 3B activos | 40.960 (Loom) / 65.536 (GGUF) | MIT | Paquete Loom para AMD Strix Halo | Runtime draft, sin validacion de correctitud |
| hletrd/Qwen4-35B-A3B-Uncensored-GGUF | 35B MoE, 3B activos | 65.536 | MIT (segun este paquete) | GGUF generico | Mismo checkpoint sin empaquetar; sirve en llama.cpp |
| Qwen4-35B-A3B (base upstream) | 35B MoE, 3B activos | no disponible | no disponible | no disponible | Modelo original con filtros; soporta imagen |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` commit `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantia de que las salidas coincidan con la matematica exacta del modelo.
- Modelo "uncensored": el afinado elimina filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino; requiere supervision y politicas de uso claras.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo sin filtros, la probabilidad de afirmaciones no verificadas puede ser mayor.
- Contexto limitado a 40.960 tokens en el preset Loom y concurrencia de 1 peticion, lo que restringe su uso en servicios con carga concurrente.
- Prefill lento (-76 % a -78 % frente a llama.cpp): inadecuado para cargas con documentos largos y requisitos de baja latencia inicial.
- Sin soporte de imagen en Loom, aunque el modelo upstream la tenga.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento multilingue.
- Licencia MIT declarada por el empaquetador, pero no se verifica la licencia del checkpoint base ni del modelo original.
- Solo 99 descargas y 0 likes; sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50564481671
