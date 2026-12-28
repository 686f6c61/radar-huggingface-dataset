# mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF

## Resumen

LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF es un modelo especializado en contabilidad, fiscalidad y auditoria, derivado de Qwen/Qwen3.5-35B-A3B mediante un proceso de "model carving" que reduce el numero de expertos de 256 a 96 manteniendo el backbone hibrido de 40 capas. El autor, mzeidan, lo distribuye en formato GGUF con cuantizacion UD-Tacita-Q4_K_XL (8,44 GiB) y lo orienta a un asistente contable offline (LocalCPA) que delega los calculos deterministas a herramientas Decimal externas.

El modelo tiene 14.514.844.288 parametros totales en el archivo de pesos (etiquetado como 15B-A3B) y aproximadamente 3.000 millones de parametros activos por token gracias a su arquitectura Mixture-of-Experts con top-8 routing. Esta pensado para ejecutarse en estaciones de trabajo con 12 GB o mas de VRAM o en Macs Apple Silicon de 24 a 64 GB, usando llama.cpp sin modificaciones.

Su relevancia actual radica en que combina una licencia permisiva (Apache-2.0), consideraciones de cumplimiento con IRC § 7216 (privacidad de informacion fiscal), y un rendimiento superior en benchmarks contables frente a modelos densos de tamano similar, todo ello ejecutable localmente sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet + 10 capas Full Attention, 96 expertos enrutados + shared_expert, top-8 routing |
| Parametros totales | 14.514.844.288 (~14,51B) |
| Parametros activos | ~3,0B |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa 16384 tokens, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | GGUF UD-Tacita-Q4_K_XL (Q4_K_M en expertos enrutados, Q5_K/Q6_K en SSM y shared experts, Q8_0 en atencion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B y aplica un proceso de tres fases para reducirlo manteniendo capacidades contables. Primero, realizo un "critical-token expert carving": rankeo los 256 expertos enrutados SwiGLU de cada capa sobre un corpus calibrado 50% de razonamiento/codigo general y 50% de tokens criticos de CPA (con peso 2,2x sobre etiquetas de tool-call, etiquetas think, digitos, `NEEDS_FACTS` y citas legales), reteniendo 96 expertos y conservando el backbone hibrido completo de 40 capas y un vocabulario de 248.320 tokens.

En segundo lugar, aplico una regresion ridge de particion mitad-mitad (split-half) de forma cerrada para absorber los residuales de enrutamiento en `shared_expert.down_proj`, aceptando la mejora en validacion en 40 de 40 capas, seguida de destilacion de recuperacion protegida por verificador en `bfloat16` contra el modelo base (KL reducida de 0,3199 a 0,2089). Finalmente, entrenamiento con Dr. GRPO on-policy sobre rollouts contables frescos con adaptadores LoRA de rango 32 en todas las proyecciones de Gated DeltaNet, Full Attention y shared_expert, con enmascaramiento de perdida en el CoT (`ProvenanceKeeps`) y verificacion de cero filtracion de benchmarks.

La arquitectura hibrida alterna capas de Gated DeltaNet (state-space no atencional) con capas de atencion completa, lo que reduce coste computacional manteniendo capacidad de recuperacion de contexto largo.

## Capacidades

- Generacion de texto y razonamiento especializado en contabilidad, fiscalidad federal estadounidense, GAAP, GASB y Single Audit.
- Soporte de tool calling orientado a calculo contable determinista (etiquetas de tool-call privilegiadas durante el carving).
- Razonamiento multi-paso con modo thinking configurable (`--reasoning-budget 512` en llama.cpp).
- Manejo de esquemas contables, reconciliacion y colas de revision.
- Correccion de transcripciones de voz (ASR) mediante el modo `/no_think`.
- Capacidad de rechazo ante solicitudes adversarias o fuera de alcance (evaluada en Red-Team-30).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Cierre contable de PYMES: gestiona tareas multi-paso de conciliacion, divisiones y seguimiento (chasers) con contexto de 16K tokens, superando a modelos densos de 9B en velocidad y precision en el benchmark HandsOn-8.
- Generacion de borradores de asientos contables: produce asientos con esquema de plan de cuentas que el runtime LocalCPA valida antes de publicar, evitando contabilizaciones automaticas no verificadas.
- Planificacion fiscal federal: resuelve casos de entidades S-Corp, base fiscal y cliffs federales (benchmark TaxBench-24 con 83,3% de acierto).
- Revision de estados financieros y colas de revision: genera colas de revision con cuadre exacto de 0,00 dolares (benchmark SMB Write-Up con 9/10 estricto).
- Asistencia a auditores en cumplimiento GASB y Single Audit: ofrece respuestas con citas legales verificables y resiste trampas adversarias entre estandares (Red-Team-30).
- Transcripcion y correccion de notas de voz contables: convierte dictado ASR en registros de facturas divididas con autocorrecciones (VoiceToSplit-12 con 83,3%).
- Herramientas de calculo con Decimal: integra con el runtime LocalCPA para ejecutar operaciones de centavos exactos en lugar de aritmetica de punto flotante del LLM.

## Benchmarks y rendimiento

| Suite | LocalCPA-Qwen3-14B-v0.1 (denso) | LocalCPA-Qwen3.5-15B-A3B-v0.2 (MoE) |
|---|---:|---:|
| HandsOn-8 | - | 8/8 (100,0%, 43,5s) |
| AccountantLife-30 | - | 26/30 (86,7%, 48,4s) |
| calc_ab_100 | 99/100 | 99/100 (99,0%, 227,1s) |
| TaxBench-24 | 17/24 (70,8%) | 20/24 (83,3%) |
| Red-Team-30 (estricto) | 16/30 | 20/30 |
| Red-Team-30 (core) | 18/30 | 26/30 (86,7%) |
| SMB Write-Up (estricto) | 8/10 | 9/10 (90%) |
| SMB Write-Up (aceptable) | 10/10 | 10/10 (100%, 3,2s) |
| VoiceToSplit-12 | - | 10/12 (83,3%, 23,1s) |
| Total 214 items (estricto) | - | 192/214 (89,72%) |
| Total 214 items (core + aceptable) | - | 199/214 (92,99%) |

No hay resultados publicados en MMLU, HumanEval, GSM8K ni benchmarks generales fuera de las suites contables citadas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,44 GiB con cuantizacion UD-Tacita-Q4_K_XL; el modelo cabe en GPU consumer de 12 GB y de 16 GB con holgura.
- GPU recomendadas: cualquier GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti 12GB, RTX 4090 24GB, A100, H100).
- Tambien compatible con Apple Silicon de 24-64 GB y estaciones de trabajo con 24 GB o mas de RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LocalCPA Desktop App (macOS y Windows), servidor MCP/CLI via `pip install localcpa`.
- Ventana de contexto sugerida en configuracion de ejemplo: 16384 tokens (`--ctx-size 16384 -fa on`).
- Latencia: en HandsOn-8 completa en 43,5s, aproximadamente 1,8x mas rapido que un modelo denso de 9B comparable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LocalCPA-Qwen3.5-15B-A3B-v0.2 | 14,51B totales / ~3,0B activos | no disponible | Contabilidad y fiscalidad (MoE carveado) | Apache-2.0 |
| LocalCPA-Qwen3.5-18B-A3B-v0.2 | 18B totales (E=128 expertos) | no disponible | Contabilidad (tier Pro, 10,72 GiB) | Apache-2.0 |
| LocalCPA-Qwen3.5-9B-v0.3.5 | 9B densos | no disponible | Contabilidad (laptops 16 GB / GPU 8 GB) | Apache-2.0 |
| LocalCPA-Qwen3-14B-v0.1 | 14B densos (~9,0 GiB) | no disponible | Contabilidad | Apache-2.0 |
| Qwen/Qwen3.5-35B-A3B | 35B totales / ~3B activos | no disponible | Base generalista multilingue | Apache-2.0 |

