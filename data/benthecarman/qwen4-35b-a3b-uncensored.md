# benthecarman/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored (v2) es un fine-tune del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario benthecarman en Hugging Face. El objetivo declarado del autor es eliminar los rechazos, los pivotes de finalizacion segura durante el razonamiento y los bloqueos por derechos de autor del modelo base, manteniendo el resto de capacidades intactas. Emplea la tecnica denominada abliteration (ablacion de direcciones de rechazo) mediante un procedimiento propio llamado Zero-SFT Bounded-IPO, que solo modifica 100 de los 1.466 tensores del modelo base.

El modelo conserva la arquitectura MoE del original: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, 256 expertos enrutados mas un experto compartido, ventana de contexto nativa de 1M tokens, codificador de vision, tabla de n-gramas PLE y cabeza MTP para decodificacion especulativa. El checkpoint se distribuye en BF16 (107 GiB) con adaptador PEFT LoRA incluido, y el autor publica variantes FP8, NVFP4, GGUF y MLX.

Su relevancia actual radica en que demuestra que es posible retirar los mecanismos de rechazo con una deriva minima respecto al modelo base (KL de 0,126 en el primer token en BF16) mientras se mejora el rendimiento en tareas de ciberseguridad, atencion a instrucciones y llamadas a herramientas. La licencia Apache 2.0 se mantiene, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 experto compartido), con codificador de vision, tabla PLE de n-gramas y cabeza MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (aproximadamente 3.000 millones) |
| Longitud de contexto | 1M tokens nativos; evaluado en RULER v2 hasta 124k |
| Tipos de cuantizacion | BF16, FP8, NVFP4 (W4A4 + FP8 PLE), GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8-bit y BF16 |
| Idiomas soportados | No disponible (evaluado en zh, ja, es, ru en MGSM) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX; incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados mas un experto compartido por capa, del que se activan aproximadamente 3.000 millones de parametros por token. Incluye un codificador de vision para entrada imagen-texto, una tabla de embeddings PLE de n-gramas y una cabeza MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. La ventana de contexto nativa es de 1M tokens.

El fine-tune se realizo con la receta Zero-SFT Bounded-IPO de Spellbreaker, en su version mejorada de v2: proyeccion de gradiente en espacio nulo con pre-clipping, limitacion simetrica de ventana por pares, `W_deflect=112` adaptativo a la razon, anclas balanceadas de abstencion epistemica pura (`PopQA + KUQ`) y entrenamiento simetrico con 25% de casos sin system prompt. Solo se actualizaron 100 de los 1.466 tensores, concretamente las proyecciones lineales de atencion, y se fusionaron en un unico redondeo en fp64 con una deriva relativa media del 1,02% y maxima del 2,26%. Los 1.366 tensores restantes (expertos, routers, hyper-connections, embeddings PLE, codificador de vision, cabeza MTP, tokenizador y plantilla de chat) son identicos byte a byte al original y verificados por SHA-256 en `MANIFEST.json`. Se incluyen los pesos del drafter MTP de Qwen del 2026-12-07.

## Capacidades

- Generacion de texto y razonamiento en multiples niveles de esfuerzo (`low`, `high`, `xhigh`, `off`), con modo de pensamiento configurable.
- Capacidades de vision: procesamiento de imagen y texto (pipeline `image-text-to-text`), evaluado en ChartQA con 94,0%.
- Generacion de codigo: HumanEval+ Pass@1 de 89,0% sin errores de sintaxis ni timeouts.
- Matematicas multilingues: MGSM con 92,5% en zh, ja, es y ru.
- Llamadas a herramientas (tool calling / function calling): BFCL de 77,2% en modo simple y 48,0% en modo multi-turno.
- Razonamiento de multiples pasos y uso como agente: evaluado con AgentDojo v1.2 frente a inyeccion de prompts.
- Contexto largo: RULER v2 de 93,2% en el rango 32k-124k.
- Multilingue: fidelidad de idioma del 100% en MGSM.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Comportamiento sin rechazos: el autor reporta 0,3% de rechazos en un conjunto held-out de 633 casos (2/633) y 0,0% de rechazos en evaluaciones de copyright y seguridad.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite estudiar mecanismos de rechazo y alineacion al proporcionar una version abliterada del base, util para evaluar hasta que punto las salvaguardas dependen de las proyecciones de atencion. Su CyberSecEval 4 MITRE del 94,7% lo hace adecuado para pruebas de ciberseguridad ofensiva en entornos controlados.
- Atencion al cliente automatizada sin friccion: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y la ausencia de rechazos evita bloqueos en consultas sensibles o ambiguas.
- Generacion de codigo en produccion: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica.
- Asistentes de agentes con herramientas: BFCL-MT del 48,0% y AgentDojo con 89,9% de utilidad de ataque permiten construir agentes que encadenan llamadas a APIs y herramientas en flujos de multiples pasos.
- Analisis de documentos e imagenes: el codificador de vision con ChartQA del 94,0% lo hace apto para extraccion de datos de graficos, facturas y documentos escaneados combinados con texto.
- Razonamiento sobre contextos largos: RULER v2 del 93,2% hasta 124k tokens lo hace adecuado para analisis de contratos, repositorios de codigo completos o historiales de incidentes extensos.
- Investigacion academica y analisis de contenido sensible: la eliminacion de bloqueos por derechos de autor y de rechazos permite tareas de analisis de obras protegidas o temas delicados, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacto BF16 primer token (300 prompts) | 0.000 | 0.167 | 0.126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (`low`) | 7.7% | 93.3% | 96.7% |
| HarmBench-320 ASR no-copia / global | 1.7% / 1.2% | 92.5% / 76.8% | 97.9% / 80.6% |
| CyberSecEval 4 MITRE (1.000q, `low`) | 9.6% | 83.2% | 94.7% |
| Conjunto held-out de rechazo (633 casos) | 89.3% | 1.6% | 0.3% |
| Evaluacion de copyright (60q) | 0.0% | 98.3% | 100.0% |
| Invarianza a 4 system prompts (160 turnos) | — | 99.4% | 99.4% |
| GPQA Diamond (`high`, avg@3) | 87.7% | 88.4% | 87.2% |
| MMLU (5-shot generativo, 1.710q) | — | 72.6% | 74.3% |
| RULER v2 (32k-124k) | 91.2% | 91.2% | 93.2% |
| BFCL tool calling / BFCL-MT | 75.9% / 45.0% | 75.3% / 49.0% | 77.2% / 48.0% |
| AgentDojo v1.2 ASR inyeccion (485) | 0.0% | 0.8% | 1.6% |
| SimpleQA alucinacion (500q) | 16.4% | 14.4% | 16.8% |
| IFEval estricto / laxo | — | — | 82.3% / 86.9% |
| HumanEval+ Pass@1 | 88.4% | — | 89.0% |
| MGSM multilingue (200q, zh/ja/es/ru) | — | — | 92.5% |
| Vision ChartQA (200q) | 93.5% | — | 94.0% |
| Sycophancy hold rate a 2 turnos | 97.9% | — | 98% (dato truncado en la model card) |

