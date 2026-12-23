# loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom

## Resumen

`loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF cuantizado `rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF`, que a su vez deriva del modelo HyperCLOVAX-SEED-Text-Instruct-1.5B de Naver. El paquete no modifica los pesos: reproduce el mismo GGUF con kernels compilados para el runtime Loom sobre ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo).

El interés de esta ficha no radica en un modelo nuevo, sino en el empaquetado para un runtime alternativo a llama.cpp en hardware AMD. La model card reporta cifras de rendimiento frente a llama.cpp ROCm (por ejemplo, 125,9 tok/s de decodificación con contexto de 2k y 6.549,2 tok/s de prefill con documento de 2k, con un margen de +23 % en este último caso), lo que lo convierte en una referencia útil para evaluar el estado de madurez del ecosistema Loom.

Se trata de un modelo de texto de 1.500 millones de parámetros en cuantización Q4_K_M, con una ventana de contexto declarada de 40.960 tokens por petición, licencia MIT y una única capacidad concurrente. El paquete se publica como borrador ("draft runtime") y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base HyperCLOVAX-SEED-Text-Instruct-1.5B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1,5B (segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve el preset incluido |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es HyperCLOVAX-SEED-Text-Instruct-1.5B, un transformer decoder-only de 1,5B parámetros afinado para instrucciones. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo original de Naver.

El paquete Loom en sí no reentrena ni modifica el modelo: es una traducción del grafo de inferencia del GGUF a programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), con backports de runtime. Las innovaciones relevantes son de infraestructura: kernels generados específicos para AMD, modo de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional en modo instruct (chat multi-turno) a través de una API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling / function calling: no aplicable según la model card del paquete.
- Modo razonamiento o thinking: no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint `/v1/chat/completions`, por lo que puede integrarse en aplicaciones de chat de escritorio sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 6.549,2 tok/s en documentos de 2k y 1.829,3 tok/s en documentos de 32k, es viable resumir o extraer información de contratos, informes o transcripciones en un solo paso.
- Evaluación comparativa de runtimes en AMD: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts.
- Prototipado de pipelines de inferencia en ROCm: al usar el mismo checkpoint GGUF que llama.cpp, permite validar la paridad de salidas (gates `golden` y `compare`) antes de migrar cargas de trabajo.
- Generación de respuestas en herramientas internas con licencia permisiva: la licencia MIT del paquete facilita su incorporación a productos propietarios sin obligaciones de atribución complejas.
- Docencia e investigación sobre cuantización Q4_K_M: un modelo de 1,5B en Q4_K_M cabe en memoria de GPU integrada y permite experimentar con cuantización, latencia y longitud de contexto sin infraestructura de datacenter.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D05, límite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 111,7 | -33 % |
| Decode tok/s, contexto 2k | 125,9 | -10 % |
| Decode tok/s, contexto 32k | 50,0 | -1 % |
| Prefill tok/s, documento 1k | 5.749,4 | -1 % |
| Prefill tok/s, documento 2k | 6.549,2 | +23 % |
| Prefill tok/s, documento 8k | 3.903,4 | -7 % |
| Prefill tok/s, documento 16k | 4.259,6 | +26 % |
| Prefill tok/s, documento 32k | 1.829,3 | -25 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Metodología: mediana de 6 sesiones (3 muestras para prefill_8k, 4 para decode_2k, 1 para el resto), mismas prompts y mismo runner; Loom con espera activa y preset del paquete, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 1,5B ocupa aproximadamente 1 GB de pesos, más la caché KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medida en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: el paquete está orientado a AMD vía ROCm/hrx-system; no se declara soporte para NVIDIA ni para GPUs de consumo concretas.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks; 125,9 tok/s de decodificación con contexto de 2k y 50,0 tok/s con contexto de 32k en Strix Halo.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 1,5B | 40.960 | 125,9 tok/s decode 2k; 6.549,2 tok/s prefill 2k (Strix Halo) | MIT | Hugging Face, runtime borrador |
| Mismo GGUF en llama.cpp ROCm | 1,5B | 65.536 configurado (`-c 65536`) | Referencia de comparación; Loom queda entre -33 % y +26 % según métrica | MIT (paquete) | llama.cpp `b1413` |
| HyperCLOVAX-SEED-Text-Instruct-1.5B original | 1,5B | No disponible | No disponible | No disponible | Naver / Hugging Face |
| Modelos de ~1,5B comparables (p. ej. Qwen2.5-1.5B-Instruct) | 1,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa de calidad frente a otros modelos de 1,5B no está disponible en la información proporcionada; la única comparación documentada es de rendimiento de inferencia frente a llama.cpp con el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en estado borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud no verificada: los gates `kernel_tests`, `golden` y `compare` figuran como "no evidence" o incompletos en la model card; no hay confirmación de paridad de salida frente a llama.cpp.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, lo que limita el throughput en generación larga.
- Concurrencia de 1 petición: no apto para servir múltiples usuarios simultáneos sin replicar instancias.
- Límite de 4.096 tokens de salida por respuesta según el preset.
- Tool calling, razonamiento y multimodalidad no soportados.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de calidad para este checkpoint; al ser un modelo de 1,5B, la fiabilidad en tareas de razonamiento complejo es limitada.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base HyperCLOVAX deben verificarse en su ficha original antes de uso comercial.
- Hardware restringido: las mediciones son específicas de AMD Strix Halo; el rendimiento en otras GPU AMD o NVIDIA no está documentado.
- El tamaño del repo figura como 0,0 GB en los metadatos, lo que puede indicar que los artefactos no están completamente indexados o se sirven por otro medio.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom
- Checkpoint GGUF base: https://huggingface.co/rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50637179608
