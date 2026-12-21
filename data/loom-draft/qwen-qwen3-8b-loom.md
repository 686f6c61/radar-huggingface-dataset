# loom-draft/Qwen-Qwen3-8B-loom

## Resumen

Qwen-Qwen3-8B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar Qwen/Qwen3-8B-GGUF, concretamente la cuantizacion Q4_K_M. Lo publica el usuario loom-draft y se genera con la herramienta loom-port, sin intervencion de un LLM en el proceso de generacion. No es un modelo nuevo ni un fine-tuning: los pesos son los de Qwen3-8B originales, empaquetados para el runtime Loom sobre ROCm/hrx-system.

Su relevancia es de infraestructura mas que de modelado: permite ejecutar Qwen3-8B en GPUs AMD Strix Halo (APU con memoria unificada) mediante el stack Loom, con una API compatible con OpenAI (`/v1/chat/completions`). La model card reporta comparativas de rendimiento frente a llama.cpp ROCm en el mismo hardware, con resultados cercanos en decodificacion y peores en prefill a contextos largos.

El paquete se publica como borrador (draft runtime): requiere una revision concreta de loom-port y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El repositorio tiene 81 descargas, 0 likes y un tamano declarado de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (corresponde a la del modelo base Qwen3-8B) |
| Parametros totales | no disponible en la informacion proporcionada (el nombre del modelo indica 8B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | Qwen/Qwen3-8B-GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura ni entrenamiento en la model card de este paquete. El artefacto no entrena ni modifica el modelo: toma el GGUF Qwen3-8B-Q4_K_M de Qwen/Qwen3-8B-GGUF y lo traduce a programas `.loom` mediante loom-port (commit `85a695125d`), compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. Cualquier detalle de arquitectura, datos de entrenamiento o tecnicas de alineacion corresponde al modelo base Qwen3-8B, no a este repositorio.

La innovacion tecnica del paquete es el propio runtime: ejecucion de kernels generados sobre AMDGPU con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo pero reduce latencia de sincronizacion. El preset fija contexto de 40.960 tokens, un solo slot concurrente y 4.096 tokens maximos de salida.

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun el preset incluido.
- Salida limitada a 4.096 tokens por respuesta en la configuracion por defecto.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Sampling: estado "no determinado" en la model card.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: desplegar Qwen3-8B en una APU con memoria unificada usando Loom en lugar de llama.cpp, con la ventaja de una API compatible con OpenAI y un preset ya ajustado (contexto de 40.960 tokens, 4.096 de salida).
- Sustitucion directa en clientes OpenAI: cualquier cliente que apunte a `http://127.0.0.1:8080/v1/chat/completions` puede usar el modelo cambiando solo la URL base y el nombre de modelo, lo que facilita integrarlo en aplicaciones existentes sin reescribir el cliente.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm `b1412` en el mismo runner y con los mismos prompts, por lo que sirve como banco de pruebas reproducible para medir el estado de Loom en GPUs AMD.
- Procesado de documentos de hasta 32k tokens: el preset admite prompts largos; la model card reporta 108,6 tok/s de prefill a 32k y 21,9 tok/s de decode tras 32k de contexto, adecuado para resumen o extraccion por lotes en local aunque con prefill lento.
- Desarrollo de kernels y tooling para Loom: al ser un paquete generado por loom-port con un commit concreto, es util para validar el generador y el runtime `loom-serve` antes de que las revisiones se publiquen en hrx-loom.
- Chat interactivo de un solo usuario: con 44,1 tok/s de decode en prompt corto y 1 slot concurrente, encaja en escenarios de asistente personal local, no en servicios multiusuario.
- Pruebas de regresion de runtime: la model card define puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que permiten usar el paquete como caso de prueba de fidelidad numerica frente a llama.cpp.

## Benchmarks y rendimiento

Mediciones de la model card en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y sin barrido de ajustes:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 44,1 | +2 % |
| Decode, contexto 2k | 41,4 | +2 % |
| Decode, contexto 32k | 21,9 | -4 % |
| Prefill, documento 1k | 1108,0 | -10 % |
| Prefill, documento 2k | 931,2 | -24 % |
| Prefill, documento 8k | 411,8 | -63 % |
| Prefill, documento 16k | 222,6 | -77 % |
| Prefill, documento 32k | 108,6 | -86 % |
| 4 streams, decode agregado | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia relevantes: los margenes dentro de +-3 % se consideran empate por ruido del runner; Loom se cronometra desde el cliente y llama.cpp desde su servidor; llama.cpp corre con `-ngl 99 -cram 0 -c 65536 -np 1`; los valores son la mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto); medicion del 2026-12-20 en un runner X2-LA03-S01-D02 con Linux. El techo roofline no se calculo. No hay datos de MMLU, HumanEval, GSM8K ni de calidad de modelo en la informacion disponible.

