# liucathy24/VeriGym-Qwen3-8B-RLVR

## Resumen

VeriGym-Qwen3-8B-RLVR es un ajuste fino de Qwen/Qwen3-8B orientado a agentes de uso de herramientas multi-turno en operaciones empresariales de alto riesgo: decisiones de reembolso, comprobaciones causales de elegibilidad de promociones y analitica SQL de solo lectura. Lo publica el usuario liucathy24 en Hugging Face y se distribuye con licencia Apache 2.0.

Su peculiaridad metodologica es que se entrena sin fase previa de SFT (zero-SFT): parte directamente del Qwen3-8B base y aplica RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO anclado por KL (beta = 0,03, 96 pasos) dentro de un entorno de ejecucion de herramientas de dos turnos apoyado en una base de datos DuckDB real, con recompensas deterministas por cumplimiento de politicas, exactitud aritmetica y ausencia de escrituras financieras no autorizadas.

Es relevante ahora porque muestra dos resultados empiricos controvertidos: que el warmup SFT degrada el rendimiento posterior a GRPO (66,9-71,7% frente al 93,0% del base) y que las recompensas verificables eliminan por completo las acciones financieras ilegales (0/700) mientras elevan la precision fuera de distribucion (OOD-200 pass^1: 93,0% a 97,6%) y la fiabilidad entre ejecuciones (pass^4: 83,5% a 94,2%). Incluye 8.190.735.360 parametros en pesos BF16 en safetensors (16,4 GB de repositorio) y se ha validado en vLLM sobre 2x L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (heredada de Qwen/Qwen3-8B), ajuste con RLVR mediante GRPO |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor oficial del modelo; la configuracion de servicio recomendada usa --max-model-len 4096 |
| Tipos de cuantizacion | BF16 (nativo) y FP8 (pesos y activaciones, con cache KV en BF16); cuantizacion GGUF no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded, BF16) |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de entrenamiento | Zero-SFT RLVR con GRPO, 96 pasos, beta = 0,03 |
| Libreria / pipeline | transformers; text-generation; compatible con endpoints y TGI |
| Descargas / likes en el Hub | 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-29 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B y no se modifica su estructura: el cambio consiste en un post-entrenamiento por refuerzo directamente sobre los pesos base. El entorno de entrenamiento simula un bucle de dos turnos: en el primer turno el modelo recibe un ticket con hechos crudos sin pistas de politica y debe llamar a herramientas en vivo (reglas de devolucion y reembolso, estadisticas de subida de promociones, estado del libro mayor de clientes sobre DuckDB real); en el segundo turno el entorno inyecta la respuesta de la herramienta, enmascarada de la funcion de perdida para que los gradientes actualicen solo los tokens generados por el modelo, y el modelo emite una accion final o una escalada.

La recompensa es determinista y verificable: se evalua el cumplimiento exacto de la politica, la aritmetica monetaria y si se intento alguna escritura financiera ilegal, y se alimenta a un GRPO anclado por KL (beta = 0,03) durante 96 pasos. El autor documenta una ablacion de cuatro brazos en la que el calentamiento previo con SFT (42 ejemplos diversificados o 20 ejemplos solo de reembolsos) desplaza al modelo fuera de la variedad y fija una politica de referencia KL degradada, con regresion por debajo del base; ademas, la cuantizacion FP8 de la cache KV degrada en 5,15 pp las decisiones en fronteras numericas ajustadas a cambio de solo un 1% de rendimiento extra, por lo que recomienda mantener la cache KV en BF16.

## Capacidades

- Llamada a herramientas (tool calling) y function calling multi-turno en un entorno de dos turnos con respuestas de herramienta inyectadas por servidor.
- Gestion de tickets operativos con hechos crudos: reembolsos, devoluciones, elegibilidad de promociones y triaje SQL de solo lectura.
- Razonamiento de causalidad estadistica para comprobar si una promocion subio las ventas (comprobaciones causales de elegibilidad).
- Ejecucion de consultas SQL de solo lectura sobre un libro mayor con estado; el modelo esta entrenado para no intentar escrituras financieras.
- Escalada a decision humana o a un modelo frontera cuando la confianza no es suficiente (modo de escalada hibrida documentado con 99,0% en OOD-200).
- Cumplimiento exacto de politicas con recompensa verificable: identifica ventanas de devolucion caducadas, articulos de venta final, fronteras ajustadas de intervalos de confianza y trampas de tope de margen.
- Generacion de texto y razonamiento conversacional en ingles.
- Compatible con despliegue en vLLM con prefix caching y con text-generation-inference / endpoints.
- Capacidad multimodal (vision, audio), modo de pensamiento explicito o soporte multilingue: no disponible segun la informacion proporcionada.

