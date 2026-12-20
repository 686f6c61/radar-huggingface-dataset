# loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint GGUF `kitaniai/Qwen4-35B-A3B-Uncensored-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo: es un port empaquetado (programas `.loom` y una tarjeta `model.json`) producido con la herramienta `loom-port` contra ROCm/hrx-system, pensado para ejecutarse en GPU AMD Strix Halo.

El interés reside en el runtime, no en los pesos. Loom es una pila de ejecucion alternativa a llama.cpp para GPUs AMD, y este paquete demuestra su rendimiento en decodificacion sobre un modelo MoE de 35B totales con 3B activos. Segun las mediciones del autor en runners Strix Halo a 85 W, Loom alcanza 59,5 tok/s en decodificacion de prompt corto (+9 % frente al mejor llama.cpp) y 57,9 tok/s con 32k de contexto (+17 %), aunque el prefill es entre un 83 % y un 85 % mas lento que llama.cpp.

El paquete es un borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlo todavia. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura A3B del checkpoint base |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (programas `.loom` + `model.json`) |
| Modelo base | kitaniai/Qwen4-35B-A3B-Uncensored-GGUF |
| Peticiones concurrentes | 1 |
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |

## Arquitectura y entrenamiento

El checkpoint subyacente es un transformer con arquitectura MoE de 35B parametros totales y 3B activos por token, segun la convencion de nombres `35B-A3B`. El paquete Loom no modifica los pesos: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y ejecutan el mismo GGUF Q4_K_M que serviria llama.cpp.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplico RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas del modelo original. El GGUF no incluye cabeza MTP (multi-token prediction), por lo que la decodificacion especulativa no es aplicable en este paquete.

## Capacidades

- Generacion de texto y conversacion multirronda a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Tool calling: no determinado en la documentacion del paquete.
- Razonamiento / thinking mode: no determinado.
- Razonamiento con esfuerzo configurable (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter publicado).
- Multilinguismo: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta optimizado para APUs Strix Halo a 85 W, con 59 tok/s de decodificacion, lo que permite ejecutar un MoE de 35B en hardware integrado sin GPU discreta.
- Evaluacion de runtimes alternativos a llama.cpp: util para equipos que quieren comparar Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware; los datos publicados muestran ventaja en decodificacion y desventaja clara en prefill.
- Asistente de chat con contexto largo: los 40.960 tokens de ventana permiten mantener conversaciones extensas o procesar documentos de decenas de miles de tokens, con 57,9 tok/s de decodificacion a 32k de contexto.
- Prototipado de aplicaciones con API OpenAI: el endpoint `/v1/chat/completions` permite reutilizar clientes y SDK existentes sin cambios, util para validar flujos antes de migrar a infraestructura de produccion.
- Experimentacion con modelos sin censura: el checkpoint base es una variante "Uncensored", adecuada para investigacion sobre comportamiento de modelos sin filtros de contenido, con las cautelas legales y eticas correspondientes.
- Banco de pruebas de kernels y portabilidad: los programas `.loom` generados permiten validar la correccion de kernels frente a implementaciones de referencia, aunque el autor no aporta evidencia de los tests `kernel_tests`, `golden`, `compare` ni `kl`.
- Generacion de codigo y matematicas: no hay datos especificos del paquete sobre estas capacidades; el modelo base Qwen suele cubrirlas, pero no se puede confirmar con la informacion disponible.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, en AMD Strix Halo a 85 W (DevLab Dispatch, mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,5 | +9 % |
| Decode tok/s, contexto 2k | 59,0 | +10 % |
| Decode tok/s, contexto 32k | 57,9 | +17 % |
| Prefill tok/s, documento 1k | 171,8 | -83 % |
| Prefill tok/s, documento 2k | 170,8 | -84 % |
| Prefill tok/s, documento 8k | 169,2 | -85 % |
| Prefill tok/s, documento 16k | 168,2 | -85 % |
| Prefill tok/s, documento 32k | 167,1 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La roofline no fue calculada.

## Requisitos de hardware

- Hardware objetivo: GPU AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners DevLab Dispatch Strix Halo a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa del orden de 20 GB, pero el paquete no publica la cifra.
- GPU recomendadas: AMD Strix Halo. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada fuera de Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), `loom-fetch` para descargar el paquete y Lemonade como cliente de descarga (`lemonade pull`), aunque Lemonade no puede servirlo todavia.
- Latencia y throughput: 59,5 tok/s de decodificacion en prompt corto y 167-172 tok/s de prefill segun longitud del documento, con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Aspecto | Este paquete | Qwen4-35B-A3B-Uncensored-GGUF (base) | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Parametros | 35B totales / 3B activos | 35B totales / 3B activos | 35B totales / 3B activos |
| Contexto | 40.960 tokens | no disponible | 65.536 configurado (`-c 65536`) |
| Decode tok/s (corto) | 59,5 | no aplica | ~54,6 (inferido del margen +9 %) |
| Prefill tok/s (1k) | 171,8 | no aplica | ~1.010 (inferido del margen -83 %) |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Borrador, requiere build propio | Publicado en HF | Runtime estable |

Los valores de llama.cpp son inferidos a partir de los margenes publicados, no cifras directas. No se dispone de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un borrador de runtime: hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: los tests `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay garantia de que la salida coincida token a token con llama.cpp.
- Prefill entre un 83 % y un 85 % mas lento que llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 peticion simultanea; no apto para servidores multiusuario sin cambios.
- Sin decodificacion especulativa: el GGUF no tiene MTP head y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream si la soporta.
- Tool calling, thinking mode y sampling no determinados; no se puede asumir su funcionamiento en produccion.
- Modelo "Uncensored": riesgo de generar contenido sensible o inapropiado; requiere filtros y politicas de uso en despliegues reales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT declarada, sin restricciones comerciales conocidas, pero el origen y los datos de entrenamiento del checkpoint base no estan documentados.
- Hardware limitado a Strix Halo en las mediciones; el comportamiento en otras GPU AMD o NVIDIA no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom
- Modelo base: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50572535741
