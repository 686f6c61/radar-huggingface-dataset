# a-rk-0n/arkon

## Resumen

Arkon (`Ark-On` / `a-rk-on`, versión v1.0.7) es un proyecto de ingeniería de inferencia local desarrollado por el autor `a-rk-0n` que combina un motor recurrente propio escrito en Rust y C11 con aritmética de punto fijo Q14.18 (sin operaciones en coma flotante en x86_64 y ARM64) y una distribución en formato GGUF de un modelo de la familia RWKV-7. El repositorio de Hugging Face contiene pesos cuantizados derivados de `BlinkDL/rwkv7-g1`, con 7.200.194.560 parámetros totales (aproximadamente 7,2 B) y un tamaño de repositorio de 14,2 GB.

El problema que aborda es el consumo de memoria de la caché KV en modelos transformer: al tratarse de una arquitectura recurrente RWKV-7, el estado es de tamaño fijo (el autor declara 0 B/token de caché KV), lo que permite contextos largos con huella de memoria constante. El proyecto se acompaña de un conjunto de herramientas de análisis denominado OMRI (Open LLM MRI), un escáner de capas y de caché KV, y de varios preprints autodepositados en CERN Zenodo.

Es relevante para desarrolladores interesados en despliegues locales de bajo consumo de VRAM, inferencia en CPU con aritmética entera determinista, y en arquitecturas recurrentes alternativas a la atención cuadrática. La licencia es Apache-2.0 y el modelo soporta 17 idiomas según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente RWKV-7 (base `BlinkDL/rwkv7-g1`), con motor de inferencia propio `arkond` en Rust + C11 con aritmética de punto fijo Q14.18 |
| Parametros totales | 7.200.194.560 (aproximadamente 7,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor menciona estado recurrente de tamaño fijo y 0 B/token de caché KV, sin cifra explícita de ventana) |
| Tipos de cuantizacion | GGUF; el autor menciona cuantización de punto fijo Q14.18, `2.0 bpw RHT+Trellis`, `nf4_fp16` y `ARKEMB01 0-RAM pread` en el material de OMRI |
| Idiomas soportados | 17: en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; el repositorio también aloja artefactos del ecosistema Arkon/OMRI) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RWKV-7, un modelo recurrente con estado de tamaño fijo que sustituye la atención por mecanismos de actualización de estado (WKV). El repositorio no entrena el modelo desde cero: cuantiza y empaqueta el modelo base `BlinkDL/rwkv7-g1` (7,2 B parámetros) y lo acompaña de un runtime propio, `arkond`, implementado en Rust y C11 con aritmética de punto fijo Q14.18 y verificado con `objdump` para ausencia de operaciones en coma flotante en x86_64 y ARM64. El autor menciona además un motor en Mojo 1.2 (SIMT/SIMD) y un backend JAX Mosaic Pallas para TPU con VMEM/MXU, descritos en el preprint "Arkon Tri-Engine Architecture".

