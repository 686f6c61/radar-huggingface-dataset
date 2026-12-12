# MubitLabs/Mubit-Code-Qwen4-26B-SkillBanks

## Resumen

Mubit-Code-Qwen4-26B-SkillBanks es una coleccion de cuatro adaptadores PEFT (LoRA) de dominio especifico compilados sobre el modelo base Qwen/Qwen4-35B-A3B mediante la tecnica de "weight-space programming" de Mubit Labs. El objetivo es especializar el modelo base en tareas de generacion de codigo e infraestructura (Rust, Python, TypeScript/React y SRE/IaC) sin sacrificar las capacidades generales de razonamiento del modelo original. Cada adaptador se puede intercambiar en caliente ("hot-swap") sobre el mismo modelo base, de modo que un unico despliegue puede servir distintas especialidades cargando el adaptador correspondiente.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, desarrollado por el equipo Qwen de Alibaba Cloud bajo licencia Apache-2.0. Los adaptadores se distribuyen en formato safetensors compatible con la libreria `peft` y `transformers`, sin necesidad de `trust_remote_code` ni hooks de runtime personalizados.

La relevancia de esta ficha radica en su enfoque de modularidad: en lugar de un unico fine-tuning monolitico, ofrece cuatro "SkillBanks" verificables con herramientas estandar de la industria (cargo test, clippy, checkov, shellcheck, hadolint, pytest, ruff, mypy, tsc). El repositorio ocupa 0,5 GB, lo que corresponde unicamente a los pesos de los adaptadores, no al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA) sobre base MoE Qwen4-35B-A3B |
| Parametros totales | no disponible (adaptadores; base: 35B totales) |
| Parametros activos | no disponible (base: ~3B activos, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamano. Sobre esta base, Mubit Labs ha compilado cuatro adaptadores LoRA independientes mediante su plataforma de "weight-space programming", que segun la model card garantiza un "zero forgetting matematicamente acotado" de las capacidades generales del modelo.

El entrenamiento se realizo exclusivamente con datasets de licencia permisiva (MIT, Apache-2.0) y con cero solapamiento entre entrenamiento y evaluacion (`train_eval_overlap=0`). Cada adaptador se valida contra verificadores especificos del dominio: `cargo test` y `cargo clippy -- -D warnings` para Rust; `checkov`, `shellcheck` y `hadolint` para SRE/IaC; `pytest`, `ruff` y `mypy` para Python; y `tsc --strict` y `node` para TypeScript/React. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Rust idiomatico, con enfasis en el sistema de ownership/borrow checker y codigo libre de warnings (adaptador `rust-expert`).
- Generacion de infraestructura como codigo: Terraform HCL endurecido, scripts Bash, Dockerfiles y comprobaciones de seguridad de comandos (adaptador `sre-iac`).
- Generacion de codigo Python con tipado estricto, algoritmos y uso de la libreria estandar, orientado a mantenibilidad (adaptador `python-expert`).
- Generacion de componentes React y TypeScript en modo estricto, sin uso de `any` (adaptador `ts-react-expert`).
- Intercambio en caliente de adaptadores sobre un unico modelo base, permitiendo servir varias especialidades desde un mismo despliegue.
- Preservacion de las capacidades generales de razonamiento del modelo base (medida en la evaluacion de preservacion general con n=20).
- Compatibilidad estandar con `peft` y `transformers` (`trust_remote_code=False`), sin hooks de runtime personalizados.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de codigo Rust en produccion: el adaptador `rust-expert` puede integrarse en pipelines de CI/CD que ejecuten `cargo clippy -- -D warnings` como puerta de calidad, generando codigo que pasa el linter en aproximadamente el 40% de los casos held-out y los tests en el 52%.
- Infraestructura como codigo automatizada: el adaptador `sre-iac` es el mas robusto (94% de tasa de exito en su suite held-out, 100% en Bash) y resulta adecuado para generar Terraform, Dockerfiles y scripts de despliegue que pasan `checkov`, `shellcheck` y `hadolint`.
- Asistente de refactorizacion Python: con el adaptador `python-expert`, el modelo puede generar codigo tipado que pasa `mypy` en el 96% de los casos, util para equipos que exigen tipado estricto en sus repositorios.
- Desarrollo frontend con TypeScript estricto: el adaptador `ts-react-expert` alcanza el 95% en `tsc --strict`, lo que lo hace viable para generar componentes React en proyectos con configuracion estricta de TypeScript.
- Plataforma interna de generacion de codigo multi-lenguaje: al poder intercambiar adaptadores en caliente sobre un unico modelo base, un equipo de plataforma puede ofrecer especialidades Rust, Python, TypeScript e IaC desde un mismo endpoint sin multiplicar el coste de infraestructura.
- Auditoria y hardening de infraestructura: el adaptador `sre-iac` con verificadores de seguridad (100% en safety) puede emplearse para revisar y endurecer configuraciones de Terraform y Docker existentes.
- Evaluacion comparativa de tecnicas de PEFT: investigadores pueden usar estos adaptadores como referencia para estudiar el equilibrio entre especializacion de dominio y preservacion de capacidades generales (80-85% en las pruebas de preservacion).

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (evaluacion individual de cada adaptador, con `train_eval_overlap=0`):

| Adaptador | Suite held-out | Tasa de exito objetivo | Metricas estrictas/secundarias | Preservacion general (n=20) |
|---|---|---|---|---|
| `rust-expert` | n=50 | 52,0% | 40,0% (`clippy -D warnings`) | 85,0% |
| `sre-iac` | n=50 | 94,0% | Terraform 86,7%, Bash 100%, Docker 90%, Safety 100% | 80,0% |
| `python-expert` | n=50 | 64,0% | 46,0% (`pytest + ruff`), 96,0% (`mypy`) | 85,0% |
| `ts-react-expert` | n=40 | 95,0% | 95,0% (`tsc --strict`) | 80,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas estructuradas completas se encuentran en `benchmark_summary.json` del repositorio.

## Requisitos de hardware

- Los adaptadores ocupan 0,5 GB en disco; el modelo base Qwen4-35B-A3B debe cargarse aparte y es el que determina los requisitos de memoria.
- Al ser un MoE con ~3B parametros activos sobre 35B totales, la VRAM necesaria para cargar los pesos completos en BF16 es elevada (del orden de decenas de GB); no se dispone de cifras oficiales en la informacion proporcionada.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si el modelo cabe en GPU de consumo; no disponible.
- Opciones de despliegue: la model card documenta el uso con `peft` + `transformers` (`PeftModel.from_pretrained` con `subfolder`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Existe un checkpoint fusionado alternativo (`MubitLabs/Mubit-Code-Qwen4-26B-REAP-Merged`) que combina los cuatro dominios en BF16 sin sobrecarga de adaptador, lo que puede simplificar el despliegue a costa de perder el intercambio en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Code-Qwen4-26B-SkillBanks | Adaptadores sobre base 35B-A3B | no disponible | Rust, SRE/IaC, Python, TS/React | Apache-2.0 | PEFT/safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Generalista | Apache-2.0 | safetensors |
| MubitLabs/Mubit-Code-Qwen4-26B-REAP-Merged | Base fusionada 35B-A3B | no disponible | Cuatro dominios fusionados | Apache-2.0 | safetensors (BF16) |

No se dispone de datos de benchmarks comparativos con otros modelos de codigo de la misma categoria en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Las tasas de exito held-out son moderadas en varios dominios: `rust-expert` solo alcanza el 52% en tests y el 40% en `clippy -D warnings`, y `python-expert` el 46% en `pytest + ruff`. El codigo generado requiere revision humana antes de produccion.
- La preservacion general se situa en el 80-85%, lo que implica una perdida no despreciable de capacidades generales respecto al modelo base al cargar un adaptador de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion independiente de la comunidad.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; no disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribucion al modelo base Qwen y a Mubit Labs.
- El nombre del repositorio menciona "26B" mientras que el modelo base es "35B-A3B"; la discrepancia no se aclara en la informacion disponible y conviene verificar el checkpoint antes de desplegar.
- Al ser adaptadores PEFT, el despliegue requiere cargar el modelo base completo ademas de los adaptadores, con el coste de memoria asociado.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MubitLabs/Mubit-Code-Qwen4-26B-SkillBanks
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fusionado alternativo: https://huggingface.co/MubitLabs/Mubit-Code-Qwen4-26B-REAP-Merged
- Plataforma Mubit (beta): https://beta.mubit.ai
- Metricas estructuradas: `benchmark_summary.json` (dentro del repositorio)
- Licencia: `LICENSE` (Apache-2.0, dentro del repositorio)
