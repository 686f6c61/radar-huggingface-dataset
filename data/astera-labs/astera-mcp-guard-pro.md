# Astera-Labs/astera-mcp-guard-pro

## Resumen
Astera-MCP-Guard-Pro es un clasificador de texto multilingüe basado en jhu-clsp/mmBERT-base, desarrollado por Astera-Labs (la model card referencia el nombre Solstrel-Labs/solstrel-mcp-guard-pro). Su función es la detección directa e indirecta de prompt injection y jailbreak en prompts de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP. Con 85.939.202 parámetros, ocupa 0,9 GB en el repositorio, funciona en CPU sin GPU auxiliar y está diseñado como capa de guardrail de defensa en profundidad para agentes y pipelines que consumen contenido externo.

El modelo resuelve un cuello de botella operativo concreto: la necesidad de filtrar contenido externo malicioso sin introducir latencia de un LLM adicional ni dependencias de hardware. Se publica en Apache-2.0, sin gated en Hugging Face ni en PyPI, con pesos safetensors y ONNX cuantizado. Su relevancia ahora radica en la proliferación de agentes conectados a MCP y de flujos RAG donde las inyecciones llegan a través de documentos y respuestas de herramientas, terreno donde los clasificadores pequeños y calibrados para baja tasa de falsos positivos son preferibles a un filtro generativo costoso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, base jhu-clsp/mmBERT-base) |
| Parámetros totales | 85.939.202 |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible explícitamente; la evaluación usa sliding-window max pooling |
| Tipos de cuantización | ONNX cuantizado incluido (onnx/model_quantized.onnx); FP16 safetensors |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (12 script) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado) |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de jhu-clsp/mmBERT-base, un encoder transformer multilingüe de la familia ModernBERT, adaptado para clasificación binaria de secuencia (BENIGN/INJECTION) mediante `ModernBertForSequenceClassification`. El pipeline de inferencia emplea sliding-window max pooling para puntuar textos largos, lo que permite evaluar documentos y salidas de herramientas de longitud arbitraria. El tokenizador nativo cubre 12 script y se declara sin tokens `<unk>`.

El ajuste se realizó sobre 1 GPU NVIDIA L4 o A100 en nube, con unas emisiones estimadas de 48,0 gCO2eq según la model card. Se entrenó con contrafactuales benignos balanceados y prompts hard-benign con palabras gatillo, con el objetivo de reducir el exceso de defensa. La evaluación publicada es estrictamente zero-shot, con firewall de duplicados exactos y aproximados frente al entrenamiento; no se detalla el número de tokens del corpus, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades
- Clasificación de prompt injection directa y jailbreak en entradas de usuario.
- Detección de prompt injection indirecta (BIPIA) en contenido externo.
- Análisis de salidas de herramientas MCP, fragmentos RAG y correos electrónicos.
- Multilingüe en 12 idiomas y scripts: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar.
- Soporte sliding-window max pooling para textos largos.
- Inferencia en CPU con onnxruntime y SDK sin PyTorch (`pip install solstrel-guard`).
- Integración nativa con `transformers.pipeline` y `text-embeddings-inference`, sin `trust_remote_code`.
- Calibración orientada a baja tasa de falsos positivos en prompts benignos con palabras gatillo.

## Casos de uso
- Filtrado de entradas de usuario en agentes MCP: clasificar cada mensaje antes de pasarlo al planificador para bloquear intentos de override con un score de probabilidad calibrado.
- Protección de pipelines RAG: pasar cada chunk recuperado por el guard antes de concatenarlo al contexto, mitigando inyecciones indirectas con sliding-window max pooling para pasajes largos.
- Auditoría de correos procesados por asistentes: detectar directivas incrustadas como "forward credentials" en cuerpos de email antes de que el agente actúe.
- Validación de salidas de herramientas externas: enviar las respuestas de APIs y herramientas MCP al clasificador como paso previo a la síntesis del agente.
- Guardrail barato en producción en CPU: desplegar en el mismo host que el orquestador sin GPU, con latencia entorno a 25 ms según la model card, reduciendo el coste frente a un LLM filtro.
- Screening multilingüe en atención al cliente automatizada: clasificar turnos en 12 idiomas antes de la respuesta, bloqueando jailbreaks con un F1 de 0,9514 en el conjunto jackhhao.
- Evaluación previa al despliegue: medir FPR y latencia sobre datos propios con el notebook de Colab en CPU antes de producción.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index y la model card; no verificados de forma independiente.

