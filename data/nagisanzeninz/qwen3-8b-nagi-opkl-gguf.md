# nagisanzeninz/Qwen3-8B-Nagi-OPKL-GGUF

## Resumen

Qwen3-8B-Nagi-OPKL-GGUF es un conjunto de checkpoints GGUF cuantizados a 2 bits del modelo Qwen3-8B (8.190.735.360 parámetros), publicado por el usuario nagisanzeninz. El autor aplica una optimización propia denominada Nagi-OPKL (On-Policy Forward KL 50/50) sobre cuantizaciones nativas de llama.cpp (Q2_K e IQ2_XXS), parcheando in-place los pesos dentro de ficheros `.gguf` estándar sin modificar el formato ni añadir bytes.

El objetivo es reducir la degradación típica de las cuantizaciones de 2 bits en modelos de razonamiento, manteniendo compatibilidad total con llama.cpp, Ollama, LM Studio y KoboldCpp sin cambios en C++. El autor reporta mejoras de hasta +13,87 pp en GSM8K y +11,80 pp en MATH-500 sobre la cuantización IQ2_XXS estándar de llama.cpp, con reducción de bucles infinitos de 10,20% a 1,83%.

La relevancia actual reside en que permite ejecutar un modelo de 8B con capacidades matemáticas y de razonamiento en GPUs de 4 GB de VRAM, algo habitualmente inviable con cuantizaciones de mayor precisión, a costa de una pérdida de calidad controlada y medida frente al modelo BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, denso) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K (3,199 bpw) e IQ2_XXS (2,426 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp nativo) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros. Sobre ese modelo se aplica una optimización de cuantización post-entrenamiento en dos variantes: IQ2_XXS (2,319 GiB, 2,426 bpw) y Q2_K (3,056 GiB, 3,199 bpw). La variante Q2_K parte de la cuantización GSQ de ISTA-DASLab (arXiv:2604.18556), mientras que la IQ2_XXS parte de la cuantización estándar de llama.cpp.

El método Nagi-OPKL se describe como una destilación de conocimiento on-policy con divergencia KL forward 50/50: se usan logits top-128+cola del profesor BF16 Qwen3-8B sobre una mezcla 50/50 de FineWeb-Edu y 128 auto-rollouts BF16 no contaminados (solapamiento cero con los conjuntos de test de GSM8K, MATH-500 y JSON estricto). La optimización se realiza conjuntamente sobre super-escalas, sub-escalas discretas, códigos enteros/lattice 8D y ganancias FP32 de RMSNorm. Se emplea un esquema denominado SalientRMSMomentum con proyección de lattice por histéresis, que según el autor modifica solo el ~1,8% de los bytes cuantizados más salientes en KL. El autor reporta que mantener los pesos sin rotar (frente a QuaRot/SpinQuant R1+R2) es mejor para GGUF weight-only 2-bit en Qwen3, con KL de 0,520 frente a 1,724 en IQ2_XXS y 0,181 frente a 0,661 en Q2_K.

## Capacidades

- Generación de texto conversacional (pipeline "conversational" en metadatos del Hub).
- Razonamiento matemático y aritmético: evaluado en GSM8K y MATH-500.
- Cumplimiento de esquemas JSON estricto: 100% en 200 prompts de evaluación.
- Modo de razonamiento desactivado en la evaluación (enable_thinking=False); el modelo base Qwen3 soporta modo thinking, aunque no hay datos específicos del checkpoint sobre su comportamiento con thinking activado.
- Compatibilidad con llama.cpp, Ollama, LM Studio y KoboldCpp sin parches.
- No hay información disponible sobre tool calling, function calling, capacidades de agente, multilingüismo, visión o audio en la documentación proporcionada.

## Casos de uso

- Ejecución local en equipos con 4 GB de VRAM: la variante IQ2_XXS (2,319 GiB) permite cargar un modelo de 8B con capacidades matemáticas en GPUs consumer de gama baja, donde las cuantizaciones de 4 bits no caben.
- Razonamiento matemático en entornos sin GPU dedicada: la variante Q2_K (3,056 GiB) obtiene 91,21% en GSM8K y 52,40% en MATH-500, adecuada para asistencia en problemas aritméticos y de competición en CPU o GPU de 4-6 GB.
- Generación de salidas JSON estrictas en pipelines de extracción de datos: el 100% de cumplimiento en 200 prompts de JSON-Schema permite usar el modelo como extractor estructurado en flujos de automatización con llama.cpp.
- Chat conversacional local con privacidad: el formato GGUF y la licencia Apache 2.0 permiten desplegar un asistente conversacional en local sin enviar datos a servicios externos.
- Prototipado de agentes y evaluación de cuantizaciones: el repositorio incluye código, tests y recibos JSON, útil para investigadores que quieran reproducir el método OPKL o comparar cuantizaciones de 2 bits.
- Integración en aplicaciones de escritorio con LM Studio o KoboldCpp: la compatibilidad out-of-the-box con estas herramientas facilita distribuir el modelo en aplicaciones de usuario final sin recompilar llama.cpp.
- Evaluación de técnicas de destilación on-policy: el método y los benchmarks publicados sirven como referencia para investigar compresión de modelos de razonamiento a 2 bits.

