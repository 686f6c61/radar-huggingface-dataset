# loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF` (variante Q4_K_M). No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original, sin modificar, y lo que aporta el repositorio es la compilación de kernels y el runtime para servirlo sobre GPU AMD mediante el stack ROCm/hrx-system.

El interés del paquete es de infraestructura más que de modelado: permite ejecutar un modelo de 27.000 millones de parámetros cuantizado en Q4_K_M en un APU AMD Strix Halo con un límite de potencia de 85 W, con una API compatible con OpenAI (`/v1/chat/completions`) y unas cifras de prefill que superan a llama.cpp ROCm en documentos de 1k a 16k tokens. El modelo base pertenece a la familia Qwen3.8 en su variante "Uncensored", es decir, un ajuste que relaja los filtros de rechazo del modelo original.

Se trata de un borrador de runtime: los programas se generaron con un commit concreto de `loom-port` y no funcionan con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`. Además, el repositorio no incluye evidencias de validación de correctitud (tests de kernels, comparación frente a llama.cpp, divergencia KL) y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pesados no están alojados o no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia Qwen3.8, transformer) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp medido con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom sobre ROCm/hrx-system, GPU AMD (Strix Halo) |
| Descargas / likes | 203 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: no se detalla si emplea attention lineal, decodificacion especulativa con cabeza MTP, ni la composicion del dataset de entrenamiento. El nombre del checkpoint indica que deriva de Qwen3.8-27B y que ha pasado por un ajuste "Uncensored" realizado por el autor `orcarouter`, pero no se documentan el numero de tokens de entrenamiento, el metodo de alineacion (RLHF, DPO u otro) ni las modificaciones concretas respecto al modelo original.

Lo que si describe la model card es la capa de ejecucion: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, compilando contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El preset usa `completion_spin_ns=4294967295` (espera activa de completions en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (el pool de memoria se reserva por adelantado en lugar de crecer de forma elastica). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom, con salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado (no se documentan parametros de sampling expuestos).
- Multilingue: no disponible; no se declaran idiomas soportados.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutar un modelo de 27B en Q4_K_M en equipos con memoria unificada y un limite de 85 W, con un throughput de decodificacion de 12,6 tok/s en prompt corto y 10,4 tok/s con 32k de contexto.
- Procesamiento de documentos largos: el prefill de 433 a 450 tok/s en documentos de 1k a 8k tokens permite resumir, extraer informacion o responder preguntas sobre textos extensos dentro de la ventana de 40.960 tokens.
- Asistentes conversacionales de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de chat interactivo individual, no en servicios multiusuario.
- Evaluacion de runtime y kernels: util para comparar el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con metodologia reproducible (mediana de 3 sesiones, mismo runner DevLab).
- Desarrollo de pipelines sobre ROCm: sirve como banco de pruebas para integrar `loom-serve` en herramientas que hablan la API de OpenAI sin cambiar el codigo cliente.
- Experimentacion con modelos sin filtros de rechazo: el ajuste "Uncensored" permite estudiar el comportamiento del modelo en dominios donde el modelo original rechaza peticiones, siempre que se asuma la ausencia de validacion de correctitud documentada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 12,6 | +1 % |
| Decode, contexto 2k | 12,4 | +0 % |
| Decode, contexto 32k | 10,4 | -5 % |
| Prefill, documento 1k | 433,7 | +31 % |
| Prefill, documento 2k | 450,4 | +32 % |
| Prefill, documento 8k | 446,3 | +29 % |
| Prefill, documento 16k | 383,2 | +14 % |
| Prefill, documento 32k | 276,8 | -11 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

Los margenes dentro de +-3 % se consideran empate segun la metodologia del autor. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, mas overhead de contexto y pool de memoria (el preset reserva el pool con `--pool_backing=fixed`).
- GPU objetivo: APU AMD Strix Halo (memoria unificada), medido en runners AMD DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete esta construido contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull ...`), con la salvedad de que las versiones publicadas actualmente no sirven estos programas.
- Latencia y throughput: decode de 12,6 tok/s en prompt corto y 10,4 tok/s a 32k de contexto; prefill de 433,7 a 450,4 tok/s entre 1k y 8k, cayendo a 276,8 tok/s a 32k.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (orcarouter_Qwen3.8-27B-Uncensored Q4_K_M, Loom) | 27B | 40.960 tokens (preset Loom) | 12,6 tok/s decode, 450 tok/s prefill en Strix Halo | MIT | Hugging Face, 203 descargas |
| bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF | 27B | No disponible (llama.cpp medido con `-c 65536`) | Referencia de comparacion; Loom le supera en prefill 1k-16k y empata en decode | No disponible en la informacion | Hugging Face (checkpoint base) |
| Qwen3.8-27B original | 27B | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al eje de runtime y al checkpoint base.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port 85a695125d` y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencias de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantia documentada de que las salidas coincidan con la referencia de llama.cpp.
- Modelo "Uncensored": el ajuste relaja los filtros de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino y exige controles adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad factual para este checkpoint.
- Contexto efectivo limitado: el preset Loom fija 40.960 tokens por peticion y 4.096 de salida, por debajo de los 65.536 con los que se midio llama.cpp.
- Concurrencia de 1 peticion: no apto para servicios multiusuario sin escalado horizontal.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la soporta.
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue.
- Tool calling, razonamiento y muestreo sin determinar en la model card.
- Licencia MIT declarada en el repo, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar la del checkpoint original antes de uso comercial.
- Tamano del repo de 0.0 GB: los artefactos pesados pueden no estar alojados en el repositorio o no haberse medido.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; no extrapolable a otras GPUs.
- La decodificacion especulativa no esta disponible al no existir cabeza MTP ni drafter para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF
- Herramienta de generacion loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50534098723
