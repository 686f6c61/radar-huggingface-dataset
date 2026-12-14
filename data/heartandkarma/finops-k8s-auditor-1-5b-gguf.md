# heartandkarma/finops-k8s-auditor-1.5b-GGUF

## Resumen

finops-k8s-auditor-1.5b es un modelo de lenguaje de 1.5B parámetros especializado en la auditoría de bundles de infraestructura Kubernetes y Terraform. Lo desarrolla el usuario heartandkarma y parte de Qwen/Qwen2.5-1.5B-Instruct (Apache-2.0), sobre el que se aplica un ajuste fino con LoRA durante 3 épocas sobre 1016 filas sintéticas sin fuga de datos. El modelo resuelve un problema muy concreto: dada la definición de un workload (manifiestos, registry, documentos de infraestructura), devuelve un veredicto en JSON estricto sobre fiabilidad y higiene de costes FinOps.

La salida es siempre un objeto JSON de una sola clave con uno de cuatro veredictos posibles: `clean_reliable_cost_hygiene`, `oomkill_or_probe_reliability_hazard`, `availability_pdb_topology_risk` o `unbounded_egress_or_idle_spend_waste`. Esto lo convierte en un clasificador de cuatro clases disfrazado de generador de texto, pensado para integrarse en pipelines de CI/CD o en revisiones automatizadas de infraestructura sin necesidad de GPU.

