# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de inferencia en formato AMD Loom (`hrx-loom`) derivado de Qwen/Qwen3.8-Flash-Next, un modelo MoE de 125B de parametros totales con aproximadamente 6B activos (denominacion A6B). Lo publica el usuario mr-andrey-isachenko (Tenet Lab) y se distribuye como un conjunto de programas kernel `.loom` mas un manifiesto `model.json` con hashes SHA-256, orientado especificamente a equipos con memoria unificada de 128 GB AMD Ryzen AI Max+ 395 ("Strix Halo", arquitectura `gfx1151`).

El modelo aplica la cirugia propietaria "Tenet v3 H21 + H22": una intervencion de subespacio que preserva la norma sobre los expertos del MoE (el autor declara un 90,16 % de expertos sin tocar y 0,0 de deriva en router, Engram y HC) combinada con una sincronizacion del borrador MTP para decodificacion especulativa (KL de MTP reducida un 57,49 %). Ademas incorpora un ajuste "Unslop v3" orientado a reducir el estilo generico de los modelos ajustados.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 125B en un unico equipo de escritorio con GPU integrada de 128 GB de memoria unificada, algo inviable con GPUs de consumo convencionales. La licencia es MIT y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.8-Flash-Next), con MTP para decodificacion especulativa |
| Parametros totales | 125B |
| Parametros activos | ~6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (paridad binaria de layout verificada frente a `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | AMD Loom (`.loom` + `model.json` / `model.json.lock`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 125B de parametros totales y unos 6B activos por token. Sobre esa base, Tenet Lab aplica dos intervenciones: `H21` (Strata Tier-Aware MoE Lancet), una cirugia de subespacio bi-proyectada que preserva la norma y actua de forma selectiva sobre los expertos del MoE, y `H22` (Coupled MTP/Looped Drafter Sync), que alinea el borrador de decodificacion especulativa con el modelo principal. El autor reporta que el 90,16 % de los expertos queda intacto y que no hay deriva en router, Engram ni HC, con una reduccion del 57,49 % en la KL del MTP.

El ajuste "Unslop v3" se apoya en tres conjuntos de datos declarados: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. Este ultimo sugiere entrenamiento con RLVR (refuerzo con recompensa verificable) sobre tareas de SQL e incidentes. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La decodificacion especulativa con MTP es la innovacion tecnica principal del paquete.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (soporte declarado en la CLI de Tenet, que se anuncia como "`think`-safe").
- Decodificacion especulativa mediante MTP sincronizado (H22), pensada para acelerar la generacion en Strix Halo.
- Capacidad multimodal: el paquete se descarga con la etiqueta `vision-mtp`, lo que indica soporte de vision junto al borrador MTP.
- Tareas de SQL e incidentes: el dataset `Tenet-Incident-SQL-RLVR` apunta a entrenamiento especifico en consultas SQL y analisis de incidentes.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local de un modelo de 125B en un unico equipo: con 128 GB de memoria unificada en un Ryzen AI Max+ 395, el paquete Loom permite servir el modelo sin GPU dedicada de datacenter, usando `loom-serve` con el dispositivo `amdgpu://`.
- Asistente de codigo y SQL en estacion de trabajo: el ajuste con RLVR sobre incidentes SQL y el soporte de tres idiomas lo hacen adecuado para generar y depurar consultas en entornos donde no se puede enviar codigo a la nube.
- Generacion acelerada con decodificacion especulativa: el borrador MTP sincronizado (H22) reduce la latencia de generacion en hardware AMD integrado, donde el ancho de banda de memoria es la restriccion principal.
- Analisis de imagenes y documentos: la variante `vision-mtp` permite procesar capturas, diagramas o documentos escaneados junto con texto en el mismo equipo.
- Entornos aislados o air-gapped: al ser un paquete local con manifiesto SHA-256 y licencia MIT, encaja en despliegues sin conexion donde se exige verificar la integridad de los pesos.
- Reproduccion de la cirugia sobre modelos propios: la CLI `tenet-lab` (Apache-2.0) permite aplicar el mismo procedimiento H21/H22 a checkpoints y merges propios, incluso en una T4 de 16 GB en 4 bits.
- Evaluacion de seguridad y SQL: el ecosistema incluye el benchmark `SecGym-Eval`, util para medir el comportamiento del modelo en tareas de seguridad e incidentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de la cirugia: 90,16 % de expertos sin modificar, 0,0 de deriva en router/Engram/HC y una reduccion del 57,49 % en la KL del MTP. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones publicadas.

## Requisitos de hardware

- VRAM/memoria: el paquete esta disenado para 128 GB de memoria unificada (Ryzen AI Max+ 395, "Strix Halo", `gfx1151`). El tamano exacto de los pesos en disco no esta disponible (el repo figura con 0,0 GB, probablemente por el uso de ficheros externos o LFS).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. No se declara soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamano de 125B; el objetivo es la APU Strix Halo.
- Despliegue: `hrx-loom==0.3.0` (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar y `loom-serve` para servir. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto, aunque los pesos derivan de GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP esta pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B totales / ~6B activos | no disponible | MIT | Hugging Face (paquete Loom) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | no disponible | no disponible | Hugging Face |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | 125B totales / ~6B activos | no disponible | MIT (kernels) | Hugging Face (paquete Loom) |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 (GGUF) | 125B totales / ~6B activos | no disponible | MIT | Hugging Face (GGUF) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD Strix Halo (`gfx1151`) y a la version `hrx-loom==0.3.0`; no es portable a CUDA ni a GPUs convencionales sin conversiones adicionales.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Solo se declaran tres idiomas (en, zh, ru); el espanol no figura entre los soportados.
- El ajuste "Unslop" y la cirugia H21/H22 son procedimientos del autor sin evaluacion independiente publicada; el riesgo de alucinacion y los sesgos no estan medidos.
- El repo figura con 0,0 GB y 541 descargas, sin likes: la adopcion es muy baja y la trazabilidad de los pesos depende del manifiesto SHA-256 del propio autor.
- La licencia MIT cubre los kernels adaptados de `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`; conviene verificar las condiciones de la licencia del modelo base Qwen3.8-Flash-Next antes de uso comercial.
- El soporte de tool calling, agentes y multi-step reasoning no esta confirmado en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Kernels Loom de referencia: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- AMD Loom: https://loom-fun.dev
- DOI (informe de sistemas): https://doi.org/10.5281/zenodo.24845085
- DOI (paper v4): https://doi.org/10.5281/zenodo.24945467
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
