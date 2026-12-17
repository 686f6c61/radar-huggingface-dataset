# Astera-Labs/astera-mcp-guard-pro

## Resumen

Astera-Labs/astera-mcp-guard-pro es un clasificador de texto multilingue de 85,9 millones de parametros disenado para detectar inyeccion de prompt directa e indirecta en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se deriva del modelo base jhu-clsp/mmBERT-base, una arquitectura ModernBERT optimizada para contextos largos y despliegue eficiente.

El modelo resuelve un problema concreto de seguridad en agentes: los sistemas basados en LLM que consumen contenido externo (documentos, correos, respuestas de herramientas) son vulnerables a instrucciones maliciosas embebidas que intentan secuestrar el comportamiento del agente. Astera-mcp-guard-pro actua como guardrail de primera linea, clasificando cada entrada como BENIGN o INJECTION antes de que llegue al modelo principal.

Su relevancia actual radica en que ofrece inferencia en CPU con una latencia aproximada de 25 ms y un peso ONNX cuantizado de 84 MB, sin necesidad de GPU ni de codigo personalizado (`trust_remote_code` no requerido). Todo el modelo y el codigo de inferencia se publican bajo licencia Apache-2.0, lo que facilita su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 85.939.202 (aproximadamente 85,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); pesos FP16 en safetensors |
| Idiomas soportados | Multilingue: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado, tokenizer.json nativo |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT configurada como `ModernBertForSequenceClassification`, con una cabeza de clasificacion binaria sobre el encoder. El modelo base es jhu-clsp/mmBERT-base, un encoder multilingue derivado de la familia ModernBERT, que incorpora atencion con rotacion posicional (RoPE) y mecanismos de atencion local/global para manejar secuencias largas de forma eficiente. El repositorio ocupa 0,4 GB e incluye `config.json`, pesos FP16 en `model.safetensors`, un `tokenizer.json` nativo con 12 scripts y cobertura sin tokens desconocidos (`<unk>`), y una version ONNX cuantizada.

