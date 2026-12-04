# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) derivado quirúrgicamente de `thinkingmachines/Inkling-2-Mini`, un modelo MoE de 26B parámetros totales con aproximadamente 3B activos (de ahí el sufijo A3B). Lo publica el investigador independiente Andrey Isachenko (mr-andrey-isachenko) dentro de su línea Tenet, que aplica técnicas de cirugía de subespacios sobre pesos de modelos existentes para eliminar sesgos de alineación (variante "abliterated"/"unslop") preservando el razonamiento y los formatos estructurados.

El artefacto no es un modelo entrenado desde cero, sino un paquete de kernels y manifiesto (`model.json` con hashes SHA-256) destinado a ejecutarse con `hrx-loom` sobre sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada. El modelo subyacente es un MoE con bucle (looped MoE, K=3) y decodificación especulativa mediante un drafter MTP acoplado, sincronizado en la cirugía Tenet v3 (etapas H21 y H22).

Su relevancia es doble: por un lado, demuestra un flujo de trabajo de cirugía de pesos sobre un MoE con verificación de paridad binaria de layouts GGUF (0 diferencias de forma y `ggml_type` frente al paquete de referencia de loom-fun); por otro, ofrece un camino de despliegue específico para hardware AMD de memoria unificada, un nicho poco cubierto frente al ecosistema CUDA. La licencia es MIT y el repo declara idiomas inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE, K=3), transformer con drafter MTP para decodificación especulativa |
| Parametros totales | 26B (según nombre del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el paquete deriva de un GGUF cuantizado); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernels) + manifiesto `model.json`; derivado de GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), 128 GB memoria unificada |
| Runtime | `hrx-loom==0.3.0` (`loom-fetch`, `loom-serve`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) que, según la model card, emplea una estructura de bucle con K=3 iteraciones y un drafter de decodificación especulativa basado en MTP (multi-token prediction). La cirugía Tenet v3 congela 144 claves de loop/router con deriva 0.0 y sincroniza el drafter MTP (etapa H22) para preservar la integridad de la decodificación especulativa tras la modificación de pesos.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cirugía aplicada (H21 "Strata Tier-Aware MoE Lancet" y H22 "Coupled MTP/Looped Drafter Sync") es una técnica de modificación post-entrenamiento que proyecta subespacios ortogonales a anclas para eliminar comportamientos de alineación, con verificación de paridad binaria del layout GGUF (formas y `ggml_type`) frente al paquete de referencia `loom-fun/unsloth-Inkling-2-Mini-loom`, con 0 diferencias reportadas. El autor declara calibración sobre 3.566 prompts de vLLM OpenEvals.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y ruso.
- Preservación declarada de razonamiento y salidas JSON tras la cirugía (el autor afirma que la cirugía mantiene "reasoning/JSON intact").
- Decodificación especulativa integrada mediante drafter MTP acoplado, orientada a reducir latencia en el hardware objetivo.
- Soporte de modo "thinking" mediante etiquetas think (el CLI se describe como seguro para dichas etiquetas).
- Variante "abliterated"/"unslop": se eliminan rechazos y sesgos de alineación conversacional.
- Ejecución en memoria unificada AMD mediante kernels `.loom` y servidor `loom-serve`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre 128 GB de memoria unificada, lo que permite servir un MoE de 26B sin GPU discreta.
- Investigación sobre cirugía de pesos: sirve como referencia reproducible para estudiar cómo afecta la eliminación de alineación a un MoE con bucle y drafter especulativo, comparando con el paquete de referencia de loom-fun.
- Evaluación de decodificación especulativa en AMD: el drafter MTP sincronizado permite medir aceleración de inferencia en `gfx1151` frente a decodificación autoregresiva estándar.
- Generación de código y JSON estructurado: el autor declara preservación de salidas JSON, útil para pipelines que requieran respuestas parseables sin rechazos del modelo.
- Procesamiento multilingüe en/zh/ru: adecuado para tareas de traducción o análisis de contenido en esos tres idiomas, aunque sin datos de calidad publicados.
- Experimentación con cuantización de bajo bit: el ecosistema Tenet incluye recetas `cka_quant_recipe.json` para exportaciones seguras a baja precisión, útil para estudiar degradación de MoE cuantizados.
- Reproducción de investigación en hardware de consumo: el CLI `tenet-lab` permite repetir la cirugía en una Colab T4 de 16 GB, lo que facilita validar resultados sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona calibración sobre 3.566 prompts de vLLM OpenEvals, pero no reporta cifras concretas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM/memoria: el paquete está diseñado para 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 (Strix Halo). No se especifica el consumo real por cuantización.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (`gfx1151`) como objetivo principal; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo base puede procesarse en una T4 de 16 GB solo para la cirugía/exportación de LoRA en 4 bits (según el CLI), no para inferencia completa del modelo de 26B.
- Despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve`; el ecosistema Tenet también exporta LoRA GGUF para llama.cpp. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para el paquete `.loom` en sí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B totales / ~3B activos | no disponible | MIT | Paquete `.loom` para Strix Halo |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / ~3B activos (según nombre) | no disponible | no disponible | Hugging Face |
| loom-fun/unsloth-Inkling-2-Mini-loom | mismo base | no disponible | MIT (kernels) | Paquete `.loom` de referencia |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo "abliterated"/"unslop": se han eliminado deliberadamente los mecanismos de rechazo y alineación, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual tras la cirugía.
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con ventanas largas.
- Dependencia de hardware muy específica (AMD Strix Halo, `gfx1151`) y de la versión exacta `hrx-loom==0.3.0`; el paquete no es portable a CUDA sin trabajo adicional.
- Repo con 0.0 GB y 10 descargas en el momento de la consulta: ecosistema pequeño y poca validación comunitaria independiente.
- La licencia MIT se aplica al paquete y a los kernels adaptados, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El autor es un laboratorio unipersonal; las afirmaciones de preservación de razonamiento y paridad binaria no han sido replicadas por terceros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete de referencia de kernels: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Modelo quirúrgico Tenet: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GGUF abliterated: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- AMD Loom: https://loom-fun.dev
- Repositorio Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
