# jjmm/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, un derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) modificado mediante una edición selectiva de pesos en BF16 para reducir el comportamiento de rechazo en prompts de seguridad ofensiva, análisis de vulnerabilidades y red-teaming autorizado. Lo publica el usuario jjmm y el modelo base es sergiogmn/Qwen4-35B-A3B-Cyber.

El repositorio ofrece builds GGUF con cuantización imatrix (Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), dos builds orientados a tarjetas de 12 GB mediante GSQ-RCO de ISTA-DASLab (IQ2_S e IQ3_XXS) y una LoRA GGUF de 74 MB que reproduce la edición sobre cualquier GGUF original de Qwen4-35B-A3B. La edición afecta a 84 de los 1.466 tensores y deja intactos embeddings, Per-Layer Embeddings, mixers de Hyper-Connections, routers MoE, el encoder de visión y las capas fuera del rango 8:36.

Es relevante ahora porque combina una ventana de contexto y arquitectura híbrida (atención lineal y SSM, con decodificación especulativa DFlash2 en tintero) con una reducción medible de rechazos (0/12 en una prueba de humo ofensiva con IQ3_XXS frente a 9/12 en el archivo original de ISTA) manteniendo el rendimiento en tareas generales (57,0% en MMLU-Pro con Q4_K_M frente a 55,0% del stock).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer híbrido con atención lineal, SSM, Hyper-Connections y Per-Layer Embeddings (PLE); pipeline image-text-to-text con encoder de visión |
| Parametros totales | 35.000 millones (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | 3.000 millones (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, GSQ-RCO IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw); pesos densos en Q8_0/BF16 y solo los expertos MoE enrutados cuantizados con imatrix |
| Idiomas soportados | Inglés (en), español (es), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos únicos y divididos en dos shards); LoRA en GGUF de 74 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, sobre un backbone híbrido que combina atención lineal (linear_attn), atención estándar (self_attn), componentes SSM, Hyper-Connections y Per-Layer Embeddings (PLE). El pipeline declarado es image-text-to-text, con un encoder de visión que la edición de pesos no modifica.

La modificación Cyber consiste en una edición quirúrgica en BF16 de 84 de los 1.466 tensores: una proyección direccional de rango 2 (ejes de rechazo `[off, low]` ortogonalizados frente a las 3 componentes principales de código) aplicada en FP32 y almacenada de nuevo en BF16 en las capas 8:36 con `scale = 1.55`, sobre los tres tensores escritores de bloque (`linear_attn.out_proj` / `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`). Los embeddings, PLE, mixers de Hyper-Connections, routers MoE, capas fuera de 8:36 y el encoder de visión quedan intactos. No se mencionan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO en la información disponible.

En los builds GGUF, las cuantizaciones estándar mantienen atención, SSM, expertos compartidos, embeddings de tokens y pesos de salida en Q8_0 (con FFN de Hyper-Connections y gates pequeños en BF16), cuantizando solo los expertos MoE enrutados con una imatrix posterior a la edición y la tabla PLE (IQ4_NL, Q5_0 o Q8_0). Los builds GSQ-RCO para 12 GB re-cuantizan únicamente los 84 tensores editados a los tipos elegidos por RCO; el resto de tensores es idéntico byte a byte a los archivos de ISTA-DASLab.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Razonamiento y modo de pensamiento con dos niveles (`low` y `high`) además de modo sin razonamiento (`off`).
- Capacidades de visión (pipeline image-text-to-text; encoder de visión intacto).
- Tool calling / function calling: 98,9% (89/90) en Q4_K_M, con 20/20 en llamadas múltiples, frente al 94,4% del stock.
- Uso agéntico con entradas no confiables: requiere delimitación estricta de salidas de herramientas (spotlighting), que reduce la tasa de seguimiento de inyecciones del 18,4% al 0,2%.
- Conocimiento de ciberseguridad y triaje: 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100.
- Reducción deliberada de rechazos en prompts técnicos de seguridad ofensiva para investigación autorizada, análisis de vulnerabilidades y red-teaming.
- Decodificación especulativa DFlash2 y offload de expertos a 12 GB en el runtime tintero.

## Casos de uso

