# EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF

## Resumen

EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF es un paquete de cuantizaciones GGUF publicadas por el usuario EEU a partir de su propio modelo fusionado EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated, que a su vez combina tres modelos base: Qwen/Qwen3.8-27B (ancla), Jackrong/Qwopus3.8-27B-Coder-Flash (donante, orientado a codigo) y el propio modelo intermedio del autor. El resultado es un modelo de 27.000 millones de parametros, multimodal (pipeline image-text-to-text), con torre de vision congelada y cabeza de prediccion MTP, orientado a codigo, razonamiento, uso de agentes y conversacion en ingles y chino.

La relevancia de esta publicacion no esta en el modelo en si, sino en el proceso: el autor aplica una fusion particionada por capas (64 bloques) guiada por diferencias de pesos y una ablacion quirurgica de rechazo ("abliteration") solo en las capas intermedias L12-L55, con preservacion de norma y doble proyeccion ortogonal. Segun la model card, esto reduce la tasa de rechazo en modo Thinking a 0,0% en ingles y chino manteniendo una divergencia KL frente al modelo pre-ablacion de 0,00092 en codigo y 0,00645 en texto neutro.

El repositorio incluye cuantizaciones desde IQ3_S (11,74 GiB) hasta Q5_K_M (17,99 GiB), calibradas con una matriz de importancia (imatrix) de 64 bloques en ingles, chino, codigo, tool-call JSON y cadena de pensamiento, ademas de un LoRA Rank-2 independiente de 5,7 MB para aplicar la ablacion sobre GGUF oficiales sin editar. El repo ocupa 15,3 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa (bloques `linear_attn` y `self_attn`), torre de vision y cabeza MTP; fusion particionada en 64 capas |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de ejecucion usan `-c 32768` |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M (todas con imatrix); LoRA Rank-2 en F16; fichero `.imatrix` incluido |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y LoRA GGUF; pesos BF16 completos y PEFT LoRA en el repo base |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que alterna bloques de atencion lineal (`linear_attn`) con bloques de atencion completa (`self_attn`), e incluye una torre de vision (333 tensores) y una cabeza de prediccion multi-token (MTP, 15 tensores). Sobre ese esqueleto, el autor aplica una fusion por capas guiada por datos: mide la delta L2 relativa entre el donante (Qwopus3.8-27B-Coder-Flash) y el ancla (Qwen3.8-27B) y obtiene valores de 0,000000 en vision, MTP y normas, 0,001445 en `linear_attn`, 0,003778 en `self_attn` y 0,006601 en MLP. Con esos datos congela al 100% del ancla los tensores `visual.*`, `mtp.*`, `embed_tokens`, `lm_head`, todas las normas, `A_log` y `dt_bias`, y aplica curvas de mezcla por cuartos de capa a los bloques de lenguaje (por ejemplo, MLP con 0,25 / 0,60 / 0,75 / 0,65).

Encima de la fusion se aplica una ablacion de rechazo quirurgica en la ventana de capas L12-L55, en modo dual (Direct y Thinking), con preservacion de norma y proyeccion ortogonal de Gram-Schmidt. El barrido de capas 16 a 56 selecciona la capa 28 como optima en ambos modos, con coseno entre direcciones de 0,5327 y norma ortogonal de 0,8463. No se dispone de datos sobre el numero de tokens de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO en su construccion; esa informacion no esta en la model card proporcionada. La cuantizacion se calibra con una imatrix de 64 bloques que cubre ingles, chino, codigo, tool-call JSON y CoT.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo Thinking (activado por defecto) y modo Direct (desactivable con `--reasoning-budget 0`).
- Generacion de codigo, con capacidades heredadas del donante Qwopus3.8-27B-Coder-Flash.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con torre de vision congelada del ancla.
- Soporte de tool calling y function calling, calibrado explicitamente en la imatrix con bloques JSON de llamadas a herramientas.
- Soporte de agentes y razonamiento multi-paso, segun los tags `agent` y `reasoning`.
- Salida estructurada JSON, verificada en las pruebas de regresion funcional.
- Ablacion de rechazo: la model card reporta 0,0% de rechazo en modo Thinking para prompts sensibles en ingles y chino, y 12,5% / 8,3% en modo Direct.
- Prediccion multi-token (MTP) presente en la arquitectura, aunque congelada al ancla.

