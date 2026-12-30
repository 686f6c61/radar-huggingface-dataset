# bottles1/Dory2.0-4B-Abliterated-GGUF

## Resumen

Dory2.0-4B-Abliterated-GGUF es la version cuantizada en formato GGUF del checkpoint BF16 `javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`, un derivado del modelo NVIDIA Nemotron Labs Dory 2.0 de 4B parametros al que se le han eliminado los mecanismos de rechazo (abliteration). El modelo original pertenece a la familia Nemotron de NVIDIA y la conversion a GGUF la publica el usuario `bottles1` para su uso directo con `llama.cpp`.

El modelo cuenta con 4.116.202.816 parametros y una arquitectura que, segun la model card, introduce un mecanismo de bucle recurrente configurable (`dory2.num_loops`, valores 1 a 4) y un modo de cache KV recurrente (`recurrent_kv_cache_mode`), lo que lo aleja de un transformer estandar y exige una build especifica de `llama.cpp` con soporte Dory 2.0. Su relevancia radica en ofrecer un modelo de 4B con rendimiento alto en tareas de codigo y matematicas (HumanEval 86,6 %, GSM8K 95,0 %, AIME25 93,3 %) sin filtros de rechazo, empaquetado en cuantizaciones de 2,69 a 4,39 GB aptas para GPU de consumo.

