# loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante cuantizada `RVN-Q4_K_M.gguf`). El autor, `loom-draft`, lo publica como borrador de runtime para GPUs AMD Strix Halo, generado con la herramienta `loom-port` (sin LLM en el bucle) contra la revision `cffb8e5e85` de ROCm/hrx-system.

El modelo subyacente es un Qwen de 27.000 millones de parametros, en una variante "Heretic-Abliterated-Uncensored" que elimina los mecanismos de rechazo del modelo original. La relevancia de este repositorio no reside en una nueva arquitectura, sino en el runtime: expone una API compatible con `/v1/chat/completions` de OpenAI sobre un GGUF Q4_K_M ya existente, con ventana de contexto de 40.960 tokens por peticion y un rendimiento medido frente a llama.cpp ROCm en el mismo hardware.

Se trata de un paquete de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las puertas de verificacion de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay informacion publicada en la documentacion disponible sobre la arquitectura del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint indica que deriva de un Qwen de 27B y que ha sido sometido a un proceso de "abliteracion" (eliminacion de direcciones de rechazo en el espacio de activaciones), pero no se aportan detalles tecnicos del procedimiento.

Lo que si esta documentado es la capa de despliegue: el paquete contiene programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), con backports de runtime. El servidor `loom-serve` expone una API estilo OpenAI y soporta dos opciones relevantes de ejecucion: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, con prefill medido hasta 32k tokens.
- Salida maxima de 4.096 tokens (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: estado no determinado.
- Reasoning effort: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (sampling): estado no determinado.
- Multilingue: no disponible.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y levanta un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite sustituir llamadas a la API de OpenAI por inferencia local sin cambiar el codigo cliente.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 420,4 tok/s en documentos de 16k y 296,2 tok/s en 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que caben en una sola ventana.
- Prototipado de asistentes conversacionales sin censura: la variante "Uncensored" elimina los rechazos del modelo base, lo que resulta util para investigacion sobre seguridad, red teaming y evaluacion de sesgos, siempre que se asuma el riesgo asociado.
- Evaluacion comparativa de runtimes: el repositorio incluye una metodologia reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) que sirve para medir Loom frente a llama.cpp ROCm en tareas de decode y prefill.
- Inferencia en entornos con limitacion de memoria: la cuantizacion Q4_K_M reduce el peso del modelo a aproximadamente 16-17 GB, lo que permite cargarlo en sistemas con memoria unificada de 64-128 GB como Strix Halo.
- Integracion en pipelines de CI para pruebas de regresion de inferencia: el servidor expone un endpoint HTTP estable y el paquete fija preset y limites, lo que facilita ejecutar pruebas deterministas de latencia y throughput.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts (`-ngl 99 -cram 0 -c 65536 -np 1`):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 475,6 | +42 % |
| Prefill tok/s, documento 2k | 496,4 | +44 % |
| Prefill tok/s, documento 8k | 497,4 | +43 % |
| Prefill tok/s, documento 16k | 420,4 | +25 % |
| Prefill tok/s, documento 32k | 296,2 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; medicion del 2026-12-20 en un runner X2-LA03-S04-D05. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF Q4_K_M de un modelo de 27B ocupa aproximadamente 16-17 GB, mas overhead de contexto y pool de memoria; el preset Loom usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU objetivo: AMD Strix Halo (memoria unificada), unico hardware con mediciones publicadas.
- Cabe en GPU de consumo: si, en iGPU con memoria unificada de 64 GB o superior (Strix Halo); no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade; llama.cpp ROCm se usa como referencia comparativa, no como runtime del paquete.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto, 10,9 tok/s a 32k de contexto, 475-497 tok/s de prefill hasta 8k y 296,2 tok/s a 32k, con 1 peticion concurrente y limite de 85 W.
- Advertencia de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` (este) | 27B | 40.960 tokens | Loom (borrador) | MIT | Hugging Face, 146 descargas |
| `slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | 27B | no disponible | llama.cpp, Loom | MIT | Hugging Face (modelo base) |
| Qwen3 27B (familia original) | 27B | no disponible | llama.cpp, vLLM, TGI | no disponible | Hugging Face |

La comparativa se limita al ecosistema Qwen de 27B porque no hay datos publicados de modelos alternativos en la informacion disponible. La diferencia principal frente al GGUF base es el runtime: Loom ofrece una API OpenAI y mejor prefill (+42 % a +44 % hasta 8k) a costa de un decode ligeramente inferior a 32k (-5 %) y de un estado de madurez menor.

## Limitaciones y advertencias

- Estado de borrador: el autor indica explicitamente que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento, reasoning effort y muestreo estan sin determinar; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- La variante "Uncensored" elimina los rechazos del modelo base: mayor riesgo de generar contenido danino, sesgado o ilegal, y de alucinacion sin filtros de seguridad.
- Licencia MIT en el paquete, pero la licencia y las condiciones del modelo base Qwen no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Idiomas soportados no documentados.
- Rendimiento medido unicamente en Strix Halo a 85 W; no hay datos para otras GPU.
- El repositorio ocupa 0,0 GB segun la metadata de Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50643426054
