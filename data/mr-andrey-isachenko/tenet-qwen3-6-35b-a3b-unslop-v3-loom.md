# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de despliegue para AMD Loom (`hrx-loom`) construido sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Lo desarrolla Andrey Isachenko (mr-andrey-isachenko), un laboratorio de investigacion unipersonal, y empaqueta los pesos "surgical" derivados del modelo base junto con programas de kernel `.loom` y un manifiesto `model.json` con SHA-256 fijado, orientado especificamente a sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware de memoria unificada AMD, aplicando una "cirugia" de pesos (tecnicas H21 Strata Tier-Aware MoE Lancet y H22 Coupled MTP/Looped Drafter Sync) que preserva el 90,14% de los expertos intactos y mantiene la paridad binaria de layout con el GGUF de referencia. Segun la model card, el resultado es un MMLU-Pro del 74,60% (+1,68 pp respecto al base) y un MATH-500 del 82,40%, con decodificacion especulativa integrada.

Es relevante porque combina tres elementos poco habituales: un MoE de 35B con solo 3B activos, un pipeline de cuantizacion CKA-guiado que sobrevive a bajos bits, y un formato de despliegue nativo para aceleradores AMD de memoria unificada, un nicho tradicionalmente desatendido frente a CUDA. El contexto maximo y el numero de tokens de entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP (multi-token prediction) y decodificacion especulativa |
| Parametros totales | 35B |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (ladder CKA-GGUF calibrado); export de LoRA nativo llama.cpp en 4-bit |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernel programs) + manifiesto `model.json`; GGUF subyacente |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B. Sobre esa base, el autor aplica dos tecnicas propias: H21 Strata Tier-Aware MoE Lancet, una cirugia de subespacios ancla-ortogonales que modifica selectivamente los pesos preservando el 90,14% de los expertos intactos, y H22 Coupled MTP/Looped Drafter Sync, que sincroniza el drafter de decodificacion especulativa con el modelo principal para mantener la integridad del proceso.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada (ni numero de tokens ni composicion del dataset). El proceso de ajuste del autor se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La calibracion y el benchmark se realizan sobre 3.566 prompts de vLLM OpenEvals, y el pipeline emite un `cka_quant_recipe.json` necesario para exportaciones seguras en baja precision. La innovacion destacable es la verificacion de paridad de layout binario (0 diferencias en formas de tensor y `ggml_type`) contra el GGUF de referencia de loom-fun.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" (etiquetas think) segun la model card.
- Razonamiento matematico: MATH-500 del 82,40% reportado.
- Razonamiento de conocimiento general: MMLU-Pro del 74,60% reportado.
- Generacion de JSON estructurado y preservacion de formatos estrictos (mencionado como caso de exito del pipeline).
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa integrada mediante drafter MTP sincronizado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el paquete `.loom` esta disenado para ejecutarse en sistemas Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo servir un MoE de 35B sin GPU discreta mediante `loom-serve`.
- Razonamiento matematico asistido: con un MATH-500 del 82,40%, el modelo es adecuado para tutoria o verificacion de problemas matematicos en entornos donde no se quiere depender de la nube.
- Generacion de JSON y salidas estructuradas: el pipeline "unslop" preserva formatos estrictos, util para APIs que requieren respuestas parseables en produccion.
- Investigacion sobre cuantizacion de MoE: el ladder CKA-GGUF y el recetario `cka_quant_recipe.json` permiten estudiar como sobreviven los expertos a la cuantizacion en baja precision, con paridad binaria verificada.
- Procesamiento multilingue en/zh/ru: util para pipelines de traduccion o atencion al cliente en esos tres idiomas.
- Experimentacion con decodificacion especulativa: el drafter MTP sincronizado permite medir aceleraciones de inferencia en hardware AMD con `completion_spin_ns` configurable.
- Reproduccion de cirugia de pesos en modelos propios: la CLI `tenet-lab` (Apache-2.0) permite aplicar el mismo proceso a otros checkpoints en una T4 de 16 GB.

## Benchmarks y rendimiento

| Benchmark | Tenet-Qwen3.6-35B-A3B-Unslop-v3 | Base Qwen3.6-35B-A3B | Delta |
|---|---|---|---|
| MMLU-Pro | 74,60% | 72,92% (inferido del +1,68 pp) | +1,68 pp |
| MATH-500 | 82,40% | no disponible | no disponible |
| Expertos intactos tras cirugia | 90,14% | 100% (referencia) | -9,86 pp |

No se han publicado resultados adicionales de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion se realizo sobre 3.566 prompts de vLLM OpenEvals, pero no se desglosan resultados por tarea mas alla de MMLU-Pro y MATH-500.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.
- VRAM estimada: no disponible de forma explicita; el modelo base es de 35B parametros, por lo que en 4-bit rondaria los 18-20 GB, pero el paquete `.loom` esta pensado para memoria unificada de 128 GB.
- GPU recomendadas: exclusivamente AMD Strix Halo segun la model card; no se menciona soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es un SoC integrado; no se confirma compatibilidad con GPUs consumer discretas.
- Opciones de despliegue: `hrx-loom==0.3.0` mediante `loom-fetch` y `loom-serve`; el GGUF subyacente es compatible con llama.cpp segun la referencia a paridad de layout.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa con `completion_spin_ns=4294967295` como parametro de configuracion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | 35B | ~3B | no disponible | 74,60% | MIT | Hugging Face (65 descargas) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | ~3B | no disponible | 72,92% (inferido) | no disponible | Hugging Face |
| loom-fun/ggml-org-Qwen3.6-35B-A3B-loom | 35B | ~3B | no disponible | no disponible | MIT (kernel) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware muy especifico: el paquete `.loom` esta calibrado para AMD Strix Halo (`gfx1151`); no se garantiza su funcionamiento en otras GPUs o aceleradores.
- Idiomas limitados a en, zh y ru; no se confirma soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- La cirugia modifica el 9,86% de los expertos, lo que puede introducir degradaciones no medidas en tareas fuera de MMLU-Pro y MATH-500.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia MIT se aplica al paquete y a los kernels adaptados; conviene verificar la licencia del modelo base Qwen3.6-35B-A3B para uso comercial, que no se detalla.
- Proyecto de un solo investigador con 65 descargas y 0 likes: madurez y soporte comunitario limitados.
- El benchmark se realizo sobre 3.566 prompts de vLLM OpenEvals, pero no se publican resultados desglosados por tarea mas alla de los dos reportados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo fuente Unslop-v3: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- GGUF Abliterated Unslop-v3: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- GGUF de referencia loom-fun: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- AMD Loom: https://loom-fun.dev
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
