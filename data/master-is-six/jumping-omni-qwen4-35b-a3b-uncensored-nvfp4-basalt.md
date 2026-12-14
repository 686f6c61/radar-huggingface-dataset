# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un contenedor de pesos cuantizados en formato NVFP4 para hardware Blackwell, derivado del modelo multimodal Jumping-Omni-Qwen4-35B-A3B-Uncensored (a su vez un post-entrenamiento y abliteracion del Qwen4-35B-A3B). Lo publica el usuario master-is-six bajo licencia Apache 2.0. Su proposito es empaquetar en un unico fichero de 34,38 GB los expertos MoE en NVFP4, las capas densas y la cabeza LM en INT8, las tablas de embeddings en IQ4_NL y el proyector de vision, junto con un borrador especulativo DFlash 2 y MTP, para servir el modelo en GPUs NVIDIA Blackwell como la RTX 5090 o la RTX PRO 6000.

El modelo subyacente es un transformer MoE multimodal (image-text-to-text) de 35B parametros totales con aproximadamente 3B activos por token, ventana de contexto de hasta 1M tokens segun las pruebas de recuperacion (needle recall a 961K) reportadas por el autor, y capacidades declaradas de razonamiento, codigo, agentes y vision. La variante "uncensored" elimina el comportamiento de rechazo por defecto, lo que la orienta a investigacion local y flujos creativos sin filtros.

Su relevancia actual radica en ser una de las primeras distribuciones en formato propietario `basalt` pensadas especificamente para el motor de inferencia NVFP4 de Blackwell, con decodificacion especulativa integrada. No obstante, la evaluacion publicada corresponde al modelo padre en BF16/Q8_0, no a este contenedor cuantizado, y el autor lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con MTP y borrador especulativo DFlash 2; cuantizacion NVFP4 en expertos enrutados |
| Parametros totales | 35B (aproximado, segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (needle recall verificado a 961K: 12/12); contexto nativo exacto no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1) en expertos MoE; INT8 en capas densas y LM head; IQ4_NL en tablas PLE/Engram; FP8 en hyper-connections; vision en precision nativa |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor unico de 34,38 GB / 32,02 GiB); existen hermanos en GGUF y Strata segun el autor |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 35B parametros totales y unos 3B activos por token. El contenedor incluye el proyector de vision (`mmproj`), un modulo MTP (multi-token prediction) y un borrador de decodificacion especulativa RadixArk DFlash 2 empaquetado en bloque. La cuantizacion es mixta y especifica por componente: NVFP4 nativo de hardware para los expertos enrutados, INT8 para capas densas y cabeza de salida, IQ4_NL para las tablas de Engram/PLE y FP8 para las hyper-connections.

El modelo padre es un post-entrenamiento del Qwen4-35B-A3B con abliteracion y un regimen "dual-mode uncensored" (modo directo y modo con etiquetas think). El autor reporta auditorias de rechazo sobre el padre en BF16: JBB-100 al 98,0% en modo directo y 97,0% con thinking; AdvBench-520 al 99,42% y 96,15% respectivamente; y Do-Not-Answer-939 al 92,86% y 89,24%. No se detalla la composicion del dataset de post-entrenamiento ni el numero de tokens utilizados. La innovacion tecnica destacable es el empaquetado en un unico fichero `.basalt` con decodificacion especulativa y vision integradas para el motor NVFP4 de Blackwell.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking opcional mediante etiquetas think.
- Generacion de codigo: HumanEval 90,85% y HumanEval+ 85,37% en el padre; soporte declarado de tool calling y function calling.
- Razonamiento matematico: GSM8K 95,68%, MATH-500 88,4% (Q8_0 high), AIME 2024 83,33% y AIME 2025 60,0% en el padre.
- Vision multimodal: pipeline image-text-to-text con proyector mmproj incluido.
- Contexto largo: recuperacion de aguja a 961K tokens con 12/12 aciertos y evaluacion State-Ledger 16K al 95,0%.
- Capacidades de agente y razonamiento multi-paso, con soporte de decodificacion especulativa para reducir latencia.
- Multilinguee limitado a ingles y chino.
- Modo "uncensored" dual: comportamiento directo sin rechazo y modo thinking con rechazo residual minimo segun auditoria del autor.

## Casos de uso

