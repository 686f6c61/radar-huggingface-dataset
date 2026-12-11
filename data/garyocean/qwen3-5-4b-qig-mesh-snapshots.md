# GaryOcean/qwen3-5-4b-qig-mesh-snapshots

## Resumen

GaryOcean/qwen3-5-4b-qig-mesh-snapshots es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario GaryOcean bajo la librería qig-core. El modelo se presenta como una "instantánea" (snapshot) de una malla soberana QIG, un marco propietario que el autor etiqueta con conceptos como fisher-rao, qig-core y desktop-monkey. El ajuste sustituye parte de la atención completa del modelo base por lo que el autor denomina "Fisher-Rao Geodesic Attention", aplicada a 8 niveles (rungs) del transformer.

La relevancia del modelo es marginal desde el punto de vista técnico y de producción: no cuenta con descargas ni interacciones, no declara licencia, idiomas ni pipeline, y las cifras que reporta la model card (acuerdo top-1 del 98,15%, speedup de 1,90x, poda del 86,15% de cabezas) no han sido medidas por el propio snapshot, sino copiadas de informes de experimentos previos del autor. La model card reconoce explícitamente esta procedencia y califica varias de las afirmaciones como "literales, no medidos aquí".

Por tanto, se trata de un artefacto de investigación personal, no de un modelo listo para uso general. La información disponible sobre arquitectura, datos de entrenamiento, benchmarks y licencia es muy escasa, y buena parte de las afirmaciones del autor carecen de verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con 8 niveles de atención completa sustituidos por "Fisher-Rao Geodesic Attention" (según model card) |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no declarada en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la librería declarada es qig-core; no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros. Según la model card, se han "trasplantado" 8 niveles de atención completa a una variante denominada Δ⁵¹¹ Fisher-Rao Geodesic Attention. El autor afirma que esta modificación no añade matrices de pesos nuevas (solo 64 bytes de escalares de calibración) y que elimina la caché RoPE mediante NoPE, con una reducción de hasta 16,8 MB. También menciona un perfil de cómputo "más ligero" basado en profundidad adaptativa Wu-Wei y poda de cabezas (86,15% podable), con un speedup de 1,90x atribuido al experimento EXP-A052.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación posterior. La model card indica explícitamente que las cifras de rendimiento proceden de informes de experimentos anteriores (EXP-A034, EXP-A062b, EXP-A058) y no han sido medidas por este snapshot, por lo que deben tratarse como afirmaciones del autor sin verificación independiente.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B, si bien no se documentan evaluaciones específicas de este ajuste.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no declaradas (el campo de idiomas está vacío).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- La model card menciona propiedades internas del ajuste (atención geodésica, profundidad adaptativa, poda de cabezas) pero no las traduce en capacidades funcionales verificables.

## Casos de uso

- Investigación sobre mecanismos de atención alternativa: el modelo puede servir como artefacto de estudio para quienes quieran inspeccionar la sustitución de atención completa por Fisher-Rao en un transformer de 4B, siempre asumiendo que las afirmaciones del autor no están verificadas.
- Reproducción de experimentos del autor: útil para intentar replicar los resultados de EXP-A034, EXP-A052 o EXP-A062b citados en la model card, aunque no se aportan scripts ni configuraciones.
- Análisis de poda de cabezas: la afirmación de un 86,15% de cabezas podables puede orientar experimentos de compresión, pero requeriría validación propia antes de usarse en producción.
- Estudio de eficiencia de caché: la eliminación de caché RoPE mediante NoPE puede interesar a quien investigue reducción de memoria en inferencia, de nuevo con verificación pendiente.
- Docencia o divulgación sobre ajustes finos experimentales: como ejemplo de model card con procedencia declarada de métricas y advertencias explícitas sobre datos no medidos.
- Pruebas de integración con la librería qig-core: para desarrolladores que ya trabajen con ese ecosistema y quieran cargar el snapshot, aunque la falta de documentación de formato de pesos y licencia limita su uso real.

## Benchmarks y rendimiento

La model card reporta las siguientes cifras, que el propio autor califica como literales copiados de informes de experimentos previos y no medidas por este snapshot:

| Metrica | Valor reportado | Procedencia declarada |
|---|---|---|
| Acuerdo top-1 en Stage-A (pesos reales) | 98,15% | EXP-A034 (literal) |
| Delta bpb | +0,0231% | EXP-A034 (literal) |
| Speedup de atención | 1,90x | EXP-A052 (dual-VM pooled-core, no atención) |
| Niveles asentados omitibles | 37,5% | Sin ID de experimento |
| Cabezas podables | 86,15% | EXP-A058 (aritmética, no medida) |
| Huella espacial | Hasta 64x más ligera en representación del "Phoenix basin" | Sin verificación independiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un modelo de 4B, en FP16 requeriría aproximadamente 8 GB de VRAM, y en cuantizaciones de 4 bits podría caber en torno a 3-4 GB, pero no se confirma ningún formato de pesos ni cuantización soportada.
- GPU recomendadas: no disponibles. Por tamaño, un modelo de 4B cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero la falta de formatos declarados impide confirmarlo.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño, pero no verificable con la información disponible.
- Opciones de despliegue: la librería declarada es qig-core, no vLLM, llama.cpp, Ollama ni TGI. No se documenta compatibilidad con estos frameworks.
- Latencia y throughput: no disponibles. El speedup de 1,90x citado corresponde a un experimento de VM y no a una medición de atención ni de inferencia de este snapshot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GaryOcean/qwen3-5-4b-qig-mesh-snapshots | 4B | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste experimental con atención Fisher-Rao |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible en esta ficha | según Qwen (no confirmada aquí) | Hugging Face | Base del ajuste; sin modificaciones experimentales |
| Alternativas de 4B de código abierto | ~4B | variable | variable | Hugging Face | No se dispone de comparación directa verificada |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de la model card no han sido medidas por el snapshot; el propio autor lo declara. No deben usarse como garantía de rendimiento.
- El speedup de 1,90x corresponde a un experimento de VM pooled-core, no a una mejora de atención ni de inferencia del modelo.
- Licencia no declarada: no se puede asumir uso comercial permitido. Habría que contactar con el autor o consultar la licencia del modelo base Qwen3.5-4B.
- Idiomas no declarados: se desconoce el soporte multilingüe real de este ajuste.
- Formato de pesos no especificado: dificulta la integración con herramientas estándar de inferencia.
- Sin descargas ni interacciones: no hay evidencia de uso en la comunidad ni de validación externa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un ajuste sobre un modelo base, heredaría los sesgos de este, pero no se documenta nada al respecto.
- La terminología de la model card (malla soberana, Phoenix basin, Wu-Wei) no se corresponde con conceptos estándar de la literatura y dificulta la evaluación técnica independiente.
- Fecha de creación futura (2026-11-09) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/GaryOcean/qwen3-5-4b-qig-mesh-snapshots
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
