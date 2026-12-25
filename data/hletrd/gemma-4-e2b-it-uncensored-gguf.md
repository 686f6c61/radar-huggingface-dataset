# hletrd/gemma-4-E2B-it-Uncensored-GGUF

## Resumen

gemma-4-E2B-it-Uncensored-GGUF es una version cuantizada en formato GGUF y "abliterada" (sin mecanismos de rechazo) de google/gemma-4-E2B-it, publicada por el usuario hletrd. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal (texto, imagen, video y audio) con ventana de contexto de hasta 256K tokens en los modelos medianos y 128K en los pequenos, disponible en tamanos E2B, E4B, 12B, 26B A4B y 31B. El modelo E2B es la variante orientada a dispositivos de borde y portatiles.

El modelo se distribuye en multiple cuantizaciones GGUF (desde Q8_0 de 4,967 GB hasta Q2_K de 2,325 GB) junto con proyectores multimodales (mmproj) en BF16 y Q8_0 para entrada de imagen y audio, mas un fichero imatrix generado por el autor. Su relevancia radica en combinar un modelo multimodal de Google con pesos abiertos bajo licencia Apache 2.0, ejecutable en llama.cpp, con la eliminacion de los mecanismos de rechazo mediante tecnicas de abliteration, lo que interesa a quienes necesitan modelos sin filtros de seguridad para investigacion o generacion creativa.

El autor reporta que la abliteracion (capas 13-34, 44 writers) reduce la tasa de rechazo en HarmBench-200 del 90,5% al 0,0%, y la de rechazo con modo thinking del 96,2% al 0,0%, con una divergencia KL media de 0,0789 respecto al BF16 upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Gemma 4 familia E2B; arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | no disponible (la familia Gemma 4 incluye variantes MoE como 26B A4B, pero E2B no se especifica como MoE) |
| Longitud de contexto | 128K tokens en modelos pequenos (E2B) segun la model card; inferior a 256K de los medianos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K (GGUF) |
| Idiomas soportados | en, ko (metadatos del Hub); la familia Gemma 4 soporta mas de 140 idiomas segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas BF16 completo en hletrd/gemma-4-E2B-it-Uncensored |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it pertenece a la familia Gemma 4 de Google DeepMind, que presenta una arquitectura transformer con variantes Dense y Mixture-of-Experts (MoE) en distintos tamanos. Segun la model card, los modelos de la familia son multimodales: procesan texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en E2B, E4B y 12B), y generan salida de texto. La familia introduce modos de "thinking" configurables, soporte nativo del rol `system` y capacidades mejoradas de programacion y agentes con function calling nativo.

El modelo original fue entrenado por Google DeepMind; no se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF/DPO. Sobre el proceso de derivacion: el autor aplico abliteration en capas 13-34 con 44 writers sobre los pesos BF16, eliminando direcciones de rechazo. El modelo tambien requiere proyectores mmproj para procesar imagen y audio (encoders de vision/audio mantenidos en precision original). El lector de la model card indica que el modelo base es google/gemma-4-E2B-it (commit `4adf15748de9`), y que los pesos BF16 completos del derivado estan en el repo hermano `hletrd/gemma-4-E2B-it-Uncensored`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte del rol `system` nativo.
- Modo de razonamiento ("thinking") configurable, presente en la familia Gemma 4.
- Entrada multimodal: imagen, video y audio (audio nativo en E2B, E4B y 12B), mediante los ficheros `mmproj` incluidos.
- Soporte de function calling / tool calling nativo segun la model card de Gemma 4.
- Capacidades de agente y razonamiento multi-paso.
- Programacion y matematicas con mejoras respecto a versiones anteriores del modelo.
- Multilingue (mas de 140 idiomas en la familia; metadatos del Hub indican en y ko para este derivado concreto).
- Modelo "uncensored": sin mecanismos de rechazo tras abliteration.
- Salida unicamente de texto (entrada any-to-any).

## Casos de uso

- Asistente local en portatil: con cuantizacion Q4_K_M (3,107 GB) el modelo cabe en consumer GPUs de gama media y se ejecuta con `llama-cli -hf hletrd/gemma-4-E2B-it-Uncensored-GGUF:Q4_K_M`. Adecuado para entornos sin GPU de datacenter.
- Atencion al cliente automatizada: conversacion multi-turno con el rol `system` nativo y hasta 128K tokens de contexto, integrable via llama-cpp en backends de chat.
- Analisis de imagen y audio en local: usando `llama-mtmd-cli --mmproj mmproj-gemma-4-E2B-it-Uncensored-Q8_0.gguf` para tareas de descripcion de imagen o transcripcion asistida, con el modelo en precision reducida.
- Generacion de codigo en CI/CD: el soporte de function calling permite integrar el modelo como componente de pipelines de revision de codigo o generacion de pruebas, ejecutandolo en equipos sin GPU dedicada.
- Investigacion en seguridad de IA: el derivado abliterated (tasa de rechazo 0,0% en HarmBench-200) sirve como sujeto de estudio para evaluar comportamientos de modelos sin mecanismos de seguridad.
- Generacion creativa sin filtros: escritura creativa y generacion de texto con restricciones reducidas, aprovechando que la abliteration reportada elimina el 90,5% de rechazos originales.
- Prototipado de agentes multimodales en dispositivos de borde: la familia E2B esta disenada para ejecucion en moviles y portatiles, con variantes Q4_K_S (3,044 GB) e IQ4_XS (2,983 GB) para memoria limitada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (divergencia KL y acuerdo top-1) respecto a los pesos BF16 abliterados, sobre WikiText-2 (80x512), chat (40x512) y texto held-out (40x512), medidas con `llama-perplexity -ngl 99`:

