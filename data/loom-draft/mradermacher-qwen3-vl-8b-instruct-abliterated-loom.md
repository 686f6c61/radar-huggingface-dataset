# loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom

## Resumen

`loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Qwen3-VL-8B-Instruct-abliterated.Q4_K_M.gguf` de mradermacher, que a su vez deriva de Qwen3-VL-8B-Instruct con una modificación de tipo abliteration. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom de ROCm/hrx-system para GPUs AMD.

El interés del repositorio no es el modelo en sí, sino el runtime: proporciona una ruta de ejecución alternativa a llama.cpp ROCm sobre hardware AMD Strix Halo, con un servidor compatible con la API OpenAI (`/v1/chat/completions`). El modelo base tiene 8.000 millones de parámetros en arquitectura transformer multimodal (visión-lenguaje) y una ventana de contexto de 40.960 tokens por petición según la configuración del preset.

Es relevante ahora porque documenta una comparativa medida frente a llama.cpp ROCm en Strix Halo a 85 W, con un rendimiento en decodificación ligeramente superior en contextos cortos (+4 %) pero claramente inferior en prefill de documentos largos (hasta -85 % en 32k). Además, el paquete está marcado explícitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Qwen3-VL-8B-Instruct; no se detalla en la información disponible |
| Parametros totales | 8.000 millones (8B, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (preset del paquete Loom); el GGUF de llama.cpp se ejecuta con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras cuantizaciones en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 petición concurrente |
| Descargas / likes | 169 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parámetros de la familia Qwen3-VL, en su variante Instruct. Sobre ese checkpoint, mradermacher aplica una modificación de tipo abliteration (eliminación de direcciones de rechazo en los pesos) y lo publica cuantizado en GGUF, en este caso en Q4_K_M. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

El paquete Loom no modifica los pesos: según la model card, se genera con `loom-port` a partir del GGUF "unmodified", produciendo programas `.loom` y una tarjeta `model.json`. El runtime Loom se ejecuta sobre ROCm/hrx-system y expone un servidor con API estilo OpenAI. En la configuración medida se usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad multimodal de visión en el modelo upstream (Qwen3-VL), pero **no soportada por Loom** según la tabla de features del paquete.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: marcado como "no aplicable" en el paquete Loom.
- Razonamiento multi-paso y agentes: no determinado; la concurrencia está limitada a 1 petición.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada/salida de audio: no determinado.
- Muestreo (sampling): no determinado.

## Casos de uso

- Evaluación de runtimes alternativos en AMD Strix Halo: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, midiendo decodificación y prefill en contextos de 2k a 32k tokens.
- Despliegue local de un asistente conversacional en hardware AMD de gama integrada: con 40.960 tokens de contexto y API OpenAI, permite integrar un chatbot en aplicaciones locales sin GPU NVIDIA.
- Procesamiento de documentos cortos y medianos: el prefill de 1k tokens rinde 1.155,3 tok/s (-4 % frente a llama.cpp), adecuado para resúmenes y preguntas sobre textos breves.
- Prototipado de pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente a `http://127.0.0.1:8080` cambiando solo la URL base.
- Investigación sobre modelos abliterated: permite probar en local la variante sin rechazos de Qwen3-VL-8B-Instruct para estudios de sesgo y comportamiento.
- Benchmarking de infraestructura ROCm: el paquete incluye `info.json` con throughput bruto y metodología reproducible (DevLab Dispatch), útil para validar runners y límites térmicos de 85 W.
- Generación de texto en entornos con restricciones de licencia permisiva: la licencia MIT del paquete facilita su integración en productos propietarios, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,7 | +4 % |
| Decode tok/s, contexto 2k | 41,1 | +4 % |
| Decode tok/s, contexto 32k | 21,5 | -5 % |
| Prefill tok/s, documento 1k | 1.155,3 | -4 % |
| Prefill tok/s, documento 2k | 943,7 | -22 % |
| Prefill tok/s, documento 8k | 409,6 | -62 % |
| Prefill tok/s, documento 16k | 222,9 | -76 % |
| Prefill tok/s, documento 32k | 108,4 | -85 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificación especulativa | no aplica | no aplica |

Metodología: mediana de 3 sesiones (mediana de muestras por sesión: 4 muestras para decode_2k, 1 para el resto), sin drafting en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Roofline no calculado. Medición del 2026-12-20 en runner X2-LA05-S01-D08.

Calidad: las puertas de correctitud (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia" en la model card, por lo que no hay verificación publicada de equivalencia numérica frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 8B ocupa del orden de 5-6 GB de pesos, más overhead de contexto (40.960 tokens) y pool fijo de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch a 85 W.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA con este runtime.
- Opciones de despliegue: `lemonade pull` (aunque la model card advierte que Lemonade no puede servir estos programas todavía), `loom-fetch` + `loom-serve` desde `hrx-loom[hf]==0.3.0`, o `loom-serve` compilado con Bazel desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: 43,7 tok/s en decode corto, 41,1 tok/s a 2k, 21,5 tok/s a 32k; prefill de 108,4 a 1.155,3 tok/s según longitud. Concurrencia limitada a 1 petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom) | 8B | 40.960 (preset) | Loom / ROCm, `.loom` | MIT | Draft runtime, sin visión en Loom |
| GGUF base de mradermacher | 8B | hasta 65.536 en llama.cpp | GGUF Q4_K_M | MIT | Referencia del benchmark, soporta visión en llama.cpp |
| Qwen3-VL-8B-Instruct original | 8B | no disponible | safetensors | no disponible | Modelo upstream sin abliteration |
| llama.cpp ROCm b1412 | 8B (mismo GGUF) | 65.536 configurado | llama.cpp | MIT | Mejor prefill en documentos largos (-4 % a -85 % para Loom) |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port 85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de correctitud: `kernel_tests`, `golden` y `compare` figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida con llama.cpp.
- Visión no soportada en Loom, aunque el modelo upstream es multimodal; el paquete solo sirve texto.
- Concurrencia de 1 petición y salida máxima de 4.096 tokens: limita cargas de producción con múltiples usuarios.
- Prefill degradado en contextos largos (hasta -85 % a 32k frente a llama.cpp), lo que penaliza tareas de lectura de documentos extensos.
- Modelo abliterated: la eliminación de direcciones de rechazo puede aumentar la probabilidad de respuestas inapropiadas o sesgadas; requiere filtrado y evaluación propios antes de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados para este paquete.
- Idiomas soportados no disponibles; la model card no documenta cobertura lingüística.
- Licencia MIT del paquete, pero las condiciones del modelo base Qwen3-VL no se detallan en la información proporcionada; conviene verificar antes de uso comercial.
- Repo de 0,0 GB según metadatos, lo que sugiere que los artefactos pueden no estar completos o se sirven por otra vía (`loom-fetch`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50605934180
