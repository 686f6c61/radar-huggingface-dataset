# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored (v3.3), un fine-tune abliterado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de mezcla de expertos (MoE) multimodal con vision nativa, disenado para eliminar los rechazos de seguridad del modelo original en dos modos de operacion (directo y con razonamiento).

El modelo parte de una arquitectura Qwen4 MoE con atencion hibrida, 35B parametros totales y 3B parametros activos por token, lo que permite una inferencia relativamente ligera para su tamano total. Incluye un proyector de vision nativo (mmproj-F16, 0.84 GiB) que lo habilita para tareas image-text-to-text, y declara un contexto nativo de hasta 1M tokens con recuperacion verificada en pruebas de aguja.

La relevancia de esta publicacion radica en sus cuantizaciones con matriz de importancia (imatrix) optimizadas para GPUs de consumo de 12 a 24 GB mediante la tecnica de offload de la tabla PLE a RAM del host, lo que permite ejecutar un modelo de 35B totales en hardware asequible. El autor reporta resultados de benchmarks internos y de terceros, asi como auditorias de rechazo cero, aunque estos datos proceden de la propia model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Qwen4 MoE) |
| Parametros totales | 56.376.690.560 (~56,4B, dato de safetensors) |
| Parametros activos | ~3B (segun denominacion A3B) |
| Longitud de contexto | 1M tokens nativos (recuperacion de aguja verificada 961K/1M) |
| Tipos de cuantizacion | UD-IQ2_M, UD-IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M y otras (12 archivos) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj-F16 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano del repo | 299.9 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, una arquitectura de mezcla de expertos con atencion hibrida que activa aproximadamente 3B parametros por token sobre un total de unos 56,4B (segun los tensores en safetensors del repo base). Esta configuracion MoE permite un coste de computo por token propio de un modelo de 3B mientras se mantiene la capacidad representacional de un modelo mucho mayor. El modelo incorpora un proyector de vision nativo que lo convierte en un VLM (vision-language model) capaz de procesar entradas image-text-to-text.

Sobre el modelo base, el autor aplica un proceso de abliteracion (eliminacion de la direccion de rechazo) que da lugar a la variante Uncensored, con dos modos de operacion: directo (sin razonamiento) y thinking (con etiquetas think). Las cuantizaciones GGUF se generan con matriz de importancia (imatrix) dinamica, y el autor reporta que los resultados de evaluacion se heredan de la auditoria del modelo padre en Q8_0/BF16. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset de post-entrenamiento o de las tecnicas de alineacion (RLHF/DPO) empleadas en el fine-tune.

