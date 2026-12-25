# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF

## Resumen

`Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF` es una cuantización GGUF en formato mixto (GSQ-RCO) de un derivado del modelo Qwen4-35B-A3B, un MoE de la familia Qwen con 35.000 millones de parámetros totales y 3.000 millones activos, sobre el que se aplica una LoRA japonesa de autor (Self Clean v2, r=16, alpha=32, 1 época, factor 0,65) para reforzar la salida en japonés y evitar fugas de chino en la generación. El empaquetado corre a cargo del usuario de Hugging Face `executionakata`, que parte del modelo abliterado `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF`, a su vez derivado de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` y del original `Qwen/Qwen4-35B-A3B`.

El repositorio ofrece 6 configuraciones: tres cuantizaciones (`IQ3_S`, `IQ3_XXS`, `IQ2_S`) cruzadas con dos perfiles (`Coding` y `Novel`), orientadas respectivamente a diálogo técnico y código, y a escritura creativa y rol en japonés. Adicionalmente incluye un `output.weight` condicional en japonés (Q6_K, 53.510 filas anuladas) que filtra candidatos no deseados, y requiere un fichero N-gram (PLE) separado del repositorio upstream para funcionar correctamente; el autor recomienda la versión BF16 de 40,96 GB para evitar bucles de pensamiento en contextos largos.

La relevancia de esta ficha reside en que documenta una tendencia de la comunidad: refinamientos cuantizados especializados en un idioma para modelos MoE de gran tamaño, destinados a ejecución local en GPUs de 12-16 GB mediante intercambio de la tabla PLE con la CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet (según la model card: "Attention / Gated DeltaNet 130 proyecciones, 100 tensores combinados") |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 16.384 tokens probados en el comando de ejemplo de la model card; soporte nativo no especificado para más allá del contexto documentado |
| Tipos de cuantizacion | IQ3_S (bpw 3,50+), IQ3_XXS (bpw 3,25+), IQ2_S (bpw 2,75+); mixed-precision con promoción Q8Dense (BF16+Q8_0) en atención/GDN y Q6_K en output head |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multi-shard, 2 ficheros por cuantización; el repo solo incluye el shard 00001-of-00002) |

| Parametro adicional | Valor |
|---|---|
| Tamaño del repositorio | 94,5 GB |
| Shard 1 IQ3_S | 17,10 GB |
| Shard 1 IQ3_XXS | 16,09 GB |
| Shard 1 IQ2_S | 14,06 GB |
| Fichero PLE requerido (BF16, recomendado) | 40,96 GB |
| Fichero PLE alternativo (Q8_0) | 21,76 GB |
| Perfiles | Coding / Novel |
| Runtime requerido | llama.cpp b12971+ (soporte `--ple`), LM Studio (colocando PLE como shard 00002), Strata 0.1.94 |
| Sampler recomendado | temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0, repeat_penalty=1.0 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen con 35B totales y 3B activos. La model card describe la presencia de bloques de atención y de Gated DeltaNet, lo que implica una arquitectura híbrida que combina mecanismos de attention con capas de estado espacial (linear attention tipo DeltaNet). En la versión empaquetada, las 130 proyecciones de atención/GDN (100 tensores combinados) se han promovido a Q8Dense (BF16+Q8_0) para preservar fidelidad estructural; los expertos MoE, el `token_embd` en BF16 y el bloque MTP (`blk.40`) se mantienen idénticos bit a bit respecto a la fuente `SC117`. Se conserva además un bloque MTP (multi-token prediction) en `blk.40`, lo que abre la puerta a decodificación especulativa.

El entrenamiento añadido respecto al modelo base es un LoRA japonés de autor denominado Self Clean v2 (r=16, alpha=32, 1 época), integrado con factor 0,65 sobre el modelo abliterado SC117 mediante el toolkit `Qwen4-35B-A3B-ja-kit v0.6.0`. La model card describe la construcción de un `output.weight` condicional japonés usando un "Paired Loop-Invariant Probe" (`lp1`, AUROC 0,999991, `code_in_ja p95 = 0.4194`). El perfil `Coding` anula estrictamente 53.510 filas del head, aplica decaimiento condicional a 92.205 filas de prosa inglesa y mantiene intactas 102.605 filas correspondientes a japonés, código, Rust y tokens especiales. El perfil `Novel` anula las mismas 53.510 filas, aplica un cierre de escape tipo allowlist invertida sobre 134.316 filas y preserva 60.494 filas de japonés, abreviaturas coloquiales y tokens especiales. La model card no detalla el dataset ni el número de tokens, ni proceso de RLHF/DPO adicional.

## Capacidades

- Generación de texto y chat multi-turno en japonés e inglés, con énfasis en japonés.
- Razonamiento con modo de pensamiento (thinking mode) según el comando de ejemplo; la model card menciona una validación "lp=2, pensamiento ilimitado".
- Generación de código en japonés y código mixto (incluye conservación explícita de tokens de Rust).
- Escritura creativa, novela y rol (perfil `Novel`).
- Cumplimiento y agentes: el tag de la model card incluye "chat, coding, creative-writing"; no se documenta explícitamente tool calling ni function calling, aunque el ecosistema llama.cpp en el que se ejecuta lo soporta siempre que la plantilla `--jinja` esté activa.
- Capacidad de reducción de fugas lingüísticas ("no-zh-leak"): el head condicional filtra salidas en chino según el perfil.
- Capacidad de alineación abliterada: el modelo base SC117 suprime mecanismos de rechazo.
- Soporte de decodificación especulativa vía bloque MTP (`blk.40`) y "DFlash-2" citado en benchmarks.

## Casos de uso

- Generación de código con comentarios y documentación en japonés: usar el perfil `Coding/IQ3_XXS` en llama-server con `--jinja` y plantilla Qwen4; el head condicional mantiene tokens de Rust y japonés y reduce derivas al inglés en tareas técnicas.
- Atención al cliente en japonés con contexto largo: con 16.384 tokens de ventana (ampliable según soporte del motor) y PLE en BF16 para evitar bucles, es adecuado para hilos multi-turno con historial extenso, siempre bajo supervisión por la naturaleza abliterada.
- Escritura creativa y novela ligera en japonés: el perfil `Novel` cierra las rutas de escape hacia prosa inglesa y refuerza vocabulario japonés coloquial; usar `IQ3_S` si la VRAM lo permite para maximizar calidad literaria.
- Traducción asistida inglés-japonés con sesgo a japonés natural: el par ja-en y la limpieza de fugas al chino lo hacen útil en pipelines de localización donde los modelos Qwen tienden a mezclar chino y japonés.
- Evaluación comparativa de refinamientos cuantizados en japonés: el repo incluye `quant_quality.py` (5.994 posiciones), pruebas de estrés de 6 tareas con `budget=4096` y la tarea `U1` sin censura, lo que permite reproducir comparativas entre `IQ3_S`, `IQ3_XXS` e `IQ2_S`.
- Investigación sobre abliteración y alineación: el modelo base SC117 permite estudiar comportamiento de modelos sin RLHF de seguridad, útil para auditorías de seguridad de IA.
- Asistentes de rol y personajes en japonés: el perfil `Novel` con PLE BF16 mantiene coherencia en contextos largos (26K tokens verificados según autor).
- Prototipado local en GPUs de 16 GB: `IQ3_XXS` (16,09 GB) y `IQ2_S` (14,06 GB) permiten ejecutar un MoE 35B en hardware consumer con PLE en CPU.

## Benchmarks y rendimiento

La model card incluye una sección "実測ベンチマーク (Strata 0.1.94 + Q8_0 PLE, 公式 T=1.0, DFlash-2)" con `quant_quality.py` (5.994 posiciones) y pruebas de estrés de 6 tareas. La información se corta en ese punto, por lo que solo se dispone de los valores KL declarados en la tabla de cuantizaciones:

| Cuantizacion | KL (menor es mejor) | Perplejidad all (PPL) | Perplejidad ja_novel (PPL) |
|---|---|---|---|
| IQ3_S | 0,0930 | no disponible | no disponible |
| IQ3_XXS | 0,1121 | no disponible | no disponible |
| IQ2_S | 0,1806 | no disponible | no disponible |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se han proporcionado comparaciones numéricas con modelos similares (Qwen4-35B-A3B original, otros GGUF de la misma serie). El dato de mayor valor empírico concreto es la verificación de bucles de pensamiento: 0/3 con PLE BF16 frente a 1/3 (seed=42) con PLE Q8_0 en contexto superior a 26K con `lp=2`.

## Requisitos de hardware

- VRAM estimada para inferencia (con PLE en CPU según la receta oficial `-ot "per_layer_token_embd=CPU"`):
  - `IQ3_S`: 17,10 GB de shard 1 más KV cache; en una RTX 5080/4090 de 24 GB cabe con margen. La model card indica "16 GB VRAM 帯上位".
  - `IQ3_XXS`: 16,09 GB de shard 1; la model card la señala como opción recomendada para 16 GB de VRAM.
  - `IQ2_S`: 14,06 GB de shard 1; orientada a 12-14 GB de VRAM.
- GPU recomendadas: RTX 4090/5080 (24 GB) para `IQ3_S`; RTX 4080/5070 Ti (16 GB) para `IQ3_XXS`; GPUs de 12-14 GB (RTX 4070, 3060 12 GB) para `IQ2_S`. La model card no menciona A100, H100 ni GPUs de servidor, pero el formato GGUF es compatible con ellos vía llama.cpp.
- Almacenamiento: además del shard 1 (14-17 GB) se necesita el fichero PLE en disco (40,96 GB BF16 o 21,76 GB Q8_0) y el KV cache según contexto elegido. El repo completo ocupa 94,5 GB.
- Opciones de despliegue: llama.cpp (b12971+ con soporte `--ple`), llama-server, LM Studio (colocando el PLE como `*-00002-of-00002.gguf` en la misma carpeta), Strata 0.1.94. Se menciona compatibilidad con `--jinja` para plantillas.
- Flags recomendados en llama-server: `-ot "per_layer_token_embd=CPU" -ngl 99 -fa on -c 16384 -np 1 --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (`SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF`) | 35B totales / 3B activos | 16.384 probados | GGUF multi-shard + PLE | Apache-2.0 | KL 0,0930 / 0,1121 / 0,1806 según cuant | HF, 0 descargas, 0 likes en el momento del análisis |
| `executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF` (versión segura) | 35B / 3B | no disponible | GGUF (Q4_K_S–IQ2_S, 8 cuantizaciones) | Apache-2.0 | no disponible | HF, repo hermano |
| `executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF` (UD-GGUF SC117) | 35B / 3B | no disponible | UD-GGUF (UD-Q4_K_M–UD-Q8_K_XL) | Apache-2.0 | no disponible | HF, repo hermano |
| `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` (base sin LoRA JA) | 35B / 3B | no disponible | GGUF (IQ3_S, IQ3_XXS, IQ2_S) | Apache-2.0 | no disponible | HF |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (cuantización estándar sin abliteración) | 35B / 3B | no disponible | GGUF (8 cuantizaciones) | Apache-2.0 | no disponible | HF |
| `Qwen/Qwen4-35B-A3B` (original) | 35B / 3B | no especificado en la info | Safetensors | Apache-2.0 | no disponible | HF |

