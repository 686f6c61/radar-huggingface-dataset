# loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF `Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF` de HauhauCS en cuantizacion IQ4_XS. El autor del paquete es `loom-draft`, y su proposito es ofrecer una ruta de ejecucion optimizada para GPU AMD Strix Halo mediante el runtime `hrx-loom`, con una API compatible con OpenAI.

El modelo subyacente es una variante "uncensored" de Qwen3.8 de 27.000 millones de parametros, afinada por HauhauCS con un estilo "Aggressive" y con soporte declarado de MTP (multi-token prediction) en el nombre del checkpoint, aunque el propio paquete advierte de que el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. La relevancia del paquete es de infraestructura: demuestra el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con cifras de decodificacion de 14,1 tok/s en prompt corto y prefill de 378,2 tok/s en documentos de 2k tokens.

El paquete se publica como borrador: requiere una compilacion concreta de `loom-serve` desde el commit `85a695125d` de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia. El repositorio ocupa 0,0 GB y registra 180 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8); el paquete es un runtime Loom, no una arquitectura nueva |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ4_XS (GGUF base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico conocido es la ascendencia declarada: `Qwen3.8-27B`, afinado por HauhauCS como variante "Uncensored" con perfil "Aggressive" y etiquetado MTP. El nombre sugiere multi-token prediction, pero la metodologia de benchmarks del propio paquete aclara que el GGUF no tiene cabeza MTP y que no existe drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como "no aplicable".

Tecnicamente, lo relevante esta en la capa de ejecucion: `loom-port` (commit `85a695125d`, construido contra `ROCm/hrx-system` `cffb8e5e85`) genera kernels y programas Loom a partir del GGUF sin modificar el checkpoint y sin LLM en el bucle de generacion. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence", es decir, sin evidencia registrada de validacion frente a la referencia de llama.cpp.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por preset.
- Procesamiento de prompts largos: el paquete reporta prefill medido hasta documentos de 32k tokens (240,4 tok/s).
- Tool calling: estado "no determinado" en la tabla de features del autor.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Concurrencia: limitada a 1 peticion simultanea en el preset publicado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutar un modelo de 27B cuantizado a IQ4_XS en GPU integrada de AMD con el runtime `hrx-loom`, sirviendo una API OpenAI en `127.0.0.1:8080` mediante `loom-serve`.
- Asistente conversacional de un solo usuario: con 40.960 tokens de contexto y 1 peticion concurrente, encaja en escenarios de escritorio donde una persona mantiene sesiones largas con documentos extensos en contexto.
- Analisis de documentos largos en local: el prefill medido de 317,1 tok/s a 16k y 240,4 tok/s a 32k permite procesar informes, contratos o articulos extensos sin salir del equipo, aunque con penalizacion frente a llama.cpp en contextos muy largos (-25 % a 32k).
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia reproducible (mismo GGUF, mismo runner DevLab, mismos prompts, mediana de 3 sesiones) util para comparar Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en tareas de decodificacion y prefill.
- Integracion en pipelines de desarrollo con cliente HTTP: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que hablen el protocolo OpenAI, siempre que se acepte el limite de una peticion concurrente y 4.096 tokens de salida.
- Experimentacion con modelos sin censura en entornos de investigacion: el checkpoint base es una variante "Uncensored" de Qwen3.8-27B, adecuada para estudiar comportamiento de modelos con filtros reducidos, con la advertencia de que el paquete no documenta evaluaciones de seguridad.
- Pruebas de rendimiento en hardware AMD: los datos de 14,1 tok/s de decodificacion y 378,2 tok/s de prefill a 2k sirven como referencia para dimensionar despliegues en Strix Halo a 85 W.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 14,1 | +0 % |
| Decode tok/s, contexto 2k | 13,9 | +0 % |
| Decode tok/s, contexto 32k | 11,4 | -7 % |
| Prefill tok/s, documento 1k | 361,0 | +4 % |
| Prefill tok/s, documento 2k | 378,2 | +5 % |
| Prefill tok/s, documento 8k | 358,0 | +0 % |
| Prefill tok/s, documento 16k | 317,1 | -8 % |
| Prefill tok/s, documento 32k | 240,4 | -25 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un IQ4_XS de un modelo de 27B, y el preset usa pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con backend `amdgpu://`; las mediciones se hicieron en runners DevLab Dispatch (por ejemplo `X2-LA05-S01-D06`) a 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a Strix Halo.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0` para la descarga con `loom-fetch`, pero el servidor debe compilarse desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`); tambien accesible via Lemonade con `lemonade pull`, aunque las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 14,1 tok/s de decodificacion en prompt corto, 11,4 tok/s a 32k de contexto, 240,4-378,2 tok/s de prefill segun longitud del documento; sin datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom sobre Qwen3.8-27B Uncensored IQ4_XS) | 27B | 40.960 tokens | 14,1 tok/s decode, 378,2 tok/s prefill (Strix Halo, 85 W) | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 27B | 65.536 tokens configurados (`-c 65536`) | Referencia de comparacion; Loom empata o supera hasta 8k y pierde hasta -25 % en prefill a 32k | MIT (hereda) | Ampliamente disponible |
| Qwen3.8-27B original (sin fine-tuning Uncensored) | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de `loom-port` (`85a695125d`) y `hrx-system` (`cffb8e5e85`); las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos hasta que se incluya esa revision.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo "Uncensored": el checkpoint base reduce filtros de seguridad; no se documentan evaluaciones de sesgo, toxicidad ni seguridad, y su uso en produccion orientada al publico requiere controles adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de benchmarks de calidad; no hay datos para acotar el riesgo.
- Contexto y concurrencia limitados por el preset: 40.960 tokens por peticion (frente a los 65.536 con los que se ejecuta llama.cpp en la comparativa) y 1 peticion concurrente, con salida maxima de 4.096 tokens.
- Idiomas no documentados: la model card no declara cobertura linguistica.
- Penalizacion en contextos largos: el prefill cae un 25 % frente a llama.cpp a 32k tokens, y la decodificacion un 7 % a 32k.
- Sin soporte de imagen en Loom aunque el modelo upstream lo tenga; tool calling, razonamiento y muestreo figuran como "no determinado".
- Dependencia de hardware: solo se documenta AMD Strix Halo; no hay datos de funcionamiento en otras GPU.
- Consumo de CPU: la configuracion medida usa espera activa (`completion_spin_ns=4294967295`), que ocupa CPU mientras hay trabajo en la GPU.
- Licencia MIT declarada en el paquete; las condiciones del checkpoint base y del modelo Qwen subyacente no se detallan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom
- Checkpoint base (GGUF): https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50563442487
