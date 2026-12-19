# loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled` en cuantizacion Q4_K_M, publicado por el usuario `loom-draft` el 15 de diciembre de 2026. El paquete lo produce la herramienta `loom-port` (commit `c78994a957`) a partir del GGUF original de `Jackrong`, sin modificarlo, y esta pensado para ejecutarse en GPUs AMD Strix Halo mediante el runtime `hrx-loom` / `loom-serve` de ROCm.

El modelo subyacente es un Qwen3.5 de 4.000 millones de parametros afinado para razonamiento estilo Claude 4.6 Opus, con ventana de contexto de 40.960 tokens por peticion segun la configuracion del preset. La relevancia de esta publicacion es de infraestructura: demuestra que el motor Loom puede servir el mismo GGUF que llama.cpp ROCm con una mejora medida de entre el 18 % y el 62 % en prefill y de entre el 2 % y el 3 % en decodificacion en hardware Strix Halo a 85 W.

Conviene tratarlo como un borrador de runtime: el autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), segun el modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 4.000 millones (4B, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (contexto del preset Loom) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) y programas `.loom` + `model.json` (paquete Loom) |

Otros datos del repositorio: 158 descargas, 0 likes, tamano del repo 0,0 GB, creado el 2026-12-15 y actualizado el 2026-12-17. No se declara pipeline ni lista de idiomas.

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo, solo el proceso de empaquetado. El checkpoint de origen es un Qwen3.5-4B afinado por `Jackrong` con destilacion de razonamiento a partir de Claude 4.6 Opus, segun el nombre del repositorio. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base.

La aportacion tecnica del paquete es el pipeline de compilacion: `loom-port` genera kernels y programas Loom a partir del GGUF sin intervencion de un LLM en el bucle. La card indica que el GGUF no incluye cabeza MTP y que no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones. El preset fija 40.960 tokens de contexto, 4.096 tokens maximos de salida y 1 peticion concurrente.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080).
- Razonamiento y modo thinking: el modelo base esta destilado para razonamiento, pero la card marca el soporte en Loom como "no determinado".
- Tool calling / function calling: "no determinado" en la card.
- Agentes y razonamiento multi-paso: no determinado; con 1 peticion concurrente y 4.096 tokens de salida maxima el margen para bucles de agente es limitado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Servicio local de chat en equipos con AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y expone un endpoint compatible con OpenAI, lo que permite sustituir una API remota por inferencia local en un portatil o mini-PC con GPU integrada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.769,5 tok/s a 32k, es adecuado para resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada.
- Prototipado de asistentes de razonamiento: el modelo esta destilado para razonamiento, por lo que sirve para generar cadenas de analisis en tareas de matematicas o logica, siempre que se validen las pruebas de correccion pendientes.
- Evaluacion comparativa de runtimes: el repositorio incluye metodologia reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), util para equipos que comparan motores de inferencia en el mismo hardware y prompts.
- Integracion en pipelines de CI para validar kernels: las puertas `kernel_tests`, `golden`, `compare` y `kl` estan definidas y pueden ejecutarse en integracion continua para decidir si el paquete es apto para produccion.
- Generacion de codigo asistida en local: el modelo base Qwen3.5 rinde bien en codigo, pero antes de usarlo en produccion habria que confirmar el soporte de tool calling y ejecutar las pruebas de divergencia frente a llama.cpp.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm, medido el 2026-12-17 en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D02) con limite de potencia de 85 W, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 70,0 | +3 % |
| Decode, contexto 2k | 67,1 | +2 % |
| Decode, contexto 32k | 50,4 | +2 % |
| Prefill, documento 1k | 2.843,5 | +62 % |
| Prefill, documento 2k | 2.877,6 | +56 % |
| Prefill, documento 8k | 2.645,2 | +41 % |
| Prefill, documento 16k | 2.246,1 | +30 % |
| Prefill, documento 32k | 1.769,5 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones (mediana de 4 muestras para decode_2k; una muestra para el resto), sin barrido de ajuste en ninguno de los dos motores. llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`. Los margenes dentro de +-3 % se consideran empate. No se calcularon techos de roofline.

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 4B ocupa del orden de 2,5 a 3 GB de pesos mas la cache KV para 40.960 tokens, pero el paquete no publica cifras.
- GPUs recomendadas: Strix Halo segun la card; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado; el runtime Loom apunta a `amdgpu://` y no se documenta soporte CUDA.
- Despliegue: `loom-serve` de `hrx-loom` 0.3.0 (con la advertencia de que hace falta compilar desde el commit `c78994a957` de `loom-port`) o Lemonade. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Throughput medido: 70,0 tok/s en decode con prompt corto, 50,4 tok/s con 32k de contexto y hasta 2.877,6 tok/s en prefill; latencia no publicada.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.5-4B destilado) | 4B | 40.960 tokens | 70,0 tok/s decode, 2.877,6 tok/s prefill en Strix Halo | MIT | Paquete `.loom` en HF, requiere runtime borrador |
| GGUF original `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF` | 4B | no disponible | Referencia de comparacion; llama.cpp ROCm queda entre 2 % y 62 % por detras segun metrica | MIT (heredada) | HF, ejecutable con llama.cpp |
| Qwen3.5-4B base | 4B | no disponible | no disponible | no disponible | HF |
| Claude 4.6 Opus (modelo profesor) | no disponible | no disponible | no disponible | propietaria | API |

La comparativa se limita al mismo checkpoint servido por dos motores; no hay datos publicados para contrastar el modelo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit indicado.
- Correccion sin verificar: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens maximos de salida, lo que restringe cargas multi-usuario.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y muestreo marcados como "no determinados": no deben asumirse en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo.
- Modelo destilado de un modelo propietario: aunque la licencia declarada es MIT, conviene revisar las condiciones del modelo base y del profesor antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero habituales en modelos de 4B destilados.
- Idiomas soportados no declarados.
- Unico hardware medido: AMD Strix Halo; el rendimiento en otras GPUs es desconocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom
- Modelo base GGUF: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/50122775377
