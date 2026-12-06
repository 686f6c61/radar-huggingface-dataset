# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom

## Resumen

Qwen2.5-Coder-7B-Instruct-GGUF-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER que empaqueta el modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen en formato GGUF cuantizado q4_k_m, junto con programas `.loom` y un `model.json` que permiten servirlo mediante el stack HRX/Loom de AMD sobre GPUs integradas Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151). No contiene pesos propios: los pesos se descargan del repositorio upstream de Qwen en una revisión fijada y se verifican por sha256.

El modelo subyacente es un transformer decoder-only de 7.000 millones de parámetros, ajustado para instrucciones y especializado en generación de código, con licencia Apache 2.0. Esta tarjeta no modifica los pesos; su aportación es la capa de ejecución optimizada para el motor Loom sobre ROCm/HRX, con métricas de rendimiento medidas en hardware Strix Halo.

Es relevante para desarrolladores que quieran ejecutar un modelo de código de 7B en un equipo con GPU integrada AMD sin GPU dedicada, usando un backend alternativo a llama.cpp. La propia model card advierte que la cuantización q4_k_m incluida queda por debajo del umbral de calidad del autor (93,3 % de coincidencia top-1 frente a BF16, frente al 95 % exigido), por lo que se recomienda Q8_0 o superior para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct); tarjeta de despliegue Loom sobre el GGUF upstream |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | q4_k_m (fichero incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen2.5-coder-7b-instruct-q4_k_m.gguf, revision 13fb94bfda8c8cf22497dc57b78f391a9acb426a, sha256 509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c); los pesos no se alojan en este repositorio |

## Arquitectura y entrenamiento

La tarjeta no entrena ni modifica el modelo: reutiliza el GGUF oficial de Qwen2.5-Coder-7B-Instruct en cuantización q4_k_m y añade programas `.loom` derivados de loom-fun/bartowski-Qwen2.5-7B-Instruct-loom (checkpoint re-apuntado al modelo Coder). Los programas se ejecutan con hrx-loom 0.2.0 sobre el runtime HRX de AMD, con backend ROCm y soporte para gfx1151 (Strix Halo). La tarjeta original de la que deriva también lista dispositivos gfx1201, aunque no se han re-medido en esta tarjeta.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only con atención causal estándar, ajustado por instrucciones sobre el modelo base Qwen2.5-Coder-7B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica de esta tarjeta es exclusivamente de despliegue: rutas Loom con prefill y decodificación medidas, verificación de integridad por sha256 y un gate de precisión (engine#3158) que compara la salida greedy contra un árbitro CPU.

## Capacidades

- Generación de texto y código: el modelo base está especializado en completar, explicar y refactorizar código en múltiples lenguajes de programación.
- Razonamiento y matemáticas: capacidades heredadas de Qwen2.5-Coder, orientadas a tareas de programación y resolución de problemas.
- Modo thinking: la tarjeta incluye comprobación de renderizado de prompt con thinking off y thinking on (40/40 tokens en ambos casos), lo que indica soporte de etiquetas think en la plantilla.
- Servido vía API compatible con OpenAI: el stack `loom-serve` expone `/v1/chat/completions` con streaming del lado del cliente.
- Ejecución en GPU integrada AMD: soporte nativo para gfx1151 (Ryzen AI Max+ 395) mediante el runtime HRX.
- Verificación de integridad: descarga de pesos con `loom-fetch` y comprobación de sha256.
- Tool calling y function calling: no se documenta explícitamente en la información proporcionada; se heredaría, en su caso, del modelo base.
- Capacidades multimodales (visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Asistente de código en estación de trabajo local: ejecutar el modelo con `loom-serve` en un Ryzen AI Max+ 395 para autocompletado y explicación de código sin depender de la nube, aprovechando los 46,9 tok/s de decodificación medidos.
- Revisión de parches en CI: servir el modelo detrás de un endpoint compatible con OpenAI y consultarlo desde pipelines para detectar errores evidentes o sugerir cambios en diffs, con la ventaja de que los pesos se verifican por sha256 en cada despliegue.
- Prototipado de agentes de código: usar la API `/v1/chat/completions` con streaming para construir bucles multi-paso de generación y validación de código, con TTFT de 43,74 ms que reduce la latencia percibida.
- Entornos con hardware AMD integrado: desplegar en equipos sin GPU dedicada NVIDIA, donde el backend Loom ofrece un prefill de 1.515 tok/s (pp512) y 2.138,9 tok/s en prompts largos de 2k tokens.
- Docencia y experimentación con backends alternativos: comparar el rendimiento de Loom frente a la ruta llama.cpp-HRX de referencia (prefill 695,0 vs 1.298,4 tok/s en prompt corto) en un mismo equipo.
- Evaluación de cuantizaciones: usar la tarjeta como referencia para medir el impacto de q4_k_m (KLD medio 0,0199, 93,3 % same top-1) y decidir si migrar a Q8_0 para tareas sensibles a la precisión.
- Servicio interno de bajo volumen: atender consultas de código de un equipo pequeño en una máquina Strix Halo, con decodificación estable en torno a 43-47 tok/s tanto en contextos cortos como a 4k tokens.

## Benchmarks y rendimiento

Calidad de la cuantización (frente a BF16 del modelo base, 16 × 512 ventanas de wikitext-2, CPU, `llama-perplexity --kl-divergence`):

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,0199 |
| Same top-1 | 93,3 % |
| Umbral de calidad del autor | 95 % (no alcanzado) |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), medida del lado del cliente sobre `/v1/chat/completions`, 4 rondas intercaladas:

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 43,74 (43,2-45,7) | 1.515,4 (1.502,7-1.571,7) | 46,9 (44,2-47,0) | 43,34 (40,9-43,4) |
| Ruta llama.cpp-HRX (referencia) | 64,14 (43,8-85,6) | 1.754,26 (1.010,2-1.949,2) | 46,26 (46,1-46,3) | 34,87 (33,1-35,3) |

Gate de velocidad (engine#3158, 4 rondas intercaladas, un servidor a la vez):

| Prompt | Metrica | llama.cpp | Loom raw | Loom via 1bit serve |
|---|---|---|---|---|
| short | prefill tok/s | 695,0 [683,5-716,4] | 1.344,8 [1.305,3-1.352,1] | 1.298,4 [1.285,2-1.314,5] |
| short | decode tok/s (256) | 45,7 [38,1-45,8] | 47,4 [46,9-47,6] | 47,3 [46,7-47,6] |
| long2k | prefill tok/s | 1.857,2 [1.793,2-1.877,3] | 2.141,1 [2.129,4-2.163,7] | 2.138,9 [2.116,8-2.154,3] |
| long2k | decode tok/s (256) | 44,9 [43,6-45,8] | 44,4 [43,4-44,6] | 44,5 [43,2-44,6] |

Precisión del gate: 100,0 % de acierto tanto en esta tarjeta como en la ruta de referencia (greedy, thinking off, 64 tokens × 8 prompts). Renderizado de prompt: 40/40 tokens coincidentes con thinking off y 40/40 con thinking on. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU soportada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) exclusivamente; la tarjeta de la que deriva también lista gfx1201, pero no se ha re-medido en esta tarjeta.
- VRAM estimada: no disponible en la información proporcionada; el fichero es q4_k_m de un modelo de 7B, por lo que se sitúa en el rango de los ~4-5 GB de pesos, pero el autor no publica cifra de memoria.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es una GPU integrada; no se documenta compatibilidad con GPUs dedicadas de consumo (RTX 4090, etc.).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.2.0) con `--preset=chat` y `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`; descarga con `loom-fetch huggingface:1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom:chat --materialize=copy`. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp directo con esta tarjeta (aunque el GGUF subyacente sí es compatible con llama.cpp).
- Latencia y throughput: TTFT de 43,74 ms; prefill de 1.515,4 tok/s (pp512) y 2.138,9 tok/s en prompt de 2k; decodificación de 46,9 tok/s (tg128) y 43,34 tok/s a 4k tokens.
- Requisitos de software: `pipx install "hrx-loom[hf]==0.2.0"`, runtime ROCm con `libhsa-runtime64.so.1`, motor `1bit 0.0.1` (engine e697c40a0971, llama.cpp 9db01568b518, hrx-system 7f4236924aad, build 2026-11-22).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-GGUF-loom (esta tarjeta) | 7B | no disponible | Apache 2.0 | Hugging Face (tarjeta Loom; pesos upstream) | Optimizado para gfx1151; q4_k_m con 93,3 % same top-1 |
| Qwen2.5-Coder-7B-Instruct (upstream, BF16/GGUF) | 7B | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; sin optimización Loom |
| loom-fun/bartowski-Qwen2.5-7B-Instruct-loom | 7B | no disponible | Apache 2.0 (programas) | Hugging Face | Tarjeta Loom del modelo Instruct (no Coder); base de los programas de esta tarjeta |
| Ruta llama.cpp-HRX (referencia de despliegue) | 7B | no disponible | Apache 2.0 | Motor 1bit 0.0.1 | Mismo GGUF; prefill inferior en prompt corto (695,0 vs 1.298,4 tok/s) |

