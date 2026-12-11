# HyperionGrayAI/qwennifer-flash-hax

## Resumen

Qwennifer Flash Hax es un adaptador PEFT de tipo LoRA (rango 44) publicado por HyperionGrayAI sobre el modelo base `HyperionGrayAI/qwennifer-flash-bf16` (v0.1). No es un modelo completo, sino un delta de pesos que modifica exclusivamente la cabeza de salida (`lm_head`) del modelo base mediante una fusion TIES-Merge con descomposicion SVD truncada. El objetivo declarado es especializar el modelo en seguridad defensiva y ingenieria de sistemas, agregando el conocimiento de once especialistas entrenados sin GPU ("GPUless") en dominios como reconocimiento de red, hardening de servicios, revision de codigo, fuzzing, analisis de bajo nivel y defensa de aplicaciones web.

La innovacion principal es el metodo de fusion: en lugar de una suma de pesos equiponderada, aplica TIES-Merge con `trim=0.15`, una ganancia calibrada en entrenamiento `lambda=2.0` y una SVD truncada de rango 44 que retiene el 89,66 % de la energia espectral sobre 1362 filas de vocabulario activas. Segun la model card, esto mejora la NLL de validacion RAG en los 11 dominios constituyentes de forma simultanea, sin acceso al conjunto de test durante el ajuste.

