# loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom` es un paquete de inferencia en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `orcarouter_Qwen3.8-27B-Uncensored-Q4_K_M.gguf` de bartowski, derivado a su vez de un fine-tune sin censura del Qwen3.8-27B. No es un modelo nuevo: no se ha reentrenado ni cuantizado de nuevo, sino portado para el runtime Loom sobre GPUs AMD ROCm.

El interes de esta ficha es que documenta el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware (AMD Strix Halo, limite de 85 W). Loom entrega un prefill un 30 % superior en documentos de 1k-8k tokens y un decode un 21-24 % inferior, con soporte de API compatible con OpenAI y un contexto de 40.960 tokens por peticion.

Es un artefacto experimental (etiqueta `loom-draft`) con 89 descargas y 0 likes, sin evidencia de validacion de correctitud (`kernel_tests`, `golden`, `compare`, `kl` sin resultados). Su uso esta indicado para pruebas de evaluacion del runtime Loom, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; heredados de Qwen3.8-27B) |
| Parametros totales | 27B (segun nombre del modelo; configuracion exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); contexto total del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |
| Tamano del repo | 0,0 GB (reportado por Hugging Face) |
| Modelo base | bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF |
| Runtime | Loom sobre ROCm/hrx-system (build `4804a0259e`) |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen3.8-27B en su variante uncensored, del que no se dispone de detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. El checkpoint se distribuye en cuantizacion Q4_K_M, sin reentrenamiento ni recalibracion por parte de `loom-draft`.

El elemento diferencial del paquete es la capa de ejecucion: `loom-port` (commit `c78994a957`) compila los kernels y el preset de serve a partir del GGUF sin modificar el checkpoint. Loom expone un servidor compatible con `/v1/chat/completions` y permite activar espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fija (`--pool_backing=fixed`). No hay decodificacion especulativa habilitada: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo.

## Capacidades

- Generacion de texto y razonamiento conversacional a traves de la API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, util para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling: no determinado en la model card (`?`).
- Razonamiento / thinking mode: no determinado (`?`).
- Reasoning effort: no determinado (`?`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no determinado (`?`).
- Muestreo (sampling): no determinado (`?`).
- Decodificacion especulativa: no aplicable (sin MTP ni drafter).
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Casos de uso

- Evaluacion del runtime Loom sobre AMD Strix Halo: ejecutar el preset con `loom-serve` y comparar throughput de prefill y decode frente a llama.cpp ROCm con el mismo GGUF, tal como documenta la propia model card.
- Procesado de documentos largos en local: el prefill de 452,9 tok/s en documentos de 2k tokens y 348,7 tok/s en 32k permite ingerir contratos o informes extensos dentro de los 40.960 tokens de contexto antes de generar la respuesta.
- Asistente conversacional sin filtros en entorno de investigacion: el fine-tune uncensored evita rechazos en tareas de redaccion creativa o analisis de contenido sensible, con la advertencia de que no hay evaluacion de seguridad publicada.
- Desarrollo de aplicaciones cliente de la API OpenAI: al exponer `/v1/chat/completions`, se puede integrar con SDKs existentes (openai-python, LangChain, etc.) apuntando al `127.0.0.1:8080` de `loom-serve`.
- Pruebas de integracion en CI para runtimes ROCm: el paquete sirve como caso de prueba reproducible de `loom-fetch` + `loom-serve` en runners Strix Halo con limite de 85 W.
- Generacion de codigo y texto tecnico en local: el modelo base Qwen3.8-27B esta orientado a codigo, aunque el paquete no incluye benchmarks de HumanEval ni MMLU que lo confirmen.
- Inferencia en portatil o mini-PC con GPU integrada AMD: el preset esta pensado para Strix Halo, lo que permite servir un 27B en Q4_K_M sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D02, limite 85 W, Linux, 2026-12-17) frente a llama.cpp ROCm `llamacpp-rocm/b1410` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 9,9 | -21 % |
| Decode tok/s, contexto 2k | 9,8 | -21 % |
| Decode tok/s, contexto 32k | 8,4 | -24 % |
| Prefill tok/s, documento 1k | 434,1 | +30 % |
| Prefill tok/s, documento 2k | 452,9 | +31 % |
| Prefill tok/s, documento 8k | 453,7 | +30 % |
| Prefill tok/s, documento 16k | 406,7 | +20 % |
| Prefill tok/s, documento 32k | 348,7 | +12 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones por fila (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un 27B en Q4_K_M se situa tipicamente en el rango de 16-18 GB, pero no hay dato oficial en el paquete.
- GPU objetivo del preset: AMD Strix Halo (APU con memoria unificada), con limite de 85 W en las mediciones.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090 en la informacion proporcionada; el runtime es exclusivamente ROCm/AMD.
- Consumer GPU: el preset esta orientado a Strix Halo; no hay datos de ejecucion en GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (build desde `loom-port` commit `c78994a957`), Lemonade (`lemonade pull loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom`), y `loom-fetch` para descarga. llama.cpp ROCm se usa solo como referencia comparativa.
- Latencia y throughput: decode 8,4-9,9 tok/s y prefill 348,7-453,7 tok/s segun longitud de contexto, en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`) y pool fijo.
- Advertencia de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 27B | 40.960 tok por peticion | MIT | `.loom` + GGUF | Prefill +30 % vs llama.cpp; decode -21 % |
| bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF | 27B | no disponible | MIT | GGUF | Checkpoint origen, sin empaquetar; ejecutable en llama.cpp, Ollama, LM Studio |
| llama.cpp ROCm b1410 con el mismo GGUF | 27B | 65.536 tok configurados (`-c 65536`) | MIT | GGUF | Referencia de rendimiento en la comparativa; decode superior, prefill inferior |

No se dispone de datos de modelos comparables de la misma categoria (27B uncensored) en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete experimental (`loom-draft`): la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde el commit `c78994a957`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay garantia de que las salidas coincidan con la referencia de llama.cpp.
- Fine-tune uncensored: no hay evaluacion de seguridad publicada; el modelo puede producir contenido no filtrado y no se recomienda su uso en aplicaciones de cara al publico sin moderacion adicional.
- Concurrencia limitada a 1 peticion simultanea en el preset, lo que descarta escenarios de servidor con carga paralela.
- Salida maxima de 4.096 tokens por peticion, insuficiente para generacion de documentos largos en una sola llamada.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Tool calling, razonamiento y sampling sin determinar (`?`), lo que impide asumir soporte de agentes o function calling en produccion.
- Idiomas soportados no documentados.
- Rendimiento de decode un 21-24 % inferior a llama.cpp ROCm en el mismo hardware; Loom solo gana en prefill.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales no reflejadas en el paquete.
- Repo de 0,0 GB reportado por Hugging Face: posible inconsistencia con el tamano esperado de un 27B en Q4_K_M (en torno a 16 GB); conviene verificar los archivos antes de descargar.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50002300785

Nota: la busqueda web devolvio unicamente resultados de productos no relacionados (Loom, la herramienta de grabacion de pantalla de Atlassian, y la marca de ropa Loom), por lo que no se han incluido como enlaces relevantes.
