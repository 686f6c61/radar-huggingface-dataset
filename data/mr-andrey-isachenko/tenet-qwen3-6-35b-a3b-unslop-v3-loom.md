# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom` + manifiesto `model.json` con SHA-256 fijado) para el modelo quirurgico Tenet-35B-A3B-Qwen3.6-Unslop-v3, derivado de Qwen/Qwen3.6-35B-A3B. Lo publica Tenet Lab, un laboratorio de investigacion unipersonal de Andrey Isachenko, y esta orientado especificamente a sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada, un nicho de hardware donde el modelo puede residir completo en memoria compartida CPU/GPU sin cuantizacion agresiva.

El modelo base es un transformer de mezcla de expertos (MoE) de 35B parametros totales, del que solo se activa una fraccion por token (A3B). Sobre el se aplica una cirugia de subespacios ("Lancet & Strata", variantes H21 y H22) que preserva el 90.14% de los expertos intactos y sincroniza el drafter de decodificacion especulativa con el MTP del modelo; segun el autor, esto mantiene MMLU-Pro en 74.60% (+1.68 pp respecto al base) y MATH-500 en 82.40%. La relevancia actual es doble: por un lado demuestra tecnicas de edicion de pesos y cuantizacion de bajo bit sobre MoE sin colapso de rendimiento; por otro, es uno de los pocos paquetes nativos para Strix Halo, una plataforma emergente para inferencia LLM local de gran tamano.

La ficha describe el paquete y el modelo quirurgico subyacente. Los datos disponibles son mayoritariamente los de la model card y los tags del repositorio; no hay informacion publica sobre la composicion exacta del dataset de entrenamiento ni sobre el pipeline completo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y decodificacion especulativa; paquete de kernels AMD Loom para `gfx1151` |
| Parametros totales | 35B (aproximado, segun nombre y model card) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (referenciado via Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF); receta `cka_quant_recipe.json` para exportacion segura en bajo bit; no se detallan niveles concretos |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT (pesos y kernels adaptados de loom-fun/ggml-org-Qwen3.6-35B-A3B-loom); el modelo base Qwen3.6-35B-A3B figura como apache-2.0 en la model card del Abliterated |
| Formato de pesos | `.loom` (kernels) + `model.json` / `model.json.lock` con SHA-256; GGUF para la variante Abliterated-Unslop-v3 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, heredado de Qwen/Qwen3.6-35B-A3B. Sobre esa base, Tenet Lab aplica dos procedimientos propios: `H21` Strata Tier-Aware MoE Lancet, una cirugia de subespacios anclada y ortogonal que modifica pesos de expertos de forma selectiva, y `H22` Coupled MTP/Looped Drafter Sync, que acopla el drafter de decodificacion especulativa con el modulo MTP del modelo para mantener coherencia entre ambos. El resultado declarado es un 90.14% de expertos sin tocar, lo que reduce el riesgo de degradacion catastrofica tipico de las ediciones agresivas de pesos.

El paquete Loom anade una capa de ejecucion especifica para AMD: kernels `.loom` adaptados bajo licencia MIT del repositorio oficial `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`, con paridad binaria de layout verificada al 100% (cero diferencias en formas de tensor y `ggml_type` respecto al GGUF de referencia). El manifiesto `model.json.lock` fija hashes SHA-256 para reproducibilidad. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset de ajuste (los datasets citados son de contraste, benchmark de arena e incidentes SQL-RLVR, no de preentrenamiento) ni si hubo RLHF o DPO adicionales sobre la cirugia.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento declarado de 74.60% en MMLU-Pro.
- Razonamiento matematico: 82.40% en MATH-500 segun la model card.
- Capacidades de codigo y SQL, inferidas de la existencia del dataset Tenet-Incident-SQL-RLVR y del enfoque AppSec del ecosistema Tenet.
- Decodificacion especulativa integrada con MTP, pensada para reducir latencia en inferencia local.
- Soporte multilingue limitado a ingles, chino y ruso.
- Ejecucion en memoria unificada de 128 GB (Strix Halo), sin necesidad de dividir el modelo entre VRAM y RAM del sistema.
- Tooling asociado: CLI `tenet-lab` (Apache-2.0) para reproducir la cirugia, exportar LoRA GGUF en 4 bits y generar recetas de cuantizacion.
- No se documentan capacidades de vision, audio ni modo thinking explicito mas alla de la mencion a etiquetas think en la CLI.

## Casos de uso

