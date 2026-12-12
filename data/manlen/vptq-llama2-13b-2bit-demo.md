# manlen/vptq-llama2-13b-2bit-demo

## Resumen

VPTQ 2-bit demo es un paquete de despliegue offline que contiene dos modelos Llama-2 (13B y 7B) cuantizados a 2 bits mediante VPTQ (Vector Post-Training Quantization), una tecnica de cuantizacion post-entrenamiento basada en cuantizacion vectorial por codebooks. Lo publica el usuario manlen en Hugging Face y no es una release oficial ni de Meta ni de Microsoft, aunque reutiliza el codigo de VPTQ de Microsoft Research y pesos base de NousResearch.

El objetivo del paquete es demostrar que un Llama-2-13B puede ejecutarse en una GPU consumer con apenas 8 GB de VRAM, reduciendo el peso de los tensores FP16 de 24,24 GiB a 3,63 GiB. Para compensar la perdida de precision del 2-bit, el autor aplica una recuperacion supervisada de las filas no/yes del LM head sobre BoolQ (SuperGLUE), con 10.240 parametros ajustados en el caso del 13B y 8.192 en el 7B.

Es relevante ahora porque muestra un flujo completo de cuantizacion extrema reproducible: ZIP de 10,43 GB con entorno Python 3.12, Torch 2.8 y Transformers 4.46.3, un script `one_click.sh` y evaluacion completa sobre las 3.270 preguntas de BoolQ. La ficha se centra en el modelo 13B, que es el referenciado en el ID del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), capas lineales cuantizadas con VPTQ |
| Parametros totales | 13B (modelo principal del repo); el paquete incluye tambien un 7B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-2-13b-hf) |
| Tipos de cuantizacion | VPTQ 2-bit en capas lineales; embeddings y LM head en FP16 |
| Idiomas soportados | Ingles (segun model card; Llama-2 base multilingue no declarado) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (repo), empaquetado en ZIP de despliegue con entorno offline |
| Presupuesto de bits | ~2,0163 bit/peso en lineales; ~2,3688 bit/peso contando embedding/head FP16 (13B) |
| Modelo base | NousResearch/Llama-2-13b-hf (y Llama-2-7b-hf para el segundo modelo) |
| Tamano del repo | 29,1 GB (ZIP de despliegue: 10.430.950.909 bytes) |

## Arquitectura y entrenamiento

El modelo es un Llama-2-13B estandar (transformer decoder-only con atencion causal, RoPE y SwiGLU) cuyas capas lineales se sustituyen por capas VPTQ. VPTQ es una tecnica de cuantizacion vectorial post-entrenamiento que agrupa pesos en vectores y los representa mediante codebooks compartidos, con indices y residuales cuantizados, alcanzando presupuestos de 2 bits por peso. El paquete fija el codigo de Microsoft VPTQ en la revision `5a8dfb93d2a7475151f66c559a44e057fe5322f9`.

No hay entrenamiento desde cero ni RLHF/DPO. El unico ajuste es una recuperacion supervisada de las filas `no`/`yes` del LM head sobre BoolQ: 10.240 parametros en el 13B, con splits de 7.379 preguntas de train y 2.048 de dev, verificando que no hay solapamiento por hash con la validacion oficial. Los codebooks, indices y demas pesos permanecen congelados. El autor documenta que la version sin adaptar daba 76,4220% en BoolQ y que la adaptada sube a 81,0398%, y advierte que el PPL de WikiText2 objetivo del paper (5,32) no se ha reproducido: el modelo adaptado queda en ~5,615.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Llama-2-13B.
- Clasificacion binaria de preguntas (si/no) mediante comparacion de logits de las filas `no`/`yes` del LM head, con recuperacion especifica para BoolQ.
- Razonamiento basico y respuesta a preguntas de sentido comun, con la precision degradada propia de un 2-bit.
- Inferencia offline completa: el ZIP incluye Python 3.12.12, Torch 2.8.0+cu128, Transformers 4.46.3, datos de evaluacion y scripts.
- Modo de generacion opcional con `--generate` (no activado por defecto).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue no garantizada: la model card declara solo `en`.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el paquete permite reproducir la comparativa FP16 vs 2-bit sobre las 3.270 preguntas de BoolQ con `bash one_click.sh --full`, util para investigar el impacto de VPTQ en tareas de clasificacion.
- Despliegue en GPUs de gama media o consumer: con 8 GB de VRAM y 16 GB de RAM host se puede cargar el 13B cuantizado (3,63 GiB de pesos residentes), lo que habilita prototipos en estaciones de trabajo modestas.
- Docencia y formacion en cuantizacion: el ZIP autocontenido evita instalar Python, PyTorch o Conda y sirve para demostrar en clase el flujo completo de un modelo cuantizado.
- Entornos air-gapped: al no requerir red tras la descarga, encaja en laboratorios o servidores aislados donde no se puede acceder a Hugging Face.
- Benchmarking de infraestructura: el script `watch_gpu.sh` y las mediciones de memoria de proceso (27,02 → 6,80 GiB en 13B) permiten comparar GPUs (H200, B200) en cargas de inferencia con modelos cuantizados.
- Clasificacion binaria de preguntas en ingles a bajo coste: para pipelines donde baste una respuesta si/no sobre texto corto, el modelo adaptado a BoolQ ofrece ~81% de accuracy con una huella de VRAM muy reducida.
- Prototipado de asistentes conversacionales en ingles: aunque no esta afinado para dialogo, el Llama-2 base subyacente puede generar texto con `--generate` para pruebas de concepto.

