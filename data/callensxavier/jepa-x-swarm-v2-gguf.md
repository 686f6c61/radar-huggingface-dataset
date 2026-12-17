# callensxavier/jepa-x-swarm-v2-gguf

## Resumen

JEPA-X Swarm v2 es un modelo derivado de Qwen2.5-Coder-7B-Instruct (7.615.616.512 parametros) publicado por el usuario callensxavier en formato GGUF Q4_K_M para su uso directo con Ollama. El autor lo presenta como un especialista federado de seis dominios (Lean 4, fisica/rusty-SUNDIALS, Rust/Verus SMT, seguridad ASan/CWE, biologia/GUDHI TDA y computacion cuantica Qiskit/Stim/QuTiP) obtenido mediante una fusion lineal en el espacio nulo ortogonal ker(V_0) del modelo base, con el objetivo declarado de preservar las capacidades generales de prosa sin olvido catastrofico.

El modelo se distribuye como un unico blob GGUF compartido por seis perfiles de especialista que se diferencian unicamente por sus instrucciones de sistema en el Modelfile, de modo que no es necesario descargar pesos adicionales para cambiar de dominio. La propuesta tecnica se apoya en un bucle de verificacion determinista de dos turnos: el modelo genera codigo o una demostracion en el primer turno y el usuario devuelve la traza de un verificador externo (pytest, cargo test, gcc con ASan/UBSan, lake env lean, rusty-SUNDIALS, BioPython/GUDHI o Qiskit/Stim) en el segundo.

Es relevante ahora porque ejemplifica una tendencia de 2026: adaptaciones de modelos abiertos de 7B con tecnicas de subespacios ortogonales y entrenamiento por RL (GRPO) orientadas a dominios de verificacion formal, empaquetadas como artefactos GGUF listos para Ollama. La licencia es mixta (apache-2.0-and-agpl-3.0) y el proyecto incluye archivos en Zenodo con DOI, lo que facilita su citacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B-Instruct) con fusion en espacio nulo ortogonal ker(V_0) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (artefacto principal); Q8_0 disponible en la variante v2.1.0 de 1.5B |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-agpl-3.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct y aplica una adaptacion descrita por el autor como entrenamiento dentro del espacio nulo ortogonal P_0 = I - V_0^T V_0, respaldado por los teoremas Lean 4 T1-T26 sin "sorry". La fusion de los seis especialistas se realiza de forma lineal, con una matriz BAV_0^T cuya norma de Frobenius reportada es 1.41e-07, un coseno medio entre especialistas |cos_ij| de 0.02385 y una retencion de energia del 99.21% en rango 64 y del 99.96% en rango 128. El autor afirma que este diseno evita el olvido catastrofico de las capacidades generales de prosa.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo de 7.6B. La actualizacion v2.1.0 (un modelo de 1.5B derivado de Qwen2.5-Coder-1.5B-Instruct) si menciona GRPO con una tasa de victoria del 100% y cinco puertas monotone ratchet superadas en una Tesla T4, con una mejora de AUROC de trampa de 0.7475 a 0.8616 y una reduccion de 7.1x en la deriva de NLL de prosa.

## Capacidades

- Generacion de codigo en seis dominios especializados: Lean 4, fisica y astrofisica (rusty-SUNDIALS), Rust con Verus/Z3 SMT, seguridad en C/Python (ASan/UBSan, CWE), biologia computacional (BioPython, GUDHI TDA) y computacion cuantica (Qiskit, Stim, QuTiP).
- Verificacion determinista en dos turnos: el modelo produce un artefacto en el primer turno y refina a partir de la traza de un verificador externo devuelta en el segundo.
- Seis perfiles de especialista seleccionables mediante alias de Ollama que comparten el mismo blob GGUF.
- Conversacion multi-turno (etiqueta "conversational" en el Hub) y compatibilidad con endpoints.
- Capacidad de prosa general presuntamente preservada por el entrenamiento en espacio nulo, segun el autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Demostracion formal en Lean 4: el perfil base o un Modelfile orientado a Lean permite generar borradores de teoremas y pruebas que el usuario valida con `lake env lean` en el segundo turno, aprovechando el bucle de verificacion determinista.
- Verificacion de contratos en Rust: el perfil JEPA-RustLM genera anotaciones Verus y aserciones Z3 que se comprueban con `cargo test` y el solver SMT, con un HumanEval-rs reportado del 95.83%.
- Auditoria y parcheo de seguridad en C y Python: el perfil JEPA-SecLM produce parches para CWEs concretos y el usuario ejecuta `gcc -fsanitize=address,undefined` o `pytest` para confirmar la correccion; el autor reporta un 95.0% de revision y 81.80/100 de parcheo.
- Analisis de datos genomicos y topologicos: el perfil JEPA-BioLM genera scripts de BioPython y complejos GUDHI que se validan con el propio interprete de Python, con un 100% de Pass@8 en T1/T2 reportado.
- Prototipado de circuitos cuanticos: el perfil JEPA-QuantumLM produce codigo de Qiskit 2.6, Stim 1.16 y QuTiP 5.3 que se ejecuta en local para comprobar resultados.
- Simulacion fisica y astrofisica: el perfil JEPA-PhysLM genera codigo para rusty-SUNDIALS y calculos de mecanica orbital, con un Pass@8 del 87.5% reportado.
- Despliegue local en estaciones de trabajo: al estar empaquetado en GGUF Q4_K_M y soportar Ollama, puede ejecutarse en una unica GPU de consumo sin infraestructura adicional.

