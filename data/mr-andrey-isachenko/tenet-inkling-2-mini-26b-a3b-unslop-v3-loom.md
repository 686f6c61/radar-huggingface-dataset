# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de pesos en formato AMD Loom (`.loom` + manifiesto `model.json` con hashes SHA-256) publicado por el usuario mr-andrey-isachenko, derivado del modelo base thinkingmachines/Inkling-2-Mini mediante el pipeline de "cirugía" Tenet v3 (H21 Strata Tier-Aware MoE Lancet y H22 Coupled MTP/Looped Drafter Sync). El modelo se presenta como un MoE con 26B de parámetros totales y 3B activos (A3B), con decodificación especulativa integrada y orientado a sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El paquete está diseñado para ejecutarse con `hrx-loom` (0.3.0) y `loom-serve`, con paridad binaria verificada (0 diferencias de forma y `ggml_type`) frente a loom-fun/unsloth-Inkling-2-Mini-loom. Es relevante porque ejemplifica el ecosistema emergente de despliegue local de MoE en hardware AMD con memoria unificada, y porque publica artefactos de ajuste ("unslop") y datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) junto con un informe de sistemas con DOI.

La información pública disponible es escasa en cuanto a arquitectura interna detallada, datos de entrenamiento y benchmarks; esta ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE, K=3) según la model card; detalles internos no disponibles |
| Parametros totales | 26B (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (A3B, según nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona GGUF en el pipeline de origen y exportación LoRA 4-bit con la CLI tenet-lab, pero no lista cuantizaciones del paquete) |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | AMD Loom (`.loom` + `model.json` / `model.json.lock`); derivado de GGUF |

## Arquitectura y entrenamiento

La model card describe un MoE con bucle ("Looped MoE K=3") en el que se han congelado 144 claves de bucle/router con deriva 0.0, y sincronización H22 MTP (multi-token prediction) para decodificación especulativa. El paquete se obtiene aplicando las técnicas Tenet v3 H21 (Strata Tier-Aware MoE Lancet) y H22 (Coupled MTP/Looped Drafter Sync) sobre los pesos de thinkingmachines/Inkling-2-Mini, y se distribuye con paridad binaria verificada frente a loom-fun/unsloth-Inkling-2-Mini-loom.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los datasets referenciados en los metadatos (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) sugieren etapas de ajuste contrastivo, evaluación tipo arena y RLVR sobre tareas SQL de incidentes, pero la model card no detalla su uso ni sus hiperparámetros. La innovación técnica destacable es la integración de decodificación especulativa mediante MTP sincronizado con el bucle del MoE, junto con el formato de despliegue Loom específico para Strix Halo.

## Capacidades

- Generación de texto en inglés, chino y ruso (idiomas declarados en los metadatos).
- Razonamiento y ajuste "unslop" (eliminación de estilo redundante o "slop") según la nomenclatura del paquete.
- Decodificación especulativa mediante MTP sincronizado (H22), orientada a reducir latencia en inferencia local.
- Ejecución de MoE con bucle K=3 y claves de router congeladas, lo que sugiere comportamiento determinista en las capas de enrutamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada; la model card menciona que la CLI tenet-lab es "think-safe", lo que implica manejo de etiquetas think en el pipeline, no una capacidad declarada del modelo.
- Capacidad específica inferida por los datasets: ajuste para tareas SQL de incidentes (Tenet-Incident-SQL-RLVR), aunque no se documenta su rendimiento.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre Ryzen AI Max+ 395 con 128 GB de memoria unificada, aprovechando el formato `.loom` y la decodificación especulativa para servir un MoE de 26B con 3B activos en un solo equipo.
- Asistente multilingüe en inglés, chino y ruso: el modelo declara soporte para estos tres idiomas, por lo que es adecuado para aplicaciones de chat o generación de contenido en esos mercados, siempre que se valide la calidad real por idioma.
- Evaluación de técnicas de "unslop" y ajuste de estilo: al proceder de una línea de trabajo centrada en eliminar redundancia en las respuestas, puede usarse como referencia en experimentos de control de estilo y concisión.
- Prototipado de decodificación especulativa con MTP: la sincronización H22 y las claves de bucle congeladas permiten estudiar el impacto del drafter acoplado en latencia y throughput sin modificar el modelo base.
- Tareas de análisis SQL de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere ajuste para consultas SQL en contextos de incidentes; puede emplearse como base para asistentes de diagnóstico de bases de datos, con validación previa.
- Reproducción de cirugía de pesos MoE: la model card documenta que la CLI `tenet-lab` permite reproducir el proceso en un Colab T4 de 16 GB o en local, por lo que el paquete sirve como caso de estudio reproducible de compactación y ajuste de MoE.
- Despliegue en entornos con memoria unificada y sin GPU dedicada: al no requerir VRAM separada en Strix Halo, encaja en estaciones de trabajo o mini-PC con 128 GB de memoria compartida para cargas de inferencia moderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete está orientado a 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`), por lo que no se especifica un requisito de VRAM dedicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada (objetivo declarado). No se documentan otras GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible. El formato `.loom` es específico de AMD Loom y no se indica soporte para NVIDIA u otras arquitecturas.
- Opciones de despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve` sobre `amdgpu://`. La model card menciona también la CLI `tenet-lab` para exportar LoRA GGUF de 4 bits en 16 GB de VRAM, pero como herramienta de reproducción, no como vía de despliegue del paquete Loom.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con MTP sincronizado se presenta como mecanismo de reducción de latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B totales / 3B activos (según nombre) | no disponible | MIT | AMD Loom (`.loom` + `model.json`) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |
| loom-fun/unsloth-Inkling-2-Mini-loom | no disponible | no disponible | no disponible | AMD Loom (referencia de paridad binaria) |
| mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3 | 26B totales / 3B activos (según nombre) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un ajuste "unslop" sobre un modelo base, el comportamiento factual depende del modelo original.
- Limitaciones de contexto e idioma: solo se declaran inglés, chino y ruso; no se especifica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo.
- Restricciones de licencia: el paquete se distribuye bajo MIT, pero los pesos derivan de thinkingmachines/Inkling-2-Mini y los kernels `.loom` de loom-fun/unsloth-Inkling-2-Mini-loom (MIT); conviene verificar la licencia del modelo base antes de uso comercial.
- Dependencia de hardware y software muy específicos: el formato `.loom` y `hrx-loom==0.3.0` están orientados a AMD Strix Halo; no hay indicios de portabilidad a CUDA, llama.cpp u Ollama.
- Paridad binaria declarada: la model card afirma 0 diferencias de forma y `ggml_type` frente a la referencia, pero no se aportan logs de verificación en la información disponible.
- Nomenclatura y trazabilidad: el repositorio tiene 0.0 GB de tamaño y 318 descargas, sin likes; la información técnica detallada (arquitectura, entrenamiento, benchmarks) es escasa y procede mayoritariamente de la propia model card.
- Advertencia sobre el contenido promocional: la model card incluye enlaces a productos de pago y créditos; no constituyen documentación técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de paridad Loom: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Modelo Tenet v3 relacionado: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GGUF relacionado: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- AMD Loom: https://loom-fun.dev