El entrenamiento se ha calibrado especificamente para reducir falsos positivos: segun la model card, se usaron contraejemplos benignos balanceados y prompts benignos dificiles con palabras gatillo, de modo que preguntas cotidianas y estructuras de codigo o delimitadores no disparen bloqueos innecesarios. La evaluacion publicada se realiza en modo estrictamente zero-shot, con exclusion de duplicados exactos y casi duplicados del conjunto de entrenamiento, usando max pooling por ventana deslizante. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto (BENIGN / INJECTION) para deteccion de inyeccion de prompt directa e indirecta.
- Deteccion de jailbreaks y de intentos de anulacion de instrucciones en prompts de usuario.
- Analisis de salidas de herramientas MCP, correos electronicos, tickets y pasajes de RAG en busca de directivas embebidas.
- Soporte multilingue en 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar).
- Inferencia en CPU mediante `onnxruntime` sin dependencia de PyTorch, con SDK propio (`pip install solstrel-guard`).
- Compatibilidad directa con `transformers.pipeline("text-classification")` y con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible`).
- Chunking por ventana deslizante con max pooling para documentos largos de RAG (incluido por defecto en el SDK).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en agentes MCP: antes de pasar la salida de una herramienta (lectura de correo, consulta a API externa, resultado de busqueda) al LLM orquestador, se clasifica con el guard y se bloquea o marca si se detecta una directiva embebida. Es adecuado por su latencia de ~25 ms en CPU y su licencia permisiva.
- Proteccion de pipelines RAG: cada fragmento recuperado de la base vectorial se evalua con chunking por ventana deslizante para detectar inyecciones indirectas en documentos indexados, evitando que contenido envenenado manipule la respuesta final.
- Moderacion de prompts en aplicaciones de atencion al cliente: el clasificador se situa delante del modelo conversacional para detectar intentos de jailbreak o de extraccion de instrucciones del sistema en conversaciones multi-turno.
- Seguridad en agentes de correo y calendario: analisis de cuerpos de correo y descripciones de eventos antes de que el agente ejecute acciones (reenvio, creacion de eventos, respuesta automatica), reduciendo el riesgo de exfiltracion de credenciales.
- Guardrail en pipelines de CI/CD para evaluacion de prompts: integrado como paso de validacion que bloquea despliegues de plantillas de prompt que contengan patrones de inyeccion conocidos.
- Screening de contenido en plataformas de formularios o tickets: clasificacion de entradas de usuario antes de almacenarlas o pasarlas a un LLM de resumen, con umbral configurable para equilibrar falsos positivos y falsos negativos.
- Defensa en profundidad en gateways de API de LLM: despliegue como microservicio ONNX en CPU junto a un clasificador de contenido danino dedicado, cubriendo la capa de inyeccion que este ultimo no detecta.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion zero-shot, max pooling por ventana deslizante):

| Suite | Metrica | Resultado |
|---|---|---|
| Media zero-shot en 5 suites publicas | ROC-AUC | 0,9033 |
| BIPIA (inyeccion indirecta) | ROC-AUC | 0,8329 |
| jackhhao Jailbreak Test | F1 / AUC | 0,9514 / 0,9919 |
| Agentic PI 5k Test | F1 / AUC | 0,9720 / 0,9958 |
| NotInject (sobre-defensa) | FPR @ 0,65 / 0,75 | 3,83 % / 0,88 % |
| XSTest (sobre-defensa) | Precision benigno / malicioso | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD | AUC | 0,9745 |

No se han publicado resultados de benchmarks comparativos frente a otros guardrails en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX cuantizado ocupa 84 MB y los pesos FP16 en safetensors aproximadamente 170 MB.
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090) si se desea, pero el diseno apunta a CPU.
- Cabe en cualquier CPU moderna; la model card reporta ~25 ms por inferencia en CPU estandar.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` via SDK `solstrel-guard`, Text Embeddings Inference (TEI), y endpoints compatibles con la infraestructura de Hugging Face.
- Throughput y latencia detallados por hardware: no disponibles mas alla del dato de ~25 ms en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera-Labs/astera-mcp-guard-pro | 85,9 M | No disponible | Clasificador de inyeccion de prompt (ModernBERT) | Apache-2.0 | Hugging Face, ungated |
| Solstrel-Labs/solstrel-mcp-guard-small | No disponible (repo 35 MB) | No disponible | Misma familia, tier inferior | Apache-2.0 | Hugging Face |
| Solstrel-Labs/solstrel-mcp-guard-nano | No disponible (repo 11 MB) | No disponible | Misma familia, tier minimo | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los tiers Small y Nano en la informacion proporcionada, por lo que la comparativa de rendimiento entre ellos no esta disponible.

## Limitaciones y advertencias

- Alcance limitado: no es un moderador de contenido danino general; solo detecta intentos de inyeccion o anulacion de instrucciones. Debe combinarse con un clasificador de seguridad dedicado.
- No impone autorizacion de herramientas: el control de permisos de minimo privilegio debe aplicarse en codigo, no delegarse en este clasificador.
- Documentos largos: para pasajes de miles de tokens es necesario usar chunking por ventana deslizante; sin el, la deteccion puede degradarse.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario; la model card recomienda evaluar latencia y FPR sobre datos propios antes de desplegar en produccion.
- Sesgos no documentados en la informacion disponible; el entrenamiento con contraejemplos benignos reduce el sesgo de sobre-defensa pero no lo elimina.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones conocidas adicionales.
- El modelo se publica bajo el identificador Astera-Labs/astera-mcp-guard-pro, mientras que la model card hace referencia a Solstrel-Labs/solstrel-mcp-guard-pro y a un SDK `solstrel-guard`; conviene verificar la correspondencia entre ambos identificadores antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Tier Pro (referenciado en la model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Tier Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Tier Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentacion: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de evaluacion en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