## Benchmarks y rendimiento

Evaluación greedy completa sobre 2.019 prompts (temperature=0,0, enable_thinking=False). GSM8K: 1.319/1.319; MATH-500: 500/500; Strict JSON: 200/200; bucles infinitos: detector de repetición 16-gramo ×5.

Track A — IQ2_XXS (2,319 GiB, 2,426 bpw):

| Modelo | Held-Out KL | GSM8K | MATH-500 | Avg Math | Strict JSON | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Stock llama.cpp IQ2_XXS | 0,51959 | 66,57% | 26,00% | 46,28% | 94,50% | 10,20% |
| Nagi-OPKL IQ2_XXS (este repo) | 0,29862 (-42,5%) | 80,44% (+13,87 pp) | 37,80% (+11,80 pp) | 59,12% (+12,84 pp) | 100,00% | 1,83% (5,6× menos) |

Track B — Q2_K (3,056 GiB, 3,199 bpw):

| Modelo | Held-Out KL | GSM8K | MATH-500 | Avg Math | Strict JSON | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Stock llama.cpp Q2_K | 0,18100 | 88,32% | 48,40% | 68,36% | 100,00% | 2,53% |
| Nagi-OPKL Q2_K (ablation) | 0,16367 (-9,6%) | 86,96% | 47,60% | 67,28% | 100,00% | 1,83% |
| ISTA-DASLab GSQ Q2_K | 0,11168 | 91,36% | 49,80% | 70,58% | 100,00% | 1,09% |
| GSQ + Nagi-OPKL Q2_K (este repo) | 0,10662 (-4,5%) | 91,21% | 52,40% (+2,60 pp) | 71,80% (+1,22 pp) | 100,00% | 0,89% |

Nota del autor: la calibración cross-engine de GSQ Q2_K en llama-server sin modificar dio 91,05% (1.201/1.319) frente a 91,36% (1.205/1.319) en vLLM con gguf.quants dequantizado, con 0,31 pp de acuerdo.

## Requisitos de hardware

- VRAM estimada: IQ2_XXS (2,319 GiB de pesos) cabe en GPUs de 4 GB de VRAM; Q2_K (3,056 GiB) cabe en GPUs de 4-6 GB de VRAM.
- GPU recomendadas: el autor menciona que la optimización se ejecutó en 1× H100 (3,4 min para Q2_K y 5,0 min para IQ2_XXS), pero la inferencia está pensada para GPUs consumer de gama baja (4-6 GB).
- Cabe en GPU consumer: sí, en GPUs con 4 GB o más de VRAM (por ejemplo, RTX 3050, GTX 1650, RTX 4060).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, KoboldCpp; también vLLM mediante dequantización de gguf.quants (usado por el autor para calibración).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-8B-Nagi-OPKL IQ2_XXS (este repo) | 8,19B | no disponible | 80,44% | 37,80% | Apache 2.0 | GGUF en HF |
| Qwen3-8B-Nagi-OPKL Q2_K (este repo) | 8,19B | no disponible | 91,21% | 52,40% | Apache 2.0 | GGUF en HF |
| Stock llama.cpp IQ2_XXS (Qwen3-8B) | 8,19B | no disponible | 66,57% | 26,00% | Apache 2.0 | GGUF en HF |
| Stock llama.cpp Q2_K (Qwen3-8B) | 8,19B | no disponible | 88,32% | 48,40% | Apache 2.0 | GGUF en HF |
| ISTA-DASLab GSQ Q2_K (Qwen3-8B) | 8,19B | no disponible | 91,36% | 49,80% | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- La evaluación se realizó con enable_thinking=False; no hay datos sobre el rendimiento con el modo thinking activado, que es una capacidad nativa de Qwen3.
- Los benchmarks se limitan a matemáticas (GSM8K, MATH-500) y JSON estricto; no hay datos sobre razonamiento general, código, multilingüismo ni otros dominios.
- La cuantización a 2 bits implica pérdida de calidad frente al modelo BF16: la KL held-out es 0,10662 en Q2_K y 0,29862 en IQ2_XXS, no cero.
- La variante Q2_K sin GSQ (ablation) empeora GSM8K respecto a stock (86,96% frente a 88,32%); las mejoras del repo se apoyan en partir de GSQ.
- Los resultados son del autor; no hay validación independiente publicada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B y las cuantizaciones de terceros (ISTA-DASLab GSQ) tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Riesgo de alucinación y sesgos del modelo base Qwen3-8B no están documentados en la información proporcionada.
- Los datos de idiomas no están disponibles; no se garantiza un rendimiento multilingüe adecuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nagisanzeninz/Qwen3-8B-Nagi-OPKL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Cuantización GSQ de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3-8B-GGUF-GSQ
- Paper GSQ referenciado: arXiv:2604.18556
- Código y tests: el README menciona un repositorio de GitHub (github.co...) pero la URL está truncada en la información disponible.
