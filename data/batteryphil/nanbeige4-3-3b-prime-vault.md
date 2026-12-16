# batteryphil/Nanbeige4.3-3B-PRIME-VAULT

## Resumen

Nanbeige4.3-3B-PRIME-VAULT es una cuantización de 4 bits del modelo Nanbeige4.3-3B, publicada por el usuario batteryphil. El modelo base es un transformer con arquitectura de bucle recurrente (22 capas físicas que se ejecutan dos veces, dando 44 capas efectivas) y 3.000 millones de parámetros, desarrollado por Nanbeige. Esta versión aplica una cuantización Schur-GPTQ dual-pass de 4,50 bits por peso, reduciendo el peso del modelo a 2,35 GB.

La relevancia de esta ficha radica en que el autor añade un conjunto de optimizaciones de inferencia (kernels HIP para GPU RDNA4, decodificación especulativa sin pérdida con T=5, caché KV con presupuesto O(1) denominada VAULT y un puente FastKAN de 2,17 millones de parámetros) que permiten ejecutar el modelo en aproximadamente 2,75 GB de VRAM residente, con velocidades de 62,5 tok/s en modo T=1 y hasta 115,3 tok/s con decodificación especulativa en una GPU de consumo AMD Radeon RX 9060 XT de 16 GB.

