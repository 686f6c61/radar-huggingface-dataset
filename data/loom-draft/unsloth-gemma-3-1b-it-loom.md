# loom-draft/unsloth-gemma-3-1b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-1b-it-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF cuantizado `gemma-3-1b-it-UD-Q4_K_XL.gguf`, derivado de `unsloth/gemma-3-1b-it-GGUF` (a su vez una cuantizacion Unsloth Dynamic del modelo Google Gemma 3 1B Instruct). No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

Su relevancia es de infraestructura: permite ejecutar Gemma 3 1B en GPUs AMD mediante el runtime `hrx-loom` y el servidor `loom-serve`, exponiendo una API compatible con `/v1/chat/completions` de OpenAI. El paquete esta marcado como runtime en borrador (draft): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han re-medido.

El modelo subyacente es Gemma 3 1B Instruct, un transformer pequeno de ~1.000 millones de parametros con ventana de contexto de 32.768 tokens y licencia MIT en este paquete (el checkpoint base de Google tiene su propia licencia de terminos de uso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B Instruct, checkpoint GGUF `UD-Q4_K_XL`) |
| Parametros totales | ~1.000 millones (familia Gemma 3 1B; no detallado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, `gemma-3-1b-it-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun la ficha del paquete) |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 40 descargas, 0 likes |

## Arquitectura y entrenamiento

El paquete no entrena nada: toma el GGUF `gemma-3-1b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-1b-it-GGUF` (commit `f0b45be`) y lo compila a programas `.loom` mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del propio runtime. Los artefactos generados son `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` (con su `model.json.lock` de hashes sha256) e `info.json`.

El modelo subyacente es un transformer decoder-only de la familia Gemma 3 de Google, en su variante de 1B parametros ajustada para instrucciones (it). El empaquetado aplica cuantizacion Q4_K_XL (Unsloth Dynamic) sobre los pesos originales. No se detallan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del runtime mas alla del propio backend de kernels generados para AMD. Las puertas de correccion del runtime (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional en formato chat, con API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: no aplicable segun la ficha del paquete.
- Modo de razonamiento o thinking: no aplicable segun la ficha del paquete.
- Decodificacion especulativa: no aplicable segun la ficha del paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined" en la ficha.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD: el paquete permite servir Gemma 3 1B sobre ROCm/hrx-loom mediante `loom-serve` o Lemonade, sin depender de CUDA ni de llama.cpp, lo que resulta adecuado para estaciones de trabajo con hardware AMD.
- Asistentes de chat ligeros en local: con 32.768 tokens de contexto y 4.096 de salida, el modelo puede gestionar conversaciones multi-turno y documentos de hasta 32k tokens en un portatil o mini-PC con GPU integrada AMD.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar un cliente OpenAI existente cambiando solo la URL base, util para pruebas sin coste de API en la nube.
- Evaluacion de runtimes: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) que permiten comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para validar el backend antes de adoptarlo en produccion.
- Procesamiento de documentos cortos y resumenes: la combinacion de cuantizacion Q4_K_XL (bajo uso de memoria) y contexto de 32k lo hace apto para tareas de extraccion y resumen en entornos con recursos limitados.
- Educacion y experimentacion con runtime: al ser un paquete draft con `REPORT.md` que documenta como se midieron los valores, sirve como caso de estudio reproducible de portabilidad de modelos GGUF a un runtime alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured". No hay numeros de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint es Q4_K_XL de un modelo de ~1B parametros, pero no se publican cifras de memoria del paquete.
- GPU recomendadas: el paquete esta orientado a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante ROCm/hrx-system; no se mencionan otras GPU.
- Cabe en GPU consumer: no disponible; el hardware objetivo declarado es Strix Halo (GPU integrada de AMD), no se detallan GPUs discretas.
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0`, con la salvedad de que la version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-1b-it-loom`). Tambien se puede usar `loom-fetch` para descargar el paquete.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU y `--pool_backing=fixed` reserva por adelantado el pool de memoria del preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| loom-draft/unsloth-gemma-3-1b-it-loom | ~1B | 32.768 | MIT (segun ficha) | `.loom` sobre GGUF Q4_K_XL, hrx-loom | Draft, sin mediciones |
| unsloth/gemma-3-1b-it-GGUF | ~1B | 32.768 | no disponible en la ficha | GGUF (Q4_K_XL), llama.cpp | Base del paquete |
| Gemma 3 1B Instruct (Google) | ~1B | 32.768 | Terminos de uso de Gemma | safetensors / GGUF | Modelo original |

No se dispone de mas alternativas comparables en la informacion proporcionada; los datos de rendimiento de las tres filas no estan publicados en la ficha, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Estado draft: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia, y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Sin benchmarks ni mediciones de rendimiento: no hay datos de calidad, latencia ni throughput.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Tool calling, thinking, decodificacion especulativa, vision y audio marcados como "not applicable"; el muestreo esta "not determined".
- Idiomas soportados no disponibles en la ficha.
- Licencia MIT declarada en el paquete, pero el checkpoint base de Google Gemma 3 tiene sus propios terminos de uso; conviene verificar la compatibilidad antes de uso comercial.
- Modelo de ~1B parametros cuantizado a Q4_K_XL: esperable mayor riesgo de alucinacion y menor precision en tareas complejas que modelos mayores, aunque no hay mediciones que lo cuantifiquen en esta ficha.
- Repositorio con 0,0 GB y 0 likes: el paquete es muy reciente (creado el 2026-12-15) y de adopcion minima (40 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-1b-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-3-1b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