Su relevancia actual radica en el formato de distribución: se publica únicamente en GGUF, con cuantizaciones Q4_K_M (986 MB) y Q8_0 (1647 MB), y está pensado para ejecutarse en CPU mediante llama.cpp u Ollama. Es un ejemplo de modelo pequeño y de dominio muy estrecho, orientado a una tarea de clasificación estructurada más que a generación abierta. La longitud de contexto no está declarada de forma explícita en la información disponible; los ejemplos de uso emplean `-c 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct), ajuste fino con LoRA |
| Parametros totales | 1.5B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de la model card usan 4096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB) y Q8_0 (1647 MB); el modelo fusionado se generó en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento consistió en 3 épocas sobre 1016 filas sintéticas con garantía de cero fuga de datos (zero-leakage), documentada mediante un fichero de procedencia con identificadores y SHA-256 canónicos. Se realizaron 189 pasos, con un tiempo de pared de 21,7 minutos en una única NVIDIA A100 y una pérdida final de 0,1025. Tras el ajuste, los pesos LoRA se fusionaron al modelo base en bf16 y se cuantizaron con llama.cpp en la versión b13171.

No se especifica en la información disponible la composición exacta del dataset sintético más allá de su temática (Kubernetes, Terraform, FinOps, fiabilidad SRE), ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no es arquitectónica sino de formato y dominio: el modelo está entrenado para emitir siempre un objeto JSON estricto de una sola clave, lo que facilita su uso como clasificador determinista con `temperature 0` y `max_tokens 64`. La model card incluye además métricas de fidelidad de cuantización (Q4_K_M en CPU frente al modelo fusionado) y un registro de ejecución con hiperparámetros y curva de pérdida.

## Capacidades

- Clasificación de bundles de infraestructura Kubernetes y Terraform en cuatro clases de veredicto predefinidas.
- Emisión de salida en JSON estricto con el esquema `{"verdict": "<clase>"}`, con un 100 % de validez de esquema según el autor.
- Detección de hazards de fiabilidad: límites de memoria ausentes o mal ajustados, probes con puerto o temporización incorrectos, ausencia de margen de reinicio.
- Detección de riesgos de disponibilidad: réplica única, colocación sin zonas, ausencia de PDB o PDB que bloquea drenajes.
- Detección de residuos de coste FinOps: hairpin NAT entre zonas de disponibilidad, IPs huérfanas, nodos GPU sobredimensionados en no producción, retención de logs sin límite.
- Ejecución en CPU mediante llama.cpp, Ollama y llama-cpp-python.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el alcance es la clasificación estructurada en inglés.

## Casos de uso

- Puerta de calidad en CI/CD de infraestructura: integrar el modelo en un pipeline que, ante un cambio en los manifiestos de un workload, genere el bundle y obtenga un veredicto JSON; si la clase no es `clean_reliable_cost_hygiene`, el pipeline puede bloquear el merge o solicitar revisión. Es adecuado por su salida determinista y su bajo coste de ejecución en CPU.
- Auditoría masiva de repositorios de manifiestos: recorrer cientos de deployments y statefulsets de una organización, construir un bundle por workload y clasificarlos por lotes para priorizar los riesgos de fiabilidad y coste antes de una migración o revisión trimestral.
- Revisión de pull requests en equipos de plataforma: comentar automáticamente en el PR el veredicto del bundle modificado, señalando si el cambio introduce un hazard de OOMKill, un riesgo de disponibilidad o un residuo de gasto, con un coste de inferencia mínimo al caber en CPU.
- Análisis de coste en entornos no productivos: clasificar bundles de staging y desarrollo para detectar nodos GPU sobredimensionados, IPs huérfanas o retención de logs sin límite, y alimentar informes de FinOps con etiquetas estructuradas.
- Triaje en operaciones SRE: ante una alerta de fiabilidad, pasar el bundle del workload afectado al modelo para obtener una etiqueta inicial que oriente al operador hacia la causa probable (probe, límites, PDB o topología) antes de la investigación manual.
- Enriquecimiento de inventarios de infraestructura: clasificar cada workload de un cluster y almacenar el veredicto como metadato para dashboards de cumplimiento, priorización de deuda técnica o informes de auditoría interna.
- Filtrado previo en pipelines de LLM mayores: usar este modelo de 1.5B como primer clasificador barato que descarte bundles limpios, reservando modelos mayores o revisión humana para los casos marcados como defectuosos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre las 200 filas de held-out publicadas en `heartandkarma/cloud-finops-k8s-eval-200-sample`, con decodificación greedy en bf16 sobre una NVIDIA A100 (`temperature 0`, `max_new_tokens 64`). Las métricas están marcadas como no verificadas en el model-index.

| Metrica | Base Qwen2.5-1.5B-Instruct | 3-epoch LoRA (este modelo) |
|---|---|---|
| Exact verdict accuracy | 0,0 % | 59,5 % |
| Macro-F1 (4 clases) | 0,0000 | 0,5924 |
| Veredicto extraído | 12,0 % | 100,0 % |
| JSON válido según esquema | 50,5 % | 100,0 % |
| Tasa de falso limpio en filas defectuosas | 0,7 % | 11,3 % |
| Tasa de falsa alarma en filas limpias | 100,0 % | 68,0 % |

El autor señala que el modelo base a menudo responde con el nombre de la clase sin JSON, por lo que su precisión se mide sobre la respuesta real emitida. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos en esta tarea.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q4_K_M ocupa 986 MB y el Q8_0 1647 MB en disco, y la inferencia está pensada para CPU.
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento se realizó en una A100, pero la inferencia documentada es en CPU.
- Cabe en cualquier equipo consumer: el Q4_K_M puede ejecutarse en CPU con llama.cpp u Ollama sin GPU dedicada; el Q8_0 requiere algo más de memoria pero sigue siendo muy ligero.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante el Modelfile incluido) y llama-cpp-python (`llama_cpp.Llama` con `create_chat_completion`).
- Latencia y throughput: no disponibles en la información proporcionada; el autor incluye un fichero `eval/quant_fidelity.json` con la concordancia entre Q4_K_M en CPU y el modelo fusionado, pero no se citan cifras de latencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparaciones con otros modelos de clasificación de infraestructura o de auditoría FinOps. Como referencia de la familia base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| finops-k8s-auditor-1.5b | 1.5B | no disponible (ejemplos a 4096) | Clasificación de bundles K8s/Terraform en 4 clases | Apache-2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | Instrucción general | Apache-2.0 | safetensors, GGUF |
| Alternativas especializadas en FinOps/K8s | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: la precisión exacta de veredicto es del 59,5 % y el Macro-F1 de 0,5924 sobre 200 filas, lejos de un uso desatendido en producción sin revisión humana.
- Tasa de falso limpio del 11,3 % en filas defectuosas: el modelo puede declarar limpio un bundle que tiene problemas, lo que es el error más peligroso en una puerta de calidad.
- Tasa de falsa alarma del 68 % en filas limpias: la mayoría de bundles correctos se marcan como defectuosos, lo que genera ruido si se usa como filtro automático.
- Solo inglés: la model card declara únicamente el idioma `en`; no hay evidencia de funcionamiento en castellano.
- Dominio muy estrecho: está entrenado para cuatro clases concretas de auditoría K8s/Terraform; fuera de ese esquema no debe esperarse un comportamiento fiable.
- Entrenamiento sobre datos sintéticos (1016 filas): el rendimiento en infraestructura real puede diferir del medido en el held-out publicado.
- Riesgo de alucinación en la etiqueta: aunque el JSON es válido en el 100 % de los casos según el autor, la clase emitida puede ser incorrecta; la validez de esquema no garantiza corrección semántica.
- Métricas no verificadas: el model-index marca los resultados como `verified: false`; proceden del propio autor.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las obligaciones de atribución del modelo base Qwen2.5.
- Contexto no declarado formalmente: los ejemplos usan 4096 tokens; bundles muy grandes pueden truncarse y degradar la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/finops-k8s-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/cloud-finops-k8s-eval-200-sample
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
