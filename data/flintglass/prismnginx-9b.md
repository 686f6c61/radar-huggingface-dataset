# flintglass/PrismNginx-9B

## Resumen

PrismNginx-9B es un adaptador LoRA PEFT desarrollado por flintglass que especializa a Qwen/Qwen3.5-9B en la generacion y validacion de configuraciones de NGINX para entornos de produccion. El modelo resuelve un problema muy concreto: los LLM generalistas generan configuraciones de reverse proxy, TLS y cabeceras HTTP que a menudo son sintacticamente validas pero inseguras o incompletas, lo que obliga a revision manual en pipelines de SRE. PrismNginx-9B se entrena sobre el corpus flintglass/PrismNginx-Hard-Corpus (100% Apache-2.0) con verificacion de ejecucion contra el AST de crossplane, la herramienta oficial de NGINX Inc.

El adaptador pesa 0,2 GB en disco y se aplica sobre el modelo base de 9B parametros, por lo que no sustituye al modelo base sino que lo modifica mediante pesos de bajo rango. Segun la model card, el modelo alcanza un 100% de All-Pass@1 en el conjunto hard_test (n=500 configuraciones, 4 dominios empresariales disjuntos), frente al 97% del Qwen3.5-9B sin ajustar. Su relevancia actual radica en que demuestra que un adaptador LoRA pequeno y verificado por ejecucion puede superar a modelos frontera de 27B a 120B en una tarea de dominio acotado, con un coste de inferencia muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; existe una version GGUF Q4_K_M en flintglass/PrismNginx-9B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF Q4_K_M en el repositorio hermano |

## Arquitectura y entrenamiento

PrismNginx-9B no es un modelo entrenado desde cero, sino un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-9B. El entrenamiento se realizo sobre el dataset flintglass/PrismNginx-Hard-Corpus, descrito como un corpus de configuraciones NGINX de dificultad alta, con 500 configuraciones de prueba repartidas en cuatro dominios empresariales disjuntos. La model card destaca que el ajuste es "execution-verified": las respuestas se validan ejecutando la configuracion contra el AST de crossplane, la herramienta oficial de NGINX Inc., y contra comprobaciones de seguridad (TLS 1.2/1.3 y ausencia de perdida de cabeceras por `add_header`).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el propio pipeline de verificacion por ejecucion: en lugar de evaluar solo la sintaxis, se comprueba que la configuracion generada pasa el parser de crossplane y cumple reglas de endurecimiento de seguridad, lo que reduce las alucinaciones tipicas en configuraciones de infraestructura.

## Capacidades

- Generacion de configuraciones NGINX de produccion: bloques `server`, `location`, `upstream`, `proxy_pass`, `ssl_*`, `add_header` y directivas de seguridad.
- Validacion sintactica mediante el AST de crossplane (NGINX Inc.), con un 100% de AST valido reportado en el conjunto de evaluacion.
- Endurecimiento de seguridad: configuracion de TLS 1.2/1.3 y gestion correcta de cabeceras HTTP sin perdida por herencia de `add_header`.
- Higiene de proxy: directivas de proxy inverso, timeouts, buffering y cabeceras de reenvio.
- Razonamiento de dominio DevOps/SRE: el modelo esta especializado en reverse proxy y seguridad de capa 7.
- Capacidades generales heredadas del modelo base Qwen3.5-9B (generacion de texto, codigo, matematicas), aunque no se documentan en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.

## Casos de uso