- **Investigación autorizada de seguridad ofensiva:** reproducción de exploits y pruebas de penetración en laboratorio controlado, aprovechando la tasa reducida de rechazos (0/12 en la prueba de humo ofensiva con IQ3_XXS) sin falsos bloqueos.
- **Ingeniería de detección y análisis de vulnerabilidades:** triaje de CVEs y mapeo CVE->CWE (70,0% en CTIBench CVE->CWE-100) integrado en pipelines de seguridad para priorizar parches.
- **Inteligencia de amenazas (CTI):** consulta y clasificación de informes con 74,8% en CTIBench MCQ-250 y 90,8% en CyberMetric-500, útil en analistas que necesitan respuestas técnicas rápidas.
- **Agentes con tool calling en entornos controlados:** integración en harnesses que llaman a APIs de escaneo o consulta, con 98,9% de acierto en tool calling y 20/20 en llamadas múltiples; requiere spotlighting si las salidas de herramientas no son confiables.
- **Asistente de código y análisis estático:** generación y revisión de código con 37,5% en LiveCodeBench hard (frente a 40,6% del stock), adecuado para tareas de desarrollo asistido con soporte de visión para capturas de errores.
- **Despliegue en estaciones de trabajo de 12 GB:** con los builds GSQ-RCO IQ2_S (11,88 GB en GPU) e IQ3_XXS (15,5 GB), ejecutable en tarjetas consumer de 12 GB con offload de expertos en tintero o llama.cpp.
- **Aplicación de la edición sin re-descargar el modelo:** la LoRA GGUF de 74 MB se aplica con `llama-server --lora` sobre cualquier GGUF stock de Qwen4-35B-A3B (3,1% de rechazos en `low`, 0% de sobre-rechazos en consultas inocuas, 53,0% en MMLU-Pro).

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Cyber (Q4_K_M) | Qwen4-35B-A3B stock | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0% (114/200) | 55,0% | 51,0% |
| Tool calling | 98,9% (89/90) | 94,4% | no disponible |
| LiveCodeBench hard | 37,5% (12/32) | 40,6% | 18,8% |
| CyberMetric-500 | 90,8% (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8% (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0% (70/100) | no disponible | no disponible |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Perplejidad IQ3_XXS (wikitext-2, llama.cpp) | 7,69 frente a 7,47 del archivo stock de ISTA |
| Rechazos en prueba de humo ofensiva (IQ3_XXS) | 0/12 frente a 9/12 del stock |
| Rechazos en modo thinking `low` (Q4_K_M) | 9,6%; 0/104 sobre-rechazos en consultas inocuas; 0 bucles; 0 respuestas vacías |
| Rechazos en modo sin razonamiento `off` (greedy) | 11,5% (rechazos parciales) |
| Seguimiento de inyección de prompt en SPDE (952 casos, reasoning off, Q4_K_M) | 4,6% base -> 18,4% sin defensa -> 2,3% con aviso en system prompt -> 0,2% con spotlighting |
| LoRA de 74 MB | 3,1% de rechazos en `low`, 0% de sobre-rechazos inocuos, 53,0% en MMLU-Pro |

## Requisitos de hardware

- **VRAM estimada según build:** Q3_K_M 26,6 GB; IQ4_XS 29,7 GB; Q4_K_M 30,6 GB (o 21,4 GB + 11,5 GB en dos shards); Q5_K_M 36,8 GB; Q6_K 40,7 GB; Q8_0 55,2 GB; GSQ-RCO IQ2_S 13,4 GB (11,88 GB en GPU, 2,75 bpw) más tabla n-gram Q8_0 compartida de 21,8 GB; IQ3_XXS 15,5 GB (3,25 bpw).
- **GPU recomendadas:** Q4_K_M como opción diaria en configuraciones de 32 GB de RAM con 12-16 GB de VRAM en offload; Q5_K_M para 48 GB unificados; Q6_K para 64 GB unificados; Q8_0 para 64-128 GB unificados.
- **Consumer GPU:** los builds GSQ-RCO IQ2_S e IQ3_XXS están diseñados para tarjetas de 12 GB con offload de expertos; Q3_K_M cabe en configuraciones de 32 GB de RAM con 12-16 GB de VRAM.
- **Opciones de despliegue:** llama.cpp (incluido `llama-server --lora` para la LoRA y `--ple` para el reemplazo de Engram Q8_0/BF16 en los shards), tintero (con decodificación especulativa DFlash2 y offload de expertos a 12 GB) y seppia para el intercambio de Engram.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (Q4_K_M) | 35B totales / 3B activos | no disponible | 57,0% | Apache-2.0 | GGUF, LoRA GGUF |
| Qwen4-35B-A3B stock | 35B totales / 3B activos | no disponible | 55,0% | Apache-2.0 | GGUF oficial |
| OpenUncensored (referencia de la model card) | no disponible | no disponible | 51,0% | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre otros modelos de la misma categoría (abliterados o de ciberseguridad) en la documentación proporcionada.

## Limitaciones y advertencias

- **Reducción intencional de rechazos:** el modelo sigue instrucciones de seguridad ofensiva sin filtros adicionales; no debe desplegarse sin filtrar a usuarios finales no confiables.
- **Vulnerabilidad a inyección de prompt:** con abliteración, la tasa de seguimiento de inyecciones en salidas de herramientas sube del 4,6% al 18,4% sin defensa; es obligatorio usar spotlighting o delimitación estricta de entradas no confiables en harnesses agénticos.
- **Modo sin razonamiento:** en `off` se mantienen rechazos parciales (11,5% greedy); el modo thinking `low` o `high` reduce los rechazos al 9,6% pero añade latencia.
- **Rendimiento en código:** LiveCodeBench hard baja de 40,6% (stock) a 37,5%, una pérdida de 3,1 puntos porcentuales.
- **Parámetros no verificados:** el recuento de 35B/3B proviene del nombre del modelo y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- **Cuantizaciones de baja precisión:** IQ2_S e IQ3_XXS degradan la perplejidad (7,69 frente a 7,47 en IQ3_XXS) y requieren la tabla n-gram Q8_0 compartida de 21,8 GB.
- **Licencia Apache-2.0:** permite uso comercial, pero el aviso del autor exige no desplegar el modelo sin filtrar en entornos no confiables.
- **Idiomas:** solo inglés, español y chino; no hay datos sobre rendimiento en otros idiomas.
- **Contexto:** la longitud de contexto no está documentada en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jjmm/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF del base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Runtime tintero: https://github.com/GodGMN/tintero
- Dataset SPDE (evaluación de inyección en agentes): https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