El modelo se distribuye como adaptador LoRA en safetensors bajo licencia Apache 2.0, con un repositorio de 0,0 GB (solo el delta). Esta pensado para integrarse en pipelines de retrieval-augmented generation (RAG) sobre una indice SQLite FTS5 de 374 pasajes de referencia offline, orientado a tareas de ciberseguridad defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `HyperionGrayAI/qwennifer-flash-bf16`; adaptador de cabeza de salida (`lm_head`) fusionado con TIES-Merge + SVD truncada |
| Parametros totales | no disponible (adaptador de rango 44; el recuento depende del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (adaptador en bfloat16; cuantizacion del base no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 44 |
| Energia espectral retenida | 89,66 % (sobre 1362 filas de vocabulario activas) |
| Indice de referencia | SQLite FTS5, 374 pasajes offline |
| Dominios especializados | 11 |

## Arquitectura y entrenamiento

El adaptador modifica unicamente la matriz de proyeccion de salida (`lm_head`) del modelo base mediante un delta de bajo rango. Los once especialistas de origen fueron entrenados sin GPU y fusionados con TIES-Merge, una tecnica que recorta los pesos de menor magnitud (`trim=0.15`), resuelve conflictos de signo entre expertos y aplica una ganancia calibrada (`lambda=2.0`) antes de la descomposicion SVD truncada de rango 44. Esta SVD conserva el 89,66 % de la energia espectral sobre las 1362 filas de vocabulario activas, lo que reduce el ruido de la fusion frente a una suma directa.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El entrenamiento se describe como "GPUless" y orientado a dominios de seguridad defensiva y sistemas, con evaluacion en conjuntos `test-closed` y `test-rag` por dominio. La model card afirma que la fusion mejora la NLL en los 11 dominios de forma simultanea sin acceso al conjunto de test ("zero test-set peeking").

## Capacidades

- Generacion de texto especializada en seguridad defensiva y ingenieria de sistemas.
- Razonamiento sobre reconocimiento de red, protocolos y triaje de incidentes.
- Auditoria de limites de confianza y bypass de controles.
- Hardening de servicios: Nginx, sshd, nftables, BIND, Redis, JMX y systemd.
- Revision de codigo de seguridad y generacion de scripts de verificacion Python/NSE verificados por AST.
- Fuzzing y analisis de bajo nivel.
- Defensa de aplicaciones web.
- Integracion con RAG sobre indice SQLite FTS5 de 374 pasajes offline.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje de vulnerabilidades y banners: el modelo responde a consultas como la verificacion de un candidato CVE a partir de un banner de OpenSSH, usando el indice RAG para fundamentar la respuesta en pasajes de referencia concretos.
- Hardening automatizado de servicios: genera y revisa configuraciones de Nginx, sshd, nftables, BIND, Redis, JMX y systemd, aprovechando el especialista `soqol-flash-sec-hardening` fusionado en el adaptador.
- Revision de codigo con enfoque de seguridad: analiza fragmentos de codigo para detectar patrones inseguros, apoyandose en el dominio `soqol-flash-sec-codereview`.
- Generacion de scripts de verificacion: produce scripts Python o NSE verificados por AST para validar hallazgos, adecuado por el especialista `soqol-flash-sec-harness`.
- Auditoria de limites de confianza: evalua flujos de control y posibles bypass en arquitecturas de sistemas, mediante el dominio `soqol-flash-sec-bypass`.
- Reconocimiento de red y triaje de protocolos: asiste en la interpretacion de resultados de reconocimiento y en la clasificacion de trafico o eventos, con los especialistas `soqol-flash-net-recon`, `net-protocols` y `net-triage`.
- Fuzzing y analisis de bajo nivel: apoya la definicion de estrategias de fuzzing y el analisis de artefactos binarios, con `soqol-flash-sec-fuzzing` y `soqol-flash-sec-lowlevel`.
- Asistencia RAG offline en entornos aislados: el indice SQLite FTS5 permite desplegar el sistema sin conectividad, util en laboratorios de seguridad air-gapped.

## Benchmarks y rendimiento

La model card reporta NLL de validacion (menor es mejor) en los conjuntos `test-closed` y `test-rag`, comparando el modelo base Flash con `qwennifer-flash-hax`. Promedios: `test-closed` 2,4473 → 2,4301; `test-rag` 1,6654 → 1,6374 (11/11 dominios mejoran en RAG).

| Dominio | `test-closed` NLL | `test-rag` NLL |
|---|---:|---:|
| `soqol-flash-net-recon` | 3,0951 → 3,0633 | 2,2504 → 2,1996 |
| `soqol-flash-net-protocols` | 3,2012 → 3,1600 | 2,1488 → 2,1146 |
| `soqol-flash-net-triage` | 4,5846 → 4,5693 | 3,1162 → 3,0729 |
| `soqol-flash-net-agent` | 2,2753 → 2,2447 | 1,8614 → 1,8008 |
| `soqol-flash-sec-harness` | 0,8177 → 0,8122 | 0,6336 → 0,6257 |
| `soqol-flash-sec-bypass` | 1,3927 → 1,3795 | 1,0374 → 1,0242 |
| `soqol-flash-sec-hardening` | 1,2225 → 1,2136 | 1,0020 → 0,9911 |
| `soqol-flash-sec-codereview` | 2,3508 → 2,3484 | 1,5523 → 1,5344 |
| `soqol-flash-sec-fuzzing` | 2,5102 → 2,5112 | 1,5610 → 1,5490 |
| `soqol-flash-sec-lowlevel` | 2,7121 → 2,6997 | 1,5914 → 1,5714 |
| `soqol-flash-sec-webapp` | 2,7585 → 2,7293 | 1,5651 → 1,5274 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base `qwennifer-flash-bf16`, cuyo tamano no se especifica en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible (el adaptador es un delta pequeno, pero requiere cargar el modelo base completo).
- Opciones de despliegue: carga mediante `peft` + `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `PeftModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HyperionGrayAI/qwennifer-flash-hax` | Adaptador LoRA (lm_head) sobre base Flash v0.1 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `HyperionGrayAI/qwennifer-flash-fused` | Adaptador exacto de rango 56 (v0.1 + v0.2) | no disponible | no disponible | no disponible | Hugging Face |
| `HyperionGrayAI/soqol-security-qwens` | Swarmites de seguridad sobre Qwen3-8B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador modifica solo la cabeza de salida (`lm_head`); las capacidades heredadas dependen integramente del modelo base `qwennifer-flash-bf16` v0.1.
- No se documentan sesgos conocidos, pero al ser un modelo especializado en seguridad y entrenado sin datos explicitos de composicion, el riesgo de sesgo y alucinacion no puede descartarse.
- Riesgo de alucinacion en respuestas tecnicas de seguridad: la model card no reporta tasas de error factual fuera de la NLL de validacion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Longitud de contexto no especificada; heredada del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no documentadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- El indice RAG es offline (SQLite FTS5, 374 pasajes); la cobertura de conocimiento esta acotada a ese corpus.
- La evaluacion se limita a NLL en conjuntos propios; no hay benchmarks estandar que permitan comparar con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/qwennifer-flash-hax
- Modelo base: https://huggingface.co/HyperionGrayAI/qwennifer-flash-bf16
- Adaptador fusion exacto v0.1 + v0.2: https://huggingface.co/HyperionGrayAI/qwennifer-flash-fused
- Swarmites de seguridad sobre Qwen3-8B: https://huggingface.co/HyperionGrayAI/soqol-security-qwens
- Dataset de entrenamiento y evaluacion: https://huggingface.co/HyperionGrayAI/cybermodels-v0.2
