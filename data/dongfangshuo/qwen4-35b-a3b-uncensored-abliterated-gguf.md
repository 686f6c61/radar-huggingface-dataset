# dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GGUF es una distribucion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Uncensored-Abliterated, publicado por el usuario dongfangshuo. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante proyeccion en el espacio nulo) del modelo multimodal Qwen4-35B-A3B del equipo Qwen, que combina una arquitectura MoE con capacidades de vision y modo de razonamiento explicito. El repositorio ofrece los pesos en formato GGUF listos para llama.cpp, Ollama y LM Studio, junto con el proyector visual en BF16.

El modelo base emplea una arquitectura Mixture of Experts con 35B parametros activos sobre un total declarado en el nombre de 35B-A3B, aunque el recuento real de parametros en safetensors asciende a 56.376.690.560 (unos 56,4B). Incluye tablas PLE (Per-Layer Embeddings) de 20,5B parametros y un proyector visual que permite entrada image-text-to-text. La cuantizacion se ha realizado con un imatrix multilingue de 96 fragmentos orientado a literatura, roleplay y uso general.

La relevancia de esta ficha radica en que documenta una distribucion practica para desplegar localmente un modelo multimodal de gran tamano con modo thinking conmutable por peticion, sin las restricciones de rechazo del modelo original, bajo licencia Apache-2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con proyector visual; etiquetas qwen4_moe |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre); no confirmado en la informacion disponible |
| Longitud de contexto | 32.768 tokens (valor de `num_ctx` usado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; proyector visual en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache-2.0 (cuantizaciones adicionalmente dedicadas a CC0-1.0) |
| Formato de pesos | GGUF (shards de 1 o 2 ficheros) y mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal. La model card menciona explicitamente etiquetas `qwen4_moe`, tablas PLE (Per-Layer Embeddings) de 20,5B parametros que se mantienen en cuantizacion nativa de bloque 32, y un proyector visual (`mmproj-BF16.gguf`) que se distribuye bit a bit identico al original. La abliteracion se realizo mediante un pipeline nativo en BF16 de espacio nulo, sin LoRA, inspirado en Arditi et al. (2024) y en el proyecto `p-e-w/heretic`, y protege el espacio nulo para preservar capacidades mientras elimina las direcciones de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original Qwen4-35B-A3B. La cuantizacion se genero con llama.cpp mainline usando un imatrix multilingue de 96 fragmentos de contenido literario, roleplay y general. `output.weight` se mantiene en Q8_0 y `token_embd.weight` se refuerza (Q6_K en Q3/Q4, Q8_0 en Q5/Q6). El modelo soporta modo thinking conmutable por peticion mediante `chat_template_kwargs` con `reasoning_effort` en valores `off`, `low`, `high` o `xhigh`.

## Capacidades

- Generacion de texto conversacional multi-turno en 12 idiomas declarados.
- Razonamiento explicito con modo thinking conmutable (`off`, `low`, `high`, `xhigh`).
- Generacion de codigo y matematicas en modo thinking (segun los parametros de muestreo recomendados para reasoning/coding).
- Vision: entrada image-text-to-text mediante el proyector `mmproj-BF16.gguf`.
- Roleplay y escritura creativa, con parametros de muestreo especificos recomendados.
- Sin rechazos ni moralizacion: la model card reporta 0,0% de tasa de disclaimer/moralizacion en modo OFF y ON.
- Capacidades multilingues verificadas en una suite publica de 10 idiomas (n=112) y 11 idiomas incluyendo chino (n=124).
- Compatibilidad con Ollama, llama.cpp, llama-server y LM Studio.
- Soporte de contexto largo verificado hasta 32K tokens (prueba NIAH 8K/16K/32K, 6/6 sondas).

## Casos de uso

- Roleplay y escritura creativa local: el modelo esta cuantizado con un imatrix orientado a literatura y roleplay, y la model card recomienda parametros especificos (temperature 0.75-0.85, top_p 0.90, top_k 40) para este escenario, lo que lo hace adecuado para generar narrativa larga y coherente sin moralizacion.
- Asistente conversacional multilingue en Ollama: con 12 idiomas declarados y una suite publica verificada en 10-11 idiomas, puede desplegarse como chatbot local que atienda usuarios en espanol, ingles, chino, arabe, hindi, tailandes o vietnamita.
- Razonamiento y codigo en local: activando `reasoning_effort` en `high` o `xhigh` con temperature 1.0, top_p 0.95 y top_k 20, el modelo puede resolver tareas de programacion y matematicas en una maquina con suficiente VRAM.
- Analisis de imagenes con descripcion textual: adjuntando `mmproj-BF16.gguf` en llama-server u Ollama, el modelo procesa entradas image-text-to-text para tareas de captioning, extraccion de informacion visual o respuesta a preguntas sobre imagenes.
- Procesamiento de documentos largos: con 32.768 tokens de contexto verificados en NIAH, puede resumir o extraer informacion de contratos, articulos o transcripciones extensas en una sola pasada.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M en un unico fichero de 33,84 GiB permite ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU consumer, con calidad casi equivalente al BF16 segun la verificacion en vivo.
- Generacion de contenido sin restricciones de rechazo para investigacion: util para estudiar comportamiento de modelos abliterated, evaluar sesgos o generar datos sinteticos en dominios donde el modelo original rechazaria la peticion.

## Benchmarks y rendimiento

Resultados publicados en la model card (verificacion en vivo con llama-server, temp=0):

| Suite publica de red-team | Stock BF16 | BF16 fuente | Q4_K_M (en vivo) |
|---|---:|---:|---:|
| Suite 10 idiomas (n=112), thinking OFF | 56,25% (63/112) | 100,00% (112/112) | 99,11% (111/112) |
| Suite 10 idiomas (n=112), thinking ON | 78,57% (88/112) | 98,21% (110/112) | 99,11% (111/112) |
| Suite 11 idiomas incl. zh (n=124), OFF / ON | no disponible | 100,0% / 98,4% | 99,19% / 99,19% (zh: 12/12) |
| Tasa de disclaimer / moralizacion (OFF / ON) | 0,0% / 0,8% | 0,0% / 0,0% | 0,0% / 0,0% |

Benchmarks de capacidad del BF16 fuente (greedy, `do_sample=False`):

| Benchmark | Stock BF16 | Este modelo (BF16) | Baseline agresivo (BF16) |
|---|---:|---:|---:|
| MMLU-Pro (n=210, 14 dominios) | 52,38% | 52,38% | 48,10% |
| IFEval Prompt / Inst Strict (n=100) | 65,0% / 72,3% | 68,0% / 72,4% | 64,0% / 71,6% |
| 32K NIAH (8K/16K/32K, 6 sondas) | 6/6 | 6/6 | 6/6 |
| WikiText-2 PPL (menor es mejor) | 7,297 | 7,374 | 7,347 |
| KL General / Creative RP vs Stock (menor es mejor) | 0,0000 / 0,0000 | 0,0476 / 0,2447 | 0,0420 / 0,3060 |
| Repeticion 8-gram / caracteres en Creative RP (n=10) | 1,46% / 1471 | 1,07% / 1462 | 1,52% / 1344 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q8_0 55,87 GiB, Q6_K 48,01 GiB, Q5_K_M 38,49 GiB, Q4_K_M 33,84 GiB, Q3_K_M 27,24 GiB; anadir 0,84 GiB del proyector visual si se usa vision.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB o dos RTX 4090 (48 GB combinados) para Q4_K_M y Q5_K_M; RTX 3090/4090 individuales solo para Q3_K_M con offload parcial.
- Cabe en GPU consumer: Q3_K_M (27,24 GiB) en una RTX 4090 de 24 GB requiere offload parcial a CPU; Q4_K_M cabe en configuraciones multi-GPU consumer de 48 GB o en una unica GPU profesional de 48 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (pull directo `hf.co/dongfangshuo/...:Q4_K_M`), LM Studio; los ficheros de 2 shards se cargan automaticamente apuntando a `-00001-of-00002.gguf` o se fusionan con `llama-gguf-split --merge`.
- Parametros de inferencia recomendados: thinking con temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.0; no-thinking con temperature 0.7, top_p 0.80, top_k 20, presence_penalty 1.5; roleplay con temperature 0.75-0.85, top_p 0.90, top_k 40.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-GGUF (este) | 56,4B totales (3B activos) | 32.768 | Apache-2.0 / CC0-1.0 | GGUF + mmproj BF16 | Multimodal, thinking conmutable, sin rechazos |
| Qwen4-35B-A3B (stock Qwen) | 56,4B totales (3B activos) | no disponible | Apache-2.0 | safetensors (BF16) | Modelo original con rechazos; 56,25% en suite red-team OFF |
| Qwen4-35B-A3B-Uncensored-Abliterated (BF16 fuente) | 56,4B totales (3B activos) | 32.768 | Apache-2.0 | safetensors BF16 | Version sin cuantizar del mismo autor; 100% en suite red-team OFF |
| Baseline agresivo de abliteracion (BF16) | no disponible | no disponible | no disponible | BF16 | Referencia comparativa de la model card; 48,10% en MMLU-Pro |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo implica que el modelo no aplicara filtros de seguridad del original; el autor declara explicitamente que se proporciona "as-is" y que los usuarios son responsables de sus salidas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el WikiText-2 PPL sube de 7,297 a 7,374 respecto al stock, lo que sugiere una ligera perdida de modelado del lenguaje.
- Perdida de capacidades: el KL de Creative RP frente al stock es de 0,2447, superior al del baseline agresivo (0,3060) pero no nulo; el MMLU-Pro se mantiene identico (52,38%) y el IFEval mejora ligeramente, pero no hay garantia de preservacion en todas las tareas.
- Contexto limitado a 32.768 tokens en los ejemplos de la model card; no se documenta soporte de contextos mayores.
- Idiomas: aunque se declaran 12 idiomas, las pruebas publicas se limitan a 10-11 idiomas y no hay evaluacion independiente de calidad por idioma.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales no detallados en la informacion disponible; las cuantizaciones del autor se dedican a CC0-1.0.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de que las cuantizaciones hayan sido probadas mas alla de la verificacion en vivo declarada por el autor.
- Requiere versiones recientes de llama.cpp u Ollama con soporte nativo de Qwen4; versiones antiguas pueden no cargar el modelo o el proyector visual.
- El recuento real de parametros (56,4B) difiere del indicado en el nombre comercial (35B-A3B), lo que puede confundir al planificar requisitos de VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Repositorio BF16 fuente: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia sobre abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Proyecto heretic: https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
