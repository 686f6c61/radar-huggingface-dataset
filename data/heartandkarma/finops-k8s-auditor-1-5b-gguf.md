# heartandkarma/finops-k8s-auditor-1.5b-GGUF

## Resumen

finops-k8s-auditor-1.5b es un modelo de 1.500 millones de parámetros derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste fino con LoRA durante 3 épocas y publicado en formato GGUF por el usuario heartandkarma. Su función es actuar como auditor especializado de bundles de Kubernetes y Terraform: recibe los manifiestos de una carga de trabajo y devuelve un veredicto en JSON estricto con una de cuatro clases (limpio, riesgo de OOMKill o sondas, riesgo de disponibilidad/PDB/topología, o gasto desbordado por egreso o recursos ociosos).

El modelo está pensado para ejecutarse en CPU con llama.cpp u Ollama, con cuantizaciones Q4_K_M (986 MB) y Q8_0 (1647 MB), lo que lo hace desplegable en entornos de CI/CD o estaciones de trabajo sin GPU. La relevancia actual reside en su enfoque de auditoría de FinOps y fiabilidad automatizada con salida estructurada y coste de inferencia prácticamente nulo.

No obstante, el propio autor advierte de que todas las métricas se midieron sobre filas sintéticas generadas por el mismo generador que produjo los datos de entrenamiento, por lo que los resultados reflejan un techo de generador sintético y no precisión en datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct), ajuste fino con LoRA |
| Parametros totales | 1.5B (según nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; no se declara máximo oficial) |
| Tipos de cuantizacion | Q4_K_M (986 MB), Q8_0 (1647 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 2.6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros con licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino con LoRA durante 3 épocas sobre 1.016 filas sintéticas sin fuga de datos (zero-leakage), con 189 pasos de entrenamiento, 21,7 minutos en una NVIDIA A100 y una pérdida final de 0,1025. Posteriormente el adaptador se fusionó en bf16 y se cuantizó con llama.cpp build b13171.

La tarea es de clasificación de texto con salida estructurada: el modelo debe emitir siempre un objeto JSON estricto con la clave `verdict` y uno de los cuatro valores definidos. El autor proporciona artefactos de procedencia y evaluación (provenance.json, benchmark.json, samples.jsonl, quant_fidelity.json, run_log.json) para respaldar la ausencia de fuga entre entrenamiento y evaluación. No se documenta el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de bundles de Kubernetes y Terraform en cuatro clases de veredicto: `clean_reliable_cost_hygiene`, `oomkill_or_probe_reliability_hazard`, `availability_pdb_topology_risk` y `unbounded_egress_or_idle_spend_waste`.
- Generación de salida JSON estricta con una única clave `verdict` (100 % de validez de esquema según el autor).
- Detección de patrones de riesgo de fiabilidad: límites de memoria ausentes o desajustados, puertos o tiempos de sonda incorrectos, ausencia de margen de reinicio.
- Detección de riesgos de disponibilidad: réplica única, colocación sin zonas, ausencia de PDB o PDB que bloquea drenajes.
- Detección de residuos de coste FinOps: NAT hairpin entre zonas, IPs huérfanas, nodos GPU sobredimensionados en no producción, retención de logs sin límite.
- Modo conversacional con plantilla de chat tipo ChatML (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`).
- No dispone de tool calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Auditoría de manifiestos en CI/CD: integrar el modelo en un pipeline que, ante cada pull request que modifique manifiestos de Kubernetes, ejecute el GGUF Q4_K_M en CPU y bloquee el merge si el veredicto no es `clean_reliable_cost_hygiene`. El coste de inferencia es despreciable y la salida JSON permite un parseo determinista.
- Revisión previa al despliegue en entornos de staging: pasar los bundles de Terraform y Kubernetes de una carga de trabajo antes de aplicar cambios en producción para detectar límites de memoria ausentes o PDBs mal configurados que provocarían incidentes en horas de guardia.
- Gate de FinOps en plataformas internas: usar el modelo como primer filtro para señalar gasto ocioso (IPs huérfanas, retención de logs ilimitada, nodos GPU sobredimensionados en no producción) antes de una revisión humana más profunda.
- Clasificación masiva de inventario de cargas de trabajo: procesar cientos de manifiestos existentes con Ollama en una máquina sin GPU para priorizar qué equipos deben revisar primero sus riesgos de fiabilidad o coste.
- Prototipado de asistentes de SRE: servir el modelo con llama-cpp-python dentro de una herramienta interna que explique, a partir del veredicto, qué categoría de problema se ha detectado en un bundle concreto.
- Evaluación comparativa de configuraciones: usar el modelo como clasificador de referencia en experimentos que comparan variantes de manifiestos (por ejemplo, con y sin PDB) para medir si el cambio elimina un riesgo de disponibilidad.
- Filtrado previo en pipelines de análisis de coste en la nube: combinar el veredicto con reglas deterministas para reducir el volumen de bundles que llegan a un revisor humano o a un modelo de mayor tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Exact verdict accuracy | 0.595 (59,5 %) | Base: 0,0 %; 200 filas held-out |
| Macro F1 (4 clases) | 0.592359 | Base: 0,0000 |
| Schema-valid JSON | 100,0 % | Según la tabla de la model card |
| False-clean rate en filas defectuosas | 11,3 % | Base: 0,7 % |
| Entrenamiento | 189 pasos, 21,7 min en A100, pérdida final 0,1025 | 3 épocas, 1.016 filas |

Todas las métricas se midieron sobre filas sintéticas producidas por el mismo generador que creó los datos de entrenamiento, sin ruido OCR, sin manifiestos reales de Kubernetes, sin estado real de Terraform ni facturas reales de nube. El autor lo denomina "techo de generador sintético" y recomienda reevaluar sobre datos propios de-identificados antes de citar cualquier cifra a un cliente.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el Q4_K_M (986 MB) y el Q8_0 (1647 MB) están diseñados para inferencia en CPU con llama.cpp u Ollama. En GPU, el Q4_K_M cabe holgadamente en cualquier tarjeta con 2 GB o más de VRAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo con llama.cpp, pero no es el escenario previsto.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en Q4_K_M y 3 GB en Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp-python`), Ollama (incluye `Modelfile`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor documenta el tiempo de entrenamiento (21,7 min en A100) pero no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finops-k8s-auditor-1.5b | 1.5B | 4096 (uso documentado) | Auditoría K8s/Terraform, 4 clases JSON | Apache-2.0 | GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | Hasta 128K según especificaciones de Qwen2.5 (no verificado en esta ficha) | Instrucciones generales | Apache-2.0 | Safetensors, GGUF comunitarios |
| Modelos de clasificación genéricos (p. ej. BERT-base) | ~110M | 512 | Clasificación de texto general | Variable | Amplia |

La comparación principal es con su modelo base: el ajuste fino eleva la exactitud de 0,0 % a 59,5 % en la tarea específica, a costa de perder generalidad y de especializarse en un dominio muy concreto. No se han identificado en la información disponible otros modelos auditores de FinOps/Kubernetes comparables.

## Limitaciones y advertencias

- Techo de generador sintético: todas las métricas provienen de datos sintéticos generados por el mismo generador que produjo el entrenamiento. No hay evidencia de precisión sobre manifiestos reales, estado de Terraform real ni facturas reales de nube.
- Exactitud moderada: 59,5 % de exactitud en veredicto exacto y Macro F1 de 0,5924 sobre 200 filas held-out; un 40,5 % de los casos se clasifican incorrectamente.
- Tasa de falso limpio del 11,3 % en filas defectuosas: el modelo puede declarar limpio un bundle que tiene un riesgo real, lo que es especialmente peligroso en un gate de CI/CD si se usa como único criterio.
- Sesgo de dominio: entrenado únicamente con plantillas sintéticas de Kubernetes y Terraform; es probable que falle ante manifiestos con estructuras, operadores o campos no presentes en el generador.
- Idioma: solo inglés; los comentarios o cadenas en otros idiomas dentro de los manifiestos no están cubiertos.
- Contexto limitado: los ejemplos usan 4096 tokens; bundles grandes con muchos manifiestos pueden truncarse.
- Licencia Apache-2.0: permite uso comercial, pero el autor recomienda reevaluar sobre datos propios antes de citar cifras a clientes.
- El modelo no es un auditor completo: solo emite una clase de veredicto; no explica el razonamiento ni señala la línea concreta del manifiesto que provoca el problema.
- No dispone de tool calling ni de capacidades de agente; no debe usarse como orquestador.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/finops-k8s-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/cloud-finops-k8s-eval-200-sample
- Arena de benchmarks GGUF (13 modelos): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Bundle de evaluación completo: https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
