# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una version comprimida y cuantizada en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B de Alibaba, publicada por el usuario mr-andrey-isachenko bajo el paraguas del proyecto Tenet. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text al que se le ha aplicado una poda de expertos enrutados (de 256 a 112 por capa, en las 40 capas del backbone) que reduce el total de parametros de 35,95B a 17,37B, manteniendo aproximadamente 3B de parametros activos por token.

El objetivo es claro: hacer caber un MoE de calidad en GPUs de consumo de 12-16 GB y en Macs de Apple Silicon de 16 GB, sin necesidad de offload por PCIe. Para ello se combina la poda REAP con destilacion forward-KL desde el profesor original y una cuantizacion calibrada especifica (CKA-GGUF) que deja los routers de expertos en F32 y los expertos compartidos en Q8_0. El autor declara una retencion del 96,5% de la precision del modelo original en matematicas y codigo.

Es relevante ahora porque demuestra un patron replicable de compresion de MoEs de ultima generacion que conserva capacidades clave (tool calling, vision, decodificacion especulativa con MTP) en hardware asequible, y porque la ficha tecnica y los artefactos de reproducibilidad (imatrix, perfil de activaciones, informes por capa) estan publicados de forma abierta bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion estandar, 40 capas backbone + bloque NextN MTP (blk.40); proyector de vision multimodal |
| Parametros totales | 16.920.781.952 segun metadatos del Hub; 17,37B segun la model card (antes de podar: 35,95B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (10,46 GB / 9,74 GiB), CKA-IQ3_M (7,76 GB / 7,23 GiB); routers de expertos en F32, expertos compartidos en Q8_0; proyector de vision mmproj en F16 (0,90 GB) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE multimodal con 40 capas de backbone y un bloque adicional NextN de prediccion multi-token (MTP) para decodificacion especulativa. Sobre esa base el autor aplica una compactacion REAP calibrada por activaciones: se podan los expertos enrutados de 256 a 112 por capa en las 40 capas del backbone, manteniendo intacto el bloque MTP. El resultado baja el total de parametros de 35,95B a 17,37B (-51,69%) sin tocar los expertos compartidos ni los routers (ffn_gate_inp se mantienen en F32).

A la poda le sigue una destilacion forward-KL con el profesor top-64, y sobre el modelo resultado se genera una cuantizacion CKA-GGUF calibrada con una matriz de importancia (imatrix.dat) construida a partir de datos multi-dominio: prosa, matematicas, AST de Python y diffs unificados. El pipeline incluye tambien un ajuste "Terse-Unslop" orientado a reducir rechazos falsos y sesgos de respuesta excesiva ("low-overrefusal", "false-refusal-calibration"). El proyector de vision multimodal (mmproj-model-f16.gguf) se ha mantenido sin deriva respecto al original, de modo que el modelo sigue siendo capaz de procesar imagenes y realizar inferencia image-text-to-text.

## Capacidades

- Generacion de texto conversacional con soporte multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K reportado en 91,67 con Q4_K_M y 0-shot).
- Generacion y reparacion de codigo (HumanEval Pass@1 de 91,67 con Q4_K_M).
- Capacidades de vision: inferencia image-text-to-text con proyector mmproj en F16.
- Decodificacion especulativa con bloque NextN MTP (drafter integrado).
- Orientacion a seguridad de aplicaciones y DevSecOps (tags appsec, devsecops, SecGym-Eval).
- Calibracion de rechazos ("low-overrefusal", "false-refusal-calibration") para evitar denegaciones innecesarias.
- Soporte multilingue en ingles, chino y ruso.
- Compatibilidad con tool calling a traves de los formatos estandar de llama.cpp/Ollama/LM Studio (no se detalla el mecanismo en la model card).
- Modo "terse" para respuestas concisas.

## Casos de uso

