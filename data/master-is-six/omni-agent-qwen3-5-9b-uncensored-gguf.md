# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo multimodal Omni-Agent-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una fusion de tres modelos especializados derivados de Qwen3.5 de 9B (un agente de desarrollo web, un agente de computer-use con grounding de GUI y un arquitecto de prompts bilingue), unificados mediante una tecnica propia denominada NSP-SkillFusion v2. El resultado es un VLM de proposito general orientado a tareas de agente, con el encoder visual intacto respecto al modelo base.

El modelo resuelve el problema de disponer de un unico checkpoint capaz de cubrir simultaneamente generacion de frontend, automatizacion de escritorio y construccion de prompts, sin el coste de mantener tres modelos separados. Con 9.197.093.888 parametros totales y un peso cuantizado de aproximadamente 4,95 GiB en la variante recomendada DP-5GB, esta pensado para ejecutarse en GPU de consumo como una RTX 4060 de 8 GB, una RTX 3060 de 6 GB o un Mac con 16 GB de memoria unificada.

La relevancia actual reside en su enfoque de cuantizacion "optimal-quant-dp" y en la preservacion bit a bit del tower visual, que permite mantener capacidades de vision y grounding de pantalla con un footprint muy reducido. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con encoder visual separado; base Qwen3.5 |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con `-c 16384`) |
| Tipos de cuantizacion | DP-5GB (4,95 GiB), Q4_K_M (5,43 GiB), Q8_0 (9,11 GiB); mmproj-F16 (0,86 GiB) para vision |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj-F16 para el encoder visual |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 de 9B y combina tres especializaciones mediante la tecnica NSP-SkillFusion v2: Web-Qwen3.5-9B-Uncensored (agente de frontend HTML/CSS/JS/SVG), ComputerUse-Qwen3.5-9B-Uncensored (grounding de GUI y automatizacion de CLI) y Prompt-Omni-Qwen3.5-9B-Uncensored (arquitecto de prompts bilingue NAI5/MOSS/T2I). La fusion se evalua frente a metodos clasicos como Task Arithmetic y TIES, con un KL conjunto de logits de 0,2905 frente a 0,6627 y 0,6406 respectivamente, y un KL de retencion del profesor de GUI de 0,1083 frente a 0,3174 y 0,2999.

El encoder visual (333 tensores) se mantiene bit a bit identico al del modelo base, lo que preserva las capacidades de percepcion de imagen y captura de pantalla. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. El modelo se distribuye como version "uncensored" o "abliterated", con una tasa de rechazo declarada de 0 sobre 48 en la prueba Refusal-48.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de tareas de agente de varios pasos.
- Generacion de codigo de frontend: HTML, CSS, JavaScript y SVG.
- Grounding de interfaz grafica y automatizacion de escritorio y CLI (computer-use).
- Construccion de prompts para modelos de imagen (NAI5, MOSS, T2I).
- Soporte de tool calling / function calling, con 100% de exito en la prueba ToolCall-20 Schema Pass.
- Vision: entrada de imagen y captura de pantalla mediante el modulo mmproj-F16.
- Capacidades bilingues en ingles y chino.
- Modo sin censura (abliterated), orientado a evitar rechazos en produccion.

## Casos de uso

- Automatizacion de escritorio: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz gracias a su grounding de GUI (ScreenSpot-v2 de 94,67%), lo que permite construir agentes que rellenen formularios o naveguen aplicaciones.
- Generacion de frontend en produccion: dado un brief, produce componentes HTML/CSS/JS y SVG, integrable en pipelines de desarrollo asistido.
- Agente de computer-use por CLI: combinando vision y tool calling, puede ejecutar comandos y verificar el resultado visual de cada paso.
- Arquitectura de prompts para generacion de imagenes: genera prompts estructurados para modelos T2I en ingles y chino.
- Asistente de atencion al cliente multimodal: con 16.384 tokens de contexto, gestiona conversaciones largas e incorpora capturas de pantalla del usuario.
- Despliegue en hardware de consumo: su variante DP-5GB (4,95 GiB) permite servir el modelo en una RTX 4060 de 8 GB o un Mac de 16 GB para prototipos y demos locales.
- Evaluacion de agentes en entornos controlados: su perfil sin censura y su soporte de tool calling lo hacen util para pruebas de robustez de agentes.

## Benchmarks y rendimiento

| Metrica | Omni-Agent-9B | Task Arithmetic 3-Way | TIES 3-Way |
|---|---:|---:|---:|
| KL conjunto de logits (menor es mejor) | 0,2905 | 0,6627 | 0,6406 |
| KL del profesor de GUI | 0,1083 | 0,3174 | 0,2999 |
| Deriva benigna KL | 0,0163 | 0,0289 | 0,0807 |
| ToolCall-20 Schema Pass | 100% (20/20) | 100% | 95% |
| Refusal-48 | 0/48 (0,0%) | 0/48 | 0/48 |
| ScreenSpot-v2 (150 items, BF16) | 94,67% | no disponible | no disponible |

Desglose de ScreenSpot-v2: escritorio 98,0%, web 88,0%, movil 98,0%.

| Cuantizacion | Tamano | WikiText-2 PPL | KL de logits vs Q8_0 |
|---|---:|---:|---:|
| DP-5GB | 4,95 GiB | 8,4606 | 0,026313 |
| Q4_K_M | 5,43 GiB | 8,3496 | 0,015672 |
| Q8_0 | 9,11 GiB | referencia | 0,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para DP-5GB, 5,5 GB para Q4_K_M y 9,2 GB para Q8_0, mas 0,86 GiB adicionales del mmproj-F16 si se usa vision.
- GPU recomendadas: RTX 3060 de 6 GB, RTX 4060 de 8 GB para las variantes cuantizadas; 12-16 GB de VRAM para Q8_0.
- Cabe en GPU de consumo: si, en RTX 3060 y RTX 4060 con DP-5GB; tambien en Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de `-hf` para descarga directa y `--mmproj` para vision; Ollama y otros runners basados en GGUF de forma indirecta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,2B | 16.384 | Si (mmproj-F16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B base | 9B | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-VL-7B | 7B | no disponible | Si | Apache 2.0 | pesos safetensors y GGUF de terceros |

La comparacion con alternativas de la misma categoria es limitada: la model card no aporta datos de modelos externos y no se dispone de informacion de rendimiento de los competidores en la fuente consultada. Los datos de ScreenSpot-v2 (94,67%) son el unico punto de referencia objetivo, pero no se acompanan de cifras de modelos comparables.

## Limitaciones y advertencias

- El modelo es "uncensored" o "abliterated": no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado o danino en produccion y requiere moderacion externa.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento largo y en la interpretacion de capturas de pantalla ambiguas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La fusion de tres especializaciones puede degradar capacidades no cubiertas por las pruebas declaradas (solo se evaluan KL, tool calling, rechazo y ScreenSpot-v2).
- La informacion de entrenamiento (tokens, dataset, RLHF/DPO) no esta disponible, lo que dificulta evaluar la calidad y los sesgos del modelo.
- El modelo no declara resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que su rendimiento general es dificil de comparar.
- Aunque la licencia es Apache 2.0, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles restricciones adicionales.
- El contexto de 16.384 tokens es el valor del ejemplo de despliegue; no se confirma si es el maximo soportado por la arquitectura base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
