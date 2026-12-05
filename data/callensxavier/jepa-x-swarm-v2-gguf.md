# callensxavier/jepa-x-swarm-v2-gguf

## Resumen

JEPA-X Swarm v2 es una distribución GGUF publicada por el usuario callensxavier que empaqueta un modelo base Qwen2.5-Coder-7B-Instruct (7.615.616.512 parámetros) junto con lo que el autor describe como una fusión lineal de seis especialistas de dominio en un subespacio ortogonal nulo (ker(V_0)). Según la model card, los seis dominios cubiertos son Lean 4, física y rusty-SUNDIALS, Rust y Verus SMT, seguridad (ASan/CWE), biología y GUDHI TDA, y computación cuántica con Qiskit, Stim y QuTiP. El autor afirma que la fusión se realizó mediante el denominado Teorema T23 y que preserva las capacidades de prosa general sin olvido catastrófico.

El artefacto se distribuye en cuantización Q4_K_M (aproximadamente 4,7 GB de repositorio) y está pensado para ejecutarse con Ollama mediante un comando directo. La model card incluye seis perfiles de especialista que comparten el mismo blob GGUF y solo cambian las instrucciones de sistema, de modo que el usuario no necesita descargar pesos adicionales para cambiar de dominio.

La relevancia del modelo es limitada y debe evaluarse con cautela: no hay pipeline declarado, el número de descargas y likes es cero, la licencia es una combinación poco habitual (apache-2.0-and-agpl-3.0) y los benchmarks que aparecen en la model card son afirmaciones del autor sin verificación independiente. La información disponible es escasa y procede casi exclusivamente de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con fusión de especialistas en subespacio nulo ker(V_0) según el autor |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor no documenta otras variantes |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0-and-agpl-3.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (archivo `jepa_x_federated_swarm_6way_fused_7b_p0-q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.6 mil millones de parámetros. Sobre esa base, el autor afirma haber aplicado una fusión lineal de seis especialistas de dominio dentro de un subespacio ortogonal nulo definido como P_0 = I - V_0^T V_0, respaldado por lo que describe como teoremas Lean 4 (T1–T26, sin `sorry`). La model card reporta métricas de la fusión: coseno medio entre especialistas |cos_ij| = 0.02385, energía en rango 64 del 99.21% y en rango 128 del 99.96%, y una norma ||BAV0^T|| = 1.41e-07. Estas cifras son afirmaciones del autor y no se han verificado de forma independiente.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La model card menciona un bucle de verificación determinista en dos turnos: en el primer turno se ejecuta un verificador de dominio (pytest, cargo test, gcc con ASan/UBSan, lake env lean, rusty-SUNDIALS, BioPython/GUDHI, Qiskit/Stim) y en el segundo se devuelve la traza al modelo.

## Capacidades

- Generación de texto y código sobre la base Qwen2.5-Coder-7B-Instruct.
- Perfiles de especialista declarados por el autor: Lean 4, física y rusty-SUNDIALS, Rust y Verus SMT, seguridad (ASan/CWE), biología y GUDHI TDA, y computación cuántica (Qiskit, Stim, QuTiP).
- Verificación determinista en dos turnos con retorno de trazas de herramientas externas.
- Compatibilidad con Ollama y endpoints compatibles (según tags).
- Soporte conversacional multi-turno (tag `conversational`).
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma independiente.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistencia en pruebas formales con Lean 4: el perfil JEPA-X Swarm v2 está orientado a generar y revisar teoremas, con verificación mediante `lake env lean` en el segundo turno del bucle determinista.
- Desarrollo en Rust con verificación SMT: el perfil JEPA-RustLM permite generar código Rust y validarlo con `cargo test` y Z3/Verus, útil en pipelines de integración continua.
- Revisión de seguridad de código C y Python: el perfil JEPA-SecLM está pensado para detectar y parchear CWEs, apoyándose en `gcc -fsanitize=address,undefined` para validar las correcciones.
- Análisis genómico y topológico: el perfil JEPA-BioLM se orienta a tareas con BioPython y GUDHI TDA, con validación mediante scripts de prueba.
- Programación de circuitos cuánticos: el perfil JEPA-QuantumLM apunta a generar código Qiskit, Stim y QuTiP, verificable ejecutando los circuitos en simuladores.
- Cálculo físico y astrofísico: el perfil JEPA-PhysLM se plantea para problemas de física con validación mediante rusty-SUNDIALS.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 4,7 GB, puede ejecutarse con Ollama en equipos con GPU de consumo, lo que facilita prototipado sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card incluye cifras aportadas por el autor, sin verificación independiente:

| Perfil | Métrica reportada |
|---|---|
| JEPA-X Swarm v2 | mean\|cos\|=0.02385; r64=99.21%; r128=99.96% |
| JEPA-PhysLM v2 | Composite 90.55/100; T2 Pass@8 87.5% (7/8) |
| JEPA-RustLM / Verus v2 | Composite 97.60/100; Verus+Z3 T2 100%; HumanEval-rs 95.83% |
| JEPA-SecLM v2 | Reviewer 95.0%; Patcher 81.80/100 (75% T2, 6/8) |
| JEPA-BioLM v2 | 100.0% T1/T2 Pass@8 (8/8); Composite 94.84/100 |
| JEPA-QuantumLM v2 | RankMe=106.2; Sym R@5=89.8%; Wave 2 early 51.41/100 (62.5% T2) |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval general) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no deben tratarse como resultados validados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5–5 GB para el GGUF Q4_K_M de 4,7 GB, más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (soporte explícito en la model card), llama.cpp y otros runners compatibles con GGUF. vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JEPA-X Swarm v2 (este) | 7,6B | No disponible | apache-2.0-and-agpl-3.0 | GGUF en Hugging Face, Ollama |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens (según el modelo base original) | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128K tokens | Licencia propia de DeepSeek | Hugging Face |
| CodeLlama-7B-Instruct | 6,7B | 16K tokens | Llama 2 Community License | Hugging Face |

La comparación con el modelo base es la más directa: JEPA-X Swarm v2 hereda la arquitectura y el tamaño de Qwen2.5-Coder-7B-Instruct, pero añade una fusión de especialistas no verificada y cambia la licencia a una combinación apache-2.0-and-agpl-3.0. No se dispone de datos independientes que permitan afirmar una mejora sobre el modelo base.

## Limitaciones y advertencias

- Las métricas y afirmaciones de la model card (teoremas Lean, fusión ker(V_0), benchmarks por perfil) no han sido verificadas de forma independiente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.
- La licencia "apache-2.0-and-agpl-3.0" es ambigua y poco habitual; conviene revisar los términos antes de cualquier uso comercial, ya que AGPL-3.0 impone obligaciones de copyleft sobre el código derivado.
- No se documentan idiomas soportados, longitud de contexto ni composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en dominios técnicos como Lean 4 o computación cuántica, donde la verificación externa es imprescindible.
- El bucle de verificación en dos turnos requiere que el usuario ejecute herramientas externas (Lean, Z3, Qiskit, etc.) y devuelva las trazas; sin ese paso, la fiabilidad del modelo no está garantizada.
- El pipeline no está declarado en Hugging Face y la fecha de creación (2026-12-05) es posterior a la fecha habitual de consulta, lo que puede indicar metadatos inconsistentes.
- No hay evidencia de que la fusión de especialistas preserve realmente las capacidades de prosa general más allá de lo afirmado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/callensxavier/jepa-x-swarm-v2-gguf
- Repositorio de adaptadores y recibos: https://huggingface.co/callensxavier/jepa-x-swarm-fused-v1
- Archivo Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24868986
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