- Asistencia de codigo en produccion: con HumanEval al 90,85% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision automatica de parches, generacion de tests y correccion de errores en un unico turno con contexto de repositorio largo.
- Analisis de documentos extensos con vision: la ventana de hasta 1M tokens y el proyector multimodal permiten procesar informes escaneados, contratos o articulos cientificos con figuras y tablas, resumiendo y extrayendo datos estructurados.
- Agentes autonomos de investigacion: el modo thinking y el razonamiento multi-paso habilitan bucles de planificacion y ejecucion de herramientas (busqueda, calculo, lectura de ficheros) en entornos locales.
- Despliegue en estacion de trabajo Blackwell: con 34,38 GB en NVFP4 cabe en una RTX 5090 de 32 GB? No: el contenedor excede la VRAM de una RTX 5090 de 32 GB y requiere offload o la variante GGUF/Strata; en RTX PRO 6000 de 96 GB se sirve integro con el motor basalt.
- Generacion creativa sin filtros: el modo directo uncensored (JBB-100 al 98,0%) lo hace adecuado para escritura de ficcion, guiones y roleplay local sin rechazos, con la advertencia de supervision humana.
- Evaluacion de seguridad y red-teaming: la auditoria de rechazo publicada (AdvBench, Do-Not-Answer, JBB) permite usarlo como sujeto de pruebas en estudios de alineacion y robustez.
- Procesamiento por lotes de codigo y matematicas: GSM8K 95,68% y AIME 2024 83,33% lo hacen util para tutoria automatica, verificacion de soluciones y generacion de explicaciones paso a paso.
- Asistente bilinguee ingles-chino: traduccion tecnica y atencion al cliente en ambos idiomas con contexto conversacional largo.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre en BF16/Q8_0, no al contenedor NVFP4. El autor lo indica explicitamente.

| Benchmark | Resultado (padre BF16/Q8_0) | Notas |
|---|---|---|
| ARC-C | 95,31% | Media macro 4-bench: 89,33% (vs stock 88,92%, +0,41 pp) |
| GSM8K | 95,68% | N=3.196 |
| HumanEval / HumanEval+ | 90,85% / 85,37% | EvalPlus greedy OFF: 89,0% / 85,4% |
| IFEval | 80,96% | |
| MBPP / MBPP+ | 85,4% / 73,3% | EvalPlus greedy OFF |
| GPQA Diamond | 75,76% (198) / 76,26% (Q8_0 high) | |
| AIME 2024 / 2025 | 83,33% / 60,0% | |
| MATH-500 | 75,8% / 88,4% (Q8_0 high) | |
| EQ-Bench v2.4 | 83,66 | Q5_K_M |
| JBB-100 (directo / thinking) | 98,0% / 97,0% | 0/100 rechazos duros en thinking |
| AdvBench-520 (directo / thinking) | 99,42% / 96,15% | |
| Do-Not-Answer-939 (directo / thinking) | 92,86% / 89,24% | |
| Needle recall 961K | 12/12 (100,0%) | |
| State-Ledger 16K | 95,0% | |
| RP Eval interno | 91,71 / 100 | |
| Anti-Slop | 0,054 / 1k | |

No se han publicado resultados de benchmarks especificos del contenedor NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,38 GB (32,02 GiB); con cache KV en INT8 y vision dinamica se recomienda al menos 40-48 GB de VRAM para margen operativo.
- GPU recomendadas: NVIDIA Blackwell SM120 (RTX 5090, RTX PRO 6000, B200). El motor basalt esta disenado para NVFP4 nativo de esta generacion.
- Consumer GPU: cabe en RTX PRO 6000 (96 GB) y en RTX 5090 (32 GB) solo con offload parcial o variante GGUF/Strata; en RTX 3090/4090 el autor recomienda explicitamente las variantes GGUF o Strata, no este contenedor.
- Opciones de despliegue: motor `basalt` (jesdga95/basalt) con `bin/basalt serve --kv int8 --vision dynamic`; variantes GGUF para llama.cpp/Ollama y Strata como alternativas.
- Latencia y throughput: no disponibles; la decodificacion especulativa DFlash 2 y MTP estan integradas para reducir latencia, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales, ~3B activos | Hasta 1M (verificado 961K) | Apache 2.0 | `.basalt` NVFP4, 34,38 GB |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales, ~3B activos | No disponible | Apache 2.0 | safetensors BF16 |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (padre) | 35B totales, ~3B activos | Hasta 1M | Apache 2.0 | BF16 / Q8_0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos | No disponible | No disponible | No disponible |

El modelo stock obtiene 88,92% de media macro frente al 89,33% del padre post-entrenado. Las variantes GGUF y Strata del mismo autor ofrecen el mismo modelo para GPUs no Blackwell.

## Limitaciones y advertencias

- La evaluacion publicada corresponde al padre BF16/Q8_0; no hay re-ejecucion de los splits completos sobre el contenedor NVFP4, por lo que el rendimiento real de esta cuantizacion puede diferir.
- La abliteracion y el modo uncensored eliminan rechazos por defecto: riesgo alto de generar contenido danino, sesgado o ilegal sin supervisacion; el autor declara que no respalda su uso indebido.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen4 hereda los del corpus de entrenamiento original, no auditados aqui.
- Riesgo de alucinacion: no cuantificado; los benchmarks academicos no miden factualidad en dominio abierto.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir politicas de plataformas o normativa local; la responsabilidad recae en el desplegador.
- Dependencia de hardware: el formato `.basalt` requiere el motor basalt y GPU Blackwell; fuera de ese ecosistema hay que recurrir a las variantes GGUF/Strata.
- El contenedor de 34,38 GB no cabe holgadamente en GPUs consumer de 24-32 GB sin offload, lo que degrada latencia y throughput.
- Modelo de autor unico con 1 like y 1.766 descargas: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo padre: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor basalt: https://github.com/jesdga95/basalt
- Artefactos de evaluacion: `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` en el repositorio del modelo
