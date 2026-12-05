# capooom/polaris-1-cortex-v0.1

## Resumen

Polaris-1 Cortex v0.1 es un checkpoint de investigación publicado por Furkan Elmas (capooom) que implementa una capa de razonamiento "pre-output" no-transformer sobre modelos de lenguaje congelados. No se trata de un LLM completo, sino de un componente de 92,6 MB (bloques 18 y 19, `final_norm` y `latent_brake_gate` extraídos de un backbone Polaris-1 de 385M parámetros) que se acopla mediante el denominado Bridge v3.1 a modelos como Qwen2.5, Llama-3.1 o Mistral para intentar mejorar el razonamiento en tiempo de inferencia.

La propuesta técnica es poco convencional: abandona el transformer clásico en favor de una arquitectura Pure-FP32 con 16 canales, sin softmax QKV, sin BF16 y sin AdamW, empleando en su lugar kernels Triton fusionados y un optimizador propio (`TritonPolarisL7Optimizer`) con un freno basado en `cos(g, m_old)` y factorización `O(R+C)`. El repositorio incluye el código completo de entrenamiento, los kernels, el script de acoplamiento a modelos de Hugging Face y un informe técnico preliminar de 8 páginas.

Es relevante ahora como objeto de estudio reproducible: el autor reconoce explícitamente que las ganancias medidas son preliminares (177 → 180 sobre 212 problemas, McNemar exacto p = 0,629) y que los controles de igual número de parámetros (SwiGLU y Polaris aleatorio) aún están pendientes, por lo que no puede establecerse todavía que la mejora se deba a la arquitectura y no al azar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; backbone Polaris-1 Pure-FP32, 16 canales, sin softmax QKV, con kernels Triton fusionados |
| Parametros totales | 385M en el backbone Polaris-1 completo; el checkpoint publicado (Top-2 cortex) ocupa 92,6 MB |
| Parametros activos | No aplica (no es MoE); el adaptador acoplado entrena 6,31M parámetros (0,019% del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El cortex se distribuye en FP32 puro; el acoplamiento admite el modelo base en FP16 o NF4 (4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch); código Python + kernels Triton |

## Arquitectura y entrenamiento

El componente publicado es un "cortex" de dos bloques (18 y 19) extraído de un backbone Polaris-1 de 385M parámetros con dimensión `d=1024`, 16 canales y entrenado hasta el step 9000. La arquitectura se describe como no-transformer y Pure-FP32, con innovaciones como "Zero QKV-Softmax", "Zero BF16", "Zero AdamW", "Zero-Potential p→0", una formulación `L = 1 + ln(1 + τp)`, criba de primos relativos, `Self_reverse` y `BanachTop`. El optimizador propio (`TritonPolarisL7Optimizer`) sustituye a AdamW con una actualización RMS factorizada `O(R+C)` y un freno `L⁷` basado en el coseno entre el gradiente y el momento previo.

El acoplamiento a LLMs congelados se realiza mediante `PolarisCortexBridgeV31`, que usa "Top-12 Semantic Conflict + Hermite", anclas primas `{3,11,31}` y consenso de Banach en dos rondas, con la restricción de que el token EOS se preserva verbatim (`z_final[EOS] === z_raw[EOS]`). La calibración del bridge tarda entre 30 y 90 segundos. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición del dataset más allá del ejemplo con GSM8K.

## Capacidades

- Capa de razonamiento en tiempo de inferencia acoplable a LLMs congelados de Hugging Face (Qwen2.5, Llama-3.1, Mistral).
- Modo de comparación A/B entre la salida Raw del modelo base y la salida con Polaris-1 Cortex.
- Chat interactivo con el modelo acoplado.
- Entrenamiento desde cero de un cortex propio sobre corpus del usuario (texto o razonamiento) y exportación a `.pt` listo para acoplar.
- Reducción del número de tokens de razonamiento en algunos casos (GSM8K: 252 → 198 tokens, −21,5%).
- No se documentan capacidades de visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Investigación reproducible en arquitecturas no-transformer: el repositorio incluye kernels Triton y script de entrenamiento, lo que permite replicar el experimento y verificar las afirmaciones del informe preliminar.
- Evaluación de capas de razonamiento pre-output: útil para grupos que investigan si un adaptador pequeño (0,019% de parámetros) puede modificar el comportamiento de un LLM congelado de 32B.
- Pruebas de eficiencia en tokens de razonamiento: el caso GSM8K con reducción del 21,5% en tokens es un escenario concreto para medir coste de inferencia frente a precisión.
- Prototipado de pipelines de verificación matemática: el autor reporta 12/12 en problemas de Python difícil con el adaptador, lo que sirve como banco de pruebas para tareas de código.
- Acoplamiento a modelos locales cuantizados (NF4): permite experimentar con Qwen2.5-7B o Llama-3.1-8B en GPUs de consumo para estudiar el efecto del cortex.
- Formación y docencia: el código y el informe de 8 páginas constituyen material para estudiar optimizadores alternativos a AdamW y kernels Triton fusionados.

## Benchmarks y rendimiento

Resultados preliminares del autor sobre Qwen2.5-32B-Instruct FP16 con 212 problemas sin fuga de datos:

| Arm | Entrenables | OOD MATH-500 | GSM8K no visto | Python difícil | Global (212) | Estado |
|---|---:|---:|---:|---:|---:|---|
| Arm 0: Raw Base | 0 | 70/100 | 96/100 (252t) | 11/12 (91,7%) | 177/212 (83,5%) | Verificado |
| Arm 1: Pure Polaris v3.1 | 6,31M (0,019%) | 70/100 (8 truncados; 76,1% no truncado) | 98/100 (198t, −21,5%) | 12/12 (100%) | 180/212 (84,9%, p=0,629) | Verificado |
| Arm 2: SwiGLU v3.1 (control) | 6,32M (0,019%) | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| Arm 3: Random Polaris-1024 (control) | 6,31M (0,019%) | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

El propio autor califica la mejora global como no significativa (McNemar exacto p = 0,629) y los controles de igual número de parámetros están sin publicar.

## Requisitos de hardware

- El checkpoint del cortex ocupa 92,6 MB en FP32 y se ejecuta junto al modelo base; la VRAM dominante la determina el LLM acoplado.
- Con Qwen2.5-7B-Instruct en NF4 se estima un consumo en torno a 6-8 GB de VRAM; con Llama-3.1-8B en NF4, en torno a 7-9 GB (estimación orientativa, no publicada por el autor).
- El ejemplo de referencia con Qwen2.5-32B-Instruct se ejecuta en FP16, lo que requiere aproximadamente 64 GB de VRAM (A100 80GB, H100 o varias GPUs).
- Cabe en GPUs de consumo (RTX 3090/4090, 24 GB) si se usa el modelo base en NF4 con 7B u 8B.
- Despliegue mediante PyTorch y kernels Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris-1 Cortex v0.1 | Capa de razonamiento no-transformer sobre LLM congelado | 6,31M entrenables (cortex de 92,6 MB) | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| LoRA estándar sobre Qwen2.5-32B | Adaptador de bajo rango | Típicamente 10-100M | Hereda del base | Según base | Amplia |
| Control SwiGLU v3.1 (Arm 2) | Control del propio autor | 6,32M | No disponible | Apache-2.0 (previsto) | Pendiente de publicación |

La comparación directa con LoRA u otros adaptadores no está disponible en la información proporcionada; los controles de igual presupuesto del propio autor siguen pendientes.

## Limitaciones y advertencias

- Resultado principal no significativo estadísticamente (p = 0,629) y controles de igual número de parámetros sin publicar; no puede atribuirse la mejora a la arquitectura.
- Estado explícitamente preliminar y "work in progress" según el autor.
- Cero descargas y cero likes en Hugging Face; sin validación independiente conocida.
- Sin datos publicados sobre sesgos, alucinación, idiomas soportados ni longitud de contexto.
- El acoplamiento exige calibración del bridge (30-90 s) y preserva el token EOS; puede alterar el comportamiento del modelo base de formas no caracterizadas.
- En MATH-500 se reportan 8 truncamientos con el adaptador, lo que indica posibles fallos de estabilidad en la generación.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación de robustez desaconseja su uso en producción.
- Dependencia de kernels Triton personalizados, lo que limita la portabilidad a entornos sin soporte Triton.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capooom/polaris-1-cortex-v0.1
- Research Hub: https://polaris.capteraudio.com/
- Informe técnico preliminar (PDF, 8 páginas): https://polaris.capteraudio.com/paper.pdf