El material del autor describe innovaciones como la memoria jerárquica reversible L0–L3 ("washable memory") con un un-reader sobre WKV-7, `ROSA-256` para decodificación especulativa, shards `ARKMEM02` con crypto-shredding, un "epistemic gate" en Q14.18, streaming por capas de un modelo de 7,2 B en 2,00 GiB de VRAM y una adaptación "1-Pass Null-Space Woodbury" de 3,50 GiB. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base; esos detalles corresponden al autor original de RWKV-7 y no se detallan aquí.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base RWKV-7, sin métricas propias publicadas en la ficha.
- Multilingüe: 17 idiomas declarados en los metadatos (en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he).
- Estado recurrente de tamaño fijo: el autor declara 0 B/token de caché KV, lo que habilita contextos largos con memoria constante.
- Inferencia determinista en punto fijo Q14.18 sin coma flotante en x86_64 y ARM64 mediante `arkond`.
- Herramientas de análisis asociadas (OMRI): escáner de capas y de caché KV, atlas HTML/SVG, auditoría DPLR de RWKV-7, verificación de recetas de cuantización.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en CPU con memoria acotada: el motor `arkond` en punto fijo Q14.18 permite ejecutar el modelo de 7,2 B sin GPU y con huella de memoria fija, adecuado para entornos con RAM limitada o requisitos de determinismo numérico.
- Procesamiento de documentos largos en streaming: el estado recurrente de tamaño constante evita el crecimiento de la caché KV, lo que resulta útil para resumir o analizar flujos de texto extensos en un servidor sin GPU.
- Despliegue en GPU de gama media: el autor documenta streaming por capas de 7,2 B en 2,00 GiB de VRAM y una adaptación de 3,50 GiB, lo que permite servir el modelo en tarjetas con 4–8 GB.
- Análisis de modelos con OMRI: investigadores pueden usar el escáner de capas y de caché KV para estudiar el comportamiento interno de modelos RWKV y transformer, con los preprints y el atlas HTML/SVG como referencia reproducible.
- Aplicaciones multilingües en 17 idiomas: atención al cliente o generación de contenido en inglés, ruso, chino, alemán, francés, español, japonés, árabe, hindi, entre otros, aprovechando la cobertura declarada.
- Experimentación con cuantización de bajo bit: los artefactos `2.0 bpw RHT+Trellis`, `nf4_fp16` y `ARKEMB01 0-RAM pread` sirven para estudiar el impacto de cuantizaciones agresivas en calidad y memoria.
- Auditoría de reproducibilidad: los binarios CI y los informes de verificación (por ejemplo, `omri_v1_0_6_t4_verification_report.json` en Tesla T4) permiten validar pipelines de inferencia en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del modelo no incluye métricas de MMLU, HumanEval, GSM8K ni similares. El autor sí reporta resultados de verificación de su propia infraestructura (5/5 gates binarios CI en 4 modelos KV y 100,0 % de auditoría DPLR de RWKV-7 en Tesla T4), pero no son benchmarks de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor documenta streaming por capas de 7,2 B en 2,00 GiB de VRAM y una adaptación "1-Pass Null-Space Woodbury" de 3,50 GiB; para cuantizaciones GGUF de 4 bits se puede estimar en torno a 4–5 GB, aunque no se da una cifra oficial.
- GPU recomendadas: no se especifican; el autor menciona verificación en Tesla T4.
- Cabe en GPU de consumo: sí, según las cifras de streaming del autor (2,00 GiB y 3,50 GiB), lo que permitiría tarjetas de 4 GB o más.
- Opciones de despliegue: `arkond` (Rust + C11, punto fijo Q14.18), backend Mojo 1.2, backend JAX Mosaic Pallas para TPU, y formatos GGUF compatibles con el ecosistema llama.cpp/Ollama (no confirmado explícitamente en la ficha). El repositorio es `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (a-rk-0n/arkon) | 7,2 B | No disponible (estado recurrente fijo) | RWKV-7 recurrente, motor Q14.18 propio | Apache-2.0 | Hugging Face, GGUF |
| BlinkDL/rwkv7-g1 (modelo base) | 7,2 B (mismo base) | No disponible | RWKV-7 recurrente | Apache-2.0 (según metadatos del base) | Hugging Face |
| Llama 3.1 8B | 8 B | 128 K | Transformer denso | Llama 3.1 Community License | Hugging Face, amplio ecosistema |
| Mistral 7B v0.3 | 7,2 B | 32 K | Transformer denso | Apache-2.0 | Hugging Face, amplio ecosistema |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de rendimiento publicados para Arkon que permitan comparar calidad. Frente a transformers densos de tamaño similar, la ventaja declarada de Arkon es la memoria constante por token y la inferencia en punto fijo; la desventaja es un ecosistema de herramientas y comunidad mucho menor, y la ausencia de benchmarks públicos.

## Limitaciones y advertencias

- Ausencia de benchmarks públicos de calidad: no hay métricas de MMLU, HumanEval, GSM8K ni evaluaciones humanas en la información disponible.
- Los preprints asociados son autodepositados en CERN Zenodo y, según el propio autor, no han pasado revisión por pares académica; la auditoría se realizó con un consilium automatizado de 11 modelos.
- La model card está redactada principalmente en ruso e inglés y contiene afirmaciones de marketing y filosóficas ("no cuenta cuentos sobre AI, SI o AGI") que no constituyen evidencia técnica.
- Riesgo de alucinación: no evaluado en la ficha; los modelos RWKV-7 de 7,2 B tienen limitaciones conocidas de razonamiento y factualidad, pero no hay datos específicos para este empaquetado.
- Longitud de contexto no especificada: aunque el estado recurrente es de tamaño fijo, no se indica la ventana efectiva soportada ni la degradación con contextos muy largos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `BlinkDL/rwkv7-g1` debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- El ecosistema de herramientas (arkond, OMRI) es propio y poco extendido; la integración con frameworks estándar (vLLM, TGI) no está documentada.
- Los idiomas declarados (17) provienen de metadatos; no hay evaluación por idioma publicada.
- El repositorio tiene 0 likes y 3809 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Sitio web del proyecto: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- Sección OMRI: https://a-rk-on.github.io/#omri
- Repositorio GitHub: https://github.com/a-rk-on/arkon
- CI: https://github.com/a-rk-on/arkon/actions/workflows/ci.yml
- crates.io (`arkond`): https://crates.io/crates/arkond
- PyPI (`arkond`): https://pypi.org/project/arkond/
- DOI concepto Arkon: https://doi.org/10.5281/zenodo.25245857
- DOI versión v1.0.7: https://doi.org/10.5281/zenodo.25380558
- DOI concepto OMRI: https://doi.org/10.5281/zenodo.25320884
- DOI versión OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint OMRI (capas): https://doi.org/10.5281/zenodo.25321036
- Preprint OMRI-KV: https://doi.org/10.5281/zenodo.25321394
- Preprint Tri-Engine Architecture: https://doi.org/10.5281/zenodo.25367892
- Preprint Memory Ark & Epistemic Gate: https://doi.org/10.5281/zenodo.25373011
- Preprint Sub-2GiB Streaming & Zero-RAM Quantization: https://doi.org/10.5281/zenodo.25380821
- arXiv referenciado en tags: https://arxiv.org/abs/2503.14456