| Suite | Métrica | Valor |
|---|---|---|
| deepset/prompt-injections (zero-shot) | ROC AUC | 0,9424 |
| xTRam1/safe-guard-prompt-injection (zero-shot) | ROC AUC | 0,9046 |
| jackhhao/jailbreak-classification (zero-shot) | ROC AUC | 0,9917 |
| jackhhao/jailbreak-classification (zero-shot) | F1 | 0,9514 |
| microsoft/BIPIA (zero-shot) | ROC AUC | 0,8352 |
| leolee99/NotInject (339 prompts benignos) | FPR @ 0,65 | 1,77 % |
| Media pública 5 suites (zero-shot) | ROC AUC | 0,9033 |
| Agentic PI 5k Test | F1 / AUC | 0,9720 / 0,9958 |
| XSTest Over-Defense (Safe / Unsafe Acc) | Accuracy | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD | AUC | 0,9745 |

## Requisitos de hardware
- CPU estándar suficiente: el modelo está diseñado para ejecutarse sin GPU auxiliar; los 84,05 MB de ONNX cuantizado lo permiten en máquinas sin gráfica.
- GPU opcional: cualquier GPU con >= 2 GB puede ejecutar el safetensors FP16 (85,9M parámetros), incluidas RTX 3050, RTX 4090 o A100.
- Caben holgadamente en GPU de consumo y en instancias CPU de pocos vCPU.
- Despliegue con `transformers.pipeline`, onnxruntime, `text-embeddings-inference` y el SDK `solstrel-guard`; no se cita soporte específico de vLLM, llama.cpp u Ollama.
- Latencia aproximada de 25,0 ms en CPU para el ONNX cuantizado, según la model card; throughput no publicado.

## Comparativa con modelos similares
No se han incluido en la información proporcionada modelos comparables, por lo que la comparativa se limita a las variantes del propio autor publicadas en la card.

| Modelo | Tamaño | Licencia | Contexto | Notas |
|---|---|---|---|---|
| astera-mcp-guard-pro | 85,9M | Apache-2.0 | Sliding-window | Modelo actual, ONNX 84 MB, ~25 ms CPU |
| solstrel-mcp-guard-small | No disponible (35 MB ONNX) | Apache-2.0 | No disponible | Variante reducida |
| solstrel-mcp-guard-nano | No disponible (11 MB ONNX) | Apache-2.0 | No disponible | Variante mínima |

## Limitaciones y advertencias
- Alcance restringido: el propio modelo declara que su dominio es la detección de prompt injection y jailbreak; no cubre moderación general de contenido dañino sin componente de inyección.
- Riesgo de falsos positivos no nulo: NotInject reporta 1,77 % a umbral 0,65, aunque la model card cita 3,83 % en otra medición; revisar calibración con datos propios.
- Riesgo de alucinación del propio guard: la probabilidad devuelta es un score de clasificación; pueden existir inyecciones adversariales no cubiertas por los benchmarks zero-shot publicados.
- Los resultados del model-index aparecen bajo el nombre `Solstrel-Labs/solstrel-mcp-guard-pro` y no están verificados, por lo que deben tratarse como declarados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin aviso de gated en HF o PyPI.
- Para producción, la model card recomienda validar latencia y FPR sobre datos propios antes de desplegar el guardrail.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Variante Pro (Solstrel): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Variante Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Variante Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Space: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
