# callensxavier/jepa-rustlm-verus-v1

## Resumen

JEPA-RustLM / Verus v1 es un adaptador LoRA (no un modelo completo) construido sobre Qwen/Qwen2.5-Coder-7B-Instruct y especializado en generación de código Rust formalmente verificado con Verus y el solver SMT Z3. Lo publica el usuario callensxavier como parte del proyecto HiveMind, y su tesis técnica es que el adaptador se entrena exclusivamente dentro del subespacio ortogonal nulo (ker(V_0)) de las representaciones del modelo base, de modo que las capacidades originales de prosa y código no se degradan (lo que el autor denomina "zero-forgetting").

El modelo resuelve un problema concreto: obtener un especialista en verificación formal de Rust sin sacrificar el rendimiento general del modelo base. Según la model card, el adaptador alcanza un Pass@8 del 100,0 % en tareas Verus SMT retenidas (frente al 50,0 % del base) manteniendo una deriva mínima en WikiText y LAMBADA (deltas de -0,00004 y -0,00020). La relevancia actual está en el creciente interés por pipelines de código asistido con garantías formales, aunque conviene tratar las cifras como declaraciones del autor pendientes de replicación independiente.

El repositorio es pequeño (0,1 GB), tiene cero descargas y cero likes en el momento de la consulta, y se distribuye bajo AGPL-3.0. La información disponible proviene íntegramente de la model card del autor; no hay pipeline declarado ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado (ThinProjectedLoRALinear, Delta W = B A P_0) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-7B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (se menciona un artefacto GGUF en model/, sin detallar variantes) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador LoRA y artefacto GGUF (release_manifest.json con SHA-256); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. Sobre él se aplica un adaptador LoRA cuya actualización se restringe algebraicamente al espacio nulo ortogonal de una matriz de referencia V_0: Delta W = B A P_0, con P_0 = I - V_0^T V_0. El autor afirma que esta construcción se verificó formalmente en Lean 4 (fichero lean4/JepaLeanMMLeCunSpec.lean, teoremas T1–T24, cero "sorry"), garantizando que las direcciones de prosa de referencia permanecen invariantes (norma de B A V_0^T inferior a 1e-5) y que múltiples especialistas de dominio pueden componerse linealmente mediante HiveMind Swarm Federated Fusion (teorema T23).

El entrenamiento combina el dataset verus-lang/verus con GRPO (Group Relative Policy Optimization) y verificación real mediante Verus v0.2026.11.29 y Z3 4.16.0 como oráculo. Se mencionan además evaluaciones con MultiPL-E humaneval-rs ejecutadas con rustc. El autor declara entrenamiento en una NVIDIA Tesla T4 local con al menos 4.300 MiB de VRAM libre, y un embedder de CPU compatible con cero VRAM en el puerto :8096. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO citado.

## Capacidades

- Generación de código Rust con anotaciones de especificación Verus y descargas de obligaciones de verificación a Z3.
- Razonamiento sobre verificación formal: el adaptador produce código orientado a pasar comprobaciones SMT, no solo a compilar.
- Ejecución de tareas de verificación tipo oracle (16 tareas Verus SMT reportadas como 16/16 verificadas).
- Generación de código Rust estándar evaluada con MultiPL-E humaneval-rs (Pass@8 del 95,8 % según el autor).
- Composición con otros especialistas del ecosistema HiveMind mediante fusión federada (declarado, no verificado de forma independiente).
- Conservación de las capacidades del modelo base (prosa y código general) gracias a la restricción al espacio nulo, según métricas de deriva del autor.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado.

## Casos de uso

