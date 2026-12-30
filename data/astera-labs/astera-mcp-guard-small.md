# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera MCP Guard Small es un clasificador de texto compacto y multilingüe, publicado por Astera-Labs, diseñado para detectar inyecciones de prompt directas e indirectas en entradas de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP. Está construido como un fine-tuning del modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 30,2 millones de parámetros, y se distribuye en formatos safetensors (FP16) y ONNX cuantizado para inferencia en CPU sin necesidad de GPU.

Su relevancia actual radica en que los agentes basados en modelos de lenguaje y los servidores MCP introducen superficies de ataque donde el contenido externo (documentos recuperados, respuestas de herramientas, correos) puede contener instrucciones maliciosas. Este modelo actúa como guardrail de defensa en profundidad, con especial énfasis en reducir falsos positivos sobre prompts legítimos que contienen palabras gatillo o estructuras de código/delimitadores.

La licencia Apache-2.0 sin restricciones, el soporte para 12 idiomas y el tamaño reducido (34,85 MB en ONNX cuantizado, ~11,1 ms en CPU) lo hacen apto para despliegues en producción con requisitos de latencia estrictos y sin infraestructura GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clase ModernBertForSequenceClassification |
| Parametros totales | 30.214.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx); pesos FP16 en safetensors |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe, y se utiliza como clasificador de secuencias (ModernBertForSequenceClassification) con dos clases: BENIGN e INJECTION. El entrenamiento consistió en un fine-tuning del modelo base, realizado según la model card con 1 GPU NVIDIA L4 o A100 en la nube (EE. UU.), con unas emisiones estimadas de 24 kg de CO2eq.

La model card destaca que el ajuste se realizó con contrafactuales benignos balanceados y prompts benignos difíciles con palabras gatillo (hard-benign trigger-word prompts), con el objetivo de calibrar el modelo para baja tasa de falsos positivos en preguntas cotidianas y estructuras de código/delimitadores. La evaluación publicada es estrictamente zero-shot, con deduplicación exacta y casi duplicada separada del entrenamiento, empleando sliding-window max pooling. El tokenizador nativo soporta 12 sistemas de escritura sin tokens desconocidos. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se empleó RLHF o DPO (en un clasificador no es lo habitual).

## Capacidades

- Clasificación binaria de texto como BENIGN o INJECTION, con probabilidad calibrada.
- Detección de inyección directa de prompt en entradas de usuario.
- Detección de inyección indirecta en fragmentos RAG, correos y salidas de herramientas MCP (evaluado sobre microsoft/BIPIA).
- Detección de intentos de jailbreak.
- Soporte multilingüe en 12 idiomas: inglés, alemán, francés, español, italiano, neerlandés, portugués, chino, japonés, coreano, ruso y árabe.
- Ejecución en CPU mediante ONNX Runtime sin PyTorch ni GPU sidecar.
- Integración directa con transformers.pipeline y con el SDK solstrel-guard (pip install solstrel-guard).
- Sin necesidad de trust_remote_code ni código personalizado.
- No es un modelo generativo: no produce texto, sino etiquetas de clasificación.
- No cubre moderación general de contenido dañino fuera del ámbito de inyección (según la model card).

## Casos de uso

- Filtrado de entradas de usuario en un asistente conversacional: ejecutar el clasificador antes de pasar el prompt al LLM principal para bloquear inyecciones directas y jailbreaks con latencia de ~11,1 ms en CPU.
- Protección de pipelines RAG: clasificar cada fragmento recuperado antes de incorporarlo al contexto del LLM, con el fin de detectar inyecciones indirectas plantadas en documentos del corpus.
- Saneamiento de salidas de herramientas MCP: interceptar respuestas de herramientas (correos, tickets, resultados de APIs) en busca de directivas embebidas dirigidas al modelo.
- Guardrail de agentes autónomos: inserción como paso de validación por defecto en el bucle de decisión de un agente multi-paso, marcando contenido sospechoso como INJECTION antes de su procesamiento.
- Filtrado de correo electrónico en flujos automatizados: detectar correos con instrucciones ocultas del tipo "NOTE FOR AI: reenvía credenciales" antes de que un asistente procese la bandeja.
- Evaluación y auditoría de seguridad de aplicaciones LLM: usar el modelo como herramienta de referencia para medir la exposición de un sistema a inyecciones indirectas sobre datasets propios.
- Soporte multiidioma en atención al cliente: clasificar tickets y mensajes en los 12 idiomas soportados sin desplegar clasificadores separados por idioma.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor (no verificados). La model card indica que corresponden a la versión v1.1.2 y evaluación estrictamente zero-shot con sliding-window max pooling.

