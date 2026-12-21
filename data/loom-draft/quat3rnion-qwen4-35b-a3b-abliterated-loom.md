# loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom

## Resumen

Quat3rnion-Qwen4-35B-A3B-abliterated-loom es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por loom-draft a partir del checkpoint GGUF sin modificar `Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF`, en su variante `Q4_K_M`. El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE (35B-A3B, es decir, unos 3.000 millones de parametros activos por token), en una version "abliterated" que elimina los mecanismos de rechazo del modelo original. El paquete no cambia los pesos: aporta los programas compilados y el manifiesto necesarios para servirlo con el runtime Loom de ROCm sobre GPUs AMD.

Su relevancia es de infraestructura mas que de modelado: Loom es una pila de inferencia alternativa a llama.cpp para hardware AMD (en concreto Strix Halo), y este paquete demuestra que un GGUF Q4_K_M de 35B puede servirse con un decode de 60,5 tok/s y un prefill de 173,5 tok/s en un runner Strix Halo a 85 W. Es un draft runtime: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (sparse mixture-of-experts), 35B-A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF cuantizado Q4_K_M empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos dispersa (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que explica su velocidad de decode en hardware de gama integrada. La variante "abliterated" procede de un proceso de edicion de pesos orientado a suprimir la direccion de rechazo aprendida, de modo que el modelo responde a peticiones que el Qwen4 original rechazaria; no se dispone de datos sobre el metodo exacto, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el runtime: loom-port genera programas `.loom` especificos para el GGUF (sin LLM en el bucle) y Loom los ejecuta sobre ROCm con espera activa de completions GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El GGUF no incluye cabeza MTP ni drafter publicado, por lo que la decodificacion especulativa no aplica en ninguna de las dos pilas comparadas.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": no determinado en la model card (las etiquetas think del modelo base no estan verificadas en Loom).
- Tool calling / function calling: no determinado.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles (idiomas no declarados en el repo).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (temperatura, top-p, etc.): no determinado.
- Contexto de 40.960 tokens por peticion con 1 peticion concurrente y hasta 4.096 tokens de salida.
- Decodificacion especulativa: no aplica (sin drafter ni cabeza MTP en el GGUF).

## Casos de uso

- Servicio de chat local en Strix Halo: el paquete se despliega con `lemonade pull` o `loom-fetch` + `loom-serve` y expone un endpoint OpenAI; a 60,5 tok/s de decode y 59,1 tok/s con 2k de contexto, es adecuado para un asistente de un solo usuario en una maquina AMD integrada de 85 W.
- Procesado de documentos largos hasta 40k tokens: con prefill de 169-173 tok/s en documentos de 1k a 32k, se puede resumir o extraer informacion de contratos, informes o transcripciones en una sola peticion, aunque el prefill es un 84-85 % mas lento que llama.cpp ROCm.
- Evaluacion de modelos "abliterated" para investigacion de seguridad: al eliminar los rechazos del Qwen4 original, sirve para estudiar comportamientos no filtrados y comparar con la version alineada; conviene aislarlo en un entorno controlado.
- Generacion de codigo y texto tecnico en local: el modelo de 35B con 3B activos ofrece calidad de un modelo grande con coste de inferencia de uno pequeno, util en estaciones de trabajo sin GPU NVIDIA.
- Prototipado de pipelines sobre ROCm: el paquete permite comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, como hace el propio benchmark del autor, para decidir el motor de inferencia en produccion.
- Base para fine-tuning o cuantizaciones adicionales: al ser un GGUF Q4_K_M con licencia MIT, se puede redistribuir y adaptar, aunque el formato `.loom` es especifico de Loom y no sustituye al GGUF original para otras herramientas.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismas prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,5 | +12 % |
| Decode tok/s, contexto 2k | 59,1 | +11 % |
| Decode tok/s, contexto 32k | 58,4 | +18 % |
| Prefill tok/s, documento 1k | 173,5 | -84 % |
| Prefill tok/s, documento 2k | 172,4 | -84 % |
| Prefill tok/s, documento 8k | 171,0 | -85 % |
| Prefill tok/s, documento 16k | 169,8 | -85 % |
| Prefill tok/s, documento 32k | 169,0 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa del orden de 20-22 GB de pesos, mas overhead de contexto y pool fijo de Loom.
- GPU objetivo del paquete: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no soportada por este paquete; Loom es una pila ROCm/AMD y los programas `.loom` son especificos de ese backend.
- Despliegue: `lemonade pull loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom`, o `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Runtime: hrx-loom 0.3.0 publicado y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 60,5 tok/s de decode en prompt corto, 58,4 tok/s a 32k de contexto, 169-173 tok/s de prefill; 1 peticion concurrente.
- No compatible con vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.loom`; para esas pilas hay que usar el GGUF original de Quat3rnion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Quat3rnion-Qwen4-35B-A3B-abliterated-loom | 35B totales, 3B activos | 40.960 tokens | MIT | `.loom` + `model.json`, runtime Loom (ROCm) | Draft runtime; decode +11-18 % vs llama.cpp, prefill -84-85 % |
| Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF | 35B totales, 3B activos | no disponible | MIT (heredada) | GGUF Q4_K_M, llama.cpp / Ollama / vLLM | Mismo modelo sin empaquetar; sirve en cualquier pila GGUF |
| Qwen4-35B-A3B (original, no abliterated) | 35B totales, 3B activos | no disponible | no disponible | safetensors / GGUF | Version alineada con rechazos; soporta imagen en upstream |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales, 3B activos | 65.536 tokens (`-c 65536`) | MIT | GGUF, llama.cpp | Referencia del benchmark: prefill mucho mas rapido, decode 11-18 % mas lento |

## Limitaciones y advertencias

- Estado de draft: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` estan sin evidencia, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Variante abliterated: los pesos han sido editados para eliminar rechazos, con el consiguiente riesgo de contenido inapropiado, sesgos amplificados y menor adherencia a politicas de seguridad; no es apta para atencion al cliente ni para exposicion publica sin filtros adicionales.
- Riesgo de alucinacion: inherente a un modelo de 35B cuantizado a Q4_K_M; la cuantizacion anade degradacion de calidad frente a BF16.
- Prefill lento: 169-173 tok/s, un 84-85 % por debajo de llama.cpp ROCm, lo que penaliza cargas con documentos largos o muchas peticiones.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por preset.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, modo de razonamiento y parametros de muestreo no determinados: no se deben asumir en produccion.
- Idiomas no declarados en el repositorio; el multilingueismo del Qwen4 original no esta verificado en este paquete.
- Hardware restringido a AMD ROCm (Strix Halo medido); no hay soporte para NVIDIA ni Apple Silicon en este formato.
- Licencia MIT heredada del modelo base; conviene verificar las condiciones del Qwen4 original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50627589010
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom/blob/main/info.json
