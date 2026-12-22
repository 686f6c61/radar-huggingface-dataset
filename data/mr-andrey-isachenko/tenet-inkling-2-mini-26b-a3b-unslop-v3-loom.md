# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`hrx-loom`) publicado por el usuario mr-andrey-isachenko sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo entrenado desde cero, sino una cirugía de pesos ("Unslop v3") combinada con un empaquetado nativo de kernels `.loom` y un manifiesto `model.json` con hashes SHA-256, pensado para ejecutarse en sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El modelo subyacente es un MoE de 26B de parámetros totales con aproximadamente 3B activos (A3B), con arquitectura de bloques repetidos (looped MoE, K=3) y decodificación especulativa mediante MTP (multi-token prediction). La propuesta del autor es ofrecer una alternativa "limpia" (unslop) al checkpoint original, con paridad binaria de layout verificada frente a `loom-fun/unsloth-Inkling-2-Mini-loom` (0 diferencias en formas de tensor y `ggml_type`), y con soporte de decodificación especulativa intacto tras la cirugía.

Es relevante ahora porque permite ejecutar un modelo de 26B en hardware consumer de gama alta AMD sin GPU dedicada, aprovechando la memoria unificada de Strix Halo, y porque documenta un flujo reproducible de cirugía de pesos MoE (Tenet v3, `H21` y `H22`) con herramientas abiertas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bloques repetidos (looped MoE, K=3) y MTP para decodificación especulativa; transformer denso en capas no repetidas |
| Parámetros totales | 26B (según el nombre del modelo) |
| Parámetros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el paquete Loom referencia el GGUF `Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `.loom` con `model.json` y `model.json.lock` SHA-256) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un MoE de 26B de parámetros totales y ~3B activos. La variante publicada aplica una cirugía de pesos denominada Tenet v3, con dos componentes citados en la model card: `H21` (Strata Tier-Aware MoE Lancet) y `H22` (Coupled MTP/Looped Drafter Sync). Según el autor, la cirugía congela 144 claves de loop y router (drift 0.0) y mantiene la sincronización del drafter MTP, de modo que la decodificación especulativa sigue operativa tras la modificación de pesos.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los datasets citados en los metadatos (`Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench`, `Tenet-Incident-SQL-RLVR`) corresponden al proyecto Tenet y no se especifica su uso exacto en esta variante. El empaquetado Loom incluye kernels `.loom` adaptados bajo licencia MIT de `loom-fun/unsloth-Inkling-2-Mini-loom` y verifica paridad binaria de layout GGUF (0 diferencias) frente a ese paquete de referencia.

## Capacidades

- Generación de texto en inglés, chino y ruso.
- Razonamiento y matemáticas: capacidades no verificadas con benchmarks en la información disponible.
- Generación de código: no disponible como capacidad documentada explícitamente; el dataset `Tenet-Incident-SQL-RLVR` sugiere trabajo previo en SQL, pero no se confirma su efecto en este checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a en, zh y ru según los metadatos.
- Decodificación especulativa con drafter MTP sincronizado (`H22`), mantenida tras la cirugía de pesos.
- Modo de razonamiento con etiquetas think: la model card menciona compatibilidad con etiquetas think en la herramienta Tenet CLI, pero no se detalla el comportamiento en este checkpoint.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia local en Strix Halo: el paquete está diseñado para ejecutarse con `loom-serve` sobre Ryzen AI Max+ 395 con 128 GB de memoria unificada, usando `loom-fetch` para descargar el modelo y `--device=amdgpu://` para fijar el backend. Es el escenario principal y el único documentado explícitamente.
- Servidor de chat personal en un equipo de escritorio AMD: con `loom-serve` se expone un endpoint de chat sin GPU dedicada, aprovechando los ~3B parámetros activos del MoE para mantener el throughput razonable en CPU+GPU integrada.
- Evaluación de cirugía de pesos MoE: sirve como caso de estudio reproducible de la técnica Tenet v3 (`H21` + `H22`) para investigadores que quieran comparar el checkpoint original con la versión "unslop" manteniendo la decodificación especulativa.
- Despliegue en entornos con requisitos de trazabilidad: el manifiesto `model.json.lock` con hashes SHA-256 permite verificar integridad de pesos y kernels en pipelines internos.
- Experimentación multilingüe en en/zh/ru: el modelo cubre tres idiomas, útil para prototipos de traducción o generación en esos idiomas, aunque sin benchmarks publicados que respalden calidad.
- Base para fine-tuning posterior: al ser un MoE de 26B con licencia MIT y pesos GGUF, puede servir como punto de partida para adaptaciones con LoRA (el propio CLI Tenet soporta exportación de LoRA en GGUF 4-bit), aunque no hay datos de calidad del checkpoint tras la cirugía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está orientado a sistemas con 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo"). El tamaño exacto del GGUF no está disponible en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (`gfx1151`) con 128 GB de memoria unificada; no se documenta soporte para NVIDIA ni Apple Silicon en este paquete concreto.
- GPU consumer: el modelo de 26B en GGUF probablemente no quepa en GPUs consumer de 16-24 GB en cuantizaciones altas; no hay datos confirmados de cuantizaciones concretas ni de tamaño en disco.
- Opciones de despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve` (flujo documentado). Al ser GGUF, en teoría podría usarse con llama.cpp u otros runners GGUF, pero no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B | ~3B | no disponible | MIT | Hugging Face (paquete Loom) |
| thinkingmachines/Inkling-2-Mini (base) | 26B | ~3B | no disponible | no disponible en la información | Hugging Face |
| loom-fun/unsloth-Inkling-2-Mini-loom | 26B | ~3B | no disponible | MIT (según créditos) | Hugging Face |
| Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF | 14B | ~3B | no disponible | no disponible | Hugging Face (`@tenet-lab`) |

La comparativa se limita a variantes del mismo linaje; no hay datos de rendimiento para comparar con modelos de otras familias.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar que la cirugía "unslop" mejore ni degrade el rendimiento frente al modelo base.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas: solo en, zh y ru; no se declara soporte de español.
- Licencia MIT en el paquete, pero el modelo base `thinkingmachines/Inkling-2-Mini` no tiene licencia explícita en la información proporcionada; conviene verificar los términos del checkpoint original antes de uso comercial.
- Hardware muy específico: el flujo documentado depende de `hrx-loom` y de Strix Halo; fuera de ese entorno el paquete `.loom` no es directamente utilizable.
- El repositorio tiene 0.0 GB de tamaño declarado y 0 likes, con 367 descargas; es un proyecto de autor individual con poca validación comunitaria.
- La model card incluye contenido promocional de otros productos del mismo autor (Tenet v4, Foundry, SecGym-Eval); no debe confundirse con documentación técnica del checkpoint.
- No se especifica la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF referenciado: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Paquete de referencia Loom: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- AMD Loom: https://loom-fun.dev
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
