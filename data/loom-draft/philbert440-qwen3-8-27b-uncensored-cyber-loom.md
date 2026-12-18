# loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom

## Resumen

`loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Uncensored-Cyber-Q4_K_M.gguf` del autor philbert440, sin modificar los pesos. Lo publica el usuario loom-draft y esta pensado para ejecutarse en GPU AMD Strix Halo mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI.

El modelo subyacente es un Qwen de 27.000 millones de parametros en cuantizacion Q4_K_M, con una variante "Uncensored-Cyber" (sin datos publicados sobre el proceso de ajuste). El paquete Loom aporta programas `.loom` generados automaticamente con `loom-port` (sin LLM en el bucle) y una tarjeta `model.json`, junto con mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware.

Su relevancia es acotada pero tecnica: sirve como ejemplo de empaquetado de un GGUF para el stack Loom en AMD y como referencia de rendimiento (prefill y decode) en Strix Halo. El estado es de borrador ("draft runtime") y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen; detalles de capas y atencion no publicados en la informacion) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del checkpoint base mas alla de su denominacion Qwen3.8-27B. El paquete Loom no modifica los pesos: genera programas `.loom` que ejecutan el GGUF original sobre el runtime hrx-system. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni tecnicas de ajuste del checkpoint "Uncensored-Cyber".

El componente tecnico destacable del paquete es el propio runtime: Loom compila kernels especificos para AMD y ofrece espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). Segun la model card, no hay head MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tamano de contexto de 40.960 tokens por peticion.
- Limite de salida de 4.096 tokens por defecto (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo aguas arriba si la soporta, segun la model card).
- Entrada/salida de audio: no aplica.
- Estrategia de muestreo: no determinada.

## Casos de uso

- Chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambiar el codigo de aplicacion.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite introducir documentos extensos (informes, contratos, codigo) en una sola peticion, con prefill medido en torno a 495 tok/s en documentos de 2k-8k.
- Asistencia a la programacion en entornos aislados: con un modelo de 27B en Q4_K_M cabe en memoria unificada de Strix Halo y puede usarse como asistente local en pipelines de desarrollo sin depender de la nube.
- Evaluacion de runtimes de inferencia: sirve como caso de prueba para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y hardware, con metricas de decode y prefill publicadas.
- Prototipos de agentes conversacionales: la API estilo OpenAI facilita conectar orquestadores existentes, aunque el tool calling no esta determinado y la concurrencia es de 1 peticion.
- Investigacion sobre modelos sin censura: el checkpoint "Uncensored-Cyber" puede usarse para estudios de comportamiento en dominios sensibles, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm (`llamacpp-rocm/b1411`), mismo GGUF y mismas peticiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,7 | +1 % |
| Decode, contexto 2k | 11,5 | +0 % |
| Decode, contexto 32k | 9,8 | -4 % |
| Prefill, documento 1k | 474,7 | +39 % |
| Prefill, documento 2k | 494,9 | +40 % |
| Prefill, documento 8k | 495,6 | +39 % |
| Prefill, documento 16k | 439,5 | +28 % |
| Prefill, documento 32k | 372,8 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: medianas de 3 sesiones, sin drafting en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-18 en runner X2-LA03-S01-D08. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: un modelo de 27B en Q4_K_M ocupa aproximadamente 15-17 GB de pesos; con contexto de 40.960 tokens y cache KV se requiere mas memoria, aunque el paquete no publica cifra exacta.
- GPU objetivo: AMD Strix Halo (memoria unificada), segun las mediciones del autor.
- GPU consumer: no se indica compatibilidad con NVIDIA ni con GPU AMD discretas; el paquete esta orientado a `amdgpu://` en Strix Halo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 con backports del commit `c78994a957` de loom-port) o Lemonade mediante `lemonade pull`.
- Nota importante: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: decode de 9,8-11,7 tok/s segun contexto; prefill de 372-496 tok/s segun tamano del documento (medido en Strix Halo a 85 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| philbert440-Qwen3.8-27B-Uncensored-Cyber-loom (este) | 27B | 40.960 tokens (preset Loom) | Decode 9,8-11,7 tok/s; prefill 372-496 tok/s en Strix Halo | MIT | Paquete Loom en HF |
| philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF | 27B | no disponible | no disponible | no disponible en la informacion | GGUF en HF |
| llama.cpp ROCm (motor, no modelo) | no aplica | 65.536 configurado en el benchmark | Decode y prefill similares a Loom (margen +-4 % en decode, hasta -40 % en prefill) | MIT (llama.cpp) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete esta marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que no hay garantia publicada de equivalencia numerica con llama.cpp.
- Tool calling, modo thinking, esfuerzo de razonamiento y estrategia de muestreo no estan determinados.
- La entrada de imagen no esta soportada por Loom aunque el modelo aguas arriba la tenga.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- La variante "Uncensored-Cyber" implica ausencia de filtros de seguridad; puede generar contenido sensible o inapropiado. El uso en produccion exige controles externos y evaluacion legal.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles.
- El repo tiene 0.0 GB y 69 descargas: es un artefacto de borrador con poca validacion externa.
- La licencia MIT aplica al paquete; no se especifica la licencia del checkpoint base en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom
- Checkpoint base GGUF: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50222821860