## Benchmarks y rendimiento

| Modelo | BoolQ oficial (Meta) | FP16 local | 2-bit + recuperacion | VRAM pesos FP16 → 2-bit | VRAM proceso FP16 → 2-bit |
|---|---:|---:|---:|---:|---:|
| Llama-2-13B | 81,70% | 80,4893% | 81,0398% | 24,24 → 3,63 GiB | 27,02 → 6,80 GiB |
| Llama-2-7B | 77,40% | 77,7676% | 78,3486% | 12,55 → 2,04 GiB | 14,88 → 4,65 GiB |

Notas: evaluacion completa de 3.270 preguntas, SDPA, batch=8, comparacion de logits no/yes, sin BOS ni plantilla de chat. Mediciones de 13B en H200 y de 7B en B200, cada par FP16/2-bit en la misma GPU. El 7B upstream sin recuperacion daba 71,3456%. Tiempo de worker en B200: ~12,90 s (13B) y ~4,08 s (7B) para la demo corta. No hay benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible, y el PPL de WikiText2 (~5,615) no alcanza el 5,32 del paper.

## Requisitos de hardware

- VRAM minima recomendada: 8 GB (al menos 7 GiB libres al arrancar); el 13B cuantizado ocupa 3,63 GiB de pesos y 6,80 GiB de pico de proceso.
- RAM host: 16 GB; disco libre: 40 GB.
- GPU validadas: H200 (13B) y B200 (7B); RTX 4090 (24 GB) se considera suficiente pero no se ha medido.
- Sistema: Linux x86_64, glibc >= 2.28, driver NVIDIA funcional; no requiere sudo, Conda ni Docker.
- Despliegue: paquete propietario con `one_click.sh` sobre Torch 2.8 + Transformers 4.46.3; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. Los pesos safetensors podrian cargarse con el runtime VPTQ de Microsoft, aunque no se detalla en la model card.
- Latencia: ~12,90 s (13B) y ~4,08 s (7B) por demo corta en B200, sin incluir instalacion ni arranque del proceso padre.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | BoolQ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VPTQ Llama-2-13B 2-bit (este) | 13B | VPTQ 2-bit + recuperacion BoolQ | no disponible | 81,04% | Llama 2 | HF (repo de autor) |
| Llama-2-13B FP16 (NousResearch) | 13B | FP16 | no disponible | 80,49% (local) | Llama 2 | HF oficial |
| VPTQ-community Llama-2-7B 2-bit | 7B | VPTQ 2-bit | no disponible | 71,35% (antes de recuperacion) | Llama 2 | HF (VPTQ-community) |
| GPTQ/AWQ Llama-2-13B 4-bit | 13B | 4-bit GPTQ/AWQ | no disponible | no disponible | Llama 2 | HF (multiples autores) |

La comparativa se limita a los datos publicados por el autor; no hay resultados de alternativas 4-bit en la informacion proporcionada.

## Limitaciones y advertencias

- El 2-bit degrada la precision fuera de BoolQ: el autor advierte explicitamente que la recuperacion no garantiza menos de 2 puntos de caida en tareas zero-shot, y que la prueba negativa en PIQA no supero el umbral fijado.
- El PPL de WikiText2 (~5,615) no alcanza el objetivo del paper (5,32); no es una reproduccion exacta de la receta VPTQ.
- El ajuste se limita a 10.240 parametros (13B) y 8.192 (7B); el resto del modelo queda congelado y puede conservar sesgos de Llama-2 (genero, raza, religion, etc.).
- Riesgo de alucinacion propio de Llama-2-13B, agravado por la cuantizacion extrema.
- Solo se declara ingles; el multilingue de Llama-2 no esta verificado en esta version.
- Licencia Llama 2 Community License: restricciones de uso comercial (umbral de 700 millones de usuarios mensuales) y prohibiciones de uso contempladas en USE_POLICY.md; no es una licencia open source pura.
- Repo de autor individual, sin publicacion oficial de Meta ni Microsoft; 0 descargas y 0 likes en el momento de la ficha, sin garantia de mantenimiento.
- El paquete esta pensado para Linux x86_64 y no se ha probado en RTX 4090; el rendimiento en otras GPU puede diferir.
- No hay integracion documentada con servidores de inferencia estandar (vLLM, TGI) ni con formatos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manlen/vptq-llama2-13b-2bit-demo
- Paper VPTQ: https://arxiv.org/abs/2409.17066
- Codigo VPTQ de Microsoft: https://github.com/microsoft/VPTQ
- Modelo base 13B: https://huggingface.co/NousResearch/Llama-2-13b-hf
- Modelo base 7B: https://huggingface.co/NousResearch/Llama-2-7b-hf
- Pesos 7B upstream: https://huggingface.co/VPTQ-community/Llama-2-7b-hf-v6-k4096-0-ft
- Paper Llama 2 (tabla 20, resultados BoolQ): https://ar5iv.labs.arxiv.org/html/2307.09288#A1.T20
- Descarga del ZIP: https://huggingface.co/manlen/vptq-llama2-13b-2bit-demo/resolve/main/vptq-2bit-deploy.zip
- Checksum SHA256: https://huggingface.co/manlen/vptq-llama2-13b-2bit-demo/resolve/main/vptq-2bit-deploy.zip.sha256
