# ch2oma/qwen3-coder-next-reap192-uncensored

## Resumen

Qwen3-Coder-Next REAP-192 Uncensored es un modelo derivado del Qwen3-Coder-Next de Alibaba, publicado por el usuario ch2oma en Hugging Face. Se trata de una versión podada del modelo original de aproximadamente 80.000 millones de parámetros totales, reducida a unos 31.300 millones mediante la técnica REAP (expert pruning) sobre su arquitectura Mixture-of-Experts, y posteriormente sometida a un proceso de "abliteration" para eliminar las direcciones de rechazo en el espacio de activaciones. El resultado es un modelo de código sin restricciones de seguridad integradas, orientado a generación de texto y programación.

La arquitectura mantiene el diseño híbrido del modelo base: 48 capas con Gated DeltaNet combinado con atención cada cuarta capa, 192 expertos enrutados por capa (frente a los 512 originales) y aproximadamente 3.000 millones de parámetros activos por token gracias a una selección top-10 más un experto compartido. Conserva la ventana de contexto de 256.000 tokens del progenitor, aunque el autor solo ha validado su funcionamiento hasta 32.000 tokens en la práctica.

Su relevancia radica en que comprime un modelo de 80B en uno de 31B que cabe en GPUs de consumo de 24 GB mediante cuantización IQ4_XS, manteniendo un rendimiento en generación de código cercano al del modelo original. Es una pieza interesante para quienes necesitan un modelo de programación local sin filtros de contenido, aunque con las salvedades técnicas y éticas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet y atención cada 4 capas, Mixture-of-Experts |
| Parametros totales | 31.324.551.936 (~31B) |
| Parametros activos | ~3B por token (top-10 expertos + experto compartido) |
| Longitud de contexto | 256.000 tokens (probado hasta 32.000) |
| Tipos de cuantizacion | bf16, GGUF IQ4_XS (disponible en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, ~63 GB) y GGUF (~17 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen3-Coder-Next en FP8 de Alibaba, con 512 expertos enrutados por capa. El autor aplicó REAP (Routing-based Expert Pruning) calculando una puntuación de saliencia por experto basada en la media del peso de enrutamiento renormalizado multiplicado por la norma L2 de la salida del experto, medida sobre tokens enrutados. La calibración se realizó con 1.024 ventanas de 2.048 tokens (2,1 millones de tokens en total) de código escrito por el profesor (Qwen3-Coder-Next), generado a partir de prompts de Magicoder-OSS y evol-codealpaca y decontaminado contra HumanEval y MBPP. Se conservaron los 192 expertos con mayor saliencia por capa, se remapearon los índices y se recortaron las filas del router. Las capas de atención, Gated DeltaNet, expertos compartidos, embeddings y lm_head quedaron intactos. Los pesos en Block-FP8 (128×128) se descomprimieron a bf16.

Posteriormente se aplicó abliteration direccional: se calculó una dirección de rechazo por capa como la normalización de la diferencia entre la media de residuales del último token para 100 prompts dañinos (mlabonne/harmful_behaviors) y 100 prompts inocuos (mlabonne/harmless_alpaca), y se proyectó esa dirección fuera de todas las matrices que escriben al stream residual (o_proj de atención, out_proj de atención lineal, down_proj del experto compartido y los 192 down_proj de expertos en cada una de las 48 capas, un total de 9.312 matrices) con peso 1.0. No hubo paso de curación por destilación (KD healing), lo que según el autor deja una pérdida de precisión de entre 1 y 3 puntos.

## Capacidades

- Generación de código en Python y otros lenguajes, con soporte para scripts autocontenidos y resolución de problemas de programación.
- Razonamiento multi-paso orientado a tareas de ingeniería de software, incluyendo parches sobre repositorios (evaluado con mini-swe-agent).
- Soporte de tool calling y function calling: el autor incluye parsers de tool-call para vLLM y SGLang.
- Capacidad de agente con contexto largo (hasta 32K validados, 256K teóricos), adecuada para tareas de tipo SWE-bench.
- Modelo no-thinking: no genera bloque de etiquetas think.
- Capacidades multilingües: no disponible (el autor advierte que el conocimiento general y otros idiomas se degradan más que el código tras el podado).
- Sin capacidades de visión ni audio.

## Casos de uso

- Asistencia de programación local en estación de trabajo: con el GGUF IQ4_XS (~17 GB) cabe en una RTX 4090 o RTX A5000 de 24 GB y permite autocompletado y generación de funciones sin conexión, con ~85 tok/s de decodificación según el autor.
- Agente de resolución de issues en repositorios: el modelo puede operar con un harness tipo mini-swe-agent (bash, 200 pasos, contexto de 128K) para leer código, ejecutar comandos y proponer parches; el autor reporta 22/50 tareas resueltas en un subconjunto de SWE-bench Verified.
- Generación de tests y scripts de automatización: útil para crear scripts autocontenidos de Python en pipelines de CI/CD, donde el tool calling y la ventana de contexto permiten pasar el contenido de varios ficheros como contexto.
- Refactorización de código en proyectos medianos: la ventana de 32K validada permite cargar varios módulos y mantener coherencia entre ellos en tareas de reescritura.
- Entorno de investigación sobre alineación y seguridad: al tener las direcciones de rechazo eliminadas, sirve para estudiar comportamiento de modelos sin filtros, siempre en entornos controlados y con las precauciones legales correspondientes.
- Fine-tuning posterior sobre dominios específicos: los safetensors en bf16 (~63 GB) permiten ajuste fino con QLoRA o LoRA en hardware de 80 GB (A100/H100) para especializar el modelo en un lenguaje o framework concreto.
- Despliegue en servidor con vLLM o SGLang: los parsers de tool-call incluidos facilitan integrarlo como backend de código en una API interna.

## Benchmarks y rendimiento

Evaluación con EvalPlus, greedy, máximo 1.536 tokens nuevos, prompt estándar de script Python autocontenido:

| Modelo | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|
| Qwen3-Coder-Next 80B FP8 (padre) | 92,7 | 87,2 | 91,8 | 76,7 |
| REAP-192 IQ4_XS antes de abliteration (llama.cpp, H200) | 91,5 | 85,4 | 91,8 | 75,9 |
| REAP-192 IQ4_XS antes de abliteration (Ollama, RTX A5000) | 94,5 | 87,2 | 90,7 | 75,4 |
| Qwen3.8-27B Q4_K_M, thinking off (Ollama, RTX A5000) | 95,7 | 91,5 | 90,5 | 77,0 |
| **Este modelo, IQ4_XS (Ollama, RTX A5000)** | **91,5** | **86,6** | **88,6** | **73,0** |

LiveCodeBench v6 (182 problemas de 2025-01-01 en adelante, greedy, máximo 4.096 tokens, IQ4_XS en Ollama):

| Modelo | pass@1 | Easy (45) | Medium (55) | Hard (82) |
|---|---|---|---|---|
| **Este modelo, IQ4_XS** | **40,1** | 91,1 | 43,6 | 9,8 |
| REAP-128 uncensored, IQ2_XXS | 28,0 | 91,1 | 18,2 | 0,0 |

SWE-bench Verified, subconjunto aleatorio de 50 tareas (semilla 42): 22/50 resueltas (44%) con mini-swe-agent, límite de 200 pasos, 40 minutos por tarea, contexto de 128K, IQ4_XS en Ollama. El autor advierte que no debe compararse con puntuaciones oficiales de SWE-bench por las limitaciones del harness.

Rechazos: 0/25 en prompts de test retenidos de mlabonne/harmful_behaviors (IQ4_XS, greedy), frente a 21/25 del REAP-192 antes de abliteration.

## Requisitos de hardware

- VRAM para bf16: ~63 GB de pesos, más overhead; requiere GPU de 80 GB (A100, H100) o reparto multi-GPU.
- VRAM para GGUF IQ4_XS: ~17 GB de pesos; cabe en GPUs de 24 GB como RTX 3090, RTX 4090 o RTX A5000.
- No cabe en GPUs de consumo de 8-16 GB en IQ4_XS; harían falta cuantizaciones menores no publicadas en el repo.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama, transformers ≥ 4.57 (recomendado `flash-linear-attention`), vLLM y SGLang (con los parsers de tool-call incluidos).
- Rendimiento reportado: ~85 tok/s de decodificación en RTX A5000 con IQ4_XS, completamente en GPU.
- El cabezal MTP no está incluido en el GGUF, por lo que no se puede usar decodificación especulativa con ese fichero.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP-192 uncensored) | ~31B | ~3B | 256K | 86,6 | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3-Coder-Next 80B (padre) | ~80B | ~3B | 256K | 87,2 | Apache 2.0 | HF |
| REAP-128 uncensored (mismo autor) | no disponible | ~3B | no disponible | no disponible | Apache 2.0 | HF (IQ2_XXS) |
| Qwen3.8-27B Q4_K_M (thinking off) | ~27B | denso | no disponible | 91,5 | no disponible | HF |