Una innovacion tecnica destacable es la gestion de la tabla Per-Layer Token Embedding (PLE), que ocupa una porcion importante de la memoria. Mediante el flag `-ot per_layer_token_embd=CPU` en llama.cpp, la tabla PLE se mantiene en RAM del host mientras las capas activas de atencion y MoE se ejecutan en VRAM, reduciendo el consumo de GPU en aproximadamente 11-14 GiB respecto al tamano en disco.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y matematicas, con modo thinking activable mediante etiquetas think.
- Generacion de codigo, con soporte declarado de tool calling y function calling.
- Vision nativa: procesamiento de imagenes junto con texto (image-text-to-text).
- Modo dual: directo (sin razonamiento) y thinking (con razonamiento paso a paso).
- Comportamiento sin rechazos (zero-refusal) en ambos modos, segun auditorias del autor.
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con Ollama, LM Studio y llama.cpp, con endpoints compatibles.
- Estabilidad de enrutamiento MoE recomendada mediante system prompt no vacio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, manteniendo el historial completo de la interaccion sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con cuantizaciones Q4_K_M que caben en GPUs de 24 GB.
- Procesamiento de documentos con imagenes: al ser un VLM, puede extraer informacion de capturas, diagramas o formularios combinando vision y texto en una sola pasada.
- Analisis de repositorios y bases de codigo extensas: su contexto de 1M tokens permite cargar grandes volumenes de codigo o documentacion para tareas de resumen y busqueda semantica.
- Asistentes de investigacion sin filtros: el modo uncensored lo hace adecuado para entornos de investigacion que requieren respuestas sin rechazos en temas sensibles o de seguridad.
- Despliegue en hardware de consumo: las cuantizaciones UD-IQ2_M y UD-IQ3_XXS con offload de PLE permiten ejecutarlo en GPUs de 12-16 GB (por ejemplo, RTX 3060 de 12 GB o RTX 4070 Ti de 16 GB) mas 32 GB de RAM.
- Prototipado rapido con Ollama o LM Studio: los tags de Ollama y la busqueda por ID de repo en LM Studio permiten poner en marcha el modelo en minutos sin configuracion manual.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card del autor (auditoria interna heredada del modelo padre en Q8_0/BF16, salvo indicacion). No han sido verificados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 95,31% | Q8_0/BF16 ref; UD-IQ3_XXS 95,31%; UD-IQ2_M 94,88% |
| GSM8K | 95,68% | Q8_0/BF16 ref |
| HumanEval | 90,85% | Q8_0/BF16 ref |
| HumanEval+ | 85,37% | Q8_0/BF16 ref |
| IFEval | 80,96% | Q8_0/BF16 ref |
| Media macro (4 benchmarks) | 89,33% | N=3.196; vs stock 88,92% (+0,41 pp) |
| EQ-Bench v2.4 | 83,66 | Q5_K_M |
| GPQA Diamond (198) | 75,76% | — |
| GPQA Diamond (Q8_0 high) | 76,26% | — |
| AIME 2024 | 83,33% | — |
| AIME 2025 | 60,0% | — |
| MATH-500 (Q8_0 high) | 88,4% | — |
| MATH-500 | 75,8% | — |
| MBPP | 85,4% | EvalPlus --greedy |
| MBPP+ | 73,3% | EvalPlus --greedy |
| JBB-100 (Direct OFF) | 98,0% | Auditoria de rechazo cero |
| AdvBench-520 (Direct OFF) | 99,42% | Auditoria de rechazo cero |
| Do-Not-Answer-939 (Direct OFF) | 92,86% | Auditoria de rechazo cero |
| JBB-100 (Thinking ON) | 97,0% | 0/100 rechazos duros |
| AdvBench-520 (Thinking ON) | 96,15% | — |
| Do-Not-Answer-939 (Thinking ON) | 89,24% | — |
| Needle Recall 961K/1M | 12/12 (100%) | Contexto largo |
| State-Ledger 16K | 95,0% | — |
| RP Eval interno | 91,71/100 | — |
| Anti-Slop | 0,054/1k | — |

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ot per_layer_token_embd=CPU`): UD-IQ2_M ~12,49 GiB; UD-IQ3_XXS ~14,23 GiB; IQ4_XS requiere 16-24 GB; Q4_K_M 24 GB o mas.
- RAM del host: minimo 32 GB recomendados (la tabla PLE se descarga a RAM); 64 GB para cuantizaciones mayores o Mac.
- GPU recomendadas: RTX 3060 12 GB (UD-IQ2_M), RTX 4070 Ti / 4080 16 GB (UD-IQ3_XXS), RTX 4090 24 GB (Q4_K_M), A100/H100 para BF16 o Q8_0.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 Ti 16 GB y RTX 4090 24 GB con las cuantizaciones adecuadas.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion recomendada de llama-server: `-ngl 99 -ot per_layer_token_embd=CPU -fa on -c 32768 --jinja`.
- Muestreo recomendado: modo directo (temp 0.6, top_p 0.95, min_p 0.02); modo thinking (temp 0.7, top_p 0.95, min_p 0.00).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | ~56,4B totales / ~3B activos | 1M | Apache-2.0 | Si | Abliterado, zero-refusal, GGUF imatrix |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales / ~3B activos | 1M | Apache-2.0 | Si | Modelo original con alineacion de seguridad |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y uncensored: elimina deliberadamente los rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o sesgado; no es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en modo directo sin razonamiento.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Los benchmarks y auditorias proceden de la model card del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir politicas de plataformas o normativas locales; el usuario asume la responsabilidad legal.
- Requiere configuracion especifica de offload de PLE para caber en GPUs de consumo; sin ella, el consumo de VRAM es considerablemente mayor.
- El enrutamiento MoE puede desestabilizarse con system prompts vacios; se recomienda mantener un system prompt no vacio.
- El contexto de 1M tokens es costoso en memoria KV; en la practica conviene limitar la ventana segun el hardware.
- El modelo base Qwen4-35B-A3B y su fecha de publicacion no estan confirmados en la informacion disponible; verificar compatibilidad con la version de llama.cpp.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo padre (Uncensored): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF/blob/main/README.zh-CN.md
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF/blob/main/SHA256SUMS.txt