- Asistente de codigo en equipo local: el modelo mantiene Pass@1 de 91,67 en HumanEval con Q4_K_M, por lo que puede actuar como autocompletado y generacion de funciones integrandose en editores o pipelines de CI/CD sin depender de la nube.
- Revision de codigo y deteccion de vulnerabilidades en entornos air-gapped: los tags appsec y devsecops y el benchmark SecGym-Eval lo orientan a tareas de analisis estatico y revision de cambios en diff, ejecutandose en una GPU de consumo.
- Razonamiento matematico y resolucion de ejercicios: con GSM8K en 91,67 (0-shot) es util como tutor o validador de pasos en aplicaciones educativas.
- Atencion al cliente automatizada en varias lenguas: soporta conversaciones multi-turno en ingles, chino y ruso, aunque la model card no detalla la ventana de contexto maxima.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal F16, puede describir capturas, extraer texto de imagenes y responder preguntas sobre diagramas o pantallazos.
- Prototipado edge en Mac de 16 GB: la variante IQ3_M (7,23 GiB) cabe en un MacBook con Apple Silicon y permite ejecuciones locales de un MoE con 3B activos sin offload.
- Servidor interno de inferencia con llama.cpp o LM Studio: al estar en GGUF con soporte de Ollama y endpoints compatibles, es desplegable detras de un gateway interno para tareas de clasificacion, resumen y generacion.
- Evaluacion de seguridad defensiva con SecGym-Eval: el modelo esta orientado a tareas de DevSecOps, lo que permite usarlo como baseline en laboratorios de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por Hugging Face):

| Benchmark | Metrica | Valor | Checkpoint | Observaciones |
|---|---|---|---|---|
| GSM8K | Accuracy 0-shot | 91,67 | CKA-Q4_K_M | Benchmark Tenet v4, llama.cpp CUDA |
| HumanEval | Pass@1 | 91,67 | CKA-Q4_K_M | Benchmark Tenet v4, llama.cpp CUDA |

El autor reporta una retencion del 96,5% de la precision del Qwen3.6-35B-A3B original para CKA-Q4_K_M y del 93,9% para CKA-IQ3_M. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, vision multimodal ni el resto de la ablacion (la model card la menciona pero el contenido se corta en la extraccion).

## Requisitos de hardware

- VRAM para inferencia (estatica, sin offload): 9,74 GiB con CKA-Q4_K_M; 7,23 GiB con CKA-IQ3_M; sumar 858 MiB si se carga el proyector de vision F16.
- GPU recomendadas: cualquier GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090, RTX A6000) o una Mac de Apple Silicon de 16 GB. Las GPUs de 10-12 GB pueden usar IQ3_M.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con Q4_K_M y en 10-12 GB con IQ3_M. La model card indica explicitamente "12-16 GB consumer GPUs and 16 GB Apple Silicon Macs".
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; existe un notebook de Colab de un clic para T4 y un CLI `tenet-lab` con subcomandos `fit`, `inspect` y `compact`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa via MTP se declara activa y puede reducir latencia respecto a decodificacion estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 17,37B | ~3B | no disponible | GSM8K 91,67; HumanEval 91,67 | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact (mismo proyecto) | 16B | ~3B | no disponible | no disponible | no disponible | GGUF (~10,1 GiB) |
| Tenet-Gemma-4-14B-A4B-Compact | 14B | ~4B | no disponible | no disponible | no disponible | GGUF (~9,7 GiB) |

La comparativa con el modelo base y las otras variantes del proyecto Tenet se apoya en los datos publicados en la propia model card; para el resto de modelos similares (por ejemplo otros MoE podados de la familia Qwen3.6) no hay informacion suficiente en la busqueda.

## Limitaciones y advertencias

- Los resultados de GSM8K y HumanEval son autoinformados por el autor y estan marcados como `verified: false`; conviene reproducirlos en el entorno de despliegue.
- La poda REAP puede degradar capacidades especificas que no esten bien representadas en los benchmarks (por ejemplo, lenguajes distintos de en/zh/ru o tareas de razonamiento largo).
- La ventana de contexto no se ha publicado en la model card; para usos con historial largo o documentos extensos hay que medirla empiricamente.
- Riesgo de alucinacion inherente a modelos de su tamano; los expertos compartidos en Q8_0 y routers en F32 reducen el impacto de la cuantizacion, pero no lo eliminan.
- El ajuste "Terse-Unslop" reduce los rechazos, lo que puede traducirse en respuestas menos cautas en contextos sensibles; conviene revisar filtros en aplicaciones de seguridad o contenido.
- La licencia Apache-2.0 se hereda del modelo base; es compatible con uso comercial, pero verificar terminos de Qwen3.6-35B-A3B por si hubiera condiciones adicionales no reflejadas aqui.
- El modelo depende de llama.cpp y del soporte de los tags MoE, MTP y proyector multimodal; versiones antiguas de llama.cpp pueden no cargar el bloque MTP ni el mmproj.
- El autor es un usuario particular (mr-andrey-isachenko / tenet-lab); la documentacion remite a su repo de GitHub y a papers en Zenodo, no a documentacion oficial de Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repo SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
