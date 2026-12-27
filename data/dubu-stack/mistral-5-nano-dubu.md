# dubu-stack/Mistral-5-Nano-DUBU

## Resumen

Mistral-5-Nano-DUBU es una cuantización nativa en formato `.dubu` del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dubu-stack el 19 de diciembre de 2026. El modelo base es un MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, desarrollado por Mistral AI, y esta versión está optimizada para el runtime de inferencia Dubu en dos perfiles de cuantización: 42 GB y 56 GB.

El propósito de esta publicación es ofrecer pesos ya cuantizados y verificados con sumas SHA-256, listos para ejecutarse con el motor Dubu con decodificación en contexto de hasta 32.768 tokens, KV cache en `q8` y modo de razonamiento activado. Es relevante porque permite desplegar un MoE de 95B en GPUs de 48-80 GB sin conversión intermedia a GGUF, manteniendo métricas declaradas por el autor de hasta 71,4 en MMLU-Pro y 100 en MATH-500 en el perfil de 56 GB.

El repo ocupa 100 GB y contiene únicamente los dos perfiles de cuantización con sus manifiestos y checksums. No se dispone de información sobre capacidades multimodales ni sobre entrenamiento adicional más allá de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE, 95B totales / 7A activos) |
| Parametros totales | 95B (según nombre del modelo base: 95B-A7B) |
| Parametros activos | 7B (según nombre del modelo base: A7B) |
| Longitud de contexto | 32.768 tokens (configuración recomendada `--ctx 32768` en Dubu) |
| Tipos de cuantizacion | `.dubu` nativo en perfiles 42gb y 56gb |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | `.dubu` (pesos nativos Dubu, con SHA256SUMS y manifest.json) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un modelo de mezcla de expertos (MoE) de 95B parámetros totales con 7B activos por token, según la nomenclatura del identificador. Esta publicación de dubu-stack no modifica la arquitectura: aplica una cuantización nativa en formato `.dubu` sobre los pesos del checkpoint fijado (commit `8b1fcd46`) del repositorio upstream.

No se ha publicado en la información disponible detalle sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas internas del modelo base. La única información técnica disponible sobre el proceso de esta versión es que los pesos están cuantizados para Dubu, con dos perfiles (42 GB y 56 GB) y sumas SHA-256 verificables para cada uno.

## Capacidades

- Generación de texto en inglés y razonamiento de cadena de pensamiento (`--reasoning` activado en las evaluaciones).
- Razonamiento matemático: 100% en MATH-500 (`math_verify`) y 76% en GSM8K flexible en el perfil 56gb.
- Generación de código: 84% pass@1 en HumanEval+ (perfil 56gb).
- Seguimiento de instrucciones: 92% en IFEval strict (perfil 56gb).
- Evaluación multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo logra 100% en MATH-500 en el perfil 56gb y 96% en el perfil 42gb, lo que lo hace adecuado para resolución de problemas de nivel competición en pipelines de evaluación o como asistente de cálculo.
- Generación de código asistida: con 84% pass@1 en HumanEval+ en 56gb, puede usarse en entornos de autocompletado o revisión de código donde se requiera una tasa alta de código funcional sin ejecutar tests adicionales.
- Seguimiento de instrucciones complejas: el 92% en IFEval strict permite usarlo en aplicaciones que requieren respuestas que cumplan formatos específicos (JSON, listas, longitudes concretas) en agentes de automatización.
- Razonamiento multi-paso con cadena de pensamiento: las métricas de BBH CoT (70,4% en 56gb, 55,6% en 42gb) indican capacidad razonable para tareas de razonamiento simbólico y lógico, útil en evaluación de modelos y prototipos de agentes.
- Despliegue en GPU de 48 GB con el perfil 42gb: permite ejecutar el modelo en una A6000 o RTX 4090 con un perfil cuantizado que sacrifica calidad (60,7 MMLU-Pro) a cambio de caber en memoria de consumidor-profesional.
- Servicio de inferencia con contexto largo (32.768 tokens): el runtime Dubu soporta KV cache `q8` a 32k, lo que permite análisis de documentos largos y conversaciones multi-turno prolongadas en un solo servidor.
- Integración en pipelines internos de evaluación: los checksums SHA-256 y el manifest permiten verificar integridad de pesos en entornos de CI antes de desplegar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), sobre una suite `lm-eval` de 6 tareas, `seed=42`, `temperature=0.0`, `q8` KV cache, reasoning activado, `max_gen_toks=4096` en chat y `512` en HumanEval+. Las muestras son pequeñas (n entre 25 y 28).