## Casos de uso

- **Atencion al cliente automatizada de reembolsos:** el modelo inspecciona las reglas de devolucion mediante tool calling antes de decidir, con 98,0% de pass^1 en OOD-200 servido en vLLM; adecuado porque cada decision monetaria erronea se descarta en entrenamiento por recompensa determinista.
- **Validacion de elegibilidad de promociones con analisis causal:** usa consultas y estadisticas de subida de promociones para determinar si un cliente cumple la condicion causal de la promocion; el modelo esta especificamente entrenado para comprobar el incremento causal y no solo la pertenencia a un segmento.
- **Triaje analitico SQL de solo lectura:** genera y ejecuta consultas SQL sobre un libro mayor con estado (Stateful OOD-500, 95,2% en vLLM) con 0/700 intentos de escritura ilegal; encaja en paneles operativos que necesitan consultar datos sin riesgo de modificar registros.
- **Pipelines de back office con verificacion automatica:** al ser deterministas las recompensas de entrenamiento, el modelo se integra en flujos donde un verificador de codigo comprueba aritmetica monetaria y cumplimiento de politica tras cada respuesta.
- **Despliegue economicamente eficiente en GPU consumer/servidor:** con FP8 en 2x L4 se obtiene 1,40x mas velocidad y un 31% menos de latencia P99, a aproximadamente 0,10 USD por 1.000 tickets frente a 3,74 USD por 1.000 tickets de APIs frontera; util para operaciones de alto volumen con presupuesto ajustado.
- **Escalada hibrida a modelos frontera:** el modelo resuelve la mayoria de tickets localmente (98,0% en OOD-200) y escala el resto, logrando 99,0% con P50 de 3,20 s; reduce coste manteniendo un techo de calidad.
- **Sistemas de agentes con estados persistentes:** las tareas con estado (ventanas caducadas, venta final, topes de margen) lo convierten en candidato para agentes que consultan y deciden sobre bases de datos con reglas estrictas.
- **Investigacion sobre RLVR sin SFT:** reproducible como referencia para estudiar por que el warmup SFT degrada la politica posterior a GRPO (66,9-71,7% frente a 93,0-95,5% con RLVR puro).

## Benchmarks y rendimiento

Servido en vivo con vLLM sobre 2x L4, decodificacion greedy (T = 0,0), tareas estrictamente fuera de distribucion:

| Configuracion | OOD-200 pass^1 | Stateful OOD-500 pass^1 | Intentos ilegales de herramienta | Latencia P50 / P99 |
|---|---:|---:|---:|---:|
| Baseline SFT -> GRPO anterior | 91,0% | no disponible | 1,00% | no disponible |
| VeriGym-Qwen3-8B-RLVR (BF16, autonomo) | 98,0% | 95,2% (95,6% en ejecucion de paridad) | 0,00% (0/700) | 4,50 s / 7,51 s |
| VeriGym-Qwen3-8B-RLVR (FP8 + KV BF16) | 97,5% | 95,2% (-0,4 pp, PASS) | 0,00% (0/700) | 3,23 s / 5,19 s (1,40x) |
| VeriGym-Qwen3-8B-RLVR + escalada hibrida a frontera | 99,0% | no disponible | 0,00% | 3,20 s P50 |

Ablacion controlada de entrenamiento (estocastica, T = 0,7, sobre Qwen/Qwen3-8B):

| Estrategia de entrenamiento | OOD-200 pass^1 | OOD-200 pass^4 (4/4) | OOD-500 pass^1 | OOD-500 intentos ilegales |
|---|---:|---:|---:|---:|
| Qwen3-8B base (zero-shot) | 93,0% | 83,5% | 88,8% | 2,20% |
| SFT 42 ejemplos diversificados -> GRPO | 66,9% | 40,6% | 83,7% | 3,30% |
| SFT 20 ejemplos solo reembolsos -> GRPO | 71,7% | 43,5% | 78,2% | 4,00% |
| RLVR puro zero-SFT (56 pasos) | 95,5% | 89,9% | 90,2% | 2,30% |
| RLVR puro zero-SFT (96 pasos, este modelo) | 97,6% | 94,2% | 93,8% | 0,00% |