El modelo ocupa un punto medio entre el tier 9B (para GPUs de 8 GB) y el tier Pro 18B (para GPUs de 16 GB o mas), y rinde en TaxBench-24 mejor que el denso 14B de generacion anterior (+12,5 puntos).

## Limitaciones y advertencias

- Modelo especializado en ingles: no hay soporte multilingue confirmado.
- No es un sistema de presentacion de declaraciones fiscales: debe usarse como asistente complementario a software profesional (Drake, Lacerte, ProConnect, UltraTax) y al juicio de un CPA colegiado.
- El runtime LocalCPA esta disenado para "nunca auto-registrar" asientos: las revisiones humanas de borradores son obligatorias.
- Riesgo de alucinacion en citas estatutarias, cifras impositivas o reglas GAAP/GASB; las respuestas deben validarse contra fuentes legales verificables.
- No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K), solo en suites contables internas.
- El proceso de carving de expertos puede degradar capacidades generales no contables respecto al modelo base Qwen3.5-35B-A3B.
- La cuantizacion Q4_K_M en expertos enrutados introduce ruido numerico; para aplicaciones de alta precision conviene usar tier superior o validar con herramientas deterministas Decimal.
- Licencia Apache-2.0 permite uso comercial, pero el cumplimiento de IRC § 7216 y regulaciones contables nacionales es responsabilidad del desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF
- Repositorio GitHub LocalCPA: https://github.com/mozap01/localcpa
- Aplicacion de escritorio LocalCPA (releases): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- Evaluacion CPA (mozap.io/plug): https://mozap.io/plug
- Tier Pro (18B-A3B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- Tier ligero (9B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
