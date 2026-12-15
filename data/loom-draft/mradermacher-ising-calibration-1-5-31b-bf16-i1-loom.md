# loom-draft/mradermacher-Ising-Calibration-1.5-31B-BF16-i1-loom

## Resumen

`loom-draft/mradermacher-Ising-Calibration-1.5-31B-BF16-i1-loom` es un paquete de ejecución para AMD Loom, generado a partir del checkpoint GGUF `mradermacher/Ising-Calibration-1.5-31B-BF16-i1-GGUF` (concretamente la cuantización `Q4_K_M`). No se trata de un modelo nuevo: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El paquete está orientado a la GPU integrada AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y se distribuye bajo licencia MIT. El modelo subyacente se identifica en la model card como `Ising-Calibration-1.5-31B-BF16`, de aproximadamente 31.000 millones de parámetros, con una ventana de contexto configurada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es de infraestructura más que algorítmica: permite ejecutar el checkpoint GGUF original sin modificar sobre el stack ROCm/hrx-system de AMD, con servidor compatible con la API de OpenAI (`/v1/chat/completions`). Es un runtime en estado de borrador: la propia tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe en la informacion proporcionada) |
| Parametros totales | ~31B (segun el nombre del checkpoint: 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json` y `llm_config.json` |

Otros datos de la ficha del repositorio: ID `loom-draft/mradermacher-Ising-Calibration-1.5-31B-BF16-i1-loom`, autor `loom-draft`, 0 descargas, 0 likes, tamano del repositorio 0.0 GB, creado y actualizado el 2026-12-15. Modelo base declarado: `mradermacher/Ising-Calibration-1.5-31B-BF16-i1-GGUF`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente (no se indica si es un transformer denso, MoE o hibrido), ni los datos de entrenamiento, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documenta el proceso de calibracion al que alude el nombre "Ising-Calibration-1.5".

Lo que si se documenta es la capa de ejecucion: el paquete se genera con `loom-port` (commit `bbb57cca9b`) contra ROCm/hrx-system (commit `4804a0259e`), con backports de runtime propios de `loom-port`. El generador produce programas `.loom` y `weights.loom` a partir del GGUF sin modificar, junto con `model.json`, `model.json.lock` (con hashes sha256 de los ficheros fuente), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

La tarjeta menciona dos parametros de ejecucion relevantes: `completion_spin_ns=4294967295`, que activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica.

## Capacidades

- **Generacion de texto**: servida mediante API compatible con OpenAI (`/v1/chat/completions`), con un maximo de 4.096 tokens de salida por peticion.
- **Contexto largo**: 40.960 tokens por peticion.
- **Concurrencia**: 1 peticion concurrente.
- **Tool calling**: marcado como "not applicable" en la tabla de caracteristicas.
- **Razonamiento / thinking mode**: marcado como "not applicable"; el parametro de esfuerzo de razonamiento tampoco aplica.
- **Decodificacion especulativa**: marcada como "not applicable".
- **Entrada de imagen**: no soportada por Loom, aunque el modelo upstream si la tiene.
- **Entrada y salida de audio**: no soportadas por Loom, aunque el modelo upstream si las tiene.
- **Muestreo**: estado "no determinado"; la puerta de validacion de `sampling` (temperature, top_k, seed, min_p, penalizaciones) figura sin medir.
- **Multilingue**: no disponible en la informacion proporcionada.

## Casos de uso

- **Servidor local de chat en Strix Halo**: ejecutar un modelo de ~31B cuantizado a Q4_K_M directamente sobre la GPU integrada gfx1151 mediante `loom-serve`, exponiendo el endpoint `/v1/chat/completions` para clientes compatibles con OpenAI. Es el escenario para el que el paquete esta construido.
- **Integracion con Lemonade**: la tarjeta documenta `lemonade pull loom-draft/mradermacher-Ising-Calibration-1.5-31B-BF16-i1-loom` como via de instalacion, aunque advierte de que las versiones publicadas actualmente no pueden servir el paquete.
- **Evaluacion de runtime alternativo a llama.cpp**: el paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar Loom frente a llama.cpp sobre el mismo GGUF; util para ingenieros de sistemas que validan el backend ROCm.
- **Procesamiento de documentos de hasta ~40k tokens**: la ventana de 40.960 tokens permite tareas de resumen, extraccion o preguntas sobre documentos largos en una sola peticion, con la salvedad de que la concurrencia es de 1.
- **Prototipado de pipelines de inferencia en AMD**: util para equipos que quieren probar el stack hrx-system y el formato `.loom` antes de que maduren las versiones estables, con la contrapartida de tener que compilar `loom-serve` desde el commit indicado.
- **No recomendado para agentes con tool calling**: las capacidades de tool calling y bucle de agente figuran como no aplicables o sin medir, por lo que no es adecuado para flujos multi-paso con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete "no se han vuelto a medir" en Strix Halo (gfx1151), y todas las puertas de correccion aparecen con el estado "not yet re-measured".

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. El checkpoint es de ~31B en Q4_K_M; el paquete declara un pool de memoria de respaldo fijo (`--pool_backing=fixed`) cuyo tamano no se detalla en la informacion proporcionada.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma con la que se documenta el paquete.
- **GPU recomendadas**: no disponible; no se mencionan A100, H100 ni RTX 4090.
- **Consumer GPU**: el paquete esta pensado para la GPU integrada de Strix Halo; no hay datos sobre otras GPU de consumo.
- **Opciones de despliegue**: `loom-serve` (con `loom-fetch` para descargar el paquete) y Lemonade. No se mencionan vLLM, llama.cpp, Ollama ni TGI como servidores de este paquete (llama.cpp solo aparece como referencia de comparacion en las puertas de correccion).
- **Compilacion requerida**: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de `loom-port`, mientras no exista una release de hrx-loom con esa revision.
- **Latencia y throughput**: no disponible; las mediciones frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/...-i1-loom (este) | ~31B | 40.960 tokens | Paquete Loom (desde GGUF Q4_K_M) | MIT | Runtime en borrador; sin tool calling ni vision/audio en Loom |
| mradermacher/Ising-Calibration-1.5-31B-BF16-i1-GGUF | ~31B | no disponible | GGUF | MIT (heredada) | Checkpoint fuente; ejecutable con llama.cpp |
| Otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos |

La unica comparacion documentada en la tarjeta es frente a llama.cpp sobre el mismo GGUF, y sus mediciones no se han repetido para este paquete.

## Limitaciones y advertencias

- **Estado de borrador del runtime**: el paquete se genero contra un commit concreto de `hrx-system` con backports de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.
- **Sin evidencia de correccion**: todas las puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) figuran como "not yet re-measured"; la tarjeta indica que una puerta sin ejecucion registrada no constituye evidencia.
- **Sin benchmarks de rendimiento**: no hay mediciones de latencia ni throughput frente a llama.cpp para este paquete.
- **Capacidades ausentes en Loom**: entrada de imagen y audio no soportadas por el runtime, pese a que el modelo upstream si las tiene; tool calling, thinking mode y decodificacion especulativa marcados como no aplicables.
- **Concurrencia limitada**: 1 peticion concurrente y 4.096 tokens maximos de salida por peticion.
- **Muestreo no determinado**: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- **Riesgo de alucinacion y sesgos**: no disponible; no se documentan evaluaciones de sesgo ni de alucinacion del modelo subyacente.
- **Licencia**: MIT segun la tarjeta; conviene verificar la licencia del checkpoint fuente antes de uso comercial en produccion.
- **Idiomas**: no se especifican los idiomas soportados.
- **Tamano del repositorio**: la ficha declara 0.0 GB y 0 descargas, lo que sugiere un paquete recien publicado o incompleto en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Ising-Calibration-1.5-31B-BF16-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Ising-Calibration-1.5-31B-BF16-i1-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
