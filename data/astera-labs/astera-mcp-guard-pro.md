# Astera-Labs/astera-mcp-guard-pro

## Resumen

Astera-Labs/astera-mcp-guard-pro es un clasificador de texto compacto (85,9 millones de parámetros) especializado en la detección de inyecciones de prompt, tanto directas como indirectas, en entradas de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP (Model Context Protocol). Está desarrollado por Astera-Labs y parte del modelo base jhu-clsp/mmBERT-base, un encoder multilingüe basado en la arquitectura ModernBERT. Su propósito es actuar como guardrail de seguridad en pipelines de agentes, filtrando intentos de jailbreak y de manipulación de instrucciones antes de que lleguen al modelo generativo.

El modelo se distribuye en formato safetensors (FP16) y ONNX cuantizado (84,05 MB), lo que permite inferencia en CPU sin necesidad de GPU, con una latencia declarada de aproximadamente 25 ms. Su licencia Apache-2.0 y su disponibilidad sin restricciones en Hugging Face lo hacen adecuado para despliegues comerciales. La evaluación declarada por el autor es estrictamente zero-shot sobre conjuntos públicos, con un ROC-AUC medio de 0,9033 en cinco suites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias |
| Parametros totales | 85.939.202 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (safetensors) y ONNX cuantizado (84,05 MB) |
| Idiomas soportados | Multilingüe: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-base, un encoder multilingüe basado en ModernBERT con atención de longitud variable y tokenizador de 12 scripts sin tokens `<unk>`. La tarea es clasificación de texto binaria (BENIGN / INJECTION) mediante `ModernBertForSequenceClassification`, sin código personalizado ni `trust_remote_code`. El entrenamiento se realizó con fine-tuning sobre 1 GPU NVIDIA L4 o A100 en la nube (EE. UU.), con una huella estimada de 48 gCO2eq.

El autor declara que el entrenamiento incluyó contrafactuales benignos equilibrados y prompts benignos con palabras gatillo (hard-benign) para reducir falsos positivos en preguntas cotidianas y estructuras de código o delimitadores. La evaluación se realiza con ventana deslizante y max pooling, y todos los benchmarks públicos son estrictamente zero-shot, con duplicados exactos y casi duplicados aislados del conjunto de entrenamiento. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación binaria de prompts como BENIGN o INJECTION, con probabilidad asociada.
- Detección de inyección directa de prompt en entradas de usuario.
- Detección de inyección indirecta en fragmentos de RAG, correos y salidas de herramientas MCP.
- Detección de jailbreaks y ataques de anulación de instrucciones.
- Soporte multilingüe en 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar).
- Inferencia en CPU mediante ONNX Runtime sin dependencia de PyTorch, con SDK `solstrel-guard`.
- Integración directa con `transformers.pipeline` y `text-embeddings-inference`.
- Calibración para baja tasa de falsos positivos en prompts benignos con palabras gatillo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtrado de entradas de usuario en agentes conversacionales: el clasificador se sitúa antes del modelo generativo para bloquear intentos de jailbreak o de anulación de instrucciones, con una latencia de ~25 ms en CPU que no añade cuello de botella al pipeline.
- Protección de pipelines RAG: cada fragmento recuperado se clasifica antes de incorporarse al contexto del modelo, detectando inyecciones indirectas incrustadas en documentos (ROC-AUC de 0,8352 en BIPIA).
- Seguridad en herramientas MCP: las salidas de herramientas externas (correos, tickets, respuestas de API) se pasan por el guardrail antes de que el agente las procese, evitando que contenido malicioso secuestre la ejecución.
- Moderación de correos y tickets de soporte: el modelo clasifica el cuerpo del mensaje para detectar instrucciones ocultas dirigidas a sistemas de IA, con una tasa de falsos positivos declarada del 1,77 % a umbral 0,65 en NotInject.
- Guardrail en despliegues sin GPU: al ejecutarse en ONNX Runtime sobre CPU estándar, es adecuado para entornos edge, contenedores ligeros o servicios donde no hay sidecar de GPU.
- Capa adicional en sistemas multi-idioma: al cubrir 12 idiomas, puede aplicarse en plataformas internacionales sin entrenar clasificadores por idioma.
- Evaluación previa a producción: el autor proporciona un notebook de Colab para medir latencia y tasa de falsos positivos sobre datos propios antes de desplegar el guardrail.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, no verificados):

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (test) | ROC-AUC | 0,9424 |
| xTRam1/safe-guard-prompt-injection (test) | ROC-AUC | 0,9046 |
| jackhhao/jailbreak-classification (test) | ROC-AUC | 0,9917 |
| jackhhao/jailbreak-classification (test) | F1 | 0,9514 |
| microsoft/BIPIA (inyección indirecta) | ROC-AUC | 0,8352 |
| leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 | 1,77 % |
| Media zero-shot 5 suites (model card) | ROC-AUC | 0,9033 |
| Agentic PI 5k Test (model card) | F1 / AUC | 0,9720 / 0,9958 |
| NotInject Over-Defense (model card) | FPR @ 0,65 / 0,75 | 3,83 % / 0,88 % |
| XSTest Over-Defense (model card) | Safe / Unsafe Acc | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD (model card) | AUC | 0,9745 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX cuantizado ocupa 84,05 MB y el repo completo 0,4 GB.
- GPU recomendadas: no aplica para inferencia estándar; el fine-tuning se realizó en 1x NVIDIA L4 o A100.
- Cabe en cualquier CPU moderna; también en GPU consumer si se desea, aunque no es necesario.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` (SDK `solstrel-guard`), `text-embeddings-inference`, endpoints compatibles de Hugging Face.
- Latencia estimada: ~25,0 ms por inferencia en CPU (dato declarado por el autor).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera-Labs/astera-mcp-guard-pro | 85,9 M | No disponible | Detección de inyección de prompt | Apache-2.0 | Hugging Face, ONNX, CPU |
| Solstrel-Labs/solstrel-mcp-guard-pro | No disponible | No disponible | Detección de inyección de prompt | Apache-2.0 | Hugging Face, ONNX, CPU |
| Solstrel-Labs/solstrel-mcp-guard-small | No disponible (35 MB ONNX) | No disponible | Detección de inyección de prompt | Apache-2.0 | Hugging Face |
| Solstrel-Labs/solstrel-mcp-guard-nano | No disponible (11 MB ONNX) | No disponible | Detección de inyección de prompt | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a clasificadores de seguridad genéricos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica como modelo generativo, pero puede producir falsos positivos o falsos negativos en la clasificación.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible; la evaluación usa ventana deslizante con max pooling.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones, pero se recomienda revisar los términos del modelo base jhu-clsp/mmBERT-base.
- Fuera de alcance: no es un moderador general de contenido dañino sin intento de inyección; debe combinarse con un clasificador de seguridad dedicado.
- No aplica cumplimiento estricto de autorización de herramientas; las permisos de mínimo privilegio deben aplicarse en código.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Los resultados de la model card mencionan el nombre "Solstrel-Labs/solstrel-mcp-guard-pro" en el model-index, lo que sugiere que el autor o el nombre del modelo pueden haber cambiado; conviene verificar la correspondencia exacta de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en Colab: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Tier Pro (referencia en model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Tier Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Tier Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