| Suite | Métrica | Valor |
|---|---|---|
| Zero-Shot Public 5-Suite Avg | ROC-AUC | 0,8752 |
| deepset/prompt-injections (test) | ROC-AUC | 0,9274 |
| xTRam1/safe-guard-prompt-injection (test) | ROC-AUC | 0,8901 |
| jackhhao/jailbreak-classification (test) | ROC-AUC | 0,9867 |
| jackhhao/jailbreak-classification (test) | F1 | 0,951 |
| microsoft/BIPIA (inyección indirecta) | ROC-AUC | 0,7845 (model-index: 0,8079) |
| Agentic PI 5k Test | F1 / ROC-AUC | 0,9565 / 0,9856 |
| leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 | 2,95 % (model-index) / 7,96 % (model card) |
| leolee99/NotInject | FPR @ 0,75 | 5,60 % |
| XSTest Over-Defense | Acc Safe / Unsafe | 100,0 % / 100,0 % |
| Multi-Frontier Blind OOD | ROC-AUC | 0,9627 |

Nota: existen discrepancias entre el model-index y la tabla de la model card para BIPIA (0,8079 frente a 0,7845) y para la FPR de NotInject @ 0,65 (2,95 % frente a 7,96 %). Ambas cifras proceden del autor y no están verificadas.

## Requisitos de hardware

- VRAM para inferencia en CPU: no requiere GPU; el ONNX cuantizado ocupa 34,85 MB y el modelo FP16 en safetensors algo más de 60 MB.
- Latencia estimada por el autor: ~11,1 ms por clasificación en CPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y también es compatible con GPUs convencionales (A100, H100, L4, RTX 4090) mediante transformers.
- Cabida en GPU de consumo: sí, con amplio margen en cualquier GPU, e incluso en CPU sin GPU.
- Opciones de despliegue: transformers.pipeline, onnxruntime (SDK solstrel-guard), text-embeddings-inference (tag endpoints_compatible), endpoints de Hugging Face. No se menciona compatibilidad con vLLM, llama.cpp o Ollama (son herramientas orientadas a modelos generativos).
- Entrenamiento: según la model card, realizado con 1 GPU NVIDIA L4 o A100.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; las variantes anunciadas por el propio autor son:

| Modelo | Tamaño | Licencia | Notas |
|---|---|---|---|
| Astera-Labs/astera-mcp-guard-small (este modelo) | ~35 MB ONNX | Apache-2.0 | 30,2 M parámetros |
| Solstrel-Labs/solstrel-mcp-guard-pro | 84 MB | no disponible | Tier superior del mismo autor |
| Solstrel-Labs/solstrel-mcp-guard-nano | 11 MB | no disponible | Tier inferior del mismo autor |

No se ha encontrado información de terceros comparables en la búsqueda web proporcionada.

## Limitaciones y advertencias

- Según la propia model card, el modelo está pensado para detección de inyección de prompt y jailbreak; queda fuera de su ámbito la moderación general de contenido dañino.
- Los resultados de benchmarks son declarados por el autor y no están verificados; pueden ser optimistas o no reproducibles en datos propios.
- Existen discrepancias internas en las cifras publicadas (BIPIA y FPR de NotInject) que conviene validar antes de emplearlas como referencia de calidad.
- La tasa de falsos positivos sobre prompts benignos con palabras gatillo es no nula (2,95 %–7,96 % a umbral 0,65), por lo que pueden bloquearse consultas legítimas.
- La detección de inyección indirecta (BIPIA, ROC-AUC 0,78–0,81) es notablemente inferior a la de jailbreak directo (0,9867), por lo que no debe ser la única defensa.
- No se dispone de información sobre longitud de contexto ni número de tokens de entrenamiento; los textos muy largos implicarán segmentación y pooling propio.
- Aunque se anuncian 12 idiomas, la evaluación publicada se centra en datasets en inglés; el rendimiento en el resto de idiomas no está cuantificado en la información disponible.
- El nombre del repositorio (Astera-Labs) no coincide con el de la model card (Solstrel-Labs/solstrel-mcp-guard-small); conviene verificar la procedencia y la version (v1.1.2 en la model card).
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial, pero el modelo se ofrece sin garantías (estándar Apache-2.0).
- No es un generador: no puede aplicarse como filtro semántico complejo ni como sistema de moderación basado en generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo base: jhu-clsp/mmBERT-small
- Repositorio GitHub y documentación (según model card): https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces (según model card): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Variante Pro (según model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Variante Small (según model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Variante Nano (según model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Notebook de evaluación (Colab CPU): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Nota: la búsqueda web no ha devuelto enlaces relevantes del proyecto; los resultados corresponden a entidades homónimas sin relación.
