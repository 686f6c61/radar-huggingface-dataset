# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) publicado por el investigador independiente Andrey Isachenko (mr-andrey-isachenko) para ejecutar el modelo afinado Tenet-125B-A6B-Qwen3.8-Unslop-v3 sobre sistemas con memoria unificada de 128 GB, en concreto el AMD Ryzen AI Max+ 395 con GPU integrada `gfx1151` (arquitectura "Strix Halo"). No es un modelo entrenado desde cero, sino una cirugía de pesos derivada de Qwen/Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125B parametros totales y aproximadamente 6B activos por token.

El paquete combina tres piezas: los pesos quirurgicos del modelo (procedimiento "Unslop v3" con las fases H21 y H22 de Tenet Lab), un conjunto de kernels `.loom` adaptados bajo licencia MIT del proyecto loom-fun, y un manifiesto `model.json` con hashes SHA-256 fijados para garantizar integridad binaria. La propuesta principal es ofrecer decodificacion especulativa con un drafter MTP acoplado (multi-token prediction) y una paridad de layout binario del 100% respecto a los GGUF de referencia, de modo que el modelo pueda servirse en hardware AMD de consumo profesional sin GPU discreta.

Es relevante ahora porque cubre un nicho poco atendido: inferencia de un MoE de 125B en un unico equipo con memoria unificada, usando un runtime especifico (hrx-loom) en lugar de las pilas habituales (llama.cpp, vLLM). El autor reporta que el 90,16% de los expertos quedan intactos tras la cirugia y que no hay deriva en router, Engram ni HC, con una reduccion del 57,49% en la KL del drafter MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.8-Flash-Next), con MTP para decodificacion especulativa |
| Parametros totales | 125B (aproximado, segun el nombre del modelo) |
| Parametros activos | A6B, aproximadamente 6B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete referencia una escalera CKA-GGUF y variantes 4-bit en el CLI, pero no se detallan los tipos exactos) |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernels y manifiesto `model.json` / `model.json.lock`); el modelo base intermedio se distribuye en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 125B parametros totales y unos 6B activos, heredado de Qwen/Qwen3.8-Flash-Next. Sobre esa base, Tenet Lab aplica dos procedimientos propietarios: H21 ("Strata Tier-Aware MoE Lancet"), una cirugia de subespacios ancla-ortogonales que modifica selectivamente pesos de expertos, y H22 ("Coupled MTP/Looped Drafter Sync"), que sincroniza el drafter de prediccion multi-token con el modelo principal para decodificacion especulativa. El autor afirma que tras la cirugia el 90,16% de los expertos permanecen intactos y que la deriva de router, Engram y HC es de 0,0, con una mejora del 57,49% en la KL del drafter MTP.

El paquete incluye ademas una verificacion de paridad de layout binario: cada tensor GGUF y su `ggml_type` se comprueba contra `loom-fun/unsloth-Qwen3.8-Flash-Next-loom` con 0 diferencias. Los datos de entrenamiento del afinado no se detallan en la informacion disponible; se referencian tres datasets del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR), pero no se especifica su composicion, numero de tokens ni si hubo RLHF o DPO. El autor menciona calibracion y benchmark sobre 3.566 prompts de vLLM OpenEvals.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (el autor describe el preset "terse-think" y el CLI se anuncia como "think-safe").
- Decodificacion especulativa mediante drafter MTP acoplado, orientada a reducir latencia en el hardware objetivo.
- Soporte de salida estructurada tipo JSON, segun la afirmacion del autor sobre preservacion de razonamiento y JSON tras la cirugia.
- Capacidades de codigo y SQL: uno de los datasets referenciados (Tenet-Incident-SQL-RLVR) apunta a generacion y razonamiento SQL.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita.
- Vision: el tag `vision-mtp` aparece en el comando de descarga, pero no se detalla la capacidad multimodal en la model card.

## Casos de uso

- Inferencia local de un MoE de 125B en un unico equipo AMD Strix Halo: el paquete esta disenado para `loom-serve` sobre `gfx1151` con 128 GB de memoria unificada, lo que permite ejecutar el modelo sin GPU discreta ni cluster.
- Razonamiento y generacion de texto multilingue (en, zh, ru): util para equipos que necesitan cubrir esos tres idiomas con un solo checkpoint y sin depender de APIs externas.
- Generacion y depuracion de SQL en pipelines de datos: el dataset Tenet-Incident-SQL-RLVR sugiere un afinado orientado a consultas SQL y a la resolucion de incidentes en bases de datos.
- Prototipado de agentes con salida JSON estructurada: el autor afirma que la cirugia preserva el razonamiento y el JSON, lo que facilita integrar el modelo en flujos que consumen respuestas parseables.
- Experimentacion en decodificacion especulativa: el drafter MTP acoplado y la paridad de layout permiten estudiar el impacto de la decodificacion especulativa en latencia sobre hardware AMD.
- Reproducibilidad de investigacion: el manifiesto con hashes SHA-256 y la verificacion de paridad binaria facilitan replicar exactamente el entorno de inferencia en laboratorio.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y de los kernels adaptados simplifica su uso en productos comerciales, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona calibracion y benchmark sobre 3.566 prompts de vLLM OpenEvals, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Memoria: el paquete esta dirigido a sistemas con 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo", `gfx1151`).
- GPU recomendadas: la GPU integrada del Ryzen AI Max+ 395 es el objetivo declarado; no se mencionan A100, H100 ni RTX 4090 como soportadas por este paquete concreto.
- GPU de consumo: cabe en el hardware integrado mencionado, pero no se documenta compatibilidad con GPUs discretas de consumo.
- Despliegue: `hrx-loom==0.3.0` mediante `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch` y servicio con `loom-serve` sobre `amdgpu://`.
- Latencia y throughput: no disponibles.
- Nota: el autor menciona que el CLI Tenet puede exportar un LoRA GGUF de unos 35 MB en 4-bit sobre 16 GB de VRAM, pero eso se refiere a la herramienta de cirugia, no a la inferencia del modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B totales / ~6B activos | no disponible | MIT | Hugging Face (paquete `.loom`) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | no disponible | no disponible | Hugging Face |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | 125B totales / ~6B activos | no disponible | MIT (kernels) | Hugging Face |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 125B totales / ~6B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: el paquete `.loom` esta pensado exclusivamente para hardware AMD Strix Halo con `hrx-loom`; no es portable a otras pilas de inferencia sin conversion.
- Idiomas limitados: solo se declaran en, zh y ru; el castellano no figura como idioma soportado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- Datos de entrenamiento no documentados: no se detalla la composicion del dataset de afinado ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Procedencia de un unico investigador: el modelo lo publica un laboratorio independiente de una persona; conviene tratar las afirmaciones de la model card (paridad binaria, deriva cero) como no verificadas de forma independiente.
- Licencia: el paquete y los kernels adaptados son MIT, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.8-Flash-Next para uso comercial.
- Adopcion baja: 114 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Repositorio de 0.0 GB: el peso real se descarga mediante `loom-fetch`, no esta alojado en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo Tenet intermedio: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- GGUF intermedio: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Paquete Loom de referencia: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Runtime AMD Loom: https://loom-fun.dev
- Repositorio de codigo: https://github.com/mrAndreyIsachenko/tenet-lab
- Documentacion: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
