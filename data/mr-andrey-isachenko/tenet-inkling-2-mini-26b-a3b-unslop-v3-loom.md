# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) derivado del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26B parametros totales con aproximadamente 3B activos (denominacion A3B). El autor, Andrey Isachenko (laboratorio independiente de una sola persona), aplica su pipeline "Tenet v3" de cirugia de subespacios sobre los pesos y publica un paquete optimizado para sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El paquete no es un modelo nuevo entrenado desde cero, sino un artefacto de inferencia: incluye programas kernel `.loom`, un manifiesto `model.json` con SHA-256 fijado y pesos derivados de la version GGUF "Abliterated-Unslop-v3" del mismo autor. Su interes practico es que permite ejecutar un MoE de 26B en hardware AMD de memoria unificada sin GPU discreta, apoyandose en decodificacion especulativa con un drafter MTP acoplado.

La relevancia es doble: por un lado, demuestra un flujo de cuantizacion y cirugia de pesos con verificacion de paridad binaria contra un GGUF de referencia; por otro, ataca el problema del "sloppiness" (verbosidad y perdida de formato JSON/razonamiento) mediante el ajuste "Unslop v3", calibrado sobre 3.566 prompts de vLLM OpenEvals. La licencia es MIT y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle K=3 y decodificacion especulativa MTP (segun model card) |
| Parametros totales | 26B (denominacion del nombre del modelo) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el paquete deriva de una version GGUF); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernel programs) + `model.json` / `model.json.lock` con SHA-256; pesos derivados de GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Hardware objetivo | AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), 128 GB memoria unificada |
| Version de runtime | `hrx-loom==0.3.0` |
| Descargas (HF) | 144 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 26B parametros totales y aproximadamente 3B activos por token. La model card describe una variante con "Looped MoE K=3", es decir, el bloque MoE se recorre tres veces, y un cabezal MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. El paquete Tenet congela 144 claves de loop y router con deriva 0.0 y sincroniza el drafter MTP con el modelo principal (operacion H22).

El entrenamiento original del base no se detalla en la informacion disponible. Lo que si se documenta es el post-procesado: una cirugia de subespacios "bi-proyectada que preserva la norma" (H21 Strata Tier-Aware MoE Lancet) aplicada sobre los pesos, seguida de una calibracion "Unslop v3" para reducir verbosidad y preservar formato. El autor declara paridad de layout binario total (0 diferencias en formas de tensor y `ggml_type`) contra el GGUF de referencia `loom-fun/unsloth-Inkling-2-Mini-loom`. Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, aunque no se especifica su composicion ni el numero de tokens.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (el pipeline es compatible con etiquetas think).
- Generacion de codigo y SQL; uno de los datasets de calibracion es especificamente de incidentes SQL con RLVR.
- Preservacion de salida estructurada JSON tras el ajuste Unslop.
- Decodificacion especulativa integrada mediante drafter MTP acoplado, orientada a reducir latencia en hardware Strix Halo.
- Soporte multilingue limitado a ingles, chino y ruso.
- Ejecucion en memoria unificada de 128 GB sin GPU discreta.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: el paquete esta disenado para `loom-serve` sobre `amdgpu://`, permitiendo ejecutar un MoE de 26B en un equipo de sobremesa con 128 GB de memoria unificada sin GPU dedicada.
- Generacion de SQL en pipelines de datos: el ajuste sobre Tenet-Incident-SQL-RLVR sugiere especial atencion a consultas correctas y a la recuperacion de incidentes, util para asistentes de analitica que deben emitir SQL valido y no verboso.
- Asistentes de codigo con salida JSON estricta: la calibracion Unslop busca mantener formatos estructurados, adecuado para integraciones que parsean respuestas del modelo en produccion.
- Razonamiento multi-paso con latencia contenida: el drafter MTP y el bucle K=3 permiten decodificacion especulativa, util en agentes que encadenan varias llamadas y necesitan throughput sostenido.
- Despliegue de bajo coste en laboratorio: al ser MIT y ejecutarse en hardware consumer de gama alta, sirve para prototipar aplicaciones en ingles, chino o ruso sin depender de APIs en la nube.
- Investigacion en cuantizacion y cirugia de pesos: el paquete incluye manifiesto con SHA-256 y receta `cka_quant_recipe.json`, lo que permite reproducir y auditar el proceso de cuantizacion sobre otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona calibracion sobre 3.566 prompts de vLLM OpenEvals, pero no aporta cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware

- Memoria: el paquete esta pensado para sistemas con 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo", `gfx1151`). No se documenta el consumo exacto de VRAM ni el tamano final de los pesos cuantizados.
- GPU: no requiere GPU discreta; el objetivo declarado es la iGPU de Strix Halo con backend `amdgpu://`. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU consumer: no se indica soporte en GPUs consumer NVIDIA; el runtime es especifico de AMD Loom.
- Despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto, aunque los pesos derivan de un GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa con drafter MTP apunta a mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B | ~3B | no disponible | MIT | AMD Strix Halo 128 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26B | ~3B | no disponible | no disponible | generico |
| loom-fun/unsloth-Inkling-2-Mini-loom | 26B | ~3B | no disponible | MIT (kernel) | AMD Loom |
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26B | ~3B | no disponible | no disponible | generico |

Las alternativas comparables son en su mayoria derivados del mismo base y del mismo ecosistema Tenet/Loom; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es un artefacto de inferencia y cirugia de pesos sobre `thinkingmachines/Inkling-2-Mini`; los sesgos del base se heredan y no se documentan.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad ni tasas de alucinacion.
- Cobertura idiomatica limitada a ingles, chino y ruso; el castellano no esta declarado como soportado.
- Dependencia fuerte del runtime `hrx-loom==0.3.0` y del hardware Strix Halo; no hay garantia de portabilidad a otras plataformas.
- El repositorio de Hugging Face ocupa 0.0 GB, lo que sugiere que los pesos pueden descargarse via `loom-fetch` y no estan alojados directamente en el repo; conviene verificar la integridad con el manifiesto SHA-256.
- Proyecto de un solo autor con 144 descargas y 0 likes: madurez y soporte comunitario limitados.
- La licencia MIT aplica al paquete; deben revisarse las condiciones del modelo base y de los kernels adaptados de `loom-fun/unsloth-Inkling-2-Mini-loom`.
- No se documentan limites de contexto, lo que impide planificar cargas de contexto largo con garantias.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version GGUF de origen: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint Tenet-26B-A3B-Inkling2-Unslop-v3: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GGUF de referencia Loom: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Codigo Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- AMD Loom: https://loom-fun.dev
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
