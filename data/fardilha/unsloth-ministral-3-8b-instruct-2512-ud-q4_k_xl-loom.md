# Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom

## Resumen

Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Ministral-3-8B-Instruct-2512-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva de Ministral-3-8B-Instruct-2512. La arquitectura subyacente es la de un transformer decoder-only de 8.000 millones de parametros, cuantizado en Q4_K_XL, y el paquete se genero con el flujo de trabajo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo".

El elemento diferencial no es el modelo en si, sino el runtime: Loom (`loom-serve`, del proyecto hrx-system de ROCm) permite servir el GGUF sin modificarlo sobre GPUs AMD integradas mediante una API compatible con OpenAI y con 36.864 tokens de contexto por peticion. Frente a llama.cpp ROCm, Loom logra ventajas de entre el 38 % y el 79 % en prefill a partir de documentos de 8k tokens, a costa de un 5-26 % menos en decodificacion de contexto corto y medio.

El paquete es relevante porque demuestra que es posible ejecutar un modelo de 8B con contexto de 32k en un APU de consumo a 85 W con prefill cercano a 1.000-1.670 tok/s y decodificacion de 22-41 tok/s, sin reanotar ni reconvertir el GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ministral-3-8B-Instruct-2512), empaquetado como runtime Loom |
| Parametros totales | 8.000 millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 36.864 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (fichero `UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como artefacto `.loom` + `model.json` |
| Tamano maximo de salida | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 4 peticiones simultaneas |
| Backend / dispositivo | AMD ROCm, `amdgpu://`, probado en Ryzen AI Max+ 395 (gfx1151) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-8B-Instruct-2512, un transformer decoder-only denso de 8B con soporte de entrada de imagen en el modelo upstream. Unsloth lo publica en GGUF con cuantizacion dinamica Q4_K_XL (el prefijo UD indica cuantizacion dinamica "unsloth dynamic") y esta parte genera una receta Loom sobre ese GGUF sin cambios en los pesos.

El paquete incluye kernels generados especificamente para la cuantizacion Q4_K (los tests unitarios cubren kernels `gm_q4_k_st_128` y `gm_q4_k_st_512`, de los que 93 de 95 pasan correctamente) y un preset de servido que fija el pool de memoria (`--pool_backing=fixed`) y la espera activa de completados (`completion_spin_ns=4294967295`). No hay informacion en la fuente sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni sobre innovaciones de entrenamiento del modelo base. En el runtime se documentan capacidades de decodificacion especulativa como no aplicables: el GGUF no tiene cabecera MTP ni hay drafter publicado para este modelo concreto.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas con API estilo OpenAI.
- Tool calling / function calling mediante los campos `tools` y `tool_calls` en formato OpenAI.
- Concurrencia de 4 peticiones simultaneas sobre el mismo modelo.
- Contexto efectivo de 36.864 tokens por peticion, util para documentos largos y conversaciones multi-turno extensas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty`, `repeat_penalty`.
- Limite de 4.096 tokens de salida configurado en el preset.
- Modo de razonamiento / thinking: no aplicable en este despliegue.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: soportada por el modelo upstream, no soportada por Loom.
- Audio de entrada o salida: no aplicable.

## Casos de uso

- Asistentes conversacionales en local sobre hardware AMD: se sirve un chat compatible con OpenAI y se integra con clientes existentes sin adaptar el modelo; aprovecha los 36.864 tokens de contexto para hilos largos en un equipo domestico con APU Strix Halo.
- Procesado de documentos largos en cliente: el prefill de 1.672 tok/s a 2k y 970 tok/s a 32k permite resumir, extraer informacion o responder sobre documentos extensos sin salir a la nube, algo clave en entornos con requisitos de privacidad.
- Automatizacion con tool calling: el soporte de `tools`/`tool_calls` en estilo OpenAI permite construir agentes sencillos que consulten APIs, ejecuten calculos o llamen a otras funciones definidas por el usuario.
- Atencion al cliente con sesiones concurrentes: las 4 peticiones simultaneas del runtime Loom permiten atender a varios usuarios a la vez en un solo equipo, con un throughput agregado de 147,2 tok/s en decodificacion.
- Prototipado y pruebas de prompts en desarrollo: la API `/v1/chat/completions` permite conectar el modelo a frameworks (LangChain, LlamaIndex, vLLM clients) y fijar `seed` para reproducibilidad de pruebas.
- Despliegue en portatiles o mini-PCs con APU AMD: al necesitar solo `pipx install "hrx-loom[hf]==0.3.0"` y ejecutar `loom-serve`, sirve para laboratorios, demos y entornos docentes sin GPUs dedicadas.
- Evaluacion comparativa de runtimes: util como bancada para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, las mismas prompts y el mismo dispositivo a 85 W.

## Benchmarks y rendimiento

Las mediciones se tomaron el 2026-12-24 en AMD DevLab Dispatch con un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) a 85 W, Ubuntu 26.04. Roofline de referencia: 228 GB/s y 44 TFLOP/s sostenidos.

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 41,4 | -5 % | 90 % |
| Decode tok/s, contexto de 2k | 38,2 | -26 % | 88 % |
| Decode tok/s, contexto de 32k | 22,3 | +2 % | 92 % |
| Prefill tok/s, documento de 2k | 1672,3 | +49 % | 59 % |
| Prefill tok/s, documento de 8k | 1465,1 | +38 % | 57 % |
| Prefill tok/s, documento de 16k | 1218,8 | +66 % | 54 % |
| Prefill tok/s, documento de 32k | 970,4 | +79 % | 53 % |
| 4 streams, decode agregado tok/s | 147,2 | — | 82 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia de la model card: el margen frente a llama.cpp se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; cada valor es la mediana de 1-2 sesiones con 2 muestras en `prefill_2k`, 4 en `decode_2k` y 1 en el resto. Ambos motores usan el mismo GGUF, las mismas prompts y los mismos runners, sin ajuste fino de parametros. `prefill tok/s, documento de 1k` no se midio. La fila de decodificacion especulativa figura como no aplicable porque el GGUF no tiene cabecera MTP ni drafter.

Pasarelas de correccion publicadas:

| Gate | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencias | Fallo (93/95; fallan `gm_q4_k_st_128` y `gm_q4_k_st_512`) |
| `golden` | Referencia llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k-32k | Pasa |
| `compare` | Salida greedy frente a la referencia de llama.cpp, token a token | Pasa (toda divergencia es un casi-empate) |
| `kl` | Distancia de las probabilidades de siguiente palabra frente al calculo exacto del modelo (run f32 del mismo GGUF) | Pasa |

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/ROAM estimada: no disponible en la fuente; con cuantizacion Q4_K_XL un 8B ocupa aproximadamente 4-5 GB de pesos, aunque la model card no publica cifra de memoria total del preset.
- Hardware validado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 85 W, ejecutado en Ubuntu 26.04.
- GPU recomendadas: el paquete esta orientado a APUs AMD Strix Halo; no se documenta soporte para A100, H100 ni RTX 4090.
- Ejecucion en consumer GPU: si, dentro del ecosistema AMD descrito (Ryzen AI Max+ 395 con 8060S); no hay validacion publicada en tarjetas Nvidia.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), con `loom-fetch` para descargar el modelo desde Hugging Face; tambien accesible mediante Lemonade Server con `lemonade pull D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom`.
- Opciones de despliegue adicionales (llama.cpp, vLLM, Ollama, TGI): no documentadas en la fuente para este paquete; llama.cpp ROCm se menciona solo como referencia de comparacion.
- Latencia y throughput: 41,4 tok/s en decode de prompt corto, 22,3 tok/s a 32k de contexto, 147,2 tok/s agregados con 4 streams, prefill de 1.672 tok/s a 2k y 970 tok/s a 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom | 8B | 36.864 tokens | 41,4 / 22,3 tok/s decode (corto / 32k) en Strix Halo; 1.672 / 970 tok/s prefill (2k / 32k) | MIT (paquete) | Hugging Face, Loom, Lemonade |
| unsloth/Ministral-3-8B-Instruct-2512-GGUF | 8B | no disponible en la fuente | No medido en la fuente; es el GGUF de origen | no disponible | Hugging Face |
| llama.cpp ROCm sirviendo el mismo GGUF | 8B | no disponible en la fuente | Referencia base: Loom es entre 38 % y 79 % mas rapido en prefill y hasta un 26 % mas lento en decode de 2k | segun el GGUF | GitHub (ggml-org/llama.cpp) |

No hay otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete altamente especifico de plataforma: se ha validado solo en AMD Ryzen AI Max+ 395 (gfx1151) con ROCm; no hay pruebas publicadas en GPU Nvidia ni en otras generaciones AMD.
- Dos kernels de cuantizacion (`gm_q4_k_st_128` y `gm_q4_k_st_512`) fallan los tests unitarios; conviene auditar su impacto antes de usar en produccion.
- Rendimiento dependiente de la configuracion: los numeros se midieron con espera activa (`completion_spin_ns=4294967295`), lo que consume CPU mientras la GPU trabaja, y con pool fijo (`--pool_backing=fixed`), que reserva toda la memoria por adelantado.
- Sin decodificacion especulativa: el GGUF carece de cabecera MTP y no hay drafter publicado para este modelo, por lo que el techo de decodificacion por peticion queda en 41,4 tok/s.
- Entrada de imagen desactivada: el modelo upstream es multimodal, pero Loom no soporta imagen, de modo que no puede usarse para tareas de vision.
- Limite de salida de 4.096 tokens impuesto por el preset; las respuestas mas largas requieren ajustar la configuracion.
- Concurrencia limitada a 4 peticiones simultaneas.
- Licencia MIT en el paquete, pero la licencia del modelo base Ministral-3-8B-Instruct-2512 no se detalla en la fuente; conviene verificarla antes de un uso comercial.
- No hay datos sobre idiomas soportados, sesgos, tasas de alucinacion ni calidad en tareas especificas (razonamiento, codigo, matematicas); no hay benchmarks del modelo publicados en la fuente.
- Concurrencia y latencia agregadas: los 147,2 tok/s se midieron sin drafting y con 4 streams; con colas mayores de peticiones la latencia individual puede degradarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom
- GGUF base en Hugging Face: https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF
- Proyecto Loom (hrx-system, ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Referencia `info.json` con throughput bruto y roofline: https://huggingface.co/Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom/blob/main/info.json