No se dispone de benchmarks numéricos para establecer una comparativa de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: al basarse en `SC117/...-abliterated-...`, los mecanismos de rechazo están suprimidos y puede producir contenido inapropiado o no deseado. La model card lo advierte explícitamente y recomienda revisar las salidas.
- Fugas lingüísticas residuales a chino: aunque el head condicional está diseñado para evitarlas (`no-zh-leak`), el refinamiento solo aplica sobre 53.510/92.205/102.605/134.316/60.494 filas del vocabulario según perfil; el vocabulario completo no está cerrado y pueden aparecer derrapes en prompts fuera de dominio.
- Solo japonés e inglés: no se ha validado comportamiento en castellano, francés ni otros idiomas.
- Dependencia obligatoria de un fichero PLE externo de 40,96 GB (BF16) o 21,76 GB (Q8_0). Sin `--ple` en el runtime hay que simularlo colocando el fichero PLE como shard 00002-of-00002 con el nombre adecuado, lo cual no es trivial en todas las versiones de llama.cpp.
- Necesidad de sampler específico: el anulado estricto produce `logit = 0.0` en vez de `-inf`, por lo que si el usuario no activa `top_k=20` o `min_p >= 0.01` pueden aparecer tokens del vocabulario bloqueado.
- Requisito de `--jinja` y llama.cpp b12971 o superior con soporte `--ple`; versiones anteriores no funcionan.
- Contexto verificado hasta 16.384 tokens; el autor menciona pruebas de hasta 26K con `lp=2` pero sin PLE BF16 el modelo entra en bucles de pensamiento en contextos largos (seed=42 con Q8_0).
- Licencia Apache-2.0 hereda las obligaciones de atribución del original; no se documentan restricciones de uso comercial adicionales por parte del autor, pero el modelo base abliterado no ha sido avalado oficialmente por Qwen (no hay constancia en la información proporcionada de soporte del proyecto Qwen4 original).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de coherencia en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento del análisis: sin validación comunitaria ni señales de adopción.
- La model card está escrita mayoritariamente en japonés; partes del contenido pueden haber quedado truncadas en la extracción de la información de referencia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Base abliterada: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Base GSQ-RCO estándar: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano (versión segura GSQ-RCO): https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Repo hermano (SC117 UD-GGUF): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Repo hermano (Unsloth UD-GGUF): https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Toolkit japonés: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio del toolkit en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- PLE BF16 (recomendado): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- PLE Q8_0 (alternativo): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