No se dispone de datos de benchmarks del modelo base ni de comparativas con otros modelos de código de 7B (DeepSeek-Coder, CodeLlama) en la información proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 93,3 % same top-1 y KLD medio 0,0199 frente a BF16; el autor recomienda Q8_0 o superior para uso en producción.
- Hardware restringido: solo validado en AMD Ryzen AI Max+ 395 (gfx1151); no se ha re-medido en gfx1201 ni en GPUs dedicadas.
- Pesos no incluidos: el repositorio solo contiene programas `.loom` y `model.json`; la descarga depende del repositorio upstream de Qwen y de la revisión fijada.
- Sin logprobs en la ruta Loom: el autor indica que Loom no devuelve logprobs, por lo que la KLD no se puede medir en esa ruta; la evaluación de precisión se limita a comparación greedy.
- Idiomas soportados no documentados en la tarjeta; se heredan del modelo base, pero no se especifican.
- Riesgo de alucinación: inherente a un modelo de 7B cuantizado a 4 bits; no se documentan evaluaciones específicas de factualidad.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los programas Loom se rigen por `LICENSE-programs.md`, que no se detalla en la información disponible.
- Dependencia de un stack joven: hrx-loom 0.2.0 y motor 1bit 0.0.1 con builds de noviembre de 2026; la API y el comportamiento pueden cambiar.
- Tool calling y agentes: no documentados explícitamente en esta tarjeta; verificar contra el modelo base antes de asumirlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom
- Modelo base (GGUF upstream): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base (BF16): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio HRX de AMD: https://github.com/ROCm/hrx-system
- Tarjeta Loom de origen: https://huggingface.co/loom-fun/bartowski-Qwen2.5-7B-Instruct-loom
- Perfil del autor (familias y punto de entrada): https://huggingface.co/1bit-MONSTER#families
- Perfil de loom-fun: https://huggingface.co/loom-fun
