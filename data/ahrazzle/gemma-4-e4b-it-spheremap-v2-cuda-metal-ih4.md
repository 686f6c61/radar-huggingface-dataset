# ahrazzle/Gemma-4-E4B-it-SphereMap-v2-CUDA-Metal-IH4

## Resumen

Gemma-4-E4B-it-SphereMap-v2-CUDA-Metal-IH4 es una cuantización de 4 bits del modelo de texto `google/gemma-4-E4B-it` publicada por el usuario ahrazzle. El modelo base es un decoder solo de texto de la familia Gemma 4 de Google, con encoder de texto de 7.518.069.034 parámetros. La versión publicada aplica un códec "trellis" con rotación de Hadamard (IH-4) sobre las 379 matrices de proyección y kernels Triton fusionados para CUDA, empaquetando el modelo completo en un fichero safetensors de 5.631.805.476 bytes (5,9928 bits por parámetro a nivel de fichero).

La relevancia práctica es que el modelo completo cabe residente en una GPU de portátil con 8 GiB de VRAM (RTX 3080 Laptop), alcanzando 30,695 tok/s frente a los 3,249 tok/s en BF16 con volcado de bloques desde memoria del sistema. Las tablas de embeddings (embedding de tokens atado y embedding por capa) se cuantizan a 8 bits simétrico por filas y la tabla por capa queda anclada en memoria de CPU. Licencia Apache 2.0 según la ficha del Hub, con enlace a la licencia de Gemma 4 de Google. El modelo está orientado únicamente a inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de texto Gemma 4 (`gemma4_text`); capas 24-41 comparten K/V de las capas 22 y 23 |
| Parámetros totales | 7.518.069.034 (solo texto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IH-4 (4,25 bpw con rotación Hadamard H64 por grupo de 64), W8 simétrico por filas en tablas de embedding, 338 tensores en precisión original |
| Idiomas soportados | en |
| Licencia | apache-2.0 (enlace a licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (TFP6 IH-4, dos planos uint8 grueso y fino, RMS de grupo en FP16); requiere `gemma4_spheremap.py` |

Otras especificaciones del empaquetado: 1.479 tensores empaquetados, 379 proyecciones IH-4 (343 activas y 36 matrices K/V dormidas compartidas), 2 tablas W8, tamaño de payload 5.631.631.956 bytes. SHA-256 de `model.safetensors`: `e018cda0e2a955a26eef800cf4dee4f100f85b68404ec10829fb6cdbf5bfbbff`. SHA-256 de `gemma4_spheremap.py`: `8ecbae143074e8b725ead0a6647343526fa355599076fc592394d0edea0de658`. Modelo base en la revisión `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`.

## Arquitectura y entrenamiento

El modelo es una cuantización del decoder de texto `google/gemma-4-E4B-it`. La arquitectura resultante mantiene las 42 capas del transformer original, con la particularidad de que las capas 24 a 41 comparten las matrices K/V de las capas 22 y 23, por lo que solo 343 de las 379 matrices de proyección son activas en inferencia; las 36 restantes se almacenan dormidas.

La innovación técnica principal es el esquema SphereMap IH-4: cada grupo de 64 pesos se rota con una transformada de Hadamard antes de codificarse con un códec "trellis" (TFP6) que produce dos planos uint8 (grueso y fino) y un factor de escala RMS por grupo en FP16, logrando 4,25 bits por peso en proyecciones. El resto del modelo (embeddings de tokens atados, embedding por capa y 338 tensores pequeños) usa cuantización simétrica W8 por filas o conserva la precisión original. No se documentan datos de entrenamiento propios: es un proceso de compresión post-entrenamiento sobre el modelo base; no hay RLHF, DPO ni ajuste adicional indicados.

## Capacidades

- Generación de texto en inglés; el modelo base es de tipo instruct (`-it`), por lo que soporta seguir instrucciones y diálogo.
- Razonamiento de nivel básico-medio con salida determinista en decodificación codiciosa; la model card muestra paridad greedy en 5 prompts fijos (5/5 acuerdo en rúbrica, 4/5 token a token) frente al BF16.
- Capacidad de generar código Python, incluyendo la implementación de algoritmos completos (se prueba un cribado de Eratóstenes).
- Ejecución de bucles y razonamiento aritmético verificable (preguntas con respuesta entera exacta, puzzles lógicos y de ordenación).
- Razonamiento multi-paso limitado; no se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documentan capacidades de visión, audio ni modo "thinking".
- Idiomas: solo inglés según `language: [en]`.

## Casos de uso

- Inferencia local en portátiles con GPU de 8 GiB: el modelo completo cabe residente en una RTX 3080 Laptop a 30,695 tok/s, con 2.931 MiB de VRAM pico en la ventana de decodificación, lo que permite ejecutar un modelo instruct de ~7.500 millones de parámetros sin depender de la nube.
- Prototipado de agentes conversacionales ligeros: al ser un modelo `-it`, puede gestionar diálogo multi-turno con contexto razonable, aunque la longitud exacta de ventana no está publicada.
- Asistencia de generación de código en editor local: en el prompt de prueba genera un cribado de Eratóstenes ejecutado correctamente (aunque con una diferencia de indentación de 12 vs 8 espacios frente a BF16), útil para autocompletado o generación de scripts pequeños en equipos sin GPU de alta gama.
- Evaluación académica de esquemas de cuantización: el paquete incluye un recibo `eval_r1_fused_receipt.json` con medidas de PPL, KL y acuerdo top-1 frente a BF16 (74,9%, KL 0,3421 nats), lo que lo hace útil como caso de estudio reproducible de cuantización extreme low-bit.
- Razonamiento determinista de bajo coste: puzzles lógicos, ordenaciones y respuestas numéricas exactas con decodificación greedy en un modelo residente de bajo consumo (2,5817 J/token frente a 11,8875 J/token en BF16 volcado).
- Servir el modelo con `transformers` y kernels Triton en CUDA: el pipeline declarado es `text-generation` y los tags incluyen `endpoints_compatible`, lo que permite desplegarlo en endpoints gestionados que ejecuten código Python personalizado.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3080 Laptop GPU (8 GiB VRAM), 128 pasos de decodificación greedy tras prefill:

| Métrica | BF16 con volcado (18 bloques) | IH-4 residente | Ratio |
|---|---|---|---|
| Throughput (tok/s) | 3,249 | 30,695 | 9,45x |
| VRAM pico de placa, decodificación (MiB, nvidia-smi) | 6.281 | 2.931 | 0,47x |
| Memoria asignada pico (MiB) | 5.927 | 2.665 | 0,45x |
| Energía por token (J/tok) | 11,8875 | 2,5817 | 4,60x menor |
| Potencia media (W, NVML a 100 Hz) | 38,6257 | 79,2466 | 2,05x |
| Eficiencia (tok/J) | 0,0841 | 0,3873 | 4,60x |
| Energía del run (Wh) | 0,4227 | 0,0918 | 4,60x menor |
| Chat PPL (255 objetivos desplazados) | 79,65 | 98,16 | 1,23x |
| Acuerdo top-1 frente a BF16 | 100% | 74,9% (191/255) | - |
| Divergencia KL frente a BF16 (nats) | 0,0000 | 0,3421 | - |

Paridad greedy con 5 prompts fijos: 5/5 pasan la rúbrica de respuestas en ambos brazos, 4/5 coinciden token a token. El desacuerdo (P3, cribado en Python) es una diferencia de indentación (8 vs 12 espacios) atribuida a la cuantización IH-4 según un desempaquetado FP32 independiente. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: el modelo IH-4 completo ocupa aproximadamente 2.665 MiB de memoria asignada y 2.931 MiB de placa en decodificación (pico global 2.943 MiB incluyendo setup), medido en RTX 3080 Laptop de 8 GiB. El fichero de pesos mide 5,7 GB.
- La versión BF16 de referencia necesita volcar bloques a memoria del sistema y usa 6.281 MiB de VRAM de placa en el mismo escenario, con throughput 9,45x menor.
- Cabe en GPU de consumo con ~4 GiB libres: RTX 3060/3070/3080, RTX 4060 en adelante, o cualquier GPU de 8 GiB o más. En GPUs con menos de 4 GiB no se documenta comportamiento.
- Despliegue: `transformers` con el script `gemma4_spheremap.py` y kernels Triton para CUDA; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni Metal, pese al sufijo "CUDA-Metal" en el nombre.
- Latencia y throughput: 30,695 tok/s en RTX 3080 Laptop (decodificación greedy de 128 pasos); no se publican medidas para otras GPUs.
- La tabla de embedding por capa permanece en CPU (pinned memory), lo que implica transferencias host-device aunque el modelo se declare residente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-SphereMap-v2-IH4 (este) | 7.518.069.034 (texto) | no disponible | 30,695 tok/s en RTX 3080 Laptop; PPL chat 98,16 | apache-2.0 | Hugging Face, 5 descargas |
| google/gemma-4-E4B-it (BF16) | 7.518.069.034 (texto) | no disponible | 3,249 tok/s en el mismo equipo si no cabe en VRAM y vuelca bloques | Licencia Gemma 4 de Google | Modelo base oficial |
| GPTQ/AWQ 4-bit de modelos ~7B (genéricos) | ~7B | no disponible | no disponible en la información proporcionada | variable, según base | no disponible |

La comparativa con alternativas externas concretas no está soportada por datos incluidos en esta ficha; por tanto se limita la comparación a las dos variantes documentadas del mismo modelo base.

## Limitaciones y advertencias

- Idiomas: solo inglés; no se documenta soporte multilingüe del modelo cuantizado.
- Degradación por cuantización: PPL chat 98,16 frente a 79,65 en BF16 (1,23x), acuerdo top-1 del 74,9% y divergencia KL de 0,3421 nats; se observan diferencias de formato en salida de código.
- La k/v compartida entre capas dormidas (36 matrices) implica que el modelo solo es válido con implementaciones que respeten esa arquitectura; no es un transformer estándar.
- Licencia: la ficha declara apache-2.0 pero el `license_link` apunta a la Gemma 4 license de Google; es obligatorio verificar las condiciones de la licencia de Gemma antes de uso comercial, ya que pueden aplicarse restricciones adicionales sobre el modelo base.
- El sufijo "Metal" del nombre no está respaldado por kernels documentados; solo hay Triton CUDA según la documentación disponible.
- Las mediciones energéticas son "provisional Uncontrolled Laptop Telemetry": solo cubren potencia de la placa GPU, sin CPU ni DRAM, con condiciones térmicas no controladas, por lo que no deben citarse como claim controlado de eficiencia.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo Gemma 4, hereda los riesgos y sesgos propios del modelo base, que no se detallan aquí.
- Bajo número de descargas (5) y ausencia de likes en el momento de la ficha: no hay comunidad de uso ni validación externa publicada.
- Código necesario para cargar: requiere `gemma4_spheremap.py` con un SHA-256 concreto; descargar la versión de código errónea puede producir un fallo silencioso.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Gemma-4-E4B-it-SphereMap-v2-CUDA-Metal-IH4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper, blog, repo de Triton o demo: no disponibles en la información proporcionada.
