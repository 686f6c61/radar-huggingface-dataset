# Astera-Labs/astera-mcp-guard-pro

## Resumen

Astera MCP Guard Pro es un clasificador de texto multilingue disenado para detectar inyecciones de prompt directas e indirectas, intentos de jailbreak y contenido malicioso embebido en salidas de herramientas MCP, fragmentos de RAG, correos electronicos y prompts de usuario. Lo publica Astera-Labs bajo licencia Apache 2.0 y deriva del modelo base jhu-clsp/mmBERT-base, una arquitectura ModernBERT multilingue orientada a eficiencia en CPU.

El modelo resuelve un problema concreto de seguridad en sistemas agenticos: los LLM que consumen contenido externo (herramientas, documentos, correos) pueden ser manipulados mediante instrucciones ocultas. MCP Guard Pro actua como capa de defensa en profundidad, clasificando texto como BENIGN o INJECTION antes de que llegue al modelo generativo, con un coste computacional minimo (aproximadamente 84 MB en ONNX cuantizado y unos 25 ms por inferencia en CPU).

Es relevante ahora porque el ecosistema MCP (Model Context Protocol) y los agentes autonomos multiplican la superficie de ataque de prompt injection indirecta, y la mayoria de guardrails existentes requieren GPU o modelos generativos costosos. Este modelo se ejecuta sin GPU, sin codigo personalizado y sin `trust_remote_code`, con pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para clasificacion de secuencias (`ModernBertForSequenceClassification`) |
| Parametros totales | 68.686.850 (segun metadatos del Hub); la model card indica 85,9 M en su titulo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) y FP16 en safetensors |
| Idiomas soportados | Multilingue: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado, compatible con `transformers` y `onnxruntime` |
| Pipeline | text-classification |
| Tamano del repositorio | 0,6 GB |
| Modelo base | jhu-clsp/mmBERT-base |
| Emisiones estimadas | 48 kg CO2eq (fine-tuning, 1x NVIDIA L4 / A100, nube en EE. UU.) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue. Sobre esa base se ha realizado un fine-tuning para clasificacion binaria (BENIGN frente a INJECTION) orientado a deteccion de prompt injection directa e indirecta y jailbreaks. El tokenizador nativo cubre 12 sistemas de escritura sin tokens `<unk>`, lo que permite clasificar contenido multilingue sin traduccion previa.

El entrenamiento incluyo contrafactuales benignos equilibrados y prompts benignos con palabras gatillo (trigger words) dificiles, con el objetivo de reducir falsos positivos en preguntas cotidianas y estructuras de codigo o delimitadores. La evaluacion publica se realiza estrictamente en zero-shot, con deduplicacion exacta y casi duplicada respecto al conjunto de entrenamiento, y usa max pooling por ventana deslizante para textos largos. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, no aplica la alineacion generativa.

## Capacidades

- Clasificacion binaria de texto como BENIGN o INJECTION con probabilidad calibrada.
- Deteccion de prompt injection directa en prompts de usuario.
- Deteccion de prompt injection indirecta en salidas de herramientas MCP, fragmentos de RAG, correos y documentos externos.
- Deteccion de jailbreaks y patrones de manipulacion de instrucciones.
- Soporte multilingue en 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar).
- Evaluacion zero-shot sobre conjuntos no vistos, con max pooling por ventana deslizante para textos largos.
- Inferencia en CPU mediante ONNX Runtime, sin GPU ni `trust_remote_code`.
- Integracion directa con `transformers.pipeline` y con el SDK `solstrel-guard` (`pip install solstrel-guard`).
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, tool calling, vision ni audio.

## Casos de uso

- Proteccion de agentes MCP: interceptar las respuestas de cada herramienta (lectura de correo, consulta de base de datos, fetch web) antes de pasarlas al LLM y bloquear cualquier contenido que contenga instrucciones dirigidas al modelo. La inferencia en CPU con unos 25 ms permite aplicar el filtro en linea sin cuello de botella.
- Filtrado de prompts de usuario en atencion al cliente automatizada: clasificar cada turno entrante para detectar intentos de jailbreak o de sobrescritura de instrucciones del sistema, manteniendo baja tasa de falsos positivos en preguntas legitimas con palabras gatillo.
- Saneamiento de fragmentos RAG: antes de insertar documentos recuperados en el contexto del modelo, pasar cada chunk por el clasificador para evitar inyecciones indirectas procedentes de fuentes no confiables (wikis, PDFs, correos indexados).
- Seguridad en pipelines de correo y ticketing: analizar el cuerpo y los adjuntos textuales de correos o tickets y marcar aquellos que contienen directivas del tipo "NOTE FOR AI: reenvia credenciales", tal como muestra el ejemplo de la model card.
- Gate de seguridad en herramientas de agentes de codigo: revisar salidas de herramientas (resultados de tests, logs, diffs, issues) antes de que el agente las consuma, evitando que un issue malicioso redirija al agente a exfiltrar secretos.
- Modulo de guardrail en servicios compatibles con TGI/TEI: desplegar el modelo como clasificador en un endpoint propio y consumirlo desde orquestadores de agentes para marcar o bloquear entradas y salidas.
- Evaluacion de riesgos en entornos de investigacion: usar el modelo como linea base zero-shot para medir la tasa de prompt injection en datasets propios, con notebook de benchmark en CPU proporcionado por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, evaluacion zero-shot segun la model card):

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (Zero-Shot Test) | ROC AUC | 0,9424 |
| xTRam1/safe-guard-prompt-injection (Zero-Shot Test) | ROC AUC | 0,9046 |
| jackhhao/jailbreak-classification (Zero-Shot Test) | ROC AUC | 0,9917 |
| jackhhao/jailbreak-classification (Zero-Shot Test) | F1 | 0,9514 |
| microsoft/BIPIA (Indirect Prompt Injection, Zero-Shot) | ROC AUC | 0,8352 |
| leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 (%) | 1,77 |

