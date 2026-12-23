# loom-draft/unsloth-Phi-4-mini-instruct-loom

## Resumen

`loom-draft/unsloth-Phi-4-mini-instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) que empaqueta el checkpoint GGUF `Phi-4-mini-instruct-Q4_K_M.gguf` de `unsloth/Phi-4-mini-instruct-GGUF`, es decir, el modelo Phi-4-mini-instruct de Microsoft cuantizado a Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime `ROCm/hrx-system`.

El interes no esta en el modelo base, sino en el runtime: Loom es un motor de inferencia alternativo a llama.cpp orientado a GPUs AMD (en concreto Strix Halo, APU con memoria unificada). El paquete incluye mediciones comparativas frente a llama.cpp ROCm b1413 sobre el mismo GGUF y el mismo hardware, con resultados que van desde un -5 % en decodificacion de prompt corto hasta un +88 % en decodificacion con 32k de contexto.

Es relevante ahora porque documenta una via de ejecucion de modelos pequenos (Phi-4-mini, familia de ~3.8B parametros) en hardware AMD de consumo con memoria unificada, un nicho donde las alternativas maduras (CUDA, llama.cpp) tienen menos recorrido. El estado es de borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: Phi-4-mini-instruct, transformer decoder-only) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`); no se publican safetensors en este repo |

