# 1bit-MONSTER/qwen3.5-35b-a3b-loom

## Resumen
Este repositorio no contiene un modelo de pesos propios, sino un paquete Loom (`.loom` programs y un `model.json`) para servir el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` publicado por `unsloth/Qwen3.5-35B-A3B-GGUF`. Lo distribuye el usuario de Hugging Face `1bit-MONSTER` y está pensado como alternativa de ejecución a llama.cpp sobre GPUs AMD tandem iGPU, en concreto una Ryzen AI Max+ 395 con Radeon 8060S ("Strix Halo"). El autor documenta una medición reproducible de calidad y rendimiento frente a llama.cpp ROCm con el mismo GGUF y la misma máquina.

El modelo base Qwen3.5-35B-A3B pertenece a la familia Qwen3.5 de Alibaba, con arquitectura MoE de 35B parámetros totales y 3B activos (de ahí "35B-A3B"). El empaquetado se centra en hacer viable ese modelo en una GPU integrada de 22,24 GB de pesos cuantizados, con decodificación especulativa DFlash (profundidad 3) y un preset de memoria fija.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse a 85,5 tok/s de decodificación y hasta 2.632 tok/s de prefill en hardware integrado AMD, con un margen de entre +23 % y +115 % frente a llama.cpp ROCm en la mayoría de los casos, aunque se queda atrás en decodificación con contexto de 32k (-3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer Mixture-of-Experts; detalles de bloques no disponibles) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 32k tokens (según las pruebas del autor; no se indica el máximo soportado) |
| Tipos de cuantizacion | UD-Q4_K_XL empaquetado (22,24 GB); en el ladder: BF16 (69,38 GB), Q8_0 (36,90 GB), Q6_K (28,85 GB), Q5_K_M (26,25 GB), Q3_K_M (16,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF servido mediante paquete Loom (`.loom` programs + `model.json`) |

## Arquitectura y entrenamiento
El checkpoint base es `unsloth/Qwen3.5-35B-A3B-GGUF`, revisión `bc014a17`, de la familia Qwen3.5 en configuración MoE: 35B parámetros totales con 3B activos por token. No se ha publicado en esta ficha la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF/DPO. El soporte de "thinking mode" se deduce del ejemplo de la API, que pasa `enable_thinking: false` en `chat_template_kwargs`, pero no hay más detalle técnico.

Sobre la cuantización, el autor mide la divergencia KL de cada avatar GGUF frente al BF16 de referencia mediante `llama-perplexity --kl-divergence` de su fork de llama.cpp (`345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de `wikitext-2-raw`. Sus reglas de selección: el avatar más pequeño que supera el 95 % de coincidencia en top-1 con al menos un error estándar de margen. El UD-Q4_K_XL obtiene 0,0097 de KLD y 95,91 ± 0,31 % de coincidencia; Q3_K_M cae a 92,87 % y queda descartado. La referencia BF16 da PPL 7,0099 ± 0,27014.

Además, el paquete activa decodificación especulativa con DFlash a profundidad 3 (sólo en las pruebas de 1 flujo), lo que explica parte de la ventaja de decodificación en contexto corto y de 2k.