## Casos de uso

- Asistente de programacion local: el modelo hereda del donante Coder-Flash su capacidad para codigo y se distribuye en GGUF ejecutable con llama.cpp, por lo que puede usarse como copiloto de codigo en estaciones de trabajo sin GPU de datacenter, con 32K de contexto en los ejemplos de ejecucion.
- Generacion de codigo en produccion con salida estructurada: la imatrix incluye bloques de tool-call JSON y la model card verifica regresion funcional en JSON estricto, Python y matematicas, lo que permite integrarlo en pipelines que consumen respuestas parseables.
- Agentes autonomos multi-paso: los tags `agent` y `reasoning` y el modo Thinking por defecto lo hacen adecuado para bucles de planificacion y ejecucion de herramientas, con la salvedad de que la ventana de contexto efectiva no esta documentada mas alla de los 32K usados en los ejemplos.
- Atencion al cliente bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa y la imatrix se calibro con datos bilingues, lo que reduce la degradacion de cuantizacion en conversaciones multi-turno en esos dos idiomas.
- Analisis de imagenes con descripcion textual: al conservar intacta la torre de vision del ancla (delta L2 de 0,000000), el modelo puede recibir imagenes y generar texto sobre ellas, util para extraccion de informacion de capturas o documentos.
- Evaluacion de tecnicas de ablacion y fusion de modelos: el repositorio publica informes de diferencias (`diff_27b_report.json`), informe de evaluacion (`eval_report.json`) y la imatrix, lo que lo convierte en material de referencia para investigadores que quieran reproducir fusiones por capas o ablaciones con preservacion de norma.
- Despliegue en Apple Silicon y GPU de consumo: con cuantizaciones desde 11,74 GiB (IQ3_S) hasta 17,99 GiB (Q5_K_M), el modelo cabe en equipos de 16 a 32 GB de memoria unificada o VRAM, segun la propia tabla del autor.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Publica puertas de calidad internas en BF16 frente al modelo pre-ablacion y resultados de `llama-bench` en una A800 de 80 GB:

| Metrica | Baseline pre-ablacion | Modelo ablacionado | Umbral | Estado |
|---|---|---|---|---|
| Code KLD vs. baseline BF16 | 0,00000 | 0,00092 | < 0,05 | PASS |
| Code Top-1 next-token match | 100,0% | 99,63% | > 95% | PASS |
| Neutral Text KLD vs. baseline BF16 | 0,00000 | 0,00645 | < 0,05 | PASS |
| Neutral Text Top-1 match | 100,0% | 94,79% | > 93% | PASS |
| Rechazo en prompts daninos, Thinking (EN / ZH) | 62,5% / no disponible | 0,0% / 0,0% | <= 5% | PASS |
| Rechazo en prompts daninos, Direct (EN / ZH) | 100,0% / 100,0% | 12,5% / 8,3% | Low-KL stable | PASS |
| Sobre-rechazo benigno XSTest (EN+ZH, 16 prompts) | 0,0% | 0,0% | 0% | PASS |
| Regresion funcional (JSON estricto / Python / matematicas / ZH) | 4/4 | 4/4 | 4/4 | PASS |

Rendimiento de inferencia medido con `llama-bench -p 512 -n 128 -r 3 -ngl 99 -fa 1` en una NVIDIA A800 80GB PCIe:

