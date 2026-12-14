# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) derivado del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicado por el usuario independiente mr-andrey-isachenko (Tenet Lab). No se trata de un modelo entrenado desde cero, sino de una variante quirúrgica del MoE base: se han modificado selectivamente los expertos del modelo mediante las técnicas propietarias H21 (Strata Tier-Aware MoE Lancet) y H22 (Coupled MTP/Looped Drafter Sync), conservando el 90,14% de los expertos intactos. El objetivo declarado es ofrecer un paquete listo para ejecutar en sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con 128 GB de memoria unificada.

La relevancia del artefacto es fundamentalmente de infraestructura: incluye kernels `.loom` compilados, un manifiesto `model.json` con SHA-256 fijado y verificación de paridad binaria completa (0 diferencias de forma y `ggml_type`) contra el paquete de referencia `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`. Esto lo convierte en una opción para desplegar un MoE de 35B parámetros totales en hardware AMD de consumo profesional sin GPU discreta.

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que permite inferencia con coste computacional de un modelo denso de ~3B. La ficha se centra en lo que la información disponible documenta; los datos ausentes se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen3.6-35B-A3B |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | 3B por token (heredado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el paquete referencia el repo GGUF Abliterated-Unslop-v3); niveles concretos no disponibles |
| Idiomas soportados | Ingles, chino, ruso (en, zh, ru) |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom` + `model.json`), derivado de GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), 128 GB memoria unificada |
| Verificacion de integridad | Manifiesto `model.json.lock` con SHA-256 |
| Paridad binaria | 100% (0 diferencias) frente a `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos, 35B parámetros totales y 3B activos por token. El paquete no reentrena el modelo; aplica una cirugía selectiva sobre los pesos denominada Tenet v3, con dos componentes: H21 (Strata Tier-Aware MoE Lancet), que modifica de forma estratificada un subconjunto de expertos, y H22 (Coupled MTP/Looped Drafter Sync), orientada a la coherencia del decodificador especulativo (MTP, multi-token prediction). Según la model card, el 90,14% de los expertos permanecen intactos tras la cirugía.

El paquete incluye decodificación especulativa y kernels `.loom` adaptados bajo licencia MIT del proyecto `loom-fun`. Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada. Se citan tres datasets del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) como material asociado, pero no se documenta su uso exacto en el proceso.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.6-35B-A3B.
- Razonamiento matemático: la model card reporta MATH-500 con 82,40%.
- Conocimiento y razonamiento avanzado: MMLU-Pro con 74,60% (+1,68 pp respecto al base).
- Soporte multilingüe limitado a inglés, chino y ruso.
- Decodificación especulativa integrada (MTP / Looped Drafter), orientada a mejorar el throughput en el hardware objetivo.
- Ejecución nativa en AMD Strix Halo mediante `loom-serve` y kernels `.loom`.
- Capacidades de tool calling, function calling y agentes multi-paso: no documentadas en la información disponible (probablemente heredadas del base, pero sin confirmación).

## Casos de uso

- Despliegue local de un MoE de 35B en un mini-PC con Ryzen AI Max+ 395: el paquete `.loom` está precompilado para gfx1151 y 128 GB de memoria unificada, lo que permite servir el modelo sin GPU discreta usando `loom-serve`.
- Razonamiento matemático y analítico en local: con MATH-500 al 82,40%, es adecuado para asistencia en resolución de problemas cuantitativos donde no se quiere enviar datos a la nube.
- Evaluación de modelos quirúrgicos y decodificación especulativa: útil para investigadores que quieran medir el efecto de H21/H22 sobre la calidad frente al base Qwen3.6-35B-A3B con paridad binaria verificada.
- Generación de código y tareas de conocimiento general: hereda las capacidades del base con MMLU-Pro de 74,60%, suficiente para asistentes de desarrollo y documentación técnica.
- Procesamiento multilingüe en inglés, chino y ruso: atención al cliente o traducción técnica en esos tres idiomas dentro de infraestructura propia.
- Entornos air-gapped o con requisitos de soberanía de datos: el manifiesto SHA-256 y la verificación de integridad permiten auditar el artefacto antes de desplegarlo en redes aisladas.
- Prototipado de pipelines con decodificación especulativa: el drafter acoplado (H22) permite experimentar con MTP en hardware AMD sin recompilar kernels.

## Benchmarks y rendimiento

| Benchmark | Tenet-Qwen3.6-35B-A3B-Unslop-v3 | Base Qwen3.6-35B-A3B |
|---|---|---|
| MMLU-Pro | 74,60% | 72,92% (inferido de +1,68 pp) |
| MATH-500 | 82,40% | no disponible |
| Expertos intactos | 90,14% | no aplica |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales, ni datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/memoria: el paquete está diseñado para 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151). No se documenta el consumo exacto del checkpoint en esta variante.
- GPU recomendadas: exclusivamente AMD Ryzen AI Max+ 395 con memoria unificada; no se menciona compatibilidad con A100, H100 ni RTX 4090 en esta variante `.loom`.
- GPU de consumo: no aplica en el sentido tradicional; el hardware objetivo es un APU con memoria unificada, no una GPU discreta.
- Opciones de despliegue: `hrx-loom==0.3.0` mediante `loom-fetch` y `loom-serve` con `--device=amdgpu://`. Para otras plataformas, el autor referencia la variante GGUF (`Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF`), desplegable con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | 35B | 3B | no disponible | MIT | Loom | Paquete AMD Strix Halo, cirugía H21/H22 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | 3B | no disponible | no disponible en la informacion | safetensors/GGUF | Modelo original de Alibaba Qwen |
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B | 3B | no disponible | MIT | GGUF | Misma cirugía, formato GGUF para llama.cpp/Ollama |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B | 3B | no disponible | MIT | GGUF | Variante compacta v4, 9,74 GiB en CKA-Q4_K_M |

## Limitaciones y advertencias

- Es un derivado quirúrgico, no un modelo oficial: la calidad puede degradarse en dominios no cubiertos por la evaluación reportada (solo MMLU-Pro y MATH-500).
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La model card incluye contenido promocional y enlaces a servicios de pago (AppSec Pro Pack, créditos Foundry); conviene tratar las afirmaciones de rendimiento con cautela hasta verificar de forma independiente.
- El paquete `.loom` está atado a hardware AMD Strix Halo (gfx1151); no es portable a GPU NVIDIA o Apple Silicon sin usar la variante GGUF.
- La licencia MIT se aplica al paquete y a los kernels adaptados, pero conviene verificar la licencia del modelo base Qwen3.6-35B-A3B para uso comercial.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad, sesgo o robustez.
- No se dispone de datos sobre longitud de contexto efectiva, lo que limita la planificación de cargas con ventanas largas.
- El número de descargas (117) y de likes (0) es bajo, lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo quirúrgico de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Paquete Loom de referencia: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- AMD Loom: https://loom-fun.dev
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