- Inferencia LLM local de gran tamano en estaciones Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre 128 GB de memoria unificada, lo que permite servir un MoE de 35B en un equipo de sobremesa sin GPU dedicada de datacenter.
- Asistencia de codigo y SQL en entornos con requisitos de privacidad: al ejecutarse en local, el modelo puede generar y revisar consultas SQL o parches de codigo sin enviar datos a la nube, apoyandose en el ajuste sobre incidentes SQL del ecosistema Tenet.
- Analisis de seguridad de aplicaciones (AppSec) offline: la CLI `tenet-lab` y el enfoque del proyecto apuntan a revision de codigo y deteccion de patrones de riesgo en pipelines locales, donde el modelo actua como revisor asistido.
- Razonamiento matematico y analisis tecnico: con MATH-500 en 82.40%, es adecuado para tareas de resolucion de problemas cuantitativos en cuadernos o herramientas internas.
- Prototipado de investigacion sobre edicion de pesos y cuantizacion: el paquete sirve como referencia reproducible (hashes SHA-256, paridad de layout) para estudiar el impacto de la cirugia de subespacios en MoE.
- Evaluacion comparativa de decodificacion especulativa: al integrar MTP y drafter acoplado, permite medir ganancias de latencia en hardware AMD frente a despliegues convencionales en llama.cpp.
- Despliegue multilingue en ingles, chino y ruso para documentacion tecnica o soporte interno en esas tres lenguas.

## Benchmarks y rendimiento

| Benchmark | Tenet-Qwen3.6-35B-A3B-Unslop-v3 | Base Qwen3.6-35B-A3B | Diferencia |
|---|---|---|---|
| MMLU-Pro | 74.60% | 72.92% (inferido del +1.68 pp) | +1.68 pp |
| MATH-500 | 82.40% | no disponible | no disponible |
| Expertos intactos tras cirugia | 90.14% | no aplica | no aplica |
| Paridad de layout GGUF | 0 diferencias | no aplica | no aplica |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar. Las cifras de MMLU-Pro y MATH-500 provienen de la model card del autor y no se acompanan de la metodologia de evaluacion.

## Requisitos de hardware

- VRAM/memoria: el paquete objetivo requiere 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 (Strix Halo, `gfx1151`); no esta pensado para GPUs discretas convencionales.
- GPU recomendadas: exclusivamente APUs Strix Halo con 128 GB; el modelo base en otras configuraciones se situa en la clase de 48 GB de VRAM segun la model card del Abliterated.
- GPU de consumo: no cabe en GPUs consumer de 16-24 GB en su forma completa; el autor ofrece variantes compactas de 9.7 GiB (Qwen3.6-16B-A3B, Gemma-4-14B-A4B) y 5.0 GiB (Gemma-4-E4B) para esos entornos.
- Despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve`; la variante GGUF puede servirse con llama.cpp u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP deberia reducirlos frente a decodificacion autoregresiva estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | 35B totales / ~3B activos | no disponible | MIT | Strix Halo 128 GB | Paquete Loom con cirugia y drafter acoplado |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | apache-2.0 | GPU 48 GB clase | Modelo original sin cirugia |
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B totales / ~3B activos | no disponible | apache-2.0 | GPU 48 GB clase | Variante GGUF del mismo linaje |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B totales / ~3B activos | no disponible | no disponible | GPUs 6-16 GB | Alternativa compacta de 9.7 GiB |

La comparativa se limita al linaje Tenet/Qwen porque no se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware muy especifico: el paquete Loom solo funciona en Strix Halo `gfx1151` con 128 GB; fuera de esa plataforma hay que recurrir a la variante GGUF.
- Idiomas limitados a ingles, chino y ruso; el castellano no figura como idioma soportado oficialmente.
- Los benchmarks publicados (MMLU-Pro, MATH-500) proceden del propio autor y no se detalla la metodologia, por lo que deben tomarse con cautela.
- La cirugia de pesos puede introducir sesgos o degradaciones no medidas en tareas fuera de los benchmarks declarados; el 90.14% de expertos intactos implica que un 9.86% fue modificado.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad factual publicadas.
- La licencia MIT aplica a los kernels adaptados y al paquete; el modelo base figura como apache-2.0 en la model card del Abliterated, por lo que conviene verificar la cadena de licencias antes de uso comercial.
- Proyecto de un solo investigador: soporte, mantenimiento y auditoria independiente son limitados; el DOI de Zenodo y los hashes SHA-256 ayudan a la reproducibilidad, pero no sustituyen una revision externa.
- No se especifica la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Modelo quirurgico de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Variante GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paquete Loom de referencia: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- AMD Loom: https://loom-fun.dev
- Repositorio de codigo: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Cuaderno Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- Variante compacta 16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
