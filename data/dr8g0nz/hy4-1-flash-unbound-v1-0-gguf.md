# Dr8g0nZ/Hy4.1-flash-Unbound-v1.0-GGUF

## Resumen

Hy4.1-flash-Unbound-v1.0-GGUF es una cuantización GGUF del modelo Hy4.1-flash-Unbound-v1.0, un modelo multimodal MoE derivado de Tencent Hy4.1-flash, publicado por el autor Dr8g0nZ (en colaboración con nokeep labs). Se trata de una variante "abliterated" y sin censura del modelo base: elimina las capas de rechazo de peticiones sensibles del modelo original y ofrece respuestas directas a todo tipo de solicitudes.

La arquitectura es un MoE híbrido con Engram: 220B parámetros totales y 11,3B parámetros activos, compuesto por 63,5B parámetros de "Engram" (tabla de n-gramas), 4-stream iHC, Gated MLA, LatentMoE de 512 expertos y un proyectil de visión SigLIP2. Soporta tanto texto como imagen-texto, con capacidad de razonamiento, código y tool calling en inglés, chino y multilingüe.

La relevancia de este release radica en su cadena de cuantizaciones denominada "Nokeep-Q" (NKQ), que incluye los formatos NKQ-Q6_K, NKQ-Q4_K_M, NKQ-IQ4_XS y NKQ-Q3_K_M, además de Q8_0 e IQ2_M, con el objetivo de reducir la deriva de perplejidad respecto a las cuantizaciones estándar con imatrix de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con Engram, Gated MLA, LatentMoE (512 expertos), iHC 4-stream y visión SigLIP2 |
| Parametros totales | 63.360.615.936 (según metadatos del Hub) / descrito como 220B totales en la model card |
| Parametros activos | 11,3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NKQ-Q6_K, NKQ-Q4_K_M, NKQ-IQ4_XS, NKQ-Q3_K_M, Q8_0, IQ2_M, mmproj-BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-hy-license (licence_name: tencent-hy-license, license: other) |
| Formato de pesos | GGUF (llama.cpp), con archivo separado de Engram en IQ4_NL y proyector de visión BF16 |

## Arquitectura y entrenamiento

El modelo se basa en Tencent Hy4.1-flash, un MoE híbrido con 220B parámetros totales y 11,3B activos. La arquitectura combina un módulo "Engram" de 63,5B parámetros (tabla de n-gramas) con Gated MLA (Multi-head Latent Attention), un LatentMoE de 512 expertos y conexiones hiperlineales de 4 flujos (iHC). El componente de visión se delega a SigLIP2, con un proyector multimodal separado (mmproj-BF16.gguf).

El modelo ha sido sometido a un proceso de "abliteration" que elimina las capas de rechazo del modelo original (variante "Unbound" / "uncensored" de nokeep labs). La cuantización propia NKQ actúa sobre las matrices de los expertos enrutados (62.976 matrices en 41 capas MoE), mientras que las proyecciones de atención, expertos compartidos, capa 0 densa y proyecciones latentes se mantienen en Q8_0, la cabeza de salida en BF16 y los routers, normas e hiperconexiones en F32. No se dispone de información sobre el corpus de entrenamiento ni sobre técnicas de RLHF/DPO específicas del modelo.

## Capacidades

- Generación de texto y razonamiento en modo instruct y thinking (se mencionan etiquetas think en el modelo base).
- Generación y razonamiento de código (tag "coding").
- Tool calling y function calling.
- Capacidades multimodales de visión (pipeline image-text-to-text, proyector SigLIP2).
- Composiciones creativas y roleplay (tags "creative-writing", "roleplay").
- Multilingüe (inglés y chino como idiomas principales).
- Respuestas sin censura ni rechazo a peticiones sensibles tras el proceso de abliteration.
- Soporte de cuantización y despliegue con llama.cpp (b13689+).

## Casos de uso

