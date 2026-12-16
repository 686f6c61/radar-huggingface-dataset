# 1bit-MONSTER/qwen3-vl-8b-instruct-loom

## Resumen
`1bit-MONSTER/qwen3-vl-8b-instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-VL-8B-Instruct-GGUF`, en su variante `Qwen3VL-8B-Instruct-Q4_K_M.gguf`. Lo publica el usuario 1bit-MONSTER y esta pensado para ejecutarse con `loom-serve` sobre GPUs AMD, en concreto el APU AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151). No es un modelo nuevo ni un fine-tuning: es una distribucion optimizada de inferencia con pesos, proyector multimodal y preset de ejecucion.

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo multimodal de vision-lenguaje de la familia Qwen3-VL, con unos 8.000 millones de parametros, cuantizacion Q4_K_M y una ventana de contexto declarada de 208.896 tokens por peticion en este preset. Su relevancia ahora es practica: demuestra inferencia de un VLM de 8B en hardware de consumo AMD con backend ROCm/IREE, con cifras medidas frente a llama.cpp ROCm (hasta +84 % en prefill de documentos de 2k tokens y +20 % en decode con 2k de contexto).

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, entrada de imagen mediante el proyector `mmproj-Qwen3VL-8B-Instruct-F16.gguf` y hasta 4 peticiones concurrentes. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Qwen3-VL; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 208.896 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en F16 (`mmproj-Qwen3VL-8B-Instruct-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento
El paquete no define una arquitectura propia: reutiliza el checkpoint GGUF `Qwen3VL-8B-Instruct-Q4_K_M.gguf` de `Qwen/Qwen3-VL-8B-Instruct-GGUF` sin modificarlo, junto con el proyector multimodal F16 `mmproj-Qwen3VL-8B-Instruct-F16.gguf`. La capa especifica del proyecto es el runtime: programas `.loom` generados con el flujo `loom-skills` sobre un Ryzen AI Max+ 395 y servidos por `loom-serve` (version `hrx-loom[hf]==0.3.0`), con backend IREE sobre ROCm y opciones de ejecucion como `--pool_backing=fixed` y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

No se proporcionan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. Tampoco se documenta decodificacion especulativa: la tabla de rendimiento marca esa fila como "n/a" y la metodologia indica que no hay cabecera MTP en el GGUF ni drafter para este modelo exacto, por lo que ambas comparativas se midieron sin drafting.

## Capacidades
- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`), con entrada de imagen mediante partes `image_url` al estilo OpenAI.
- Tool calling / function calling con esquema OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`, lo que facilita integrarla en clientes y frameworks existentes.
- Concurrencia de hasta 4 peticiones simultaneas con el preset incluido.
- Limite de salida de 4.096 tokens por defecto (`max_tokens` del preset).
- Contexto largo de hasta 208.896 tokens por peticion.
- Modo de razonamiento o "thinking": no aplicable segun la tabla de features del paquete.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (sampling): no determinado en la informacion proporcionada.

## Casos de uso
- Analisis de documentos largos con imagenes intercaladas: el preset admite 208.896 tokens por peticion, de modo que se pueden procesar informes, contratos o expedientes completos con figuras y tablas en una sola llamada, sin trocear el contexto.
- Atencion al cliente multimodal: el modelo acepta imagenes (capturas de pantalla, fotos de producto, tickets) y texto en la misma conversacion, con tool calling para consultar sistemas internos; encaja en flujos de soporte donde el usuario adjunta evidencia visual.
- Extraccion estructurada de informacion de imagenes: con tool calling y salida JSON, se puede usar para convertir facturas, albaranes o formularios escaneados en registros estructurados dentro de un pipeline de ingestion.
- Asistentes agenticos con acceso a herramientas: la combinacion de tool calling, contexto largo y 4 peticiones concurrentes permite agentes multi-paso que consultan APIs y mantienen estado de conversacion extenso.
- Despliegue local en hardware AMD de consumo: el paquete esta medido en un Ryzen AI Max+ 395 con Radeon 8060S, por lo que sirve para prototipos y demos en estaciones de trabajo AMD sin GPU dedicada de datacenter, usando `loom-fetch` y `loom-serve`.
- Evaluacion comparativa de runtimes de inferencia: al incluir una tabla de rendimiento frente a llama.cpp ROCm con la misma maquina, el mismo GGUF y los mismos prompts, es un punto de partida reproducible para medir prefill y decode en Strix Halo.
- Procesamiento por lotes de documentos con prefill intensivo: las mejoras medidas en prefill (de 721,8 a 1.268,5 tok/s en documentos de 8k y de 471,5 a 811,0 tok/s en 32k) lo hacen adecuado para cargas donde domina la lectura de contexto frente a la generacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son de rendimiento de inferencia del paquete Loom frente a llama.cpp ROCm, medidos el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S (Puppy 26.04), con el mismo GGUF, la misma maquina y los mismos prompts, sin ajuste fino de parametros en ninguno de los dos motores:

| Metrica | llama.cpp (ROCm) | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 44,6 | +5 % | 48,8 | 91 % |
| Decode tok/s, contexto 2k | 33,7 | 40,6 | +20 % | 45,9 | 88 % |
| Decode tok/s, contexto 32k | 22,3 | 22,9 | +3 % | 24,3 | 94 % |
| Prefill tok/s, documento 1k | 1.048,8 | 1.475,4 | +41 % | 3.087,5 | 48 % |
| Prefill tok/s, documento 2k | 837,9 | 1.540,5 | +84 % | 3.024,6 | 51 % |
| Prefill tok/s, documento 8k | 721,8 | 1.268,5 | +76 % | 2.695,2 | 47 % |
| Prefill tok/s, documento 16k | 596,7 | 1.061,8 | +78 % | 2.353,6 | 45 % |
| Prefill tok/s, documento 32k | 471,5 | 811,0 | +72 % | 1.877,5 | 43 % |
| 4 streams, decode agregado tok/s | 131,6 | 169,6 | +29 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia relevantes: los valores son la mediana de una sesion (mediana de 1 en el caso de 4 streams); Loom se cronometra desde el cliente y llama.cpp desde su servidor; los argumentos del servidor llama.cpp ROCm no se registraron; la maquina tenia carga (load average de 2,64 al inicio y 4,27 al final sobre 32 nucleos), por lo que las cifras son un suelo y no una medida en maquina ociosa. El roofline corresponde a 228 GB/s y 44 TFLOP/s sostenidos a 85 W para este GGUF en gfx1151.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El paquete usa el GGUF Q4_K_M de un modelo de 8B mas el proyector de vision en F16; la memoria real depende del preset y del pool fijado con `--pool_backing=fixed`.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con grafica Radeon 8060S (gfx1151, Strix Halo), un APU con memoria unificada; el paquete esta orientado a `--device=amdgpu://`.
- GPU dedicadas recomendadas: no disponible; no se han publicado medidas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: si, en el APU Strix Halo citado; no hay datos para tarjetas consumer NVIDIA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), con API OpenAI en el puerto 8080. En hosts con memlock de 8 MiB hay que lanzarlo con `systemd-run` y `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput: segun la tabla anterior, 44,6 tok/s de decode con prompt corto, 40,6 tok/s con 2k de contexto y 22,9 tok/s con 32k; prefill de 1.475,4 tok/s en documentos de 1k y 811,0 tok/s en 32k; 169,6 tok/s agregados con 4 streams.
- Concurrencia: 4 peticiones simultaneas con el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3-vl-8b-instruct-loom | 8B (Q4_K_M) | 208.896 tokens por peticion | 44,6 tok/s decode y 1.475,4 tok/s prefill en Strix Halo (medido) | Apache 2.0 | Paquete Loom en Hugging Face; runtime `hrx-loom` |
| Qwen/Qwen3-VL-8B-Instruct-GGUF | 8B (GGUF) | no disponible en la informacion proporcionada | 42,5 tok/s decode y 1.048,8 tok/s prefill en la misma maquina con llama.cpp ROCm | Apache 2.0 | GGUF en Hugging Face |
| llama.cpp ROCm como runtime alternativo | mismo GGUF | no disponible | 33,7 tok/s decode a 2k y 837,9 tok/s prefill a 2k | MIT (runtime) | open source |

La comparativa se limita al mismo checkpoint y a los dos motores medidos; no se dispone de datos de otros modelos de la misma categoria (por ejemplo, otros VLM de 8B) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se aportan metricas de fidelidad; al ser un VLM de 8B cuantizado en Q4_K_M, conviene validar salidas en tareas sensibles.
- Correctitud del paquete: la seccion de correctitud de la model card marca como "no evidence" las puertas `kernel_tests`, `golden`, `compare` y `vision`; es decir, no hay evidencia publicada de que los kernels generados coincidan con las implementaciones de referencia ni de paridad token a token con llama.cpp.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime `hrx-loom` por separado.
- Compatibilidad de hardware: el paquete esta generado y medido para AMD Strix Halo (gfx1151) con `loom-serve`; no hay datos de funcionamiento en otras GPUs ni en CUDA.
- Limitaciones de contexto e idioma: el contexto declarado es de 208.896 tokens por peticion, pero el rendimiento cae con la longitud (22,9 tok/s de decode a 32k); los idiomas soportados no estan documentados.
- Restricciones de produccion: maximo de 4 peticiones concurrentes con el preset, limite de 4.096 tokens de salida, sin decodificacion especulativa y con muestreo no determinado.
- Entorno: en hosts con memlock bajo (8 MiB) es necesario ajustar `ulimit -l` o usar `systemd-run` con el filtro de syscalls indicado; las mediciones se tomaron en una maquina con carga, por lo que son un suelo.
- Fecha de creacion del repositorio: 2026-12-02, con actualizacion el 2026-12-15; el ecosistema Loom es reciente y con poca adopcion (124 descargas, 0 likes).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-8b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
