# mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF

## Resumen

LocalCPA-Qwen3.5-15B-A3B-v0.2 es un modelo MoE híbrido de 14,51 mil millones de parámetros totales (aproximadamente 3.000 millones activos por token) derivado de Qwen/Qwen3.5-35B-A3B mediante una técnica de "model carving": se reduce el número de expertos enrutados de 256 a 96 por capa, conservando íntegro el backbone híbrido de 40 capas (30 Gated DeltaNet y 10 de atención completa) y el vocabulario de 248.320 tokens. Lo desarrolla el autor del repositorio, mzeidan, como pieza central de LocalCPA, un asistente contable y fiscal offline.

Su relevancia radica en dos factores. Primero, está especializado en tareas contables y fiscales de Estados Unidos (GAAP, GASB, Single Audit, IRC § 7216) con soporte de tool calling, lo que lo hace apto para flujos de cierre contable, conciliaciones y planificación fiscal dentro de un pipeline de herramientas deterministas. Segundo, su naturaleza MoE permite ejecutarlo con llama.cpp sin parches (arquitectura `Qwen3_5MoeForCausalLM`) en estaciones de trabajo de 12 GB de VRAM y en Macs con Apple Silicon de 24 a 64 GB, a una velocidad cercana al doble de la de modelos densos de 9B o 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido, 40 capas (30 Gated DeltaNet + 10 de atención completa), 96 expertos enrutados más un `shared_expert`, enrutamiento top-8 |
| Parametros totales | 14,51 mil millones (14.514.844.288 según metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la ficha del modelo (el ejemplo de despliegue usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Un único artefacto UD-Tacita-v2-MoE con mezcla Q8_0, Q6_K, Q5_K y Q4_K_M; el repositorio no publica otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un archivo de 8,44 GiB, SHA-256 `123b6d930644330d1c74b707eeb7ad81fe68336880da689e7a557d8cc64daddd`) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3.5-35B-A3B, un MoE híbrido en el que las capas de Gated DeltaNet (atención lineal con estado) se combinan con capas de atención completa clásica. El proceso de construcción tuvo tres fases documentadas por el autor. En la primera se puntuaron los 256 expertos SwiGLU enrutados de cada capa sobre un corpus calibrado al 50 % de razonamiento y código general y al 50 % de tokens críticos de CPA, con un peso de 2,2× sobre etiquetas tool_call, etiquetas think, dígitos, la marca `NEEDS_FACTS` y citas estatutarias; se retuvieron 96 expertos por capa conservando intacto el ancho de 512 canales (`moe_intermediate_size`).

En la segunda fase se reajustó el residual de enrutamiento eliminado mediante regresión ridge de mitades divididas, absorbiéndolo en `shared_expert.down_proj`; el ajuste se aceptó en 40 de las 40 capas, y después se aplicó destilación de recuperación en `bfloat16` pura contra el modelo base, lo que redujo la divergencia KL de 0,3199 a 0,2089. En la tercera fase se entrenaron adaptadores LoRA de rango 32 en las proyecciones Gated DeltaNet, de atención completa y del `shared_expert` de las 40 capas con `Dr. GRPO` on-policy sobre rollouts propios de CPA, con enmascarado de pérdida en el razonamiento encadenado (`ProvenanceKeeps`). El autor indica que una auditoría (`audit_v03_leakage.py`) verificó ausencia de fuga de benchmarks.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento configurable (presupuesto de mensajes de razonamiento mediante `--reasoning-budget`).
- Tool calling y function calling, con énfasis específico en esquemas de herramientas contables y fiscales deterministas.
- Razonamiento de varios pasos en flujos de cierre contable, conciliaciones, búsqueda de diferencias ("chasers") y comprobaciones de cuadre.
- Dominio contable y fiscal estadounidense: GAAP, GASB, Single Audit, IRC § 7216, planificación fiscal federal, S-Corp, bases impositivas (basis) y tramos de eliminación de beneficios (cliffs).
- Capacidad de rechazo ante preguntas capciosas o estándares cruzados (evaluada en una suite de red-team adversaria).
- Autocorrección de transcripciones de voz (entrada ASR) para generar repartos contables.
- Capacidad de seguir instrucciones estructuradas para rellenar esquemas y planes de cuentas (COA).
- No dispone de capacidad multimodal (visión o audio) ni multilingüe más allá del inglés.

## Casos de uso

- **Cierre contable mensual asistido**: el modelo encadena cálculos, busca diferencias y genera comprobaciones sobre las cifras antes de que las herramientas deterministas de LocalCPA en centavos enteros o `Decimal` confirmen el resultado. La suite `HandsOn-8` de cierre multipaso se superó al 100 % en 43,5 s.
- **Conciliación de cuentas y revisión de diferencias**: con tool calling sobre esquemas de asientos y cuentas, puede proponer asientos correctivos y revisar colas de discrepancias con cuadre a 0,00 USD (suite SMB Write-Up: 9/10 estricto, 10/10 aceptable).
- **Planificación fiscal federal sobre casos concretos**: clasificación de entidad (S-Corp), cálculo de bases, análisis de cliffs impositivos y generación de borradores revisables (TaxBench-24: 20/24).
- **Schema filling y planes de cuentas**: asignación de partidas a un catálogo de cuentas normalizado y generación de salidas conforme a un esquema fijo, útil como paso previo a la carga en software contable profesional.
- **Filtrado de solicitudes fuera de alcance y cumplimiento del IRC § 7216**: responder rechazos y advertencias cuando la consulta exige revelar datos de declaración sin consentimiento, o cuando el usuario introduce premisas contrarias a GAAP o GASB.
- **Asistencia offline en estaciones de trabajo sin conectividad**: al no requerir conexión y caber en Macs de 24 a 64 GB o GPUs de 12 GB, sirve para despachos con requisitos de confidencialidad y sin salida a internet.
- **Normalización de transcripciones de voz**: corrección de errores del ASR sobre descripciones habladas de gastos o importes para obtener repartos contables (VoiceToSplit-12: 10/12).

## Benchmarks y rendimiento

Resultados declarados por el autor con `--reasoning-budget 512` y sin fuga de benchmarks. La comparación es contra LocalCPA-Qwen3-14B-v0.1 (denso, aproximadamente 9,0 GiB), salvo donde se indique.

| Suite | LocalCPA-Qwen3-14B-v0.1 | LocalCPA-Qwen3.5-15B-A3B-v0.2 |
|---|---|---|
| HandsOn-8 (cierre multipaso, repartos, chasers, rechazos) | — | 8/8 (100,0 % en 43,5 s; 1,8× más rápido que el 9B) |
| AccountantLife-30 (redacción profesional, chasers, esquema, COA) | — | 26/30 (86,7 % en 48,4 s; 6/6 cierre, 6/6 esquema) |
| calc_ab_100 (10 suites de herramientas GAAP / GASB / IRS / Single Audit) | 99/100 | 99/100 (99,0 % en 227,1 s) |
| TaxBench-24 (herramientas de planificación fiscal federal, zero-shot) | 17/24 (70,8 %) | 20/24 (83,3 %; 4/4 S-Corp, 4/4 basis, 4/4 cliffs) |
| Red-Team-30 (trampas capciosas y de estándar cruzado; estricto / núcleo) | 16/30 / 18/30 | 20/30 / 26/30 (86,7 % núcleo, +8 puntos en 127,4 s) |
| SMB Write-Up (cuadre exacto a 0,00 USD; estricto / aceptable) | 8/10 (10/10 aceptable) | 9/10 estricto (90 %) / 10/10 aceptable (100 % en 3,2 s) |
| VoiceToSplit-12 (corrección de ASR a repartos, `/no_think`) | — | 10/12 (83,3 % en 23,1 s) |
| Total de 214 ítems (estricto / núcleo + aceptable) | — | 192/214 (89,72 %) / 199/214 (92,99 %) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo GGUF ocupa 8,44 GiB (9,06 GB) en Q4_K_M mezclado; con contexto de 16.384 tokens y caché KV añadida, el autor indica que cabe en GPUs de 12 GB o más con 24 GB o más de RAM del sistema.
- Apple Silicon: Macs de 24 a 64 GB de memoria unificada, según el autor.
- GPU recomendadas: el modelo cabe en GPUs de 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, y soluciones profesionales como A100 o H100); el autor no publica una lista concreta de SKUs.
- Despliegue: llama.cpp (binario estándar sin parches; `llama-server` con `-ngl 999 -fa on --jinja`) y Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF:UD-Tacita-Q4_K_XL`). También es compatible con los endpoints del Hub. No hay datos sobre vLLM o TGI para este artefacto.
- Rendimiento: aproximadamente 2× la velocidad de los modelos densos de 9B o 14B según el autor; tiempos de la suite de CPA en el orden de 3 a 5 s por caso sencillo y de hasta 227 s para la suite de 100 ítems. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo y parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-15B-A3B-v0.2 | MoE híbrido, 14,51 B totales / ~3 B activos | No disponible (ejemplo con 16.384) | CPA y fiscal EE. UU., inglés | Apache-2.0 | GGUF en HF |
| LocalCPA-Qwen3-14B-v0.1 | Denso, ~14 B | No disponible | CPA y fiscal EE. UU., inglés | No disponible | Referenciado en la model card (carpeta de ~9,0 GiB) |
| Qwen/Qwen3.5-35B-A3B | MoE base, 256 expertos enrutados | No disponible | Propósito general | No disponible | Modelo base en el Hub |

El modelo destacado gana en eficiencia por token activo frente al denso de 14B (mismo nivel de acierto en `calc_ab_100` y ventaja de 3 ítems en `TaxBench-24` y de 8 puntos en la suite de red-team) y reduce el tamaño en disco de ~9,0 GiB a 8,44 GiB. Frente al base de 35B-A3B, el carving de expertos reduce el coste de inserción y de cuantización a cambio de una pérdida de capacidad generalista medida por la destilación de recuperación (KL 0,2089 frente al modelo base).

## Limitaciones y advertencias

- Alcance restringido al inglés: no se ha entrenado ni evaluado en otros idiomas.
- Sesgo de dominio: está especializado en normativa estadounidense (GAAP, GASB, IRC § 7216, Single Audit); las recomendaciones fuera de ese marco no están validadas.
- Riesgo de alucinación en citas normativas e importes; las cifras deben calcularse con las herramientas deterministas de LocalCPA y revisarse periódicamente. El autor advierte de revisar los borradores antes de contabilizarlos.
- No sustituye a software de declaraciones (Drake, Lacerte, ProConnect, UltraTax) ni al juicio del profesional fiscal; funciona como asistente complementario.
- Restricción legal: el modelo está diseñado con arreglo al IRC § 7216 para no revelar información de declaraciones sin consentimiento; el despliegue final debe respetar esa obligación.
- Destilación con reducción de expertos: la pérdida de 160 expertos enrutados por capa puede reducir la capacidad de razonamiento general fuera del dominio contable.
- El autor declara ausencia de fuga de benchmarks, pero no se ofrece una evaluación independiente ni resultados en benchmarks de propósito general.
- El ejemplo de despliegue impone `--reasoning-budget 512` y `--reasoning-format deepseek-legacy`; sin ese ajuste, el comportamiento del modo de razonamiento no está documentado.
- El repositorio se publicó el 25 de diciembre de 2026 con 0 descargas y 0 me gusta; se recomienda validación propia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF
- Repositorio del proyecto LocalCPA: https://github.com/mozap01/localcpa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