Datos adicionales del repo: tamano del repo 0.0 GB, 53 descargas, 0 likes, creado el 2026-12-17 y actualizado el 2026-12-20. Modelo base declarado: `unsloth/Phi-4-mini-instruct-GGUF`.

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base en la informacion disponible. Lo unico documentado es el pipeline de empaquetado: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios del proyecto.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: Loom compila kernels especificos para el GGUF y expone una API compatible con OpenAI (`/v1/chat/completions`). El preset habilita espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda descartada en las mediciones.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens segun el preset (`max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Modo de razonamiento o thinking: no aplicable segun el autor (no hay etiquetas think en este paquete).
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no aplicable. Entrada o salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores. Encaja en escenarios de privacidad donde no se quiere sacar el trafico a la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de contratos, informes o expedientes que caben en una sola ventana. La comparativa muestra que Loom mantiene 26,9 tok/s de decodificacion a 32k de contexto, un +88 % frente al mejor llama.cpp medido, lo que hace viable la tarea en hardware integrado.
- Prototipado de agentes y pipelines de tool calling: aunque el soporte de tool calling figura como "no determinado", el endpoint es compatible con OpenAI y permite integrar el modelo en frameworks que ya hablan ese protocolo; conviene validar el comportamiento de llamadas a herramientas antes de llevarlo a produccion.
- Evaluacion de motores de inferencia en AMD: el paquete incluye `info.json` con吞吐 raw y metodologia reproducible (DevLab Dispatch, run 50666104825), por lo que sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y las mismas prompts.
- Generacion de codigo asistida en IDE local: un modelo de la familia Phi-4-mini con 4.096 tokens de salida maxima cubre autocompletado y explicacion de fragmentos; la latencia de prefill medida (2.561,8 tok/s en documentos de 1k) favorece ciclos interactivos con prompts cortos.
- Clasificacion y extraccion por lotes en el borde: con una sola peticion concurrente y memoria unificada, el despliegue encaja en tareas de procesamiento secuencial de tickets, correos o formularios donde el throughput no es critico pero si el coste energetico (mediciones a 85 W de limite de potencia).
- Base para fine-tuning posterior: al estar bajo licencia MIT y derivar de un GGUF de Unsloth, el paquete puede servir como referencia de despliegue tras adaptar el modelo base, aunque el repo en si no incluye pesos en safetensors.

## Benchmarks y rendimiento

El autor publica una comparativa de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo (X2-LA03-S02-D03, limite de 85 W) y las mismas prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 72,4 | -5 % | no calculado |
| Decode tok/s, contexto 2k | 66,1 | +7 % | no calculado |
| Decode tok/s, contexto 32k | 26,9 | +88 % | no calculado |
| Prefill tok/s, documento 1k | 2.561,8 | +7 % | no calculado |
| Prefill tok/s, documento 2k | 2.526,3 | +7 % | no calculado |
| Prefill tok/s, documento 8k | 1.967,8 | -1 % | no calculado |
| Prefill tok/s, documento 16k | 1.481,8 | -7 % | no calculado |
| Prefill tok/s, documento 32k | 988,7 | -12 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de +-3 % se considera empate; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build, sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna de las filas de un solo stream. El roofline no se calculo.

Puertas de correccion declaradas por el autor: `kernel_tests`, `golden`, `compare` y `kl` figuran todas como "sin evidencia" en la informacion disponible.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de la familia Phi-4-mini; el preset sirve hasta 40.960 tokens de contexto, lo que domina el consumo de memoria. El runtime usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU recomendadas segun la informacion disponible: AMD Strix Halo (APU con memoria unificada), unico hardware sobre el que se han publicado mediciones (runner DevLab Dispatch X2-LA03-S02-D03).
- Compatibilidad con GPU de consumo: el paquete esta construido contra `ROCm/hrx-system` y el backend `amdgpu://`; no hay datos de ejecucion en GPUs NVIDIA ni en GPUs AMD discretas distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` de `hrx-loom` 0.3.0 (con la salvedad de que las versiones publicadas no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-Phi-4-mini-instruct-loom`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete concreto; para llama.cpp habria que usar el GGUF base de Unsloth directamente.
- Latencia y throughput estimados: decodificacion de 72,4 tok/s con prompt corto y 26,9 tok/s a 32k de contexto; prefill de 2.561,8 tok/s en 1k y 988,7 tok/s en 32k, medidos a 85 W en Strix Halo con espera activa habilitada. La espera activa consume CPU mientras hay trabajo en GPU en vuelo.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Phi-4-mini-instruct-loom` | no disponible (base Phi-4-mini) | 40.960 tokens por peticion | 72,4 tok/s decode corto; 26,9 tok/s decode 32k (Strix Halo, 85 W) | MIT | GGUF empaquetado en Loom; runtime en borrador |
| `unsloth/Phi-4-mini-instruct-GGUF` (modelo base del paquete) | no disponible en la informacion | depende del runtime; 65.536 en la comparativa | referencia llama.cpp ROCm b1413 sobre el mismo hardware | MIT (heredada) | GGUF directo, sirvible con llama.cpp/Ollama |
| llama.cpp ROCm `b1413` sirviendo el mismo GGUF | identico | 65.536 con `-c 65536` | base de comparacion: Loom gana +88 % en decode 32k y pierde hasta -12 % en prefill 32k | MIT (del modelo) | build publico, ampliamente desplegado |
| Lemonade (cliente de despliegue) | no aplica | no aplica | no puede servir este paquete todavia segun el autor | no disponible | `lemonade pull` documentado pero bloqueado por version de runtime |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte explicitamente de que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`, lo que introduce fragilidad de version y coste de compilacion con Bazel.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia". No hay verificacion publicada de que las salidas coincidan token a token con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto en f32.
- Concurrencia limitada a 1 peticion simultanea; la fila de 4 streams no se midio, por lo que no hay datos de escalado bajo carga.
- Tool calling y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion sin validacion previa.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, de modo que no se puede acelerar la decodificacion por esa via.
- Cobertura de hardware muy estrecha: solo hay mediciones en Strix Halo a 85 W; el rendimiento en otras GPUs AMD o en NVIDIA no esta documentado.
- El margen frente a llama.cpp es negativo en prefill de contextos largos (-7 % en 16k, -12 % en 32k) y en decodificacion de prompt corto (-5 %), por lo que Loom no es uniformemente mejor.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja; en equipos con CPU limitada o en cargas concurrentes puede ser contraproducente.
- El paquete fija `max_tokens` a 4.096 en el preset, inferior a lo que el modelo base podria generar con otra configuracion.
- Sesgos conocidos y riesgo de alucinacion del modelo base: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, sin restriccion documentada para uso comercial; conviene verificar la licencia del modelo base de Microsoft y de los pesos de Unsloth antes de redistribuir.
- El repo ocupa 0.0 GB segun Hugging Face, lo que sugiere que los artefactos pueden no estar completos o se sirven por otra via; verificar antes de depender de el.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Phi-4-mini-instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50666104825

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video de Atlassian) y a la marca de ropa Loom France, sin relacion con este proyecto. No se han encontrado enlaces adicionales relevantes al runtime o al modelo.