- Generacion de configuraciones de reverse proxy en produccion: el modelo produce bloques `server` y `location` con `proxy_pass`, cabeceras y timeouts que pasan el AST de crossplane, lo que permite integrarlo en un pipeline que valide la salida antes de desplegarla.
- Auditoria de seguridad de configuraciones TLS: el modelo aplica TLS 1.2/1.3 y evita la perdida de cabeceras por `add_header`, util para revisiones automatizadas de configuraciones existentes en entornos con requisitos de cumplimiento.
- Asistente de SRE para cambios en infraestructura: dado un fragmento de configuracion y un requisito (por ejemplo, anadir HSTS o limitar metodos HTTP), el modelo propone el parche y puede verificarse contra crossplane antes de aplicarlo.
- Generacion de configuraciones para entornos multi-dominio: el entrenamiento cubre cuatro dominios empresariales disjuntos, lo que sugiere capacidad de generalizar a distintos esquemas de virtual hosting y upstreams.
- Automatizacion de pruebas de configuracion en CI/CD: el adaptador puede ejecutarse en un job que genere configuraciones candidatas y las valide con crossplane, reduciendo el trabajo manual de revision en pull requests de infraestructura.
- Formacion y documentacion tecnica: el modelo puede explicar y comentar configuraciones NGINX complejas, util para equipos que necesitan documentar infraestructura heredada.
- Migracion de configuraciones entre versiones de NGINX: el modelo puede reescribir directivas obsoletas manteniendo la semantica de proxy y TLS, con validacion posterior mediante crossplane.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismNginx hard_test` (n=500 configuraciones, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | AST valido | Seguridad | Higiene de proxy | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismNginx-9B (9B) | 100,00% | 100,00% | 100,00% | 100,00% | 1077,8 |
| Qwen/Qwen3.5-9B (base) | 97,00% | 100,00% | 99,40% | 99,80% | 790,2 |
| Qwen3.8-27B (frontera) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (frontera) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (frontera) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (frontera) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| GPT-OSS-120B (frontera) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |

La model card reporta una mejora de +3,00 puntos en All-Pass@1 respecto al modelo base (97,00% a 100,00%) y un aumento del 36,4% en tokens medios de salida (790,2 a 1077,8). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 9B en precision bf16 requiere aproximadamente 18-20 GB de VRAM; en cuantizacion Q4_K_M (version GGUF) se situa en torno a 5-6 GB, aunque estos calculos no estan confirmados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: la version GGUF Q4_K_M es compatible con llama.cpp, Ollama y LM Studio, lo que sugiere que puede ejecutarse en GPU consumer con 8 GB o mas de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: PEFT con transformers y peft para el adaptador; llama.cpp, Ollama y LM Studio para la version GGUF Q4_K_M del repositorio hermano.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNginx-9B | 9B + LoRA | no disponible | 100,00% | apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 97,00% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 89,20% | no disponible en la informacion | no disponible en la informacion |
| DeepSeek-V3.2 | no disponible | no disponible | 71,60% | no disponible en la informacion | no disponible en la informacion |
| GPT-OSS-120B | 120B | no disponible | 39,20% | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a la tarea especifica de generacion de configuraciones NGINX evaluada en la model card. No se dispone de datos de benchmarks generales para comparar con alternativas fuera de ese dominio.

## Limitaciones y advertencias

- Especializacion muy estrecha: el modelo esta ajustado exclusivamente para NGINX y tareas de DevOps/SRE relacionadas; su rendimiento en tareas generales no esta documentado y podria degradarse respecto al modelo base.
- Idioma: solo ingles segun la etiqueta `language: en`; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: aunque el entrenamiento es "execution-verified", la model card no documenta tasas de alucinacion en configuraciones fuera del dominio de evaluacion; se recomienda validar siempre con crossplane antes de desplegar.
- Dependencia del modelo base: el adaptador LoRA requiere cargar Qwen/Qwen3.5-9B, por lo que la licencia final y las restricciones de uso dependen tambien de las condiciones del modelo base, que no se detallan en la informacion disponible.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con configuraciones muy extensas.
- Sin datos de benchmarks generales: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no se puede evaluar el impacto del ajuste en capacidades generales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el modelo es muy reciente (creado el 18 de diciembre de 2026) y no cuenta con validacion de la comunidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen/Qwen3.5-9B.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/PrismNginx-9B
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/flintglass/PrismNginx-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
