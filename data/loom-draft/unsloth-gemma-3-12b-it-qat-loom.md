# loom-draft/unsloth-gemma-3-12b-it-qat-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-qat-loom` es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf` de Unsloth, derivado de Gemma 3 12B Instruct con Quantization-Aware Training (QAT) de Google. No es un modelo nuevo ni un fine-tuning: el autor (loom-draft) ha generado los programas de ejecución con la herramienta `loom-port` a partir del GGUF sin modificar, orientados al runtime AMD Loom sobre GPUs Strix Halo (APUs Ryzen AI Max con memoria unificada).

Su relevancia es de infraestructura más que de modelado: permite servir un Gemma 3 12B cuantizado a Q4_K_XL sobre ROCm mediante el stack `hrx-loom`/`loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. El paquete está marcado explícitamente como *draft runtime*: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

Al tratarse de una envoltura de despliegue, las especificaciones del modelo subyacente (arquitectura, contexto, licencia del modelo base) no están documentadas en la información disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Gemma 3 12B Instruct, checkpoint GGUF de Unsloth) |
| Parametros totales | 12B (segun el identificador del modelo base `gemma-3-12b-it-qat`) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | GGUF Q4_K_XL (UD-Q4_K_XL); el preset de Loom se sirve como `q4_0-unquantized` |
| Idiomas soportados | No disponible |
| Licencia | MIT (etiqueta del repo Loom); la licencia del modelo base Gemma no se detalla en la informacion disponible |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `model.json` (formato de despliegue de Loom) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (ROCm) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: el paquete es una traduccion del GGUF `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf` a programas `.loom` mediante `loom-port` (commit `85a695125d`), generados sin LLM en el bucle y compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime propios. El checkpoint de origen es el QAT de Unsloth sobre Gemma 3 12B Instruct, es decir, un modelo ajustado con cuantizacion consciente durante el entrenamiento para reducir la perdida de calidad al pasar a 4 bits; los detalles de dataset, numero de tokens y si hubo RLHF/DPO no se incluyen en la informacion proporcionada.

La innovacion tecnica del paquete es el propio runtime: `loom-serve` expone un servidor HTTP con API estilo OpenAI, con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y de reserva fija del pool de memoria (`--pool_backing=fixed`) en lugar de crecimiento elastico. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda descartada (`n/a`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con limite de 4.096 tokens de salida.
- Procesamiento de prompts largos: el benchmark mide prefill con documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: no aplicable segun la tabla de caracteristicas del paquete.
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no determinada.
- Muestreo (sampling): no determinado.
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre ROCm y expone un endpoint compatible con OpenAI, por lo que cualquier cliente que hable ese protocolo puede conectarse sin cambios de codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y prefill medido de 357 a 396 tok/s en documentos de 1k a 32k tokens, es viable resumir o extraer informacion de contratos, informes o expedientes completos en una sola peticion.
- Evaluacion comparativa de runtimes en hardware ROCm: el paquete incluye mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1413` en el mismo runner, lo que permite reproducir la comparativa con el mismo GGUF y los mismos prompts.
- Generacion de codigo y texto en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm y memoria unificada, ofrece una alternativa para desarrolladores con hardware AMD que no pueden usar stacks CUDA.
- Prototipado de aplicaciones de IA en local con presupuesto de memoria reducido: la cuantizacion Q4_K_XL del checkpoint QAT de Unsloth reduce el peso del modelo a ~4 bits por parametro manteniendo el ajuste consciente de cuantizacion.
- Servicio de chat de un solo usuario en estaciones de trabajo: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o herramienta interna de baja concurrencia.
- Integracion en pipelines de prueba de nuevos kernels: el paquete documenta puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) para validar los kernels generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D05, limite de potencia de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, los mismos prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 26.4 | -1 % |
| Decode tok/s, contexto 2k | 25.3 | +7 % |
| Decode tok/s, contexto 32k | 20.7 | +10 % |
| Prefill tok/s, documento 1k | 376.6 | -47 % |
| Prefill tok/s, documento 2k | 395.9 | -47 % |
| Prefill tok/s, documento 8k | 386.7 | -50 % |
| Prefill tok/s, documento 16k | 379.4 | -50 % |
| Prefill tok/s, documento 32k | 357.7 | -50 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | n/a | n/a |