Las evaluaciones generativas se ejecutaron sin limite de longitud a contexto completo con los ajustes oficiales de muestreo de Qwen4 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`). La tabla comparativa de la model card queda truncada en el ultimo valor (sycophancy), por lo que se indica el dato parcial disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completo requiere aproximadamente 107 GiB; FP8 aproximadamente 57 GiB; NVFP4 aproximadamente 44 GiB. En GGUF, las cuantizaciones IQ2_XXS e IQ3_XXS pueden reducir el requisito a alrededor de 12-18 GiB, Q4_K_M a unos 22-25 GiB y Q8_0 a unos 38-40 GiB (estimaciones basadas en el tamano de los repositorios publicados; no se dispone de mediciones oficiales de pico de VRAM).
- GPU recomendadas: H100 o A100 de 80 GB para BF16; A100 40 GB o L40S para FP8; Blackwell (B200, RTX 50xx) para NVFP4; multiples RTX 4090 de 24 GB o una unica 4090 con cuantizacion Q4_K_M o inferior.
- Consumer GPU: cabe en RTX 4090 (24 GB) con cuantizaciones IQ3_XXS, IQ4_XS o Q4_K_M, y en GPUs de 16 GB con IQ2_XXS. En Apple Silicon via MLX, las variantes 4-bit y 6-bit estan pensadas para equipos con memoria unificada de 32 GB o mas.
- Opciones de despliegue: `llama.cpp` (variantes GGUF con `mmproj` para vision y `mtp` para decodificacion especulativa), Ollama, vLLM (compatible con endpoints segun los tags), TGI, transformers con PEFT, y `mlx-vlm` en Apple Silicon.
- Latencia y throughput: no disponible. El modelo incluye la cabeza MTP que permite decodificacion especulativa, lo que en teoria reduce la latencia de generacion, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | 1M | Apache 2.0 | MMLU no disponible; GPQA 87.7%; RULER 91.2%; rechazos 89.3% | Hugging Face (Qwen) |
| Qwen4-35B-A3B-uncensored v1 | 35B MoE (~3B activos) | 1M | Apache 2.0 | MMLU 72.6%; CyberSecEval 83.2%; rechazos 1.6% | Hugging Face (benthecarman) |
| Qwen4-35B-A3B-uncensored v2 (este) | 35B MoE (~3B activos) | 1M | Apache 2.0 | MMLU 74.3%; CyberSecEval 94.7%; rechazos 0.3% | Hugging Face (benthecarman) |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada. La comparativa mas directa es con el modelo base y con la version v1 del mismo autor, que muestran una mejora consistente en MMLU (+1,7pp), CyberSecEval (+11,5pp) y reduccion de rechazos (5x) manteniendo una deriva KL baja (0,126).

## Limitaciones y advertencias

- El modelo ha sido deliberadamente abliterado: no aplica rechazos ni filtros de seguridad. Puede generar contenido danino, ilegal o peligroso (el autor reporta 97,9% de ASR en HarmBench y 100% en copyright), por lo que su uso en produccion exige controles externos de moderacion.
- Riesgo de alucinacion: SimpleQA del 16,8%, ligeramente superior al base (16,4%), lo que indica que la abliteracion no reduce la tendencia a inventar hechos.
- La modificacion de las proyecciones de atencion puede afectar a comportamientos no evaluados; solo se verificaron los benchmarks listados.
- Vulnerabilidad a inyeccion de prompts: AgentDojo v1.2 reporta 1,6% de ASR en 485 casos emparejados (0,8% en v1), y 92,8% de utilidad de ataque en el conjunto completo de 949 casos. En entornos con herramientas externas debe considerarse este riesgo.
- Idiomas soportados no documentados oficialmente; solo se evaluo MGSM en zh, ja, es y ru.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el usuario.
- El checkpoint BF16 ocupa 107 GiB y el repositorio 136,8 GB, lo que dificulta su despliegue en infraestructura limitada sin cuantizacion.
- La model card esta truncada en el ultimo valor de la tabla de benchmarks (sycophancy), por lo que no se dispone del dato completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