El modelo está orientado a generación de texto conversacional en inglés y chino, con soporte de tool calling, modo de razonamiento (etiquetas think) y contexto largo de hasta 32K tokens. La licencia es personalizada: gratuita para uso personal, académico y sin ánimo de lucro, con un 5% de participación en beneficios netos para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (looped transformer): 22 capas físicas x 2 bucles = 44 capas efectivas |
| Parametros totales | 3.000 millones (modelo base Nanbeige4.3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (con VAULT O(1) KV cache) |
| Tipos de cuantizacion | Schur-GPTQ P4_G32 (4,50 bpw), 4-bit |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | bartsch-personal-free-5pct-commercial (gratuita para uso personal, académico y sin ánimo de lucro; 5% de beneficios netos para uso comercial) |
| Formato de pesos | safetensors (2,35 GB) + archivo FastKAN .pt (4,34 MB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles recurrentes: 22 capas físicas que se ejecutan dos veces, resultando en 44 capas efectivas. Esta versión PRIME-VAULT aplica una cuantización Schur-GPTQ dual-pass denominada P4_G32 (4,50 bits por peso) que utiliza los Hessianos de ambos bucles (Loop-0 y Loop-1), transformadas Hadamard V/O con GQA H_128 y balanceo de canales SwiGLU. El proceso de cuantización está diseñado para preservar la paridad de calidad con el modelo BF16 original.

Sobre el modelo cuantizado, el autor añade un puente FastKAN de 2,17 millones de parámetros (rank=256, grid=8, proyección residual con inicialización a cero) que mejora el razonamiento matemático y reduce la perplejidad en tareas de razonamiento. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable de esta ficha es la combinación de kernels HIP nativos para RDNA4 (gfx1200), decodificación especulativa sin pérdida con T=5 mediante PromptLookupSuffixDrafter (que no consume VRAM adicional), y una caché KV con presupuesto O(1) llamada VAULT que permite manejar contexto de 32K tokens con solo 3,14 GB de VRAM pico.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático y resolución de problemas verbales (GSM8K: 19/20 con FastKAN activado).
- Generación de código (HumanEval: 15/16 con decodificación especulativa).
- Modo de razonamiento activable mediante etiquetas think (--think), con mejora en tareas de trampas cognitivas (10/10 con think).
- Tool calling / function calling (5/5 en pruebas de llamadas a herramientas).
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo de hasta 32K tokens mediante VAULT O(1) KV cache con recuperación por shingles.
- Decodificación especulativa sin pérdida (T=5) con modo automático.
- Servidor API compatible con OpenAI (/v1/chat/completions) integrado.
- Modo interactivo de terminal con comandos (/think, /nothink, /kan, /spec, /reset, /stats).
- Soporte de cuantización INT8 para la caché KV.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens gracias a la caché VAULT O(1), manteniendo un consumo de VRAM de aproximadamente 3,14 GB pico, lo que permite desplegarlo en GPUs de consumo.
- Generación de código en producción: soporta tool calling (5/5 en pruebas) y puede integrarse en pipelines de CI/CD para autocompletado o revisión de código, con una velocidad de 115,3 tok/s en HumanEval-16 usando decodificación especulativa.
- Razonamiento matemático asistido: con el puente FastKAN activado (--kan-mode on) y modo think, el modelo alcanza 19/20 en GSM8K, siendo adecuado para tutores matemáticos o resolución de problemas paso a paso.
- Servidor de API local compatible con OpenAI: el script run_nanbeige_prime.py incluye un servidor HTTP en el puerto 8080 que expone /v1/chat/completions, permitiendo integrar el modelo en aplicaciones existentes que ya usan la API de OpenAI sin modificar el código cliente.
- Procesamiento de documentos largos en chino e inglés: con 32K tokens de contexto y recuperación por shingles, el modelo puede resumir o extraer información de documentos extensos en ambos idiomas.
- Asistente de terminal para desarrolladores: el modo interactivo (--interactive) permite chatear desde la línea de comandos con comandos para activar razonamiento, FastKAN o decodificación especulativa, útil para consultas rápidas de código o matemáticas.
- Investigación académica en modelos cuantizados: al ser gratuito para uso académico y sin ánimo de lucro, sirve como banco de pruebas para experimentar con cuantización GPTQ de 4 bits, decodificación especulativa y cachés KV con presupuesto.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor, medidos en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2:

| Variante / Runtime | VRAM residente / pico | Decode (T=1 / carga) | Prefill (2K / 4K) | WT2 PPL (32) | Code PPL | MMLU-57 | GSM8K-20 | HumanEval-16 | Traps (no-think / think) | Tool Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HF BF16 Eager | 8.341 MB / — | 11,5–11,6 tok/s | — | — | — | — | — | — | — | — |
| FastRunner (BF16) | 9.079 / 9.932 MB | 15,75 tok/s | 2.099 / — tok/s | 77,69 | 8,63 | 70,18% (40/57) | 17/20 (no-think) | 16/16 | 7/10 / 9/10 | 5/5 |
| PRIME-P4 Eager Baseline | 2.749 / 4.106 MB | 28,05–29,03 tok/s | 756 / 401 tok/s | 87,55 | 9,46 | 70,18% (40/57) | 16/20 (no-think) | 15/16 (28,1 tok/s) | 8/10 / 10/10 | 5/5 |
| PRIME-P4 + RDNA4 HIP Graph + T=5 Spec (auto) | 2.748 / 4.105 MB | 62,5 tok/s (T=1) · 73,1–115,3 tok/s (spec) | 2.710 / 2.475 tok/s | 87,55 | 9,46 | 70,18% (40/57) | 15/20 (75,7 tok/s) · 16/20 think (75,0 tok/s) | 15/16 (115,3 tok/s) | 9/10 / 10/10 | 5/5 |
| PRIME-P4 + FastKAN (0.75) + HIP Graph | 2.752 / 4.109 MB | 61,7 tok/s (T=1) · 73,7 tok/s (spec) | — | 73,00 | 8,38 | 66,67% (38/57) | 19/20 (250,6 avg tok, 0 trunc) | 15/16 | 9/10 / 9/10 | 4/5 |

Datos adicionales de carga de trabajo (bench_final.json): media de 73,08 tok/s en 5 cargas reales con spec_mode=auto, incluyendo razonamiento matemático a 68,30 tok/s y código Python a 67,40 tok/s. A B=8 con decodificación especulativa se alcanzan 259,7 tok/s agregados.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,75–3,21 GB residente (3,14 GB pico con contexto de 32K mediante VAULT). El modelo BF16 original requiere 8,3–9,9 GB.
- GPU recomendadas: AMD Radeon RX 9060 XT 16 GB (probado con ROCm 7.2 y kernels HIP nativos para RDNA4 gfx1200); GPUs NVIDIA CUDA con kernels Triton fusionados y fallback de PyTorch.
- Cabe en GPU de consumo: sí, en GPUs con al menos 4 GB de VRAM (por ejemplo, RX 9060 XT 16 GB, RTX 4060, RTX 3060). El modelo BF16 no cabe en GPUs de 8 GB.
- Opciones de despliegue: script propio run_nanbeige_prime.py (CLI, modo interactivo y servidor OpenAI-compatible en el puerto 8080); integración con transformers; kernels HIP para ROCm y Triton para CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 62,5 tok/s en T=1, 73,1–115,3 tok/s con decodificación especulativa T=5, 259,7 tok/s agregados a B=8, prefill de 2.710 tok/s a 2K y 2.475 tok/s a 4K (en RX 9060 XT 16 GB con ROCm 7.2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-PRIME-VAULT (esta ficha) | 3B (cuantizado 4-bit, 2,35 GB) | 32K | Personal/académico gratis, 5% comercial | Hugging Face (65 descargas) | MMLU 70,18%, GSM8K 19/20 con FastKAN, 62,5–115,3 tok/s |
| Nanbeige4.3-3B (BF16 original) | 3B | No disponible | Apache 2.0 (según NOTICE) | Hugging Face | MMLU 70,18%, 11,5–15,75 tok/s, 8,3–9,9 GB VRAM |
| No disponible | — | — | — | — | — |

La información proporcionada no incluye datos de otros modelos comparables de la misma categoría (3B, cuantización 4-bit, contexto largo). La única comparación directa disponible es con el modelo base BF16, que ofrece la misma calidad (MMLU 70,18%) pero requiere el triple de VRAM y es 4–5 veces más lento.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el modelo tiene un MMLU de 70,18%, lo que indica un rendimiento moderado en conocimiento general.
- Limitaciones de contexto o idioma: solo soporta inglés y chino; el contexto máximo es de 32K tokens con VAULT, pero no se especifica el comportamiento más allá de esa longitud.
- Restricciones de licencia: la licencia bartsch-personal-free-5pct-commercial exige un 5% de los beneficios netos atribuibles para despliegues comerciales; el uso personal, académico y sin ánimo de lucro es gratuito. Los pesos del modelo base son Apache 2.0 según el archivo NOTICE.
- Caveats para producción: el rendimiento medido (62,5–115,3 tok/s) corresponde a una GPU AMD Radeon RX 9060 XT con ROCm 7.2 y kernels HIP específicos para RDNA4; en GPUs NVIDIA el rendimiento puede variar al usar kernels Triton o fallback de PyTorch. El modelo tiene solo 65 descargas y 1 like en Hugging Face, lo que indica una adopción muy limitada y poca validación comunitaria. La cuantización GPTQ de 4 bits puede degradar ligeramente tareas no evaluadas (por ejemplo, MMLU baja de 70,18% a 66,67% con FastKAN activado). El puente FastKAN mejora GSM8K pero reduce MMLU y tool calling (4/5 frente a 5/5).
- La decodificación especulativa T=5 es sin pérdida según el autor, pero depende de la coincidencia de prefijos en el prompt; en cargas sin repetición puede no aportar aceleración.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Licencia: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT/blob/main/NOTICE