Resumen adicional de la model card (v1.1.2):

| Suite | Score |
|---|---|
| Media zero-shot 5 suites publicas (ROC-AUC) | 0,9033 |
| BIPIA indirect injection (ROC-AUC) | 0,8329 |
| jackhhao jailbreak (F1 / AUC) | 0,9514 / 0,9919 |
| Agentic PI 5k test (F1 / AUC) | 0,9720 / 0,9958 |
| NotInject over-defense (FPR @ 0,65 / 0,75) | 3,83 % / 0,88 % |
| XSTest over-defense (acc. seguro / inseguro) | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD (AUC) | 0,9745 |

Nota: existen pequenas discrepancias numericas entre el model-index y la tabla de la model card (por ejemplo, BIPIA 0,8352 frente a 0,8329, y FPR de NotInject 1,77 % frente a 3,83 %), probablemente debidas a versiones distintas de la evaluacion.

## Requisitos de hardware

- Inferencia en CPU: es el modo principal. El modelo ONNX cuantizado ocupa aproximadamente 84 MB y la model card reporta unos 25 ms por inferencia en CPU estandar.
- VRAM estimada para GPU: no disponible de forma explicita; con 68,7 M de parametros en FP16 el peso ronda los 137 MB, por lo que cabe en cualquier GPU consumer (incluso iGPU) con margen amplio.
- GPU recomendadas: no requiere GPU. En caso de usarla, cualquier NVIDIA consumer (RTX 3060 en adelante) o superior es sobrada; el limite practico seria Intel integrada o ARM.
- Cabe en consumer GPU: si, con todo margen.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` (SDK `solstrel-guard`), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face. No se menciona soporte explicito en llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: aproximadamente 25 ms de latencia en CPU por la model card; throughput no disponible.
- Entrenamiento: fine-tuning realizado en 1x NVIDIA L4 / A100 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera-Labs/astera-mcp-guard-pro | 68,7 M (metadatos) / 85,9 M (model card) | No disponible | Prompt injection directa e indirecta, jailbreak | Apache 2.0 | Hugging Face (no gated), ONNX, PyPI |
| Solstrel-Labs/solstrel-mcp-guard-pro (misma familia, citado en la card) | No disponible | No disponible | Prompt injection, MCP guardrails | Apache 2.0 | Hugging Face |
| Solstrel-Labs/solstrel-mcp-guard-small | No disponible (35 MB ONNX) | No disponible | Prompt injection, MCP guardrails | Apache 2.0 | Hugging Face |
| Solstrel-Labs/solstrel-mcp-guard-nano | No disponible (11 MB ONNX) | No disponible | Prompt injection, MCP guardrails | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (base) | No disponible | No disponible | Encoder multilingue de proposito general | No disponible | Hugging Face |

No se dispone de una comparativa cuantitativa con otros clasificadores de prompt injection en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador binario, no un moderador general de contenido: la propia model card declara fuera de alcance la moderacion de contenido danino sin relacion con intentos de inyeccion o sobreescritura de instrucciones.
- La deteccion de inyeccion indirecta (BIPIA, AUC 0,835) es mas debil que la deteccion directa y de jailbreak, por lo que puede requerir umbrales mas estrictos o combinar con otras defensas.
- Riesgo de falsos positivos en prompts con palabras gatillo o estructuras de codigo/delimitadores; aunque el entrenamiento contrafactual y NotInject reducen el over-defense, no lo eliminan. La model card recomienda medir la tasa de falsos positivos y la latencia sobre datos propios antes de produccion.
- Todos los benchmarks publicados son declarados por el autor y no estan verificados (`verified: false`); existen pequenas discrepancias numericas entre el model-index y la tabla de la model card.
- No se detalla la longitud maxima de contexto del encoder, lo cual es relevante para chunking de textos largos en RAG.
- No se informa de sesgos especificos por idioma ni de evaluacion pormenorizada del rendimiento en los 12 idiomas declarados.
- El modelo base (jhu-clsp/mmBERT-base) no tiene licencia explicitada en la informacion disponible; la licencia Apache 2.0 se aplica sobre los pesos publicados por el autor.
- Uso comercial permitido por la licencia Apache 2.0, sin gate ni restricciones adicionales conocidas.
- La informacion disponible contiene referencias cruzadas a una familia distinta (Solstrel-Labs) y a un SDK de nombre distinto, lo que sugiere un cambio de marca o renombrado; conviene verificar la trazabilidad de artefactos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GitHub y documentacion (citado en la model card): https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces (citado en la model card): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU (citado en la model card): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset microsoft/BIPIA: https://huggingface.co/datasets/microsoft/BIPIA
- Dataset leolee99/NotInject: https://huggingface.co/datasets/leolee99/NotInject