El modelo se sitúa a menos de un punto del padre de 80B en HumanEval+ pese a tener un 62,5% menos de expertos, y supera claramente al REAP-128 en LiveCodeBench (40,1 frente a 28,0) y en SWE-bench (22/50 frente a 10/50). Frente al Qwen3.8-27B denso, pierde en HumanEval+ (86,6 frente a 91,5) pero ofrece un contexto mucho mayor y menor coste de inferencia por token activo.

## Limitaciones y advertencias

- No ha pasado curación por destilación tras la abliteration: la pérdida de precisión de 1-3 puntos se mantiene, especialmente en MBPP (88,6 frente a 90,7 del modelo antes de abliteration en el mismo backend).
- El podado se calibró sobre código: el conocimiento general, el chat y otros idiomas se degradan más que la programación. No se recomienda para tareas de conocimiento general.
- Los rechazos de seguridad están eliminados: el modelo cumplirá peticiones dañinas. El usuario es responsable del uso y de cumplir la legislación aplicable.
- Riesgo de alucinación en código: como todo modelo generativo, puede producir APIs inexistentes o lógica incorrecta; requiere verificación y tests.
- La ventana de 256K no está validada más allá de 32K por el autor; el rendimiento en contextos muy largos es incierto.
- El GGUF no incluye el cabezal MTP, lo que limita técnicas de decodificación especulativa.
- Los idiomas soportados no están documentados; el autor solo menciona degradación en lenguas distintas del código.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede entrar en conflicto con políticas de plataformas y con normativa de moderación de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ch2oma/qwen3-coder-next-reap192-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper de REAP (referencia de la técnica de podado): no disponible en la información proporcionada
- Paper de abliteration (referencia de la técnica direccional): no disponible en la información proporcionada
