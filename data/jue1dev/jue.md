# Jue1Dev/jue

## Resumen

Jue (决) es un adaptador LoRA de tipo *decision model* orientado a ciberseguridad, desarrollado por Jue1Dev y publicado bajo licencia Apache 2.0. Se construye sobre el modelo base openbmb/MiniCPM5-2B y no genera texto libre: recibe un artefacto de seguridad (una alerta, un árbol de procesos, una línea de log, una descripción de CVE, una política IAM, un manifiesto de Kubernetes o una llamada a herramienta propuesta por un agente) junto con un conjunto de preguntas tipadas, y devuelve una probabilidad calibrada para cada respuesta posible en una única pasada hacia delante.

El modelo está pensado para tareas de *blue team*: triaje de alertas en un SOC, enriquecimiento de inteligencia de amenazas, mapeo a MITRE ATT&CK, gestión de vulnerabilidades (CVE, CWE, CVSS, VEX), seguridad de cloud e identidad, seguridad de Kubernetes, DevSecOps, cadena de suministro (SBOM) y *guardrails* para agentes de IA que invocan herramientas. Al formularse como clasificación con salidas probabilísticas en lugar de generación, encaja mejor en pipelines automatizados donde se necesita una señal numérica calibrada y latencia baja.

El repositorio pesa 0,4 GB, lo que corresponde únicamente a los pesos del adaptador PEFT en safetensors, no al modelo base completo. La información pública disponible es escasa: no se detallan volúmenes de entrenamiento, composición del dataset ni proceso de alineación, y los resultados de benchmarks son autodeclarados por el autor sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder openbmb/MiniCPM5-2B; cabecera de decisión con salidas probabilísticas por pregunta |
| Parametros totales | No disponible (adaptador LoRA; el base declara 2B en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Jue no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a openbmb/MiniCPM5-2B, un transformer decoder de aproximadamente 2.000 millones de parámetros. Sobre esa base, el autor añade una formulación de decisión: en lugar de decodificar tokens de forma autorregresiva, el modelo evalúa un conjunto de preguntas tipadas sobre el artefacto de entrada y emite una distribución de probabilidad sobre las respuestas candidatas, todo en un solo *forward pass*. Esta elección elimina la generación de texto y, con ella, buena parte del riesgo de alucinación en formato libre, trasladando la carga a la calibración de las probabilidades.

La model card menciona explícitamente calibración y *decision model* entre sus etiquetas, y los benchmarks incluyen métricas como 1-MAD sobre CTIBench VSP, lo que sugiere que el autor trabajó la calibración de las salidas. Sin embargo, no se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la estrategia de aumento de datos. Tampoco se documenta si el adaptador se entrenó con congelación total del base o con algún otro esquema. Toda esa información debe considerarse no disponible.

## Capacidades

- Clasificación y decisión sobre artefactos de seguridad con salida probabilística calibrada por pregunta.
- Triaje de alertas de SOC y priorización de incidentes.
- Mapeo a MITRE ATT&CK y enriquecimiento de inteligencia de amenazas (CTI).
- Gestión de vulnerabilidades: interpretación de CVE, CWE, CVSS y VEX.
- Evaluación de políticas IAM, manifiestos de Kubernetes y configuraciones de cloud.
- Comprobaciones de DevSecOps y cadena de suministro, incluido análisis de SBOM.
- Preguntas de cumplimiento (*compliance*) y gobernanza de seguridad.
- *Guardrails* para agentes de IA: evaluación de llamadas a herramientas y detección de irrelevancia en *function calling*.
- Soporte multilingüe limitado a inglés y chino.
- No genera texto libre; no se documentan modos de razonamiento explícito ni etiquetas think.

## Casos de uso

- Triaje automatizado de alertas en un SOC: el modelo recibe la alerta y un conjunto de preguntas tipadas (severidad, táctica ATT&CK, falso positivo probable) y devuelve probabilidades calibradas que el sistema puede umbralizar para enrutar casos, sin necesidad de parsear texto generado.
- Enriquecimiento de CTI: dada una descripción de amenaza o un informe, se formulan preguntas sobre actor, motivación y TTPs, y las probabilidades resultantes alimentan una base de conocimiento o un sistema de scoring de riesgo.
- Gestión de vulnerabilidades: a partir de la descripción de un CVE, el modelo estima la probabilidad de que aplique un CWE concreto o de que la severidad CVSS sea alta, lo que permite priorizar parches en pipelines de gestión de parches.
- Revisión de políticas IAM y manifiestos de Kubernetes: se consulta al modelo si una política concede privilegios excesivos o si un manifiesto cumple una línea base, y la probabilidad resultante se integra como *gate* en CI/CD.
- Guardrails de agentes: antes de ejecutar una llamada a herramienta propuesta por un LLM, Jue evalúa la probabilidad de que sea irrelevante o insegura (evaluado en BFCL-v4 irrelevance), actuando como filtro previo de bajo coste.
- Comprobaciones de cadena de suministro: dado un SBOM o una dependencia, el modelo estima la probabilidad de que introduzca un riesgo conocido, integrándose en un pipeline DevSecOps.
- Cumplimiento normativo: responder preguntas tipadas sobre controles y evidencias, con salida probabilística que un sistema superior convierte en decisión binaria.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor en la model card; ninguno figura como verificado de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---|
| SecQA v1 | accuracy | 0,982 |
| SecQA v2 | accuracy | 0,940 |
| CyberMetric-10000 | accuracy | 0,731 |
| CyberMetric-2000 | accuracy | 0,747 |
| CyberMetric-500 | accuracy | 0,756 |
| CyberMetric-80 | accuracy | 0,788 |
| VulDetectBench task 1 | accuracy | 0,897 |
| VulDetectBench task 2 | accuracy | 0,852 |
| SECURE CWET | accuracy | 0,758 |
| SECURE KCV | accuracy | 0,832 |
| SECURE MAET | accuracy | 0,773 |
| CTIBench MCQ | accuracy | 0,523 |
| CTIBench VSP | 1 - MAD/7,7 | 0,829 |
| SecKnowledge-Eval adversarial CTI | accuracy | 0,646 |
| AthenaBench rcm-open | accuracy | 0,532 |
| CMMLU computer security | accuracy | 0,655 |
| BFCL-v4 irrelevance | accuracy | 0,783 |
| BFCL-v4 live-irrelevance | accuracy | 0,630 |
| JevBench (ítems públicos) | accuracy | 0,749 |
| JevBench hard | accuracy | 0,495 |
| When2Call (test) | macro-F1 | 0,782 |
| Decision Index 0.3 (índice público) | score | 32,52 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,4 GB; el modelo base MiniCPM5-2B necesita aproximadamente 4-5 GB en FP16 y 2-3 GB en cuantización de 4 bits, aunque la cuantización del adaptador no está documentada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en FP16; para producción con concurrencia, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se pueda cargar el base junto con el adaptador.
- Opciones de despliegue: PEFT con Transformers, vLLM o TGI para el base (el soporte de adaptadores LoRA depende de la versión), llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles. Al no generar texto, la latencia esperada es la de un único *forward pass* sobre el base, inferior a la de un modelo generativo equivalente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (modelo de decisión especializado en ciberseguridad sobre un base de 2B) es poco común, y no se han publicado comparativas directas con alternativas como clasificadores BERT de seguridad o LLMs generativos de ciberseguridad de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Jue | Base 2B + LoRA | No disponible | Apache 2.0 | Decisión probabilística en ciberseguridad |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resultados de benchmarks autodeclarados y no verificados; deben tratarse como indicativos hasta que exista replicación independiente.
- Rendimiento bajo en benchmarks exigentes: 0,495 en JevBench hard, 0,523 en CTIBench MCQ, 0,532 en AthenaBench y 0,630 en BFCL-v4 live-irrelevance, lo que sugiere dificultades en casos adversariales o de distribución distinta.
- Solo inglés y chino; no hay soporte documentado de castellano.
- No genera explicaciones en texto libre; la interpretabilidad depende de las preguntas tipadas que se formulen.
- Riesgo de alucinación reducido por el formato de decisión, pero no eliminado: las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Sesgos desconocidos: no se documenta la composición del dataset ni posibles sesgos hacia ciertos tipos de artefactos o vendors.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base openbmb/MiniCPM5-2B, que puede imponer condiciones adicionales.
- No se documenta la longitud de contexto del base ni cómo afecta a artefactos largos (por ejemplo, árboles de procesos extensos o SBOMs grandes).
- El adaptador no incluye los pesos del base; el despliegue requiere descargar ambos y gestionar la fusión o carga PEFT correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Jue1Dev/jue
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- SecQA (dataset): https://huggingface.co/datasets/zefang-liu/secqa
- CyberMetric (dataset): https://huggingface.co/datasets/tihanyin/CyberMetric
- CTIBench (dataset): https://huggingface.co/datasets/AI4Sec/cti-bench
- SecKnowledge-Eval (dataset): https://huggingface.co/datasets/cyber-pal-security/SecKnowledge-Eval
- CMMLU (dataset): https://huggingface.co/datasets/haonan-li/cmmlu
- When2Call (dataset): https://huggingface.co/datasets/nvidia/When2Call
- Repositorio PEFT: https://github.com/huggingface/peft