## Capacidades
- Generación de texto conversacional y chat multi-turno (endpoint compatible con la API OpenAI `/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `enable_thinking` en `chat_template_kwargs`.
- Servicio de prompts largos: hasta 32k tokens de contexto, con prefill expuesto en las pruebas del autor.
- Atención a la capacidad multilingüe: no hay datos de idiomas en el repo.
- Tool calling y function calling: no consta en la información del repositorio.
- Agentes y razonamiento multi-paso: no consta en la información del repositorio.
- Visión y audio: no constan.
- Capacidades especializadas (código, matemáticas): no documentadas en esta ficha.

## Casos de uso
- Servicio local de chat en una workstation Ryzen AI Max+ 395: arrancar con `loom-serve` y servir un MoE de 35B (3B activos) en la iGPU con 22,24 GB de pesos, sin GPU discreta.
- Asistente de documentos largos en local: el modelo mantiene 32k tokens de contexto y la evaluación arroja 2.082 tok/s de prefill a 32k y 2.632 tok/s a 8k, lo que hace viable cargar un PDF extenso antes de la respuesta.
- RAG de baja latencia con contexto de ~2k: con 74 tok/s de decodificación tras 2k de contexto, la ventana típica de RAG cuadra y la latencia por token usable en UI interactiva.
- Evaluación de cuantizaciones para ingeniería de despliegue: el repo incluye la metodología (KLD y top-1 frente a BF16) reproducida con `llama-perplexity --kl-divergence`, reutilizable como protocolo interno.
- Batch de cuatro peticiones simultáneas: el repo mide 4 streams con 167,2 tok/s agregados, útil para un servicio interno con varios usuarios concurrentes sin GPU dedicada.
- Entorno de experimentación de agentes e investigación con presupuesto de memoria: cargar el preset con `--pool_backing=fixed` para evitar crecimientos elásticos de pool si el modelo debe compartir la iGPU con otras tareas.
- Migración de un pipeline llama.cpp a Loom: el paquete expone el mismo GGUF con API compatible con OpenAI, así que el cliente HTTP no necesita cambios.

## Benchmarks y rendimiento
Sólo se han publicado mediciones de cuantización (divergencia frente al BF16) y de motor (Loom vs llama.cpp ROCm) sobre Ryzen AI Max+ 395 con Radeon 8060S. No hay datos de MMLU, HumanEval, GSM8K ni similares.

Cuantizaciones frente al BF16 de referencia (wikitext-2, 16 ventanas × 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 69,38 GB | 0,0000 | 100,00 % |
| Q8_0 | 36,90 GB | 0,0043 | 97,38 ± 0,25 % |
| Q5_K_M | 26,25 GB | 0,0063 | 96,86 ± 0,27 % |
| Q6_K | 28,85 GB | 0,0068 | 96,64 ± 0,28 % |
| UD-Q4_K_XL (este paquete) | 22,24 GB | 0,0097 | 95,91 ± 0,31 % |
| Q3_K_M | 16,36 GB | 0,0337 | 92,87 ± 0,40 % |

Rendimiento de motor (misma máquina, mismos prompts; Loom con DFlash profundidad 3, llama.cpp ROCm sin drafting):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 58,6 | 85,5 | +46 % |
| Decode tok/s, contexto 2k | 48,7 | 74,0 | +52 % |
| Decode tok/s, contexto 32k | 44,0 | 42,8 | -3 % |
| Prefill tok/s, 1k | 1.359,2 | 2.269,4 | +67 % |
| Prefill tok/s, 2k | 1.324,7 | 2.465,2 | +86 % |
| Prefill tok/s, 8k | 1.322,8 | 2.632,4 | +99 % |
| Prefill tok/s, 16k | 1.154,0 | 2.430,7 | +111 % |
| Prefill tok/s, 32k | 968,4 | 2.082,1 | +115 % |
| 4 streams, decode agregado | 135,4 | 167,2 | +23 % |

## Requisitos de hardware
- VRAM/VRAM compartida: el paquete UD-Q4_K_XL pesa 22,24 GB en disco. Para Q8_0 se necesitan 36,90 GB y para BF16, 69,38 GB.
- GPUs objetivo: Radeon 8060S de Ryzen AI Max+ 395 (GPU integrada AMD "Strix Halo"), única placa medida. No hay datos de NVIDIA ni de GPU discretas AMD.
- Consumer GPU: cabe en iGPU con memoria unificada de 32 GB o superior, dado el peso de 22,24 GB. No hay mediciones en RTX 4090, 3090 u otras tarjetas.
- Opciones de despliegue: Loom (`hrx-loom[hf]==0.3.0`, `loom-fetch`, `loom-serve`), con opciones `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. El paquete compara contra llama.cpp ROCm, pero no se listan vLLM, Ollama ni TGI para este formato.
- Requisito adicional: con memlock de 8 MiB (host estándar), hay que lanzar `loom-serve` bajo `systemd-run --user` con `SystemCallFilter=~io_uring_setup` (IREE cae a su POSIX proactor), o subir `ulimit -l`.
- Latencia y throughput estimados: los de la tabla de benchmarks, con la salvedad de que las mediciones son de una sola sesión y la máquina tenía carga (load average 4,61–9,4 sobre 32 cores).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Motor / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B · paquete Loom | 35B / 3B | 32k en pruebas | Loom, UD-Q4_K_XL (22,24 GB) | apache-2.0 | 85,5 tok/s decode corte, 2.082 tok/s prefill 32k |
| Qwen3.5-35B-A3B · llama.cpp ROCm | 35B / 3B | 32k en pruebas | llama.cpp ROCm, mismo GGUF | apache-2.0 | 58,6 tok/s decode corte, 968 tok/s prefill 32k |
| Qwen3.5-35B-A3B · unsloth GGUF | 35B / 3B | no disponible | GGUF (Q3_K_M a BF16) | apache-2.0 | Referencia de calidad; sin paquete Loom |

Los tres comparten pesos; la diferencia es el runtime y el perfil de memoria. No se comparan con otros modelos de familia distinta porque no hay datos de rendimiento de tareas en el repo.

## Limitaciones y advertencias
- Modelo heredado, no entrenado por 1bit-MONSTER: la calidad real depende del checkpoint Qwen3.5-35B-A3B. Cualquier sesgo de ese modelo aplica a este paquete.
- Riesgo de alucinación: no hay datos de evaluación de tareas (MMLU, HumanEval) en el repositorio; sólo se mide fidelidad de cuantización frente a BF16.
- La pérdida de calidad con UD-Q4_K_XL es medible (KLD 0,0097; 95,91 % de coincidencia top-1). Si el umbral necesario es más estricto, hay que subir a Q5_K_M o Q6_K, al coste de 26,25–28,85 GB.
- Idiomas: no consta la lista soportada en el repositorio ni en la documentación vinculada.
- Rendimiento no publicado para prefill y decodificación con ctx de 32k en la variante 4-stream; y la ventaja se pierde en decodificación con contexto de 32k (-3 % frente a llama.cpp).
- Restricciones de licencia: Apache 2.0 para el paquete; el modelo base Qwen3.5 trae su propia licencia que conviene revisar antes de uso comercial.
- El resultado de `loom-serve` depende de una configuración no estándar (spin activo, pool fijo) y de que el host permita io_uring o `systemd-run`; sin eso el comportamiento cambia.
- Medición con un único run y máquina compartida (load average hasta 9,4), por lo que los valores de latencia son indicativos y no garantías.
- Requisito de memoria muy por encima de una GPU de consumo de 24 GB discreta si se opta por Q5 o Q6: sólo UD-Q4_K_XL (22,24 GB) y Q3_K_M (16,36 GB) caben en tarjetas de 24 GB.
- No se documentan tool calling, visión, audio ni el tratamiento de idiomas en los enlaces provistos; los casos de uso que dependan de esas capacidades deben validarse localmente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
