# loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom

## Resumen

`loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`, en su variante `ThinkingCap-Qwen3.8-27B-Q4_K_M.gguf`. No es un modelo nuevo: es una portabilidad del checkpoint base a un runtime alternativo (hrx-loom / Loom) orientado a aceleradores AMD, en concreto los SoC Strix Halo, con una API compatible con OpenAI en `/v1/chat/completions`.

El interes practico esta en el runtime, no en los pesos: el paquete permite servir el modelo de 27B cuantizado en Q4_K_M sobre AMD Strix Halo con un servidor HTTP propio, y el autor publica mediciones comparativas frente a llama.cpp ROCm. Segun esas mediciones, el rendimiento en decodificacion es practicamente identico al de llama.cpp (+2 % en prompt corto, 0 % a 2k de contexto, -5 % a 32k) y el prefill es entre un 5 % y un 20 % mas rapido en documentos de 1k a 16k, con un -16 % a 32k. El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

La licencia declarada es MIT y el pipeline en Hugging Face es `image-text-to-text`, aunque el runtime Loom no soporta entrada de imagen (el modelo subyacente si la soporta). La informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base es escasa: esta ficha se limita a lo que consta en la model card y en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen 3.8, 27B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del checkpoint; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF subyacente se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `ThinkingCap-Qwen3.8-27B-Q4_K_M.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura del modelo base ni sobre su entrenamiento. Lo unico que consta es que se trata de un checkpoint de 27B de la familia Qwen 3.8 afinado por `bottlecapai` (nombre `ThinkingCap-Qwen3.8-27B`), distribuido en GGUF y cuantizado en Q4_K_M. No hay datos en la informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo.

En el plano del runtime, el paquete Loom contiene kernels generados por `loom-port` (commit `85a695125d`) compilados contra ROCm/hrx-system (commit `cffb8e5e85`), con backports de runtime. El servidor expone una API estilo OpenAI, soporta 1 peticion concurrente y un maximo de 4096 tokens de salida por preset. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. El autor marca como no determinados el soporte de tool calling, el modo de razonamiento (etiquetas think), el esfuerzo de razonamiento, la entrada de audio y el muestreo.

## Capacidades

- Generacion de texto conversacional via `/v1/chat/completions` con esquema compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Maximo de 4096 tokens de salida por peticion (valor `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento y modo thinking (etiquetas think): no determinado en la informacion disponible; el nombre del modelo sugiere capacidad de razonamiento, pero el paquete no la verifica.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado).

## Casos de uso

- Servicio local de chat sobre AMD Strix Halo: el paquete esta pensado para servir el modelo de 27B en Q4_K_M en un SoC Strix Halo con `loom-serve` o Lemonade, con un endpoint compatible con OpenAI al que apuntar clientes existentes sin cambios de codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y un prefill medido de 347-396 tok/s en documentos de 8k-16k, es adecuado para resumir o extraer informacion de documentos extensos en una maquina de escritorio con GPU integrada AMD.
- Comparativa y evaluacion de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm con la misma GPU, el mismo GGUF y los mismos prompts, lo que lo convierte en un banco de pruebas reproducible para evaluar Loom frente a llama.cpp en Strix Halo.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a frameworks que hablan el protocolo OpenAI (clientes HTTP, orquestadores) siempre que se respete el limite de una peticion concurrente.
- Prototipado de asistentes de codigo o analisis en entornos sin GPU NVIDIA: al ser un runtime ROCm sobre hardware AMD, permite ejecutar un modelo de 27B cuantizado donde no hay CUDA disponible.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion y uso comercial, sujeto a las condiciones del checkpoint base.
- Evaluacion de cuantizacion Q4_K_M en produccion: util para medir la perdida de calidad y el rendimiento real de Q4_K_M en un modelo de 27B sobre hardware de consumo antes de comprometerse con una configuracion.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, el mismo runner y los mismos prompts. Son metricas de inferencia, no de calidad del modelo.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,9 | +2 % |
| Decode tok/s, contexto 2k | 12,6 | +0 % |
| Decode tok/s, contexto 32k | 10,6 | -5 % |
| Prefill tok/s, documento 1k | 393,6 | +20 % |
| Prefill tok/s, documento 2k | 406,0 | +20 % |
| Prefill tok/s, documento 8k | 395,8 | +15 % |
| Prefill tok/s, documento 16k | 347,4 | +5 % |
| Prefill tok/s, documento 32k | 257,9 | -16 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia declarada: mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), sin barrido de ajuste en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, medicion del 2026-12-19 en un runner X2-LA03-S01-D05. Un margen dentro de +-3 % se considera empate. El autor indica que el roofline no se ha calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es de 27B en Q4_K_M; el paquete no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (SoC con GPU integrada AMD), unico dispositivo validado en las mediciones del autor.
- Cabe en GPU de consumo: si, sobre Strix Halo segun las mediciones publicadas; no hay datos para GPUs NVIDIA de consumo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: decode de 12,9 tok/s con prompt corto y 10,6 tok/s a 32k de contexto; prefill entre 257,9 y 406,0 tok/s segun longitud del documento, medidos en Strix Halo a 85 W.
- Requisito de compilacion: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.
- Ajustes de ejecucion: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria al inicio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom` | 27B | 40.960 tokens (preset Loom) | Decode 10,6-12,9 tok/s y prefill 257,9-406,0 tok/s en Strix Halo (medido por el autor) | MIT | Paquete Loom en Hugging Face; requiere runtime borrador |
| `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF` (modelo base) | 27B | no disponible (llama.cpp se ejecuta con `-c 65536` en la comparativa) | Referencia de la comparativa: dentro de +-3 % del paquete Loom en decode, 5-20 % mas lento en prefill hasta 16k | no disponible en la informacion proporcionada | GGUF en Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1412`) sirviendo el mismo GGUF | 27B | 65.536 tokens (argumento `-c 65536`) | Base de comparacion: empate en decode, inferior en prefill hasta 16k, superior en prefill a 32k | MIT (llama.cpp) | Runtime ampliamente disponible |

No se dispone de datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Las puertas de correccion del paquete no tienen evidencia: `kernel_tests` (tests de kernels generados frente a referencias), `golden` (referencia de llama.cpp con tokens greedy y top-5 log-probs), `compare` (comparacion token a token) y `kl` (distancia de probabilidades frente a la matematica exacta del modelo) aparecen como "no evidence". No hay garantia publicada de que la salida coincida con la del modelo base.
- El soporte de tool calling, razonamiento (etiquetas think), esfuerzo de razonamiento, audio y muestreo esta marcado como "not determined".
- Sin entrada de imagen en Loom, aunque el modelo upstream la soporte.
- Una sola peticion concurrente y maximo de 4096 tokens de salida por preset: limita el uso en produccion con carga concurrente.
- Decodificacion especulativa no disponible: sin cabeza MTP en el GGUF ni drafter publicado.
- Rendimiento en decodificacion inferior a llama.cpp a 32k de contexto (-5 %) y en prefill a 32k (-16 %).
- Mediciones realizadas en un unico tipo de hardware (Strix Halo, 85 W) y con runners que varian entre sesiones; la metodologia usa una sola muestra para casi todas las filas.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos de mayor bit-depth; no hay evaluacion de calidad publicada.
- La licencia MIT del paquete no sustituye a las condiciones del checkpoint base, que no se detallan en la informacion disponible.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom
- Modelo base GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50516769720
