# loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom

## Resumen

OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF sin modificar `OBLITERATUS/Ornith-1.5-9B-OBLITERATED` (variante Q4_K_M). No es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce el grafo de inferencia del GGUF a kernels ejecutables sobre el runtime Loom, orientado especificamente a GPUs AMD Strix Halo (APU con memoria unificada).

El modelo subyacente es un transformer de 9B de parametros con una ventana de contexto declarada de 40.960 tokens por peticion y capacidad de entrada de imagen en el modelo original (no soportada por Loom). Su relevancia practica es acotada: sirve como banco de pruebas para el ecosistema Loom/hrx-system y para medir el rendimiento de un runtime alternativo frente a llama.cpp ROCm en hardware Strix Halo, donde Loom reporta mejoras de hasta el 54 % en prefill y paridad en decodificacion.

El paquete se publica bajo licencia MIT, con 135 descargas y sin likes en el momento de la consulta, y se marca explicitamente como runtime en borrador (draft), por lo que no es apto para produccion sin compilar `loom-serve` desde el commit concreto de loom-port indicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 9B, segun el nombre del checkpoint) |
| Parametros totales | 9B (inferido del nombre `Ornith-1.5-9B`; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | OBLITERATUS/Ornith-1.5-9B-OBLITERATED |
| Tamano del repo | 0,0 GB (sin pesos en el repositorio; solo programas y tarjeta) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Ornith-1.5-9B-OBLITERATED, ni sobre su dataset de entrenamiento, numero de tokens, composicion, ni si se aplicaron tecnicas de RLHF o DPO. La model card del paquete Loom no describe el modelo subyacente, solo el proceso de portabilidad: los programas `.loom` se generan con la herramienta `loom-port` (commit `c78994a957`) compilada contra ROCm/hrx-system (`4804a0259e`), sin intervencion de un LLM en el bucle de generacion.

La innovacion tecnica destacable del paquete no esta en el modelo sino en el runtime: Loom compila el grafo del GGUF a kernels especificos para el dispositivo y ofrece opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con prefill medido hasta 32k tokens.
- Concurrencia limitada a 1 peticion simultanea en la configuracion publicada.
- Tool calling: no determinado (`?` en la tabla de features).
- Razonamiento / modo thinking: no determinado (`?`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Sampling: no determinado (`?`).
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP en el GGUF).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en Strix Halo: sirve para comparar Loom frente a llama.cpp ROCm en el mismo hardware y el mismo GGUF, con metricas de decode y prefill ya publicadas (39,7 tok/s en decodificacion corta, 1.594,6 tok/s en prefill de 1k).
- Pruebas de integracion con la API OpenAI-style: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDK de OpenAI, frameworks de agentes) contra `loom-serve` sin reescribir el codigo de cliente.
- Desarrollo de kernels y portabilidad: util para ingenieros que trabajan en el compilador de Loom y necesitan un modelo de 9B cuantizado en Q4_K_M como caso de prueba reproducible con gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`).
- Benchmarking de memoria unificada en APU: el modelo Q4_K_M de 9B cabe en la memoria compartida de un Strix Halo, lo que permite medir latencias de prefill con documentos largos (hasta 32k tokens) en un dispositivo de consumo.
- Prototipado de asistentes de documento largo: con 40.960 tokens de contexto y un prefill de 1.248,3 tok/s a 32k, es viable procesar documentos extensos en una sola peticion en entornos de desarrollo.
- Validacion de cuantizacion Q4_K_M: permite comparar la calidad de salida del GGUF Q4_K_M frente a otras cuantizaciones del mismo modelo base en tareas de generacion de texto.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D02, limite de 85 W, Linux) frente a llama.cpp ROCm `b1411`, mismo GGUF y mismos prompts. Medianas de 3 sesiones; margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,7 | +2 % |
| Decode tok/s, contexto 2k | 38,8 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.594,6 | +54 % |
| Prefill tok/s, documento 2k | 1.633,9 | +52 % |
| Prefill tok/s, documento 8k | 1.570,7 | +44 % |
| Prefill tok/s, documento 16k | 1.471,1 | +40 % |
| Prefill tok/s, documento 32k | 1.248,3 | +30 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correctitud de la model card reporta "sin evidencia" para los gates `kernel_tests`, `golden`, `compare` y `kl`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, mas overhead de contexto KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo validado en las mediciones publicadas.
- GPU recomendadas: no se documentan alternativas; el runtime Loom y el paquete estan orientados a `amdgpu://`.
- GPU de consumo: cabe en Strix Halo por su memoria unificada; no hay datos para RTX 4090, A100, H100 u otras.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port), o Lemonade (`lemonade pull loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: ver tabla de benchmarks; decode 32,5-39,7 tok/s y prefill 1.248-1.634 tok/s en Strix Halo a 85 W.
- Nota de despliegue: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom | 9B | 40.960 | Loom (`.loom` + `model.json`) | MIT | Paquete de portabilidad para Loom en Strix Halo; runtime en borrador |
| OBLITERATUS/Ornith-1.5-9B-OBLITERATED (GGUF Q4_K_M) | 9B | no disponible | GGUF | no disponible | Checkpoint upstream sin modificar; ejecutable con llama.cpp ROCm |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 9B | 65.536 en la config de benchmark (`-c 65536`) | GGUF | MIT (llama.cpp) | Referencia de rendimiento: hasta 54 % menos prefill que Loom, paridad en decode |

No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision no publicada de hrx-system; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit `c78994a957`.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento y sampling no determinados: no se puede asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Hardware restringido: validado solo en AMD Strix Halo; no hay datos de rendimiento en otras GPU.
- Repositorio de 0,0 GB: los pesos no se alojan en este repositorio, se obtienen via `loom-fetch` desde el checkpoint base.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se especifica en la informacion proporcionada; conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Ornith-1.5-9B-OBLITERATED
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50216666790