Notas de metodologia: valores medianos de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; un margen dentro de +-3 % se considera empate; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; roofline no calculado. Medicion del 2026-12-20 sobre Linux con `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`), fuente: DevLab Dispatch run 50659472279.

Puertas de correccion: las cuatro puertas documentadas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se publica una cifra concreta. El modelo base es de 12B parametros en cuantizacion Q4_K_XL (~4 bits por peso), lo que situa el peso del checkpoint en torno a 7-8 GB, pero la informacion proporcionada no lo confirma.
- Hardware medido: AMD Strix Halo (APU con memoria unificada) en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: exclusivamente AMD con ROCm en el estado actual del paquete; no se documenta soporte en NVIDIA ni en GPUs de consumo discretas.
- Cabe en GPU de consumo: no disponible; el unico hardware validado es Strix Halo.
- Despliegue: Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-12b-it-qat-loom`) o `loom-serve` directo, previa instalacion de `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`. Para este paquete concreto es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no lo sirven.
- Throughput estimado: 26.4 tok/s de decode en prompt corto, 25.3 tok/s con 2k de contexto y 20.7 tok/s con 32k; prefill entre 357.7 y 395.9 tok/s segun longitud del documento.
- Latencia: no se publica una cifra de latencia por peticion (solo throughput).
- Opciones adicionales: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa y `--pool_backing=fixed` para reserva fija de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-12b-it-qat-loom` | 12B | 40.960 tokens (preset Loom) | 26.4 tok/s decode corto; 357.7-395.9 tok/s prefill (Strix Halo) | MIT (paquete); base no detallada | Paquete draft, requiere `loom-serve` compilado desde commit |
| `unsloth/gemma-3-12b-it-qat-GGUF` (modelo base) | 12B | No disponible | No disponible | No disponible en la informacion | Publico en Hugging Face; ejecutable con llama.cpp, Ollama, etc. |
| llama.cpp ROCm `llamacpp-rocm/b1413` sirviendo el mismo GGUF | 12B | 65.536 configurado en el benchmark (`-c 65536`) | Decode entre -1 % y -10 % respecto a Loom; prefill ~47-50 % superior a Loom | Herramienta open source | Ampliamente disponible |
| Otros modelos de 12B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa significativa es frente al propio llama.cpp sobre el mismo GGUF y el mismo hardware: Loom gana en decode con contexto largo (+7 % a 2k, +10 % a 32k), empata en prompt corto (-1 %) y pierde claramente en prefill (-47 % a -50 %).

## Limitaciones y advertencias

- Estado draft: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas multiusuario.
- Sin soporte de tool calling, modo thinking, esfuerzo de razonamiento ni decodificacion especulativa en este paquete.
- Sin entrada de imagen, pese a que el modelo upstream Gemma 3 si la soporta.
- Entrada/salida de audio y opciones de muestreo sin determinar.
- Prefill notablemente mas lento que llama.cpp ROCm (-47 % a -50 %), lo que penaliza cargas con prompts muy largos.
- Licencia: el paquete declara MIT, pero la licencia y las condiciones de uso comercial del modelo base Gemma 3 no se detallan en la informacion disponible; conviene verificarlas antes de uso en produccion.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; son heredados del modelo base Gemma 3 12B Instruct.
- Idiomas soportados: no disponibles.
- Tamano del repo reportado como 0.0 GB, incoherente con un modelo de 12B en Q4; probablemente los pesos se descargan por separado con `loom-fetch`.
- Mediciones tomadas en runners DevLab que varian entre sesiones y con limite de 85 W, por lo que los numeros no son directamente extrapolables a otros equipos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-12b-it-qat-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50659472279
