# loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) que empaqueta el checkpoint GGUF sin modificar `RVN-Q4_K_M.gguf` del modelo `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo sobre GPUs AMD mediante el runtime Loom del proyecto ROCm/hrx-system, con soporte de Lemonade como cliente.

El interes de esta ficha no es tanto el modelo base (un fine-tune de Qwen3.8-27B de 27 mil millones de parametros, cuantizado en Q4_K_M, con ajustes de "abliteration" que eliminan los rechazos de contenido) como el hecho de que se trata de un artefacto de runtime experimental: los programas se generaron con `loom-port` en el commit `85a695125d` contra ROCm/hrx-system `cffb8e5e85`, y la model card advierte explicitamente de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit.

La relevancia actual es doble: por un lado, demuestra un flujo de portado automatico de GGUF a un runtime alternativo a llama.cpp para hardware AMD (Strix Halo); por otro, publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo GGUF, con mejoras de prefill de hasta el 44 % en documentos de 2k tokens y una decodificacion practicamente empatada (entre -4 % y +2 % segun el contexto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint Qwen3.8-27B; no se detalla en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada, `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB reportado por Hugging Face |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `http://127.0.0.1:8080` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint base: no se indica numero de capas, dimensiones de atencion, mecanismo de atencion, ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa. El unico dato estructural relevante es que el GGUF no incluye cabeza MTP (multi-token prediction), por lo que la model card marca la decodificacion especulativa como "n/a" en las mediciones.

Tampoco se documentan datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO). El nombre del checkpoint sugiere dos intervenciones sobre el modelo Qwen3.8-27B original: un ajuste "Heretic" y una "abliteration" orientada a eliminar comportamientos de rechazo, pero no se aporta detalle tecnico de ninguno de los dos procesos. Lo que si se documenta es el proceso de portado: los programas `.loom` se generaron con la herramienta `loom-port` (commit `85a695125d`), contra ROCm/hrx-system `cffb8e5e85` con backports de runtime, sin ningun LLM en el bucle de generacion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset empaquetado.
- Salida maxima de 4.096 tokens por respuesta.
- Una unica peticion concurrente (sin batching paralelo en el preset).
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; la model card no confirma soporte de etiquetas think ni de "reasoning effort".
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://`, con un preset ya ajustado (`completion_spin_ns=4294967295`, `--pool_backing=fixed`). Es el caso de uso principal y el unico validado por el autor.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 504,8 tok/s en documentos de 2k y 299,9 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una maquina de escritorio con GPU integrada AMD.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye mediciones reproducibles contra llama.cpp ROCm `b1413` sobre el mismo GGUF y el mismo runner, lo que lo convierte en un banco de pruebas para comparar motores de inferencia en hardware AMD.
- Integracion via Lemonade: la model card documenta `lemonade pull loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`, pensado para usuarios que ya gestionan modelos locales con Lemonade (con la salvedad de que la version publicada de Lemonade todavia no sirve estos programas).
- Experimentacion con modelos sin censura en entornos de investigacion: el checkpoint base ha sido sometido a abliteration, por lo que puede emplearse en estudios sobre comportamiento de modelos, sesgos y eficacia de tecnicas de eliminacion de rechazos, siempre que el uso cumpla la licencia MIT y la legislacion aplicable.
- Despliegue de un endpoint local compatible con OpenAI para prototipos: el servidor expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que permite conectar clientes existentes (SDKs de OpenAI, scripts de evaluacion) sin adaptar el codigo.
- Comparacion de rendimiento prefill vs decode en cargas de trabajo documentales: las cifras publicadas (prefill +43 % a +44 % frente a llama.cpp en documentos de 1k-8k, decode -4 % a +2 %) permiten decidir en que escenarios conviene Loom y en cuales llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom (hrx-loom `loom-serve` desde loom-port `85a695125d`) frente a llama.cpp ROCm `b1413` con el mismo GGUF, el mismo runner y los mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 484,6 | +43 % |
| Prefill tok/s, documento 2k | 504,8 | +44 % |
| Prefill tok/s, documento 8k | 503,2 | +42 % |
| Prefill tok/s, documento 16k | 425,2 | +25 % |
| Prefill tok/s, documento 32k | 299,9 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Notas de metodologia relevantes: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; no se hizo barrido de ajuste en ninguno de los dos motores; un margen dentro de +-3 % se considera empate; las cifras de roofline no se calcularon. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 27B ocupa aproximadamente 16-17 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Strix Halo (GPU integrada de la familia Ryzen AI Max), validada en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPUs NVIDIA o consumer de escritorio: no documentada; el paquete esta generado contra ROCm/hrx-system y usa el dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade como cliente de gestion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 13,5 tok/s de decode en prompt corto y hasta 504,8 tok/s de prefill en documentos de 2k en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset; la fila de 4 streams aparece sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Heretic Abliterated, Q4_K_M, Loom) | 27B | 40.960 tokens (preset Loom) | 13,5 tok/s decode, 504,8 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime experimental |
| Mismo GGUF servido con llama.cpp ROCm `b1413` | 27B | 65.536 tokens (`-c 65536`) | Decode +-3 % respecto a Loom; prefill hasta 44 % inferior en documentos de 2k | MIT (checkpoint) | Ampliamente disponible |
| Checkpoint base `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | 27B | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos de ~27B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo frente a alternativas de la misma categoria mas alla de la comparativa de motores de inferencia publicada por el autor.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit. Esto invalida el despliegue directo en produccion sin trabajo adicional.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Modelo sometido a abliteration: el checkpoint base ha sido modificado para eliminar rechazos de contenido. Esto aumenta el riesgo de generar contenido danino, legalmente problematico o inexacto, y traslada al operador la responsabilidad de filtrado y politicas de uso.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones de calidad publicadas.
- Contexto limitado a 40.960 tokens en el preset Loom, inferior a los 65.536 configurados en la comparativa con llama.cpp.
- Concurrencia de una sola peticion: no apto para cargas multi-usuario sin modificar el preset o el motor.
- Sin soporte de imagen en Loom, pese a que el modelo upstream la soporta.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- Tool calling y modo thinking sin determinar: no se deben asumir en pipelines de agentes sin verificar.
- Licencia MIT: permisiva para uso comercial, pero no exime de cumplir la legislacion aplicable al contenido generado por un modelo sin censura.
- Repo de 0,0 GB reportado: puede indicar que los pesos no estan alojados en este repositorio y que el paquete solo contiene los programas `.loom` y el `model.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50680488875