## Benchmarks y rendimiento

| Metrica | Valor reportado por el autor |
|---|---|
| Composite JEPA-PhysLM v2 | 90.55/100 (objetivo >=89% alcanzado) |
| T2 Pass@8 JEPA-PhysLM | 87.5% (7/8, fallo en Kepler) |
| Composite JEPA-RustLM v2 | 97.60/100 (objetivo 98%) |
| Verus+Z3 T2 JEPA-RustLM | 100% |
| HumanEval-rs JEPA-RustLM | 95.83% |
| Reviewer JEPA-SecLM | 95.0% |
| Patcher JEPA-SecLM | 81.80/100 (75% T2, 6/8) |
| T1/T2 Pass@8 JEPA-BioLM | 100% (8/8) |
| Composite JEPA-BioLM | 94.84/100 |
| RankMe JEPA-QuantumLM v1 | 106.2 |
| Sym R@5 JEPA-QuantumLM v1 | 89.8% |
| Wave 2 JEPA-QuantumLM | 51.41/100 (62.5% T2) |
| Trap AUROC (LLR) v2.1.0 1.5B | 0.8616 (desde 0.7475) |
| 5-Domain Honest Dual-Path LLR AUROC v2.1.0 | 0.7925 |
| Deriva NLL de prosa v2.1.0 | 0.000567 (reduccion de 7.1x) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval general) para el modelo de 7.6B en la informacion disponible. Los valores anteriores proceden exclusivamente de las metricas internas declaradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 4.5-5.5 GB de pesos mas overhead de contexto; el repositorio ocupa 6.3 GB en total.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; el autor menciona entrenamiento y evaluacion en Tesla T4, por lo que una T4 de 16 GB es suficiente para el modelo cuantizado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con margen amplio para contexto extendido.
- Opciones de despliegue: Ollama (soporte principal, con `ollama run hf.co/callensxavier/jepa-x-swarm-v2-gguf`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-X Swarm v2 | 7.6B | no disponible | Especialista multi-dominio con verificacion | apache-2.0-and-agpl-3.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7.6B | 32.768 tokens (segun documentacion publica del modelo base) | Coder generalista | Apache 2.0 | Pesos originales y GGUF de terceros |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2.4B activos, MoE) | 128K | Coder generalista | Licencia propia de DeepSeek | Pesos y GGUF |
| CodeLlama-7B-Instruct | 7B | 16K | Coder generalista | Llama 2 Community | Pesos y GGUF |

La comparativa con Qwen2.5-Coder-7B-Instruct es la mas directa porque JEPA-X Swarm v2 es un derivado del mismo; la ventaja declarada del modelo de callensxavier es la especializacion en seis dominios de verificacion formal y el bucle de verificacion determinista, a cambio de una licencia mixta mas restrictiva y de una documentacion de benchmarks menos estandarizada.

## Limitaciones y advertencias

- La licencia es mixta (apache-2.0-and-agpl-3.0) y el Hub la etiqueta como "other"; antes de uso comercial es necesario revisar que componentes quedan bajo AGPL 3.0, que impone obligaciones de copyleft sobre obras derivadas distribuidas.
- Todos los benchmarks reportados son metricas internas declaradas por el autor; no hay evaluaciones independientes ni resultados en suites estandar como MMLU o GSM8K.
- El proyecto se apoya en afirmaciones teoricas (teoremas Lean 4 T1-T26, "zero catastrophic forgetting") que no han sido verificadas de forma independiente en la informacion disponible.
- El rendimiento en dominios concretos es desigual segun el propio autor: JEPA-QuantumLM Wave 2 reporta 51.41/100 y JEPA-SecLM Patcher deja dos CWEs sin resolver (cwe787, cwe611).
- Los perfiles de especialista comparten el mismo blob GGUF y se diferencian solo por instrucciones de sistema, por lo que el cambio de dominio no implica pesos distintos y puede degradar la especializacion efectiva.
- Riesgo de alucinacion en codigo y demostraciones formales: aunque el diseno propone verificar con herramientas externas, el modelo puede producir pruebas o parches sintacticamente validos pero semanticamente incorrectos.
- Idiomas soportados no disponibles; la documentacion esta integramente en ingles y no hay evidencia de rendimiento en castellano.
- El proyecto incluye una actualizacion v2.1.0 sobre un modelo base distinto (Qwen2.5-Coder-1.5B-Instruct) dentro del mismo repositorio, lo que puede generar confusion sobre que artefacto corresponde a cada version.
- Descargas y likes muy bajos (373 descargas, 0 likes en el momento de la consulta), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/callensxavier/jepa-x-swarm-v2-gguf
- Repositorio de adaptadores y recibos: https://huggingface.co/callensxavier/jepa-x-swarm-fused-v1
- Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24868986
- Zenodo v2.1.0: https://doi.org/10.5281/zenodo.25317082
- Zenodo Concept DOI: https://doi.org/10.5281/zenodo.24794365
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
