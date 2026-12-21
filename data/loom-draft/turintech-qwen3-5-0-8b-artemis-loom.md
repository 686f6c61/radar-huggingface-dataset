# loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom` es un paquete de despliegue para AMD Loom (formato `.loom`, con programas generados y una tarjeta `model.json`) construido a partir del checkpoint GGUF sin modificar `turintech/Qwen3.5-0.8B-Artemis-GGUF`, en concreto el fichero `Qwen3.5-0.8B-Artemis-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada a ejecutar modelos en GPUs AMD, en particular Strix Halo.

El modelo subyacente es un Qwen3.5 de 0,8 mil millones de parametros afinado por TurinTech (familia Artemis), distribuido en cuantizacion Q4_K_M. El paquete Loom anade kernels y un runtime especifico que, segun las mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, supera a llama.cpp ROCm en decodificacion (hasta +11 % a 2k de contexto) y en prefill (hasta +22 % con documentos de 1k tokens).

Su relevancia es acotada pero clara: es un ejemplo temprano de empaquetado nativo para el runtime Loom de ROCm, con un modelo pequeno (0,8B) y cuantizado que cabe en GPU integrada. La publicacion es un borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no funciona aun con hrx-loom 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 0,8B (segun el nombre del checkpoint) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unico fichero GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre indica que deriva de Qwen3.5 (familia de transformers de Qwen) en variante de 0,8B, afinada por TurinTech bajo el nombre Artemis. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El componente diferencial de este repositorio no es el modelo, sino el empaquetado: `loom-port` genera programas `.loom` y kernels especificos para el runtime Loom de ROCm (`hrx-system`), con backports de runtime. El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`), soporta 1 peticion concurrente, un maximo de 4.096 tokens de salida por defecto y no implementa decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto). La entrada de imagen no esta soportada por Loom aunque el modelo original la tenga.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset de Loom.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por defecto (parametro `max_tokens` del preset).
- Tool calling: no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica en este empaquetado.
- Multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, por lo que se puede conectar a clientes existentes sin adaptadores. El modelo de 0,8B en Q4_K_M ocupa poco y deja margen para otras cargas en GPU integrada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 5.625,6 tok/s a 32k, es viable resumir o extraer informacion de documentos extensos en una sola pasada, aunque la calidad del modelo de 0,8B limita tareas de razonamiento complejo.
- Benchmarking y validacion de runtimes: el repositorio incluye mediciones comparativas frente a llama.cpp ROCm con metodologia detallada (mediana de 6 sesiones, mismo runner, mismos prompts), lo que lo convierte en una referencia util para evaluar el rendimiento de Loom frente a llama.cpp en hardware AMD.
- Pruebas de integracion de la pila Loom: util para desarrolladores que quieran validar `loom-fetch`, `loom-serve` y el formato `.loom` antes de adoptar el runtime en produccion, dado que documenta el commit exacto necesario (`loom-port 85a695125d`, `hrx-system cffb8e5e85`).
- Generacion de texto de baja latencia en edge: 251,5 tok/s de decodificacion en prompt corto y 246,1 tok/s a 2k de contexto permiten respuestas casi instantaneas para tareas de autocompletado o chat breve.
- Despliegue con Lemonade (cuando el runtime sea compatible): el flujo previsto es `lemonade pull loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom`, pensado para entornos de escritorio con GPU AMD; hoy requiere compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en AMD Strix Halo (85 W):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 251,5 | +6 % |
| Decode tok/s, contexto 2k | 246,1 | +11 % |
| Decode tok/s, contexto 32k | 163,8 | +5 % |
| Prefill tok/s, documento 1k | 10.493,2 | +22 % |
| Prefill tok/s, documento 2k | 10.643,0 | +19 % |
| Prefill tok/s, documento 8k | 9.637,4 | +12 % |
| Prefill tok/s, documento 16k | 8.021,9 | +14 % |
| Prefill tok/s, documento 32k | 5.625,6 | -1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 6 sesiones, mismo GGUF, mismo runner DevLab Dispatch (X2-LA03-S04-D02), mismos prompts; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Los margenes dentro de ±3 % se consideran empate. Roofline no calculado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 0,8B en Q4_K_M ocupa del orden de 0,5-0,6 GB de pesos, mas overhead de contexto (hasta 40k tokens) y del pool de memoria fijo de Loom (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (GPU integrada de AMD); las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer: si, al estar orientado a Strix Halo (APU con memoria unificada); no se documentan pruebas en NVIDIA ni en RTX 4090.
- Despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` (requiere compilar desde el commit `85a695125d` de `loom-port` para este borrador); Lemonade previsto pero no compatible aun con la version publicada.
- Opciones de despliegue alternativas: el GGUF base puede servirse con llama.cpp ROCm (usado como referencia en los benchmarks); no se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: 251,5 tok/s de decode en prompt corto, 163,8 tok/s a 32k de contexto, y prefill entre 5.625,6 y 10.643,0 tok/s segun longitud del documento, con espera activa de completions (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom | 0,8B | 40.960 (preset Loom) | MIT | Paquete `.loom` para Loom/ROCm | Borrador; requiere `loom-serve` compilado desde commit concreto |
| turintech/Qwen3.5-0.8B-Artemis-GGUF | 0,8B | no disponible | MIT (segun metadatos del paquete) | GGUF en Hugging Face | Modelo base sin empaquetar; sirve en llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm b1413 (runtime, no modelo) | no aplica | 65.536 (configurado `-c 65536`) | MIT | Binarios ROCm | Referencia de rendimiento en los benchmarks del autor |

No se dispone de datos de calidad (benchmarks) que permitan comparar el modelo Artemis de 0,8B con alternativas de su misma categoria; la comparativa se limita a formato de distribucion, licencia y rendimiento del runtime.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` provienen de `loom-port 85a695125d` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Correctness sin evidencia: las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la documentacion disponible, por lo que no hay garantia publicada de equivalencia numerica con la implementacion de referencia.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con carga paralela.
- Tool calling y modo de razonamiento no determinados; no conviene asumir su soporte en produccion.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tenga.
- Modelo de 0,8B: capacidad de razonamiento y conocimiento limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion elevado en tareas factuales o de codigo complejo.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Licencia MIT, permisiva para uso comercial, pero sin garantias explicitas del autor del empaquetado.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo, 85 W) y con espera activa que consume CPU; el rendimiento en otras GPUs AMD no esta documentado.
- Los resultados de busqueda web obtenidos no estan relacionados con el modelo (corresponden a la herramienta de grabacion de pantalla Loom y a la marca textil Loom), por lo que no aportan informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom
- Modelo base GGUF: https://huggingface.co/turintech/Qwen3.5-0.8B-Artemis-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente previsto): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50652853807
