# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

`1bit-MONSTER/gemma-3-4b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-4b-it-GGUF`, es decir, la variante instruct de 4.000 millones de parámetros de Gemma 3 de Google. Lo publica el usuario 1bit-MONSTER y está orientado a ejecutar el modelo sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo") mediante el runtime `hrx-loom` (versión 0.3.0 en el momento de la medición).

No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado para el ecosistema Loom, generado con el flujo `loom-skills`. Su relevancia es, por tanto, de infraestructura más que de modelado: sirve para comparar el rendimiento de inferencia de Loom frente a llama.cpp en GPU integrada AMD.

La propia model card advierte de que el paquete **no supera sus propias puertas de corrección** (fallan `compare` y `sampling`, con divergencia de logits de 3-7 nats frente a la referencia) y de que la cuantización Q4_K_M subyacente queda por debajo del umbral de calidad del autor (87,0 % de coincidencia top-1 frente al 95 % exigido). El autor lo marca explícitamente como **no apto para producción** hasta que se cierre el issue #3755.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con RoPE escalado linealmente en capas globales (factor 8.0) |
| Parametros totales | 4.000 millones (modelo base Gemma 3 4B IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32k tokens medidos en las pruebas de rendimiento (contexto nativo de Gemma 3 4B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (paquete publicado, 2,49 GB); Q8_0 (4,13 GB) y Q3_K_M (2,09 GB) referenciados en la escalera de calidad; F16 (7,77 GB) como referencia |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Modelo base | `ggml-org/gemma-3-4b-it-GGUF` @ `d0976223` |
| Runtime | `hrx-loom` 0.3.0 (`loom-fetch`, `loom-serve`) |
| Tamano del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B IT, un transformer decoder-only de Google con 4.000 millones de parámetros. La model card no documenta el entrenamiento del modelo base, por lo que no hay datos disponibles sobre número de tokens, composición del dataset ni etapas de RLHF o DPO. El único detalle arquitectónico que aparece es la mención al escalado lineal de RoPE en las capas globales con factor 8.0, que el runtime Loom ignoraba inicialmente y que fue corregido en `loom-skills#3`.

El artefacto publicado no modifica los pesos: empaqueta el GGUF `gemma-3-4b-it-Q4_K_M.gguf` sin alteraciones y añade programas `.loom` que describen el grafo de inferencia para el runtime `hrx-loom`. La generación se realizó en un AMD Ryzen AI Max+ 395 "Strix Halo" con el flujo `loom-skills`. El autor documenta dos defectos conocidos de la implementación: la omisión del escalado RoPE (ya corregida) y un error residual de logits bajo bisección por capas que provoca divergencia en decodificación greedy pasados unos pocos tokens.

## Capacidades

Las capacidades corresponden al modelo base Gemma 3 4B IT; la model card del paquete no las detalla de forma explícita.

- Generación de texto conversacional en modo instruct (chat completions vía API compatible con OpenAI en `127.0.0.1:8080/v1/chat/completions`).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct de Gemma 3.
- Capacidad multilingüe del modelo base: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no disponible en la información proporcionada (el checkpoint referenciado es de texto).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de runtimes en GPU integrada AMD: el paquete existe precisamente para medir Loom frente a llama.cpp sobre Strix Halo, con tablas de decode y prefill a distintas longitudes de contexto (1k, 2k, 8k, 16k, 32k). Uso válido únicamente como banco de pruebas, no como despliegue.
- Desarrollo y depuración del runtime `loom-serve`: el paquete actúa como caso de prueba reproducible para las puertas `consistency`, `golden`, `compare` y `sampling` del proyecto, y para la bisección del error residual de logits.
- Prototipado local de asistentes conversacionales en equipos con Ryzen AI Max+ 395: con 2,49 GB de pesos Q4_K_M cabe holgadamente en la memoria unificada del chip y permite levantar un endpoint compatible con OpenAI en local para pruebas de integración.
- Experimentación con cuantizaciones GGUF: la escalera publicada (F16, Q8_0, Q4_K_M, Q3_K_M) con KLD y coincidencia top-1 sirve para estudiar el impacto de la cuantización en un modelo de 4B, aunque el paquete publicado use la variante que no supera el umbral.
- Docencia y formación en inferencia de LLM: el flujo `loom-fetch` + `loom-serve` con parámetros explícitos (`--materialize=copy`, `--pool_backing=fixed`, `completion_spin_ns`) es un ejemplo didáctico de configuración de un servidor de inferencia.
- Referencia para reconstrucción con Q8_0: el autor tiene en cola (#3723) un rebuild sobre `gemma-3-4b-it-Q8_0.gguf`, que sí supera el umbral de calidad (98,38 % de coincidencia top-1); el caso de uso previsto es migrar a ese paquete cuando esté disponible.

## Benchmarks y rendimiento

Calidad de cuantización frente al GGUF F16 de referencia (16 ventanas × 512 tokens de wikitext-2-raw, CPU, `llama-perplexity --kl-divergence`, fork `345dbad3c`, `-ngl 0 -t 4`):

| Fichero | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| `gemma-3-4b-it-f16.gguf` (referencia) | 7,77 GB | 0,0000 | 100,00 % |
| `gemma-3-4b-it-Q8_0.gguf` | 4,13 GB | 0,0031 | 98,38 ± 0,20 % |
| `gemma-3-4b-it-Q4_K_M.gguf` (paquete publicado) | 2,49 GB | 0,1277 | 86,96 ± 0,53 % |
| `gemma-3-4b-it-local-Q3_K_M.gguf` | 2,09 GB | 0,2988 | 80,15 ± 0,62 % |

Perplejidad del F16 de referencia: 19,2522 ± 1,18110.

Rendimiento de inferencia, Loom vs llama.cpp en Strix Halo (el autor advierte de que estas cifras no son una comparación justa por los defectos abiertos):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 71,7 | 74,7 | +4 % | 91,8 | 81 % |
| Decode tok/s, contexto 2k | 52,8 | 70,0 | +33 % | 86,2 | 81 % |
| Decode tok/s, contexto 32k | 47,2 | 60,0 | +27 % | 69,9 | 86 % |
| Prefill tok/s, documento 1k | 1910,1 | 2124,1 | +11 % | 6680,3 | 32 % |
| Prefill tok/s, documento 2k | 1786,0 | 2096,5 | +17 % | 6541,4 | 32 % |
| Prefill tok/s, documento 8k | 1784,1 | 1723,7 | -3 % | 6418,2 | 27 % |
| Prefill tok/s, documento 16k | 1693,7 | 1418,9 | -16 % | 6267,7 | 23 % |
| Prefill tok/s, documento 32k | 1632,4 | 1001,2 | -39 % | 5986,9 | 17 % |

Estado de las puertas de calidad (`nightly_gates.sh LEVEL=quick`, hrx-loom 0.3.0): `consistency` y `golden` pasan; `compare` falla (9 de 24 prompts fuera de la regla de casi-empate, brecha máxima 3,8 nats); `sampling` falla (variación total del primer token 0,698 frente a un límite de 0,2). `logits` y `kernel_tests` no tienen evidencia en esta build. 8 de 13 sondas de lectura de logits difieren en 3-7 nats respecto al primer token generado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: 2,49 GB de pesos en Q4_K_M; 4,13 GB en Q8_0; 7,77 GB en F16. Hay que añadir la caché KV para el contexto, que a 32k tokens no está cuantificada en la información disponible.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con GPU integrada AMD y memoria unificada. El paquete está etiquetado con `strix-halo` y el runtime se invoca con `--device=amdgpu://`.
- GPU recomendadas: no disponible para NVIDIA u otras marcas; el paquete Loom está orientado a AMD.
- Cabe en GPU de consumo: sí, en el sentido de que 2,49 GB de pesos caben en cualquier GPU con 8 GB o más; sin embargo, el runtime `hrx-loom` no está documentado para GPUs de consumo NVIDIA, solo para la ruta AMD descrita.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). Alternativa recomendada por el propio autor hasta que se cierre #3755: ejecutar el GGUF directamente con llama.cpp.
- Latencia y throughput: 74,7 tok/s de decode con prompt corto y 60,0 tok/s a 32k de contexto en Loom sobre Strix Halo; prefill de 2124,1 tok/s a 1k y 1001,2 tok/s a 32k. Cifras no comparables de forma justa según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coincidencia top-1 vs F16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-3-4b-it-Q4_K_M` en paquete Loom (este) | 4B | 32k medidos | 86,96 % (bajo el umbral del autor) | Gemma | Publicado, 161 descargas |
| `gemma-3-4b-it-Q8_0.gguf` (mismo repo base) | 4B | 32k medidos | 98,38 % | Gemma | Disponible en `ggml-org/gemma-3-4b-it-GGUF` |
| `gemma-3-4b-it-f16.gguf` (referencia) | 4B | 32k medidos | 100,00 % | Gemma | Disponible en `ggml-org/gemma-3-4b-it-GGUF` |
| `gemma-3-4b-it-local-Q3_K_M.gguf` | 4B | 32k medidos | 80,15 % | Gemma | Generado localmente por el autor |

No hay en la información proporcionada comparativas con modelos de otros fabricantes (Llama, Qwen, Phi) ni datos de benchmarks que permitan situar el modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- **No apto para producción**: la model card lo declara explícitamente hasta que se cierre el issue `engine#3755`. La salida greedy diverge de la referencia de llama.cpp pasados unos pocos tokens.
- **Puertas de calidad incumplidas**: `compare` falla en 9 de 24 prompts (brecha máxima 3,8 nats) y `sampling` falla con una variación total de 0,698 frente a un límite de 0,2. `logits` y `kernel_tests` carecen de evidencia en esta build.
- **Cuantización por debajo del umbral**: Q4_K_M da 86,96 % de coincidencia top-1 frente al 95 % exigido por el autor; KLD medio de 0,1277. Para calidad, el autor recomienda Q8_0 o F16.
- **Regresión de prefill en contextos largos**: -3 % a 8k, -16 % a 16k y -39 % a 32k frente a llama.cpp, atribuida al defecto de logits no resuelto.
- **Sesgos conocidos**: no disponibles en la información proporcionada; se heredan los del modelo base Gemma 3 4B IT.
- **Riesgo de alucinación**: no cuantificado en la información disponible; el modelo base es un 4B instruct con las limitaciones típicas de su tamaño.
- **Idiomas**: no disponible; la model card no enumera idiomas soportados.
- **Licencia Gemma**: restricciones de uso comercial sujetas a los términos de la licencia de Google; no se detallan en la información proporcionada.
- **Dependencia de un runtime experimental**: `hrx-loom` 0.3.0 y el flujo `loom-skills` son herramientas en desarrollo activo, con parámetros de bajo nivel (`completion_spin_ns`, `--pool_backing=fixed`) que afectan al rendimiento medido.
- **Alcance de hardware**: el paquete está construido y validado solo para AMD Strix Halo; no hay evidencia de funcionamiento en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Issue de seguimiento (defectos abiertos): https://github.com/1bit-MONSTER/engine/issues/3755
- Sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