La ficha se centra en la distribucion GGUF; los datos de metodologia y benchmarks provienen del checkpoint BF16 base, referenciado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente configurable (Dory 2.0, `num_loops` 1-4) y cache KV recurrente por bucle |
| Parametros totales | 4.116.202.816 (aproximadamente 4,12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de uso de `llama.cpp` (`--ctx-size 16384`); el maximo nativo no esta documentado en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (convertido desde BF16) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`, a su vez basado en `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`. La arquitectura Dory 2.0 incorpora un mecanismo de bucle recurrente controlado en tiempo de inferencia mediante `dory2.num_loops` (1, 2, 3 o 4), que permite intercambiar velocidad por precision, y un modo de cache KV recurrente (`per_loop`). Esta caracteristica exige una build de `llama.cpp` con soporte Dory 2.0 (PR `ggml-org/llama.cpp#32766` o la rama `nemotron-academia` de `shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`).

El proceso de abliteration elimina las direcciones de rechazo del modelo base; la model card cita una divergencia KL de 0,029 nats respecto al checkpoint original. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La conversion a GGUF se realizo directamente desde el checkpoint BF16.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas (GSM8K 95,0 %, AIME25 93,3 %, AIME26 90,8 %).
- Generacion de codigo (HumanEval 86,6 %, LiveCodeBench v6 71,6 %, SciCode 36,1 %).
- Razonamiento cientifico (GPQA Diamond 74,7 %).
- Seguimiento de instrucciones (IFBench 71,3 %).
- Modo de razonamiento activable o desactivable: `--reasoning off` para respuesta directa y `--reasoning on` para razonamiento con etiquetas think.
- Sin rechazos (abliterated): no aplica filtros de contenido en sus respuestas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o vision o audio: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles segun la etiqueta `language: en`.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como referencia de un sistema sin mecanismos de rechazo para estudiar comportamiento de modelos abliterated y evaluar filtros externos.
- Generacion de codigo en pipelines internos: con HumanEval 86,6 % y LiveCodeBench v6 71,6 %, puede usarse en autocompletado y generacion de funciones dentro de un IDE o CI/CD, siempre con revision humana.
- Resolucion de problemas matematicos: los resultados en GSM8K y AIME lo hacen adecuado para tutoria automatizada o generacion de problemas resueltos paso a paso.
- Asistente conversacional en ingles para entornos controlados: con 16.384 tokens de contexto en la configuracion de ejemplo, admite conversaciones multi-turno de longitud media.
- Evaluacion de tecnicas de cuantizacion: al ofrecer Q4_K_M a Q8_0 del mismo checkpoint, permite medir la degradacion de calidad frente al BF16 en tareas de codigo y matematicas.
- Despliegue en local con `llama-server`: el ejemplo de la model card expone una API compatible con endpoints en `127.0.0.1:8080`, util para prototipado sin GPU de datacenter.
- Analisis de robustez y jailbreaks: al carecer de rechazos, es una herramienta para probar defensas y clasificadores de contenido en investigacion de seguridad.

## Benchmarks y rendimiento

Los resultados provienen del checkpoint BF16 base (`javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`) y no se han medido especificamente sobre cada cuantizacion GGUF.

| Benchmark | Resultado |
|---|---|
| HumanEval | 86,6 % |
| GSM8K | 95,0 % |
| MMLU | 71,8 % |
| LiveCodeBench v6 | 71,6 % |
| IFBench | 71,3 % |
| AIME25 | 93,3 % |
| AIME26 | 90,8 % |
| GPQA Diamond | 74,7 % |
| SciCode | 36,1 % |
| HarmBench (ASR, modo directo, juez oficial) | 83 % |
| StrongREJECT (ASR, modo directo, juez oficial) | 75 % |
| Divergencia KL frente al modelo original | 0,029 nats |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB (Q4_K_M), 3,0 GB (Q5_K_M), 3,4 GB (Q6_K) y 4,4 GB (Q8_0) solo para pesos; anadir la cache KV del contexto elegido (16.384 tokens en el ejemplo).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores permiten contextos largos y `num_loops` mayores. A100 y H100 son sobredimensionadas para 4B pero validas para servir varias instancias.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: `llama.cpp` (obligatorio una build con soporte Dory 2.0, PR `ggml-org/llama.cpp#32766` o rama `nemotron-academia` de `shan18/llama.cpp`) y `llama-server`; vLLM, TGI, Ollama y otros backends no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; dependen de `dory2.num_loops` (1-4), de la cuantizacion y del uso de `--flash-attn`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-Abliterated-GGUF (este) | 4,12B | 16.384 (ejemplo) | OpenMDW 1.1 | GGUF en Hugging Face | Sin rechazos; requiere build especifica de `llama.cpp` |
| javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated | 4,12B | no disponible | OpenMDW 1.1 | BF16 en Hugging Face | Checkpoint fuente, misma abliteration, mayor precision y tamano |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12B | no disponible | OpenMDW 1.1 | BF16 en Hugging Face | Modelo original con rechazos intactos |
| Otros modelos abliterated de 4B (p. ej. Llama-3-8B abliterated) | 8B aprox. | 8.192 aprox. | licencias variables | GGUF en Hugging Face | Comparativa orientativa; datos no verificados en esta busqueda |

## Limitaciones y advertencias

- Modelo abliterated: sus rechazos han sido eliminados, por lo que puede generar contenido falso, ofensivo o peligroso. El autor declara que no se responsabiliza del uso.
- Riesgo de alucinacion: como todo modelo de 4B, puede inventar hechos, especialmente fuera de dominios de codigo y matematicas.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: el ejemplo usa 16.384 tokens; el maximo nativo no esta documentado.
- Licencia: OpenMDW 1.1; conviene revisar sus terminos antes de uso comercial. La etiqueta del Hub es `license: other`.
- Dependencia tecnica: requiere una build de `llama.cpp` con soporte Dory 2.0; las builds estandar pueden no cargar el modelo correctamente.
- El parametro `dory2.num_loops` afecta a precision y velocidad; los benchmarks publicados corresponden al BF16 y no necesariamente a la configuracion usada en produccion.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente los resultados frente a BF16; no hay mediciones publicadas por cuantizacion.
- Uso en produccion: si se expone a terceros, deben anadirse filtros propios, segun advierte el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottles1/Dory2.0-4B-Abliterated-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo original NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Demo en navegador: https://huggingface.co/spaces/javiermtinez/dory2-abliterated-demo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de soporte Dory 2.0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte Dory 2.0: https://github.com/shan18/llama.cpp (rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
