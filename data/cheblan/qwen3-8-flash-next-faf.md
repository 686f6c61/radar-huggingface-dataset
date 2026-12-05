# Cheblan/Qwen3.8-Flash-Next-faf

## Resumen

Qwen3.8-Flash-Next-faf es una cuantización precompilada del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario Cheblan bajo el formato binario `.faf` propietario del motor de inferencia fastasfuck. El modelo base es un transformer híbrido de tipo Mixture-of-Experts con 125.000 millones de parámetros totales y aproximadamente 6.000 millones activos por token, diseñado para despliegue en memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533). Esta release concreta sustituye la cuantización RTN original por GPTQ calibrado con ActOrder en FP64 sobre un corpus de 61.440 tokens.

La relevancia de esta ficha radica en que documenta una técnica de cuantización poco habitual: GPTQ de rango completo con acumulación de Hessianas en FP64, shrinkage empírico bayesiano por experto y presupuesto de precisión mixto (Q4/Q6/Q8) que preserva los kernels WMMA F16 de RDNA 3.5. El autor reporta una reducción del 29,6% en divergencia KL frente a BF16 sin penalización de velocidad ni aumento de tamaño (65,51 GiB).

El modelo es multimodal (image-text-to-text), soporta decodificación especulativa mediante capas MTP y está orientado a cargas de trabajo de código, matemáticas y agentes con tool calling. La licencia es la Qwen Community License 1.0, con las restricciones comerciales que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (36 GDN + 12 QSA), 512 expertos enrutados top-10 + 1 experto compartido, capa MTP (`mtp.layers.0`) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (~6B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: q4g128 (exp_gu, exp_down, gdn_in), q6g64 (gdn_out, attn_qkv, attn_o, sh_gu, sh_down, ple_kv), q8g64 (hc_down, hc_up, lm_head), q4g64 (mtp_fc), bf16 (embeddings) |
| Idiomas soportados | no disponible (el corpus de calibración incluye trazas en ruso e inglés, pero no se declara cobertura oficial) |
| Licencia | Qwen Community License 1.0 (`license: other`) |
| Formato de pesos | `.faf` (formato binario propietario del motor fastasfuck); repo de 193,4 GB, `weights.faf` de 70.337.409.024 B (65,51 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida de 48 capas que combina 36 capas GDN (probablemente Gated Delta Net u operador de atención lineal similar) con 12 capas QSA (atención con compuerta o mecanismo cuadrático selectivo). La capa MoE contiene 512 expertos enrutados con top-10 más un experto compartido, lo que da el ratio de activación de ~6B sobre 125B. Incluye además una capa de Multi-Token Prediction (`mtp.layers.0`) que habilita decodificación especulativa nativa.

El proceso de cuantización documentado por el autor es el elemento técnico central de esta release. Se calibró con un corpus disjunto de 61.440 tokens (40 secuencias de 1.536) compuesto por issues de ingeniería de software, código multilingüe, documentación de sistemas y trazas matemáticas/herramientas en ruso, verificado sin solapamiento de 50 caracteres con los conjuntos de evaluación. Las Hessianas se acumularon y resolvieron estrictamente en `float64` porque los canales atípicos alcanzan RMS ~266 y la acumulación en FP32 degradaba el condicionamiento de Cholesky. Para `exp_gu` se usó una Hessiana compartida a nivel de capa (rango completo, 61.440 ≫ 2.560), y para `exp_down` un shrinkage empírico bayesiano normalizado que combina la covarianza por experto con la media de capa (tau = 384). El autor descartó AWQ/Imatrix (empeoraba KLD entre +7,1% y +31,6%), Coordinate Descent con refit BF16 y GPTAQ asimétrico por sobreajuste en la evaluación held-out.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (etiquetas think).
- Generación de código en múltiples lenguajes, con calibración específica sobre issues de software (SWE-bench) y parches.
- Matemáticas y trazas de razonamiento simbólico, incluyendo trazas en ruso.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Tool calling / function calling, con trazas de herramientas incluidas en el corpus de calibración.
- Decodificación especulativa mediante capa MTP para acelerar la generación.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües: no confirmadas oficialmente; el corpus sugiere inglés y ruso.

## Casos de uso

- **Atención al cliente automatizada con contexto largo**: el modelo puede mantener conversaciones multi-turno y adjuntar capturas o documentos como imagen, gracias a su pipeline image-text-to-text y a los ~6B parámetros activos que reducen el coste por token frente a un denso de 125B.
- **Generación de código en producción**: la calibración sobre SWE-bench e issues reales y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generar parches, revisar diffs y ejecutar herramientas de test.
- **Agentes autónomos de resolución de incidencias**: la capa MTP y la decodificación especulativa aceleran bucles de razonamiento multi-paso donde el modelo debe planificar, invocar herramientas y validar resultados.
- **Asistente de documentación técnica**: con contexto suficiente para manuales de sistemas, puede responder preguntas sobre APIs y guías internas, citando fragmentos y generando ejemplos de uso.
- **Razonamiento matemático y verificación simbólica**: útil en entornos educativos o de investigación donde se requiere resolver problemas paso a paso con trazas verificables.
- **Despliegue en estación de trabajo AMD Strix Halo**: el formato `.faf` y el presupuesto de cuantización están optimizados para un único equipo con 128 GB de memoria unificada, lo que permite ejecutar un modelo de 125B en local sin clúster de GPUs.
- **Análisis multimodal de capturas y diagramas**: extracción de información de imágenes técnicas combinada con razonamiento textual para tareas de soporte o auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas internas de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL held-out vs BF16 (RTN previo) | 0,030376 |
| Divergencia KL held-out vs BF16 (GPTQ calibrado) | 0,021393 |
| Reduccion de KLD | -29,6% |
| Tamano de `weights.faf` | 70.337.409.024 B (65,51 GiB) |
| MSE de salida `gdn_in` (q4g128, 36 capas GDN) | 0,5040× de RTN (-49,6%) |
| MSE de salida `exp_gu` / `exp_down` | -48,7% / -41,5% frente a RTN |
| Penalizacion de velocidad decode/prefill | 0% (kernels idénticos) |

## Requisitos de hardware

- **Memoria**: el peso cuantizado ocupa 65,51 GiB; con caché KV y overhead del motor se recomienda un mínimo de ~80-96 GB de memoria unificada o VRAM.
- **Plataforma objetivo**: AMD Strix Halo (gfx1151, RDNA 3.5, Ryzen AI Max+ 395) con 128 GB de LPDDR5X-8533. El formato `.faf` y los kernels `linear_q4.hip` / `linear_wmma.hip` están escritos para esta arquitectura.
- **GPU compatibles**: no se documenta soporte para A100, H100 ni RTX 4090; el motor fastasfuck y el formato binario son específicos de AMD gfx1151. No cabe en GPUs de consumo con 24 GB.
- **Despliegue**: motor fastasfuck (`fastasfuck_server`), con aislamiento de caché de prompt mediante `prebuilt_fingerprint`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor afirma que la cuantización calibrada no introduce penalización de velocidad frente a RTN, pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-faf (esta ficha) | 125B | ~6B | no disponible | Qwen Community 1.0 | `.faf` (GPTQ mixto) | AMD Strix Halo |
| Qwen3.8-Flash-Next (base) | 125B | ~6B | no disponible | Qwen Community 1.0 | safetensors BF16 | GPU NVIDIA/AMD genérica |
| Alternativas de ~100B+ MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con modelos de la misma categoría. La comparación relevante es frente al modelo base sin cuantizar, donde el autor reporta una KLD de 0,0214 y paridad de tamaño con la versión RTN.

## Limitaciones y advertencias

- **Licencia restrictiva**: Qwen Community License 1.0 impone condiciones para uso comercial (umbrales de usuarios activos y obligaciones de atribución); conviene revisar el texto antes de desplegar en producción.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad ni de tasa de alucinación; el modelo base es de tipo generativo y debe validarse en dominios críticos.
- **Cuantización irreversible**: la pérdida de precisión frente a BF16 es medible (KLD 0,0214) y puede afectar a tareas sensibles a la precisión numérica, como cálculo científico o razonamiento matemático fino.
- **Sesgos**: no se documenta ninguna evaluación de sesgos; el corpus de calibración incluye mayoritariamente contenido técnico en inglés y ruso, lo que puede desequilibrar el comportamiento en otros idiomas.
- **Idiomas**: no se declara cobertura oficial; el soporte multilingüe más allá de inglés y ruso es incierto.
- **Portabilidad limitada**: el formato `.faf` y el motor fastasfuck no son estándar; migrar a otro stack requeriría reconvertir los pesos, y no se ofrece script de exportación a safetensors o GGUF.
- **Madurez del ecosistema**: el motor fastasfuck es un proyecto personal con pocas descargas (118) y un solo like; el soporte comunitario es mínimo.
- **Contexto**: la longitud de contexto no se especifica, lo que impide planificar cargas con ventanas largas sin pruebas previas.
- **Hardware único**: sin soporte documentado para NVIDIA, el modelo queda restringido a una plataforma concreta de AMD.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor fastasfuck: https://github.com/Cheblan/fastasfuck
- Colección de cuantizaciones fastasfuck: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
- Documentación de pesos y ablaciones: `docs/WEIGHTS.md` (en el repositorio de GitHub)
- Scripts de cuantización: `tools/quantize_qwen_gptq.py` (en el repositorio de GitHub)