- Generación de código Rust con contratos formales: el adaptador produce funciones Rust anotadas con precondiciones, postcondiciones e invariantes de Verus, adecuadas para módulos críticos donde se exige verificación estática más allá del compilador.
- Integración en pipelines de CI con oráculo Z3: dado que el autor reporta verificación end-to-end con Verus y Z3, el modelo puede emplearse para proponer parches que un paso posterior de CI valide automáticamente antes de fusionar.
- Asistencia en proyectos Rust existentes: la model card cita pruebas reales sobre repositorios como rusty-SUNDIALS (113 tests superados en 20,02 s) y rusty-Fenris-CMRR (6 tests en 9,72 s), lo que sugiere uso para tareas de mantenimiento y corrección en bases de código reales.
- Formación y revisión de especificaciones: útil para que ingenieros aprendan a traducir invariantes informales a anotaciones Verus, con el solver como comprobador inmediato.
- Investigación en olvido catastrófico: el adaptador sirve como banco de pruebas reproducible para estudiar técnicas de proyección ortogonal y composición de especialistas, dado que se publican teoremas en Lean 4 y artefactos de release.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un base de 7B y declararse compatible con una T4 y con un embedder de CPU sin VRAM, encaja en entornos de laboratorio con GPUs de gama media para prototipado de verificación formal.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no replicados de forma independiente):

| Metrica | Valor medido | Base |
|---|---|---|
| Heldout Verus SMT Pass@8 | 100,0 % | 50,0 % |
| Heldout Verus SelfJEPA1 vs Rand1 | 50,0 % vs 67,2 % | no disponible |
| MultiPL-E HumanEval-rs Pass@8 | 95,8 % | 100,0 % |
| RankMe / Verb R@5 / Sym R@5 | 98,3 / 96,1 % / 94,5 % | no disponible |
| Deriva WikiText / LAMBADA | -0,00004 / -0,00020 | no disponible |
| Max P_0 Intrusion | 3,13e-07 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval en Python) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor declara entrenamiento en una Tesla T4 con al menos 4.300 MiB libres; para inferencia del base de 7B en FP16 se necesitan aproximadamente 14-16 GB, y en cuantización de 4 bits alrededor de 4-6 GB (estimación estándar para un modelo de 7B, no confirmada en la información).
- GPU recomendadas: T4 (citada por el autor), RTX 4090, A100 o H100 para despliegues con mayor throughput; no hay datos de latencia ni throughput publicados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 con cuantización de 4-8 bits; no confirmado por el autor.
- Opciones de despliegue: se menciona un artefacto GGUF, lo que sugiere compatibilidad con llama.cpp y potencialmente Ollama; para el adaptador LoRA sobre el base se requeriría vLLM, TGI o transformers con PEFT. No se documentan configuraciones concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-RustLM / Verus v1 | 7B (base) + LoRA | no disponible | Rust + Verus + Z3 | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K (según su model card oficial) | Código general | Apache-2.0 | Ampliamente disponible |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128K | Código general | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16K | Código general | Llama 2 Community | Hugging Face |

La comparación directa con especialistas en verificación formal es limitada porque no se conocen adaptadores públicos equivalentes de Rust/Verus con proyección ortogonal; en esa dimensión la información es no disponible.

## Limitaciones y advertencias

- Todas las métricas proceden de la model card del autor; no hay replicación independiente ni revisión por pares, y el repositorio registra cero descargas y cero likes, lo que impide validación comunitaria.
- El modelo es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen2.5-Coder-7B-Instruct y aplicar la proyección P_0, lo que añade complejidad de despliegue y posibles errores de configuración.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes; el uso comercial en servicios de red exige liberar el código fuente correspondiente, lo que puede ser incompatible con productos propietarios.
- El rendimiento en HumanEval-rs es inferior al base (95,8 % frente a 100,0 %), lo que indica una degradación medible en código Rust general a cambio de la especialización formal.
- El resultado SelfJEPA1 vs Rand1 (50,0 % vs 67,2 %) es peor que la línea aleatoria según los propios datos del autor, un indicio que conviene interpretar con cautela.
- No se documentan sesgos, idiomas soportados ni comportamiento ante entradas fuera del dominio Verus/Z3; el riesgo de alucinación en especificaciones formales es relevante porque una anotación incorrecta puede pasar desapercibida si el oráculo no se ejecuta.
- La ventana de contexto efectiva no está confirmada en la información disponible; no debe asumirse la del modelo base sin verificación.
- El ecosistema HiveMind y los teoremas en Lean 4 citados no cuentan con validación externa en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-rustlm-verus-v1
- Repositorio GitHub del proyecto: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-rustlm-verus-benchmark-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset Verus: https://huggingface.co/datasets/verus-lang/verus
