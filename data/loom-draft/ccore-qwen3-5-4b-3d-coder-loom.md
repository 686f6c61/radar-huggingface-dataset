# loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom

## Resumen

`loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom` es un paquete de despliegue para AMD Loom (formato `.loom`) generado a partir del checkpoint GGUF `Qwen3.5-4B-3D-Coder-Q4_K_M.gguf` del modelo base `ccore/Qwen3.5-4B-3D-Coder`. No es un modelo nuevo ni un fine-tune adicional: es una traduccion del grafo del modelo a programas Loom mediante la herramienta `loom-port`, pensada para ejecutarse sobre GPUs AMD (en concreto AMD Strix Halo) con el runtime `hrx-loom` o a traves de Lemonade.

El paquete incluye los programas `.loom` y un `model.json` con la configuracion del preset (contexto de 40.960 tokens por peticion, un maximo de 1 peticion concurrente y 4.096 tokens de salida maxima). Su relevancia es de infraestructura mas que de modelado: ofrece una via de inferencia alternativa a llama.cpp ROCm con mejoras medidas de throughput en prefill (hasta +58 % en documentos de 1k tokens) y ligeras en decode (+2 a +4 %) sobre el mismo GGUF y el mismo hardware.

El aviso principal es que se trata de un runtime en estado de borrador: los programas se generaron con un commit concreto de `loom-port` y no los sirven las versiones publicadas de `hrx-loom` 0.3.0 ni Lemonade sin recompilar `loom-serve` desde ese mismo commit. El repo ocupa 0,0 GB y registra 83 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; el paquete es un grafo Loom generado desde GGUF) |
| Parametros totales | no disponible (el identificador indica 4B; no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (paquete Loom) generados desde GGUF Q4_K_M |
| Modelo base | ccore/Qwen3.5-4B-3D-Coder |
| Generador | loom-port commit `c78994a957` |
| Runtime requerido | hrx-loom (build de `loom-serve` desde el commit de loom-port) o Lemonade |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `ccore/Qwen3.5-4B-3D-Coder` (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO, etc.). Lo unico que se documenta es el proceso de empaquetado: `loom-port` traduce el grafo del GGUF `Qwen3.5-4B-3D-Coder-Q4_K_M.gguf` a programas `.loom` sin modificar los pesos y sin intervencion de un LLM en el bucle de generacion.

El paquete esta construido contra ROCm/hrx-system commit `4804a0259e` con backports de runtime de loom-port. Las mediciones de rendimiento se tomaron con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (el pool de memoria del preset se reserva por adelantado en lugar de crecer de forma elastica). No se documenta decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Capacidad de codigo y matematicas: el modelo base se identifica como "3D-Coder", aunque la informacion proporcionada no detalla tareas concretas ni resultados.
- Tool calling / function calling: estado "no determinado" en la tabla de features del paquete.
- Modo de razonamiento / thinking: estado "no determinado".
- Razonamiento multi-paso y uso como agente: no determinado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete (marcado como no soportado).
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI-compatible, lo que permite sustituir llama.cpp ROCm en un entorno de desarrollo o laboratorio con el mismo GGUF y mejor prefill medido (+58 % en documentos de 1k tokens).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 2.795,9 tok/s a 1k y 1.790,9 tok/s a 32k, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una maquina de escritorio con GPU AMD.
- Evaluacion de rendimiento de runtimes de inferencia: el paquete incluye `info.json` con throughput bruto y metodologia, y sirve como banco de pruebas reproducible frente a llama.cpp ROCm `llamacpp-rocm/b1410` en runners DevLab Dispatch Strix Halo a 85 W.
- Integracion en pipelines de CI/CD para validacion de modelos: el generador `loom-port` permite reproducir el empaquetado desde un commit concreto y comparar salidas greedy contra la referencia de llama.cpp (gates `golden`, `compare`, `kl`), aunque en la informacion disponible esos gates figuran sin evidencia.
- Prototipado de asistentes de codigo en local: el modelo base es un coder de 4B cuantizado en Q4_K_M, con 69,7 tok/s de decode en prompt corto y 67,0 tok/s a 2k de contexto, suficiente para autocompletado y generacion interactiva en una GPU integrada de gama alta.
- Despliegue de bajo consumo en entornos sin NVIDIA: al ejecutarse sobre AMD Strix Halo a 85 W, encaja en estaciones de trabajo o mini-PC con memoria unificada, sin depender de CUDA.
- Experimentacion con el ecosistema Loom: permite a desarrolladores probar el formato `.loom`, el runtime `hrx-loom` y la herramienta `loom-port` sobre un modelo real de 4B antes de que la revision de runtime se publique en una release estable.

## Benchmarks y rendimiento

Rendimiento medido frente a llama.cpp ROCm `llamacpp-rocm/b1410` en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % considerado empate):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 69,7 | +4 % |
| Decode, contexto 2k | 67,0 | +3 % |
| Decode, contexto 32k | 50,4 | +2 % |
| Prefill, documento 1k | 2.795,9 | +58 % |
| Prefill, documento 2k | 2.870,7 | +56 % |
| Prefill, documento 8k | 2.688,3 | +43 % |
| Prefill, documento 16k | 2.279,9 | +32 % |
| Prefill, documento 32k | 1.790,9 | +20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El roofline no se calculo. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso ronda los 2,5-3 GB, pero la informacion proporcionada no da cifras de memoria del pool ni de la reserva fija.
- GPU medida: AMD Strix Halo (runners DevLab Dispatch, limite de 85 W). No se documentan pruebas en NVIDIA ni en otras AMD.
- Cabe en GPU consumer: si, en GPUs AMD con memoria unificada o dedicada suficiente para el Q4_K_M mas el pool de contexto; no se especifican modelos concretos.
- Opciones de despliegue: Lemonade (`lemonade pull`), o `loom-serve` compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 69,7 tok/s de decode en prompt corto, 50,4 tok/s a 32k de contexto, y prefill entre 1.790,9 y 2.870,7 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea; el benchmark de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom | 4B (segun identificador; no detallado) | 40.960 tokens | +2 a +4 % decode y +20 a +58 % prefill vs llama.cpp ROCm en Strix Halo | MIT | Paquete Loom en HF; requiere runtime en borrador |
| ccore/Qwen3.5-4B-3D-Coder (GGUF Q4_K_M) | 4B | no disponible | Referencia base; ejecutable con llama.cpp ROCm `b1410` | MIT (heredada) | GGUF publico en HF |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 4B | configurable (se uso `-c 65536`) | Base de comparacion en los benchmarks | MIT (llama.cpp) | Runtime ampliamente disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` se generaron contra un commit concreto de `loom-port` y no los sirven `hrx-loom` 0.3.0 ni Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Tool calling, modo de razonamiento y muestreo estan "no determinados": no deben asumirse en produccion sin validacion propia.
- Entrada de imagen no soportada en Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por preset.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la ausencia de gates de correctitud son un caveat operativo importante antes de desplegar.
- Repo de 0,0 GB y 0 likes: el paquete es reciente y con poca validacion de la comunidad.
- Los benchmarks se tomaron en un unico tipo de hardware (AMD Strix Halo a 85 W) y con espera activa de GPU, que consume CPU; los margenes frente a llama.cpp son pequenos en decode y pueden quedar dentro del ruido de +-3 % en algunos casos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50052101752