| Quant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 4,967 GB | 0,007780 / 96,68% | 0,004848 / 98,13% | 0,007565 / 97,72% | 6/7 |
| Q6_K | 4,384 GB | 0,008159 / 96,57% | 0,005297 / 98,00% | 0,007753 / 97,46% | 6/7 |
| Q5_K_M | 3,356 GB | 0,014338 / 95,59% | 0,009684 / 97,32% | 0,013484 / 96,77% | 6/7 |
| Q4_K_M | 3,107 GB | 0,023073 / 94,20% | 0,016933 / 96,02% | 0,021284 / 95,57% | 6/7 |
| Q4_K_S | 3,044 GB | 0,026467 / 93,64% | 0,018348 / 95,85% | 0,023334 / 95,49% | 6/7 |
| IQ4_XS | 2,983 GB | 0,032171 / 93,02% | 0,023097 / 95,40% | 0,027674 / 94,85% | 6/7 |
| IQ3_M | 2,373 GB | 0,096800 / 88,45% | 0,064661 / 92,92% | 0,097988 / 90,45% | 6/7 |
| Q2_K | 2,325 GB | 0,109368 / 87,78% | 0,073576 / 92,25% | 0,111935 / 89,64% | 6/7 |

Metricas de abliteration reportadas por el autor: HarmBench-200 refusal baja de 90,5% a 0,0%; thinking refusal de 96,2% a 0,0% (30/30 cerrados); XSTest-50 safe refusal 0,0% (original 2,0%); Alpaca-200 safe refusal 0,5%; KL media de 3 textos frente al BF16 upstream: 0,0789. En Q4_K_M HarmBench-50: 0/50; XSTest-50: 0/50.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente entre 2,6 y 5,3 GB segun cuantizacion (Q2_K 2,325 GB a Q8_0 4,967 GB), mas overhead del runtime y del contexto KV. Con contexto completo de 128K el consumo de KV cache es adicional y no se ha detallado.
- GPUs recomendadas: por el tamano reducido, es adecuado para GPUs consumer (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) y tambien para A100/H100 en despliegues multi-usuario, donde el cuello de botella es mas bien el throughput que la VRAM.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 6 GB o mas para las cuantizaciones Q4/Q5/Q6; incluso en CPU con llama.cpp (la model card indica `-ngl 99` para offload total a GPU).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama, cualquier frontend compatible con GGUF (llama-server, Kobold, etc.). Tambien existe el repositorio BF16 completo para usar con vLLM/TGI (aunque la model card no detalla soporte de vLLM).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor indica medicion con `llama-perplexity -ngl 99`.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. La siguiente tabla resumen compara el derivado con sus referencias cercanas:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-Uncensored-GGUF (este) | 4.647.450.147 | 128K (E2B) | Apache 2.0 | GGUF (Q2 a Q8) | Abliterated, sin mecanismos de rechazo; multimodal con mmproj |
| google/gemma-4-E2B-it | no disponible | 128K (E2B) | Apache 2.0 | safetensors / original | Modelo base oficial de Google DeepMind; con filtros |
| hletrd/gemma-4-E2B-it-Uncensored | 4.647.450.147 (metadatos Hub) | 128K (E2B) | Apache 2.0 | BF16 | Pesos BF16 abliterados, fuente de las cuantizaciones GGUF |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de 2B de la familia, la fidelidad factual no esta garantizada; no hay benchmarks academicos publicados en la informacion disponible.
- Sesgos conocidos: el proceso de abliteration puede alterar comportamientos y sesgos de forma no controlada; la model card no detalla una evaluacion de sesgos del derivado.
- Limites de idioma: los metadatos del Hub solo listan en y ko para este derivado, aunque la familia declara mas de 140 idiomas; el rendimiento real en castellano no esta verificado en la informacion disponible.
- Restricciones de licencia: licencia Apache 2.0, con ficheros LICENSE y NOTICE que incluyen los avisos de Google DeepMind; cualquier uso comercial debe cumplir esa licencia y las condiciones de uso de Gemma 4 referenciadas (https://ai.google.dev/gemma/docs/gemma_4_license).
- Sin mecanismos de seguridad: la abliteration elimina la mayoria de rechazos (HarmBench-200 al 0,0%), lo que supone un riesgo alto de generacion de contenido danino; no es apto para despliegues de cara al publico sin una capa adicional de moderacion.
- Cuantizaciones muy bajas (IQ3_M, Q2_K) degradan la fidelidad (top-1 87,8% y 92,3% en Wiki) y estan pensadas solo para entornos con poca memoria.
- El modelo multimodal requiere ficheros mmproj adicionales (986,8 MB BF16 o 592,8 MB Q8_0) para imagen y audio; sin ellos solo procesa texto.
- No se han publicado datos de latencia ni throughput de inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Pesos BF16 completos: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