Puertas de correccion declaradas en la model card: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" (sin evidencia).

## Requisitos de hardware

- VRAM: no disponible de forma explicita. El paquete esta pensado para Strix Halo, APU con memoria unificada, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que se reserva por adelantado.
- GPU objetivo: AMD Strix Halo con ROCm. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA o consumer: no se menciona soporte; el paquete esta generado contra ROCm/hrx-system.
- Despliegue: `loom-serve` desde hrx-loom (`pipx install "hrx-loom[hf]==0.3.0"`) o, obligatoriamente para este borrador, `loom-serve` compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Descarga con `loom-fetch huggingface:loom-draft/Qwen-Qwen3-8B-loom:chat --output=Qwen3-8B`. Lemonade aparece en la guia de inicio rapido, pero la propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 44,1 tok/s de decode en prompt corto; 41,4 tok/s tras 2k de contexto; 21,9 tok/s tras 32k; prefill de 1108 tok/s a 1k y 108,6 tok/s a 32k.
- Concurrencia: 1 peticion simultanea; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Aspecto | Qwen-Qwen3-8B-loom | Qwen/Qwen3-8B-GGUF (base) | llama.cpp ROCm `b1412` sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete de runtime Loom (programas `.loom` + `model.json`) | Pesos GGUF del modelo | Runtime de inferencia |
| Parametros | 8B (segun nombre) | 8B (segun nombre) | n/a |
| Contexto | 40.960 tokens por peticion (preset) | Segun configuracion del runtime | 65.536 configurado en el benchmark (`-c 65536`) |
| Decode, prompt corto | 44,1 tok/s | no disponible | ~2 % por debajo de Loom |
| Prefill 32k | 108,6 tok/s | no disponible | ~86 % por encima de Loom |
| Licencia | MIT | no disponible en esta ficha | n/a |
| Disponibilidad | Borrador; requiere build especifico de loom-serve | Publico en Hugging Face | Publico |

No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se puede comparar rendimiento de modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 ni Lemonade publicados; hace falta compilar `loom-serve` desde ese commit, lo que anade friccion y riesgo de incompatibilidad.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence"; no hay verificacion publicada de fidelidad numerica frente a llama.cpp o frente a una ejecucion f32.
- Prefill degradado a contextos largos: entre -63 % (8k) y -86 % (32k) frente a llama.cpp, lo que penaliza cargas con documentos largos.
- Concurrencia limitada a 1 peticion: no apto para servicios multiusuario sin cambios en el preset.
- Funcionalidades sin determinar: tool calling, modo thinking y sampling figuran como "not determined"; no deben asumirse en produccion.
- Sin decodificacion especulativa: el GGUF no trae cabeza MTP y no hay drafter para este modelo exacto.
- Tamanos y requisitos de memoria: el repo declara 0.0 GB y no se detalla el consumo real de VRAM ni el tamano del pool fijo.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados ni sobre sesgos del modelo base en esta ficha.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base Qwen3-8B antes de uso comercial.
- El paquete no modifica los pesos: cualquier limitacion, alucinacion o sesgo del modelo Qwen3-8B original se hereda intacta.
- Mediciones en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; no hay datos para otras GPUs.
- El uso de `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU en vuelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-8B-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen3-8B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50635976379): https://github.com/loom-fun/loom-port/actions/runs/50635976379
