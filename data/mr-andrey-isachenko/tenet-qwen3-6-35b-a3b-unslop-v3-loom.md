# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de despliegue para AMD Loom (`hrx-loom`) derivado de Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35 000 millones de parametros totales con aproximadamente 3 000 millones activos por token. Lo publica mr-andrey-isachenko, un laboratorio de investigacion unipersonal, y no es un modelo entrenado desde cero: es el resultado de una cirugia de pesos sobre el checkpoint base (abliteracion y "unslop") empaquetada como kernels `.loom` y un manifiesto `model.json` con SHA-256 fijado, dirigida especificamente a sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El interes tecnico esta en dos frentes. Por un lado, la metodologia Tenet v3 (`H21` Strata Tier-Aware MoE Lancet y `H22` Coupled MTP/Looped Drafter Sync), que modifica selectivamente expertos del MoE conservando el 90,14 % de expertos intactos y manteniendo coherencia con la decodificacion especulativa (MTP). Por otro, el empaquetado: se verifica paridad binaria de layout al 100 % (0 diferencias de forma y `ggml_type`) contra el paquete de referencia `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`, lo que permite ejecutarlo como sustituto directo en ese runtime.

Es relevante ahora porque ejemplifica una tendencia emergente: checkpoints derivados y "saneados" (sin rechazos, con sesgos de estilo reducidos) distribuidos no como safetensors genericos sino como artefactos optimizados para un backend concreto de hardware. Su utilidad practica esta acotada a ese nicho: hardware Strix Halo con el runtime Loom, no GPU discretas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.6-35B-A3B), con MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35 000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3 000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el paquete deriva de un GGUF abliterado); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | Paquete `.loom` (kernels) + `model.json` / `model.json.lock`; derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con unos 35 000 millones de parametros totales y unos 3 000 millones activos por token, lo que permite inferencia con coste computacional de un modelo mucho menor. Sobre ese checkpoint, el autor aplica la cirugia Tenet v3: el componente `H21` (Strata Tier-Aware MoE Lancet) interviene de forma selectiva sobre los expertos del MoE segun su rango o "estrato", y el componente `H22` (Coupled MTP/Looped Drafter Sync) sincroniza el drafter de decodificacion especulativa con los pesos modificados para que la prediccion multiple de tokens siga siendo valida tras la cirugia. El resultado conserva el 90,14 % de expertos sin tocar.

No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el checkpoint base. La model card menciona tres datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) usados en el proceso de calibracion y evaluacion, no necesariamente en entrenamiento supervisado clasico. La innovacion destacable es la verificacion de paridad binaria de layout (0 diferencias de forma y `ggml_type` frente al paquete de referencia) y la preservacion de la coherencia del drafter especulativo tras modificar los pesos.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y ruso.
- Razonamiento matematico: la model card reporta 82,40 % en MATH-500.
- Razonamiento de nivel profesional: 74,60 % en MMLU-Pro (+1,68 pp respecto al base).
- Decodificacion especulativa con MTP integrada y sincronizada tras la cirugia de pesos.
- Ejecucion en memoria unificada de 128 GB via runtime AMD Loom (`loom-serve`).
- Capacidades "abliterated": se han eliminado o atenuado los rechazos del modelo base.
- Capacidades "unslop": se ha reducido el estilo generico o excesivamente prolijo del base.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en estaciones Strix Halo: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada mediante `loom-serve`, lo que permite servir un MoE de 35B sin GPU discreta.
- Sustitucion directa en pipelines Loom existentes: al garantizar paridad binaria de layout con el paquete de referencia, puede reemplazar a `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` sin cambios en el codigo de integracion.
- Razonamiento matematico asistido: con 82,40 % en MATH-500, es adecuado para tutoria o verificacion de derivaciones en entornos de investigacion.
- Evaluacion de tecnicas de cirugia de pesos: sirve como caso de estudio reproducible de la metodologia Tenet v3 para quienes investigan edicion de modelos MoE.
- Experimentacion con decodificacion especulativa: el componente `H22` permite estudiar como se mantiene la coherencia del drafter MTP cuando se alteran los pesos del modelo principal.
- Generacion de texto multilingue en ingles, chino y ruso: util para prototipos de traduccion o atencion al cliente en esos tres idiomas, con la advertencia de que no cubre castellano.
- Reproduccion de la cirugia sobre otros checkpoints: la CLI `tenet-lab` (Apache-2.0) permite aplicar el mismo proceso a modelos propios, incluso en una Colab T4 de 16 GB.

## Benchmarks y rendimiento

| Benchmark | Tenet-Qwen3.6-35B-A3B-Unslop-v3 | Base Qwen3.6-35B-A3B |
|---|---|---|
| MMLU-Pro | 74,60 % | 72,92 % (inferido de +1,68 pp) |
| MATH-500 | 82,40 % | no disponible |
| Expertos intactos | 90,14 % | no aplica |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria: disenado para 128 GB de memoria unificada (Ryzen AI Max+ 395). El tamano efectivo en memoria depende del nivel de cuantizacion GGUF del que deriva el paquete; no se especifica.
- GPU recomendadas: exclusivamente AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo convencionales por el diseno del runtime; el paquete esta atado a memoria unificada AMD.
- Despliegue: `hrx-loom==0.3.0` (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar y `loom-serve` para servir. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (aunque el autor calibra con vLLM OpenEvals y exporta LoRA GGUF via `tenet-lab`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | ~35B | ~3B | no disponible | MIT | Paquete `.loom` para Strix Halo |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B | ~3B | no disponible | no disponible en la informacion | Hugging Face, safetensors/GGUF |
| loom-fun/ggml-org-Qwen3.6-35B-A3B-loom | ~35B | ~3B | no disponible | MIT (kernels) | Paquete `.loom` de referencia |
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | ~35B | ~3B | no disponible | no disponible en la informacion | GGUF |

La comparativa se limita a variantes del mismo linaje porque no se dispone de datos de rendimiento de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina rechazos del modelo base, lo que puede producir contenido inseguro o inapropiado sin filtros; requiere moderacion externa en produccion.
- El "unslop" modifica el estilo de generacion; puede alterar el tono esperado en aplicaciones que dependian del comportamiento original.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Cobertura idiomatica limitada a ingles, chino y ruso; no hay soporte declarado de castellano.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones largas.
- Atado a hardware y runtime concretos (Strix Halo + `hrx-loom==0.3.0`); no es portable a otras plataformas sin trabajo adicional.
- Con solo 5 descargas y 0 likes, la validacion comunitaria es practicamente nula; tratar los benchmarks reportados como no verificados de forma independiente.
- La licencia MIT se aplica al paquete y a los kernels adaptados; conviene revisar la licencia del checkpoint base Qwen3.6-35B-A3B antes de uso comercial, ya que no se detalla en la informacion disponible.
- El autor calibra y evalua con vLLM OpenEvals sobre 3566 prompts, pero no publica la metodologia completa de evaluacion en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Checkpoint fuente (safetensors): https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- GGUF abliterado: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Paquete Loom de referencia: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime AMD Loom: https://loom-fun.dev
- Repositorio Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