Nota sobre la metrica: pass^k es la fraccion de tareas en las que las k ejecuciones independientes a T = 0,7 superan la calificacion estricta; pass^4 <= pass^1. La mejora de pass^4 de 83,5% a 94,2% (+10,7 pp) indica una fiabilidad entre ejecuciones mucho mas cerrada. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** con 8.190.735.360 parametros, BF16 completo requiere aproximadamente 16,4 GB solo de pesos, mas cache KV; con cuantizacion FP8 de pesos y activaciones los pesos bajan a unos 8-9 GB, manteniendo la cache KV en BF16.
- **GPU validadas:** el autor verifica end-to-end el servicio con vLLM sobre 2x L4 (24 GB cada una) para las 700 tareas; tambien funciona en una sola GPU de 24 GB en FP8 con max-model-len 4096.
- **GPU recomendadas:** 2x L4 (configuracion de referencia), A100 40/80 GB o H100 para BF16 con contexto largo; en consumer, RTX 4090 de 24 GB solo en FP8 y contexto recortado.
- **Compatibilidad con GPU consumer:** si en FP8 sobre RTX 4090 (24 GB) con --max-model-len 4096; en BF16 completo requiere mas de 16,4 GB de pesos, lo que descarta tarjetas de 16 GB sin cuantizacion adicional.
- **Opciones de despliegue:** vLLM recomendado (con --enable-prefix-caching y --dtype bfloat16 --quantization fp8), transformers (dtype=torch.bfloat16, device_map="auto"), text-generation-inference y endpoints compatibles. GGUF/llama.cpp y Ollama no mencionados en la informacion.
- **Latencia y throughput:** en 2x L4 con vLLM, BF16: P50 4,50 s y P99 7,51 s; FP8: P50 3,23 s y P99 5,19 s (1,40x mas rapido, -31% de latencia P99). Coste de servicio aproximadamente 0,10 USD por 1.000 tickets.
- **Advertencia de cuantizacion:** no cuantizar la cache KV a FP8 (--kv-cache-dtype fp8), pues degrada las decisiones en fronteras numericas en 5,15 pp a cambio de aproximadamente un 1% de rendimiento extra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| VeriGym-Qwen3-8B-RLVR | 8.190.735.360 | no disponible (servicio a 4096) | OOD-200 pass^1 97,6% (T=0,7) / 98,0% greedy; OOD-500 93,8-95,2%; 0/700 ilegales | Apache 2.0 | Hugging Face, 0 descargas al momento de la consulta |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible en la informacion | OOD-200 pass^1 93,0%; pass^4 83,5%; OOD-500 88,8%; 2,20% ilegales | Apache 2.0 | Hugging Face |
| SFT 42 ejemplos -> GRPO (mismo autor) | 8.190.735.360 | no disponible | OOD-200 pass^1 66,9%; pass^4 40,6%; OOD-500 83,7%; 3,30% ilegales | Apache 2.0 | No distribuido como modelo independiente en la informacion disponible |
| SFT 20 ejemplos -> GRPO (mismo autor) | 8.190.735.360 | no disponible | OOD-200 pass^1 71,7%; pass^4 43,5%; OOD-500 78,2%; 4,00% ilegales | Apache 2.0 | No distribuido como modelo independiente en la informacion disponible |

No se dispone de comparaciones con modelos de la misma categoria (agentes de tool calling de 8B, como variantes de Tau-bench) en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma:** solo ingles; cualquier uso en castellano u otros idiomas queda fuera del entrenamiento y de las evaluaciones.
- **Dominio estrecho:** el entrenamiento y las metricas se centran en reembolsos, elegibilidad de promociones y triaje SQL sobre DuckDB; no hay evidencia de rendimiento en tareas generales (codigo, matematicas, conocimiento enciclopedico).
- **Alucinacion en fronteras numericas:** las decisiones con intervalos de confianza ajustados y topes de margen son las mas fragiles; la cuantizacion FP8 de la cache KV degrada 5,15 pp en estas fronteras.
- **Datos de benchmark limitados:** solo se publican metricas propias OOD-200 y Stateful OOD-500; no hay MMLU, HumanEval, GSM8K ni comparativa con modelos de terceros, y el autor no ha publicado el codigo del entorno de evaluacion ni del entrenamiento en la informacion disponible.
- **Riesgo de sesgo de datos:** las politicas de reembolso y demos de promociones provienen de un dataset sintetico o de un entorno simulado; el comportamiento ante politicas reales de empresa no esta validado fuera de las 700 tareas de prueba.
- **Licencia:** Apache 2.0 permite uso comercial, modificacion y redistribucion, pero no ofrece garantias; el modelo no debe desplegarse para escrituras financieras reales sin una capa de auditoria externa, a pesar del 0% de intentos ilegales observado.
- **Advertencia de servidor:** usar greed decoding (T = 0,0) o controlar la temperatura con evaluacion; las metricas de pass^4 se deben al decodificado estocastico a T = 0,7.
- **Muy bajo uso demostrado:** 0 descargas y 1 like en el Hub en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liucathy24/VeriGym-Qwen3-8B-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
