# loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL.gguf` publicado por Unsloth, derivado a su vez de Qwen3-Coder-30B-A3B-Instruct de Qwen. El paquete lo genera `loom-port` de forma automática, sin intervención de un LLM en el bucle, y está orientado a ejecutar el modelo sobre GPUs AMD mediante el runtime ROCm/hrx-system.

El modelo base es un transformer de mezcla de expertos (MoE) con 30 000 millones de parámetros totales y 3 000 millones activos por token, especializado en generación de código. El interés de esta ficha no reside en el modelo en sí, sino en el empaquetado: permite servir el GGUF sin modificar en el runtime Loom con una API compatible con OpenAI y unas cifras de rendimiento medidas frente a llama.cpp ROCm en hardware AMD Strix Halo.

Se trata de un borrador de runtime: los programas publicados se generaron contra una revisión concreta de `loom-port` y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit. Es un dato crítico para cualquier evaluador que quiera reproducir las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el modelo base Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 40 960 tokens por petición (preset de Loom); el modelo base admite contexto nativo mayor, no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y tarjeta `model.json`) |
| Modelo base | unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF |
| Tamaño del repositorio | 0,0 GB (los pesos se descargan con `loom-fetch`) |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4 096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es un port del checkpoint GGUF de Unsloth, que a su vez corresponde a Qwen3-Coder-30B-A3B-Instruct. El modelo base es un transformer MoE con 30B de parámetros totales y 3B activos, lo que reduce el coste de inferencia por token a pesar del tamaño del checkpoint. El cuantizado empleado, UD-Q4_K_XL (un cuantizado dinámico de 4 bits de Unsloth), reduce el peso en memoria a un tamaño apto para GPUs de consumo y APUs con memoria unificada.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Lo que sí describe la model card es el proceso de generación del paquete: `loom-port` en el commit `85a695125d`, construido contra ROCm/hrx-system `cffb8e5e85`, produce los programas `.loom` y la tarjeta `model.json` sin un LLM en el bucle. El runtime Loom compila y sirve esos programas sobre `amdgpu://`, con opciones de espera activa de completados (`completion_spin_ns=4294967295`) y de pool de memoria fijo (`--pool_backing=fixed`). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no se ha publicado un drafter para este modelo exacto.

## Capacidades

- Generación de texto y código en el modelo base Qwen3-Coder-30B-A3B-Instruct.
- Servidor HTTP con API compatible con OpenAI (`/v1/chat/completions`), con un máximo de 4 096 tokens de salida por petición.
- Contexto de 40 960 tokens por petición según el preset del paquete.
- Concurrencia de una única petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Modo de razonamiento o esfuerzo de razonamiento: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen y entrada o salida de audio: no aplicable.
- Multilingüismo: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la model card; dependen del modelo base.

## Casos de uso

- Asistencia de código en local sobre APU o GPU AMD: el paquete permite servir Qwen3-Coder-30B-A3B-Instruct en hardware Strix Halo con una API compatible con OpenAI, de modo que herramientas tipo IDE o CLI de chat pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambiar su cliente.
- Evaluación comparativa de runtimes: las métricas publicadas (decode y prefill a distintos tamaños de contexto frente a llama.cpp ROCm b1413) permiten usar este paquete como referencia para medir el rendimiento de Loom en un mismo GGUF y un mismo runner.
- Procesamiento de documentos largos en una sola petición: con 40 960 tokens de contexto por petición, el modelo puede recibir ficheros de código o documentación extensos y devolver análisis o resúmenes en una única llamada.
- Prototipado de asistentes de código en entornos con memoria unificada: el cuantizado Q4_K_XL y los 3B de parámetros activos del MoE reducen la presión de ancho de banda, lo que hace viable la inferencia interactiva en un equipo de escritorio con APU.
- Integración en pipelines de CI para revisión de parches: el servidor expone un endpoint estándar que puede invocarse desde scripts con `curl` o cualquier SDK compatible con OpenAI, siempre que se respete el límite de una petición concurrente.
- Reproducción de benchmarks en hardware AMD: la model card documenta el job de DevLab Dispatch (run 50670644403), el commit exacto del runtime y los argumentos de llama.cpp, lo que permite repetir la comparación de forma controlada.
- Investigación sobre compilación de kernels para ROCm: los programas `.loom` son artefactos generados por `loom-port` y pueden inspeccionarse para estudiar cómo se traduce un GGUF a kernels ejecutables en `amdgpu://`.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF y los mismos prompts. Mediana de 3 sesiones; margen dentro de ±3 % se considera empate.

| Métrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 87,5 | +11 % |
| Decode tok/s, contexto de 2k | 76,3 | +6 % |
| Decode tok/s, contexto de 32k | 26,0 | -29 % |
| Prefill tok/s, documento de 1k | 1542,9 | -6 % |
| Prefill tok/s, documento de 2k | 1641,3 | -1 % |
| Prefill tok/s, documento de 8k | 1444,2 | +0 % |
| Prefill tok/s, documento de 16k | 1015,7 | -10 % |
| Prefill tok/s, documento de 32k | 642,0 | -20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está pensado para el cuantizado UD-Q4_K_XL de un modelo de 30B, que ocupa del orden de 18-20 GB en memoria, aunque la model card no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (X2-LA05-S01-D06).
- Compatibilidad con GPU de consumo: el paquete está orientado a `amdgpu://` vía ROCm/hrx-system; no se documenta soporte para NVIDIA ni para GPUs de consumo AMD discretas.
- Despliegue: `loom-serve` desde `hrx-loom` (pipx install "hrx-loom[hf]==0.3.0") o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom`), con la advertencia de que las versiones publicadas no sirven estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Opciones de runtime: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completados, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: 87,5 tok/s de decode con prompt corto, 76,3 tok/s con contexto de 2k y 26,0 tok/s con contexto de 32k; prefill entre 642 y 1641 tok/s según el tamaño del documento.
- Limitación de concurrencia: una sola petición simultánea; la fila de 4 streams quedó sin medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B-Instruct en Loom, Q4_K_XL) | 30B totales / 3B activos | 40 960 tokens por petición en el preset | MIT | Hugging Face, runtime Loom en borrador |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF | 30B totales / 3B activos | no disponible en la información proporcionada | MIT | GGUF directo, compatible con llama.cpp |
| llama.cpp ROCm b1413 sobre el mismo GGUF | 30B totales / 3B activos | 65 536 tokens configurados con `-c 65536` | MIT | Runtime estable, ampliamente usado |
| Qwen3-Coder-30B-A3B-Instruct original (formato completo) | 30B totales / 3B activos | no disponible en la información proporcionada | MIT | Pesos completos en Hugging Face |

La diferencia entre este paquete y llama.cpp sobre el mismo GGUF se limita al runtime: Loom gana en decode con contexto corto y medio (+11 % y +6 %) y pierde de forma clara en contextos largos (-29 % a 32k) y en prefill de documentos grandes (-10 % a 16k, -20 % a 32k). llama.cpp ofrece además mayor concurrencia (el paquete Loom limita a una petición) y un ecosistema estable, mientras que Loom se encuentra en estado de borrador.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra `loom-port` `85a695125d` y ROCm/hrx-system `cffb8e5e85`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay validación publicada de que las salidas coincidan con la implementación de referencia de llama.cpp.
- Concurrencia limitada a una petición; no hay medición de 4 streams agregados.
- Sin decodificación especulativa: el GGUF no trae cabeza MTP y no hay drafter publicado para este modelo.
- Rendimiento degradado en contextos largos: -29 % en decode a 32k y -20 % en prefill a 32k frente a llama.cpp.
- Tool calling y muestreo figuran como "no determinado" en la model card.
- El paquete está atado a hardware AMD (`amdgpu://` vía ROCm/hrx-system); no se documenta funcionamiento en NVIDIA ni en CPU.
- Los sesgos conocidos del modelo base no están documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; es una característica general de los modelos de lenguaje y debe mitigarse con validación en producción.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin comprobación.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Coder-30B-A3B-Instruct y del cuantizado de Unsloth antes de desplegar.
- El repositorio tiene tamaño 0,0 GB: los pesos no están incluidos y se descargan con `loom-fetch`, lo que añade una dependencia de red en el despliegue.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Job de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50670644403