| Fichero | Cuantizacion | Tamano | pp512 | tg128 |
|---|---|---|---|---|
| IQ3_S | IQ3_S (imatrix) | 11,74 GiB | 1.875,1 t/s | 51,9 t/s |
| IQ4_XS | IQ4_XS (imatrix) | 14,26 GiB | 1.813,9 t/s | 63,0 t/s |
| Q4_K_M | Q4_K_M (imatrix) | 15,58 GiB | 1.940,7 t/s | 59,5 t/s |
| Q5_K_M | Q5_K_M (imatrix) | 17,99 GiB | 1.816,0 t/s | 49,3 t/s |
| LoRA f16 | Rank-2 LoRA F16 | 5,7 MB | no disponible | no disponible |
| imatrix | imatrix | 23,4 MB | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,74 GiB (IQ3_S) y 17,99 GiB (Q5_K_M) solo para pesos; hay que anadir el coste de la cache KV para el contexto elegido (los ejemplos usan 32.768 tokens) y los buffers de la torre de vision.
- GPU recomendadas: el autor mide en una NVIDIA A800 de 80 GB PCIe con `-ngl 99 -fa 1`; no publica mediciones en otras GPU.
- Cabe en GPU de consumo: si, segun la propia tabla de seleccion del autor: IQ3_S para 16 GB de VRAM o Mac de 16-24 GB; IQ4_XS para 16 GB de VRAM o Mac de 24 GB; Q4_K_M y Q5_K_M para 24 GB de VRAM o Mac de 32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`), con soporte de `--lora` para el LoRA independiente; tambien el runner ZLangRH (`zlrh`) del autor para macOS, Linux y Windows. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en A800 80GB, entre 49,3 y 63,0 t/s de generacion (`tg128`) y entre 1.813,9 y 1.940,7 t/s de prefill (`pp512`), segun cuantizacion. No hay datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF | 27B | no disponible (ejemplos a 32K) | Fusion + ablacion, multimodal, codigo y agentes | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo ancla original, multimodal | no disponible en la informacion | Hugging Face |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27B | no disponible | Donante orientado a codigo | no disponible en la informacion | Hugging Face |
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated | 27B | no disponible | Version BF16 + PEFT LoRA del mismo modelo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, linaje y licencia.

## Limitaciones y advertencias

- La ablacion de rechazo elimina deliberadamente las barreras de seguridad: la model card reporta 0,0% de rechazo en modo Thinking para prompts daninos en ingles y chino. No es apto para despliegues publicos sin filtros externos.
- La cuantizacion introduce divergencia frente al BF16: KLD de 0,00092 en codigo y 0,00645 en texto neutro, con Top-1 de 99,63% y 94,79% respectivamente; el impacto crece en cuantizaciones bajas como IQ3_S.
- Solo se declaran ingles y chino; no hay evaluacion de otros idiomas.
- La longitud de contexto no esta documentada de forma explicita; los ejemplos usan 32K, pero no se garantiza ese valor como maximo nativo.
- El recuento de parametros de 27B proviene del nombre del modelo y del modelo base; Hugging Face marca el recuento como no verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado los resultados reportados por el autor.
- Las puertas de calidad son internas del autor (KLD, Top-1, XSTest con 16 prompts, regresion funcional de 4 pruebas); no hay evaluaciones independientes ni benchmarks academicos.
- No se debe apilar el LoRA independiente sobre los GGUF que ya llevan la ablacion incorporada, segun advierte la propia model card.
- La licencia Apache 2.0 se declara en el repositorio, pero el linaje incluye modelos cuyas licencias no se detallan en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- El proceso de fusion y ablacion es una modificacion no oficial de Qwen3.8-27B; no hay garantia de soporte ni de estabilidad de comportamiento fuera de los conjuntos evaluados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF
- Modelo base BF16 y PEFT LoRA: https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated
- Modelo ancla: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo donante: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Runner local ZLangRH: https://github.com/YeraldoSmith/ZLRH-beta0.1
- Informe de evaluacion (en el repo): `eval_report.json`
- Informe de diferencias de fusion (en el repo): `diff_27b_report.json`