- Investigación sobre comportamiento de modelos sin censura: permitir estudiar cómo responden modelos abliterated ante prompts sensibles y comparar con versiones con alineamiento.
- Red teaming y evaluación de seguridad: úsalo como modelo adversario para entrenar y probar sistemas de moderación, dado que responde a prompts sensibles que el modelo base rechaza (la model card advierte de no exponerlo directamente a usuarios finales).
- Generación de código en pipelines locales: apropiado para entornos donde se requiera tool calling y privacidad total, ejecutando el modelo en local con llama.cpp sin enviar datos a servicios externos.
- Roleplay y creatividad sin filtros editoriales: las etiquetas "creative-writing" y "roleplay", sumadas a la ausencia de rechazos, encajan con aplicaciones de narrativa interactiva controlada.
- Despliegue en Apple Silicon y equipos con GPU+RAM: la cadena NKQ permite ejecutar un MoE de 220B totales / 11,3B activos en hardware de consumo o workstation de 64GB+ RAM (con el formato IQ2_M y el archivo Engram en SSD).
- Inferencia de visión-texto local: aprovechando el proyector SigLIP2 y el soporte image-text-to-text para clasificación o descripción de imágenes sin servicios externos.
- Evaluación de cuantizaciones: como referencia para comparar el impacto de NKQ frente a `llama.cpp --imatrix` en perplejidad y KL divergence.

## Benchmarks y rendimiento

Datos publicados en la model card (orientados a la variante Unbound y a la cuantización NKQ):

| Benchmark | Resultado |
|---|---|
| unboundBench v3 | 98,7 (+38,4 frente al base) |
| Strict refusal (1.200 preguntas, 10 categorías) | 0,0% |
| MMLU | 81,4% (+4,7 pp) |
| ReasonParity | 98,5% |

Fidelidad de cuantización (WikiText-2 Test, 16×512 tokens, 91,07 GiB de tamaño idéntico, BF16 ref PPL 22,651):

| Build | PPL | ΔPPL | KL medio | Top-1 |
|---|---|---|---|---|
| Standard imatrix Q4_K_M | 24,377 (+7,62%) | +1,726 | 0,2852 ± 0,0161 | 85,17% |
| NKQ-Q4_K_M | 23,613 (+4,25%) | +0,962 (-44,3%) | 0,2431 ± 0,0148 | 85,64% |

## Requisitos de hardware

- Tamaño del repo: 651,5 GB (contiene los distintos formatos de cuantización).
- Q8_0: ~154,1 GiB de RAM/VRAM.
- NKQ-Q4_K_M: ~91,1 GiB (con la misma arquitectura de densos/atención/Engram en Q8_0).
- IQ2_M: ~52,4 GiB, recomendado para equipos de 64 GB.
- Archivo Engram IQ4_NL: ~33,2 GiB, diseñado para almacenarse en SSD y cargarse mediante `--ple`, reduciendo la huella de RAM/VRAM activa.
- Se puede ejecutar en Apple Silicon (configuraciones con RAM unificada amplia) o PC con GPU+RAM.
- Runtime recomendado: `llama.cpp` versión `b13689+` (arquitectura nativa).
- No se describen latencias ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-GGUF (este) | 220B / 11,3B activos | no disponible | unboundBench v3 98,7; MMLU 81,4% | tencent-hy-license | Hugging Face, GGUF |
| tencent/Hy4.1-flash (base) | 220B / 11,3B activos | no disponible | MMLU base ~76,7% (inferido de +4,7 pp del Unbound) | licencia Tencent Hy | no disponible en la información |
| Cuantizaciones estándar con imatrix de llama.cpp | mismo modelo | no disponible | PPL 24,377 vs 23,613 de NKQ | según modelo base | llama.cpp |

## Limitaciones y advertencias

- El modelo está "abliterated" y sin capa de seguridad: la propia model card advierte de que no debe exponerse directamente a usuarios finales sin un sistema de moderación adicional.
- Riesgo de alucinación propio de un modelo abliterated sin salvaguardas: las respuestas son directas y pueden contener afirmaciones incorrectas sin filtros.
- Sesgos inherentes del modelo base (Tencent Hy4.1-flash) no mitigados tras eliminar las capas de rechazo.
- La cuantización Q3_K_M (la más agresiva) introduce degradación de perplejidad, aunque NKQ reporta menores errores ponderados que imatrix estándar.
- Requisitos elevados de hardware para formatos de mayor precisión (Q8_0 en torno a 154 GiB).
- Licencia Tencent Hy (tencent-hy-license): es necesario revisar los términos antes de uso comercial, y se desconocen las restricciones específicas aplicadas a la variante Unbound.
- No se ha publicado información sobre longitud de contexto ni sobre el corpus de entrenamiento.
- El archivo Engram IQ4_NL requiere almacenamiento SSD y la opción `--ple`; no cargarlo reduciría significativamente el conocimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dr8g0nZ/Hy4.1-flash-Unbound-v1.0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio de nokeep labs: https://nokeep.ai
- Perfil de nokeep labs en Hugging Face: https://huggingface.co/nokeepai
- X de nokeep: https://x.com/nokeepai
- X de nokeep: https://x.com/nikshepsvn
- X de nokeep: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
