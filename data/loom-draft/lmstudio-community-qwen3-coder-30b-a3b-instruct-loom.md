# loom-draft/lmstudio-community-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio publica un paquete Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`, distribuido originalmente por `lmstudio-community`. El paquete ha sido generado con la herramienta `loom-port` (sin LLM en el bucle) y esta orientado a la ejecucion del modelo sobre hardware AMD Strix Halo mediante el runtime `hrx-loom`. El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, especializado en generacion de codigo y tareas agenticas.

La relevancia de este repositorio no reside en el modelo en si (que ya existe en formato GGUF en otros sitios), sino en que proporciona una via de despliegue alternativa a llama.cpp para GPUs integradas AMD Strix Halo, con mediciones de rendimiento comparativas publicadas por el autor. El paquete se distribuye bajo licencia MIT, declara un contexto de 40.960 tokens por peticion y una concurrencia de una peticion simultanea en la configuracion predefinida.

Conviene senalar que el propio autor lo etiqueta como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada del modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); el GGUF base soporta contextos mayores segun llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-Coder-30B-A3B-Instruct, es un transformer decoder-only con arquitectura Mixture-of-Experts: 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Esta especializado en generacion de codigo, razonamiento sobre codigo y flujos agenticos con tool calling. Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Lo que anade este repositorio es una capa de despliegue: `loom-port` traduce el GGUF a programas `.loom` que el runtime `hrx-loom` ejecuta sobre GPUs AMD (en concreto Strix Halo). El autor indica que la generacion se hizo con la herramienta sola, sin LLM en el bucle, y que el checkpoint GGUF no se ha modificado. El runtime permite activar espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y asignacion fija de memoria (`--pool_backing=fixed`), parametros usados en las mediciones publicadas.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento sobre codigo y tareas de programacion multi-lenguaje (heredado del modelo base).
- Capacidades agenticas y multi-paso propias de la familia Qwen3-Coder (heredadas del modelo base).
- Tool calling / function calling: el autor lo marca como "not determined" en la tabla de features del paquete Loom, aunque el modelo base lo soporta.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en el preset Loom.
- Concurrencia: 1 peticion simultanea en el preset.
- Limite de salida: 4.096 tokens (`max_tokens` del preset).
- Sin modo de razonamiento explicito (marcado como "not applicable" en el paquete).
- Sin decodificacion especulativa (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).
- Sin entrada de imagen ni audio (marcado como "not applicable").
- Muestreo: "not determined" en la tabla de features.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo AMD Strix Halo: el paquete esta pensado para ejecutarse en GPUs integradas de esa familia, con una API compatible con OpenAI que permite conectar editores y asistentes tipo IDE sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: el modelo base Qwen3-Coder esta orientado a codigo y el endpoint `/v1/chat/completions` facilita integrarlo en scripts de generacion de tests, documentacion o refactorizacion.
- Analisis de documentos de hasta 40k tokens: el preset Loom admite 40.960 tokens de contexto por peticion, adecuado para revisar ficheros de codigo largos o documentacion tecnica extensa.
- Evaluacion comparativa de runtimes de inferencia: el repositorio incluye mediciones frente a llama.cpp ROCm/Vulkan sobre el mismo GGUF y el mismo hardware, lo que lo hace util para decidir entre motores de ejecucion.
- Despliegue de un asistente agentico con tool calling en entorno local: aunque el paquete marca tool calling como "not determined", el modelo base lo soporta y el endpoint expuesto es compatible con clientes que lo utilizan.
- Prototipado de aplicaciones de chat sobre AMD Strix Halo con Lemonade: el flujo de instalacion documentado (`lemonade pull ...`) permite levantar el modelo con un comando una vez disponible el runtime compatible.
- Benchmark de rendimiento de GPUs integradas: las cifras de decode y prefill publicadas (81,2 tok/s en decode corto, 1.448,9 tok/s en prefill de 2k) sirven como referencia para validar configuraciones de hardware.

## Benchmarks y rendimiento

El autor publica mediciones del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre el mismo GGUF, mismo hardware (AMD DevLab Dispatch Strix Halo, limite de 85 W) y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 81,2 | +8 % |
| Decode tok/s, contexto 2k | 71,4 | +2 % |
| Decode tok/s, contexto 32k | 25,4 | -30 % |
| Prefill tok/s, documento 1k | 1.399,4 | -13 % |
| Prefill tok/s, documento 2k | 1.448,9 | -10 % |
| Prefill tok/s, documento 8k | 1.305,8 | -8 % |
| Prefill tok/s, documento 16k | 921,9 | -17 % |
| Prefill tok/s, documento 32k | 612,2 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia declarada: mediana de 3 sesiones, sin ajuste fino en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, y margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El autor indica que el margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de rendimiento del runtime, no del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el paquete usa el GGUF Q4_K_M de un modelo de 30B, que en la practica ronda los 17-19 GB de pesos, pero el autor no publica una cifra de VRAM.
- GPU objetivo: AMD Strix Halo (GPUs integradas de la familia Ryzen AI Max). Las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU consumer: el paquete esta orientado a Strix Halo, no a GPUs NVIDIA consumer; no hay datos para RTX 4090, A100 o H100 en la informacion disponible.
- Opciones de despliegue: `hrx-loom` (`loom-serve`) y Lemonade. El autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: ver tabla de benchmarks (81,2 tok/s decode corto, 1.448,9 tok/s prefill 2k en Loom sobre Strix Halo a 85 W).
- Requisito de memoria: el preset recomienda `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (GGUF Q4_K_M via lmstudio-community) | 30B totales / 3B activos | 40.960 tokens en preset Loom; mayor en llama.cpp | MIT | Hugging Face | Modelo base de este paquete; se ejecuta con llama.cpp, LM Studio y otros motores GGUF |
| Este paquete Loom | 30B totales / 3B activos | 40.960 tokens por peticion | MIT | Hugging Face (109 descargas) | Mismo GGUF, empaquetado para `hrx-loom` en AMD Strix Halo; runtime en estado draft |
| llama.cpp ROCm/Vulkan (motor, no modelo) | no aplica | configurable | MIT | GitHub | Referencia de comparacion del autor; mejor rendimiento en prefill y en contexto 32k segun sus mediciones |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros Qwen3-Coder o modelos de codigo de 30B) en terminos de calidad o benchmarks.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Rendimiento inferior a llama.cpp en contexto largo: el autor reporta un -30 % en decode a 32k y entre -8 % y -23 % en prefill de 1k a 32k.
- Concurrencia limitada a 1 peticion simultanea en el preset; el rendimiento con 4 streams no se ha medido.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Tool calling marcado como "not determined" en la tabla de features del paquete, aunque el modelo base lo soporta.
- Muestreo marcado como "not determined".
- Contexto limitado a 40.960 tokens por peticion en el preset, frente a contextos mayores que el GGUF base puede soportar en otros motores.
- Puertas de correccion del paquete sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tabla de correctness.
- Hardware muy especifico: orientado a AMD Strix Halo; no hay datos de funcionamiento en otras GPUs.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Repositorio con 0,0 GB declarados y 0 likes: el paquete puede no estar completo o la medicion de tamano no refleja los pesos; conviene verificar antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Runtime `hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50160739108

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime Loom para AMD; no se han incluido por no ser relevantes.