| Perfil | MMLU-Pro (n=28) | IFEval strict (n=25) | MATH-500 math_verify (n=25) | GSM8K flex (n=25) | HumanEval+ (n=25) | BBH CoT (n=27) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dubu 42gb | 60,7% | 88,0% | 96,0% | 64,0% | 80,0% | 55,6% |
| Dubu 56gb | 71,4% | 92,0% | 100,0% | 76,0% | 84,0% | 70,4% |

El autor indica que las comparativas adicionales con GGUF de igual tamaño están en progreso y se añadirán cuando se completen. No hay resultados de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 42 GB para el perfil 42gb y 56 GB para el perfil 56gb (tamaño de los pesos; sumar overhead de KV cache `q8` para 32.768 tokens en un MoE de 95B, que no está cuantificado en la información).
- Perfil 42gb: apto para GPUs con 48 GB (A6000, RTX A6000, L40S) o GPUs con más memoria desalojando parcialmente a CPU.
- Perfil 56gb: requiere GPUs de 60-80 GB (A100 80GB, H100 80GB, H200).
- En GPU de consumo (RTX 4090 24GB, RTX 3090 24GB): el perfil 42gb no cabe completo en VRAM; sería necesario offload a CPU o sharding entre dos GPUs de 24 GB, lo cual no está documentado por el autor.
- Motor de despliegue: exclusivamente el runtime `dubu` (`dubu pull`, `dubu serve`), no compatible directamente con vLLM, llama.cpp, TGI u Ollama, dado que usa pesos en formato `.dubu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Benchmark destacado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Mistral-5-Nano-DUBU (esta ficha) | 95B / 7B (según base) | 32.768 | 100% MATH-500 (56gb) | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Dubu |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | no disponible en la información | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros GGUF de igual tamaño | no disponible | no disponible | "in progress" según el autor | no disponible | no disponible |

No se han encontrado en la información proporcionada datos de modelos comparables de terceros (tamaño, contexto, rendimiento o licencia de alternativas) más allá del propio modelo base.

## Limitaciones y advertencias

- Las métricas de benchmarks provienen de muestras muy pequeñas (n=25 a n=28) y no están verificadas (`verified: false`); son orientativas y no deben tomarse como representativas de un benchmark completo.
- El contexto efectivo recomendado en la configuración será de 32.768 tokens; no se ha publicado soporte para contextos mayores.
- La licencia es `mistral-5-ecosystem-open-weight-license`, con cláusulas en secciones 2 y 3 sobre uso comercial y evaluación; es obligatorio revisar el texto completo antes de usar o redistribuir.
- Los pesos usan un formato propietario (`.dubu`) y requieren el runtime Dubu; la portabilidad a otros motores es nula sin conversión adicional.
- El autor indica que las comparativas con GGUF están en progreso, por lo que no hay una referencia de degradación por cuantización frente a otros formatos.
- No se dispone de información sobre idiomas soportados, sesgos, tasas de alucinación ni sobre alineación (RLHF/DPO) del modelo base.
- El programa de licencia tiene restricciones potenciales de uso comercial que deben comprobarse explícitamente antes de llevar a producción.
- El perfil 42gb degrada notablemente MMLU-Pro (60,7% frente a 71,4%) y BBH CoT (55,6% frente a 70,4%), por lo que su uso tiene coste de calidad importante frente al perfil 56gb.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/Mistral-5-Nano-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint fijado del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia Mistral 5 Ecosystem Open-Weight: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07/LICENSE.md
