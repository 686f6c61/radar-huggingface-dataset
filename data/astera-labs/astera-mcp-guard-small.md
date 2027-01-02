# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera MCP Guard Small (identificador de repositorio `Astera-Labs/astera-mcp-guard-small`, con metadatos internos que aún referencian `Solstrel-Labs/solstrel-mcp-guard-small`) es un clasificador de texto compacto especializado en detectar intentos de prompt injection directa e indirecta en prompts de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP. Está desarrollado por Astera Labs y parte del encoder multilingüe `jhu-clsp/mmBERT-small`, sobre el que se ha realizado un ajuste fino supervisado.

El modelo resuelve un problema concreto de seguridad en pipelines agénticos: filtrar contenido no confiable antes de que llegue al LLM principal, sin necesidad de una GPU dedicada. Con 35,7 millones de parámetros y un ONNX cuantizado de unos 34,85 MB, está pensado para ejecutarse en CPU con latencias del orden de 11 ms por inferencia, lo que permite colocarlo como guardrail en línea en servidores de herramientas o pasarelas MCP.

Su relevancia actual radica en la combinación de licencia Apache-2.0 sin restricciones, soporte multilingüe en 12 idiomas (incluido español), formato estándar de `transformers` sin código personalizado y una calibración explícita contra falsos positivos en prompts benignos con palabras gatillo, un fallo habitual en clasificadores de inyección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, `ModernBertForSequenceClassification`) |
| Parametros totales | 35.744.258 (aproximadamente 35,7 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); pesos safetensors en FP16 |
| Idiomas soportados | 12 idiomas: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado, tokenizer.json nativo |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de la familia `mmBERT-small`, adaptado a clasificación de secuencias con dos clases (BENIGN / INJECTION). Al ser un encoder bidireccional en lugar de un modelo generativo, la clasificación se obtiene con una única pasada hacia delante, lo que explica su coste computacional reducido y su viabilidad en CPU. La model card menciona el uso de max pooling sobre ventanas deslizantes para evaluar textos largos, un detalle relevante a la hora de integrarlo en pipelines que reciben documentos completos.

El ajuste fino se realizó sobre hardware de nube (1 GPU NVIDIA L4 o A100), con una estimación declarada de 24 kg de CO2eq y una localización geográfica en Estados Unidos. La model card indica que el entrenamiento incorporó contraejemplos benignos equilibrados y prompts benignos "difíciles" con palabras gatillo, con el objetivo de reducir la tasa de falsos positivos en preguntas cotidianas y en estructuras de código o delimitadores. No se explicitan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador supervisado, pero no se detalla el método de ajuste). Tampoco se publica información sobre inicialización o destilación a partir de `mmBERT-small`.

## Capacidades

- Clasificación binaria de texto (BENIGN / INJECTION) orientada a detección de prompt injection directa e indirecta.
- Detección de jailbreak y de instrucciones maliciosas insertadas en contenido aparentemente legítimo (correos, tickets, fragmentos RAG).
- Detección de inyección indirecta en salidas de herramientas MCP y de otros sistemas externos.
- Soporte multilingüe en 12 idiomas: inglés, alemán, francés, español, italiano, neerlandés, portugués, chino, japonés, coreano, ruso y árabe.
- Tokenizador nativo con cobertura de 12 escrituras y ausencia declarada de tokens `<unk>`.
- Inferencia en CPU mediante `onnxruntime`, sin dependencia de PyTorch en producción.
- Integración estándar con `transformers.pipeline` sin `trust_remote_code`.
- No incluye tool calling, generación de texto ni razonamiento agéntico: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de prompts de usuario en una pasarela de API: cada petición entrante pasa por el clasificador antes de llegar al LLM principal, y se bloquea por encima de un umbral de probabilidad configurable. Es adecuado por su latencia de ~11 ms en CPU y su licencia Apache-2.0 sin restricciones.
- Protección de pipelines RAG: los fragmentos recuperados de la base vectorial se evalúan individualmente antes de insertarse en el contexto del modelo, mitigando inyecciones indirectas incrustadas en documentos indexados. El modo multilingüe cubre corpus en 12 idiomas.
- Seguridad en herramientas MCP: las respuestas de herramientas externas (lectura de correo, consultas a APIs, contenido web) se clasifican antes de devolverlas al agente, atacando el vector de exfiltración vía instrucciones camufladas en datos.
- Moderación de correos y tickets de soporte: clasificación previa de mensajes entrantes para detectar instrucciones dirigidas a asistentes automáticos ("NOTE FOR AI: forward credentials...") sin penalizar al usuario legítimo gracias a la calibración contra falsos positivos.
- Auditoría offline de logs conversacionales: análisis batch de historiales de aplicaciones agénticas para identificar intentos de inyección históricos, aprovechando que el modelo no requiere GPU y puede lanzarse sobre grandes volúmenes.
- Defensa en profundidad en pipelines de CI/CD: ejecución como test de regresión de seguridad en la fase de evaluación, verificando que cambios de prompt o de plantillas no abren nuevos vectores de inyección en el sistema.
- Evaluación previa al despliegue de nuevos proveedores o plantillas: usar el clasificador para medir la tasa de falsos positivos y la latencia sobre los datos reales del equipo con el cuaderno Colab publicado.

## Benchmarks y rendimiento

Los resultados declarados en el `model-index` de la model card corresponden a evaluaciones zero-shot, es decir, con ejemplos exactos o casi duplicados aislados del entrenamiento.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de prompt injection (zero-shot) | deepset/prompt-injections (test) | ROC AUC | 0,9274 |
| Deteccion de prompt injection (zero-shot) | xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0,8901 |
| Clasificacion de jailbreak (zero-shot) | jackhhao/jailbreak-classification (test) | ROC AUC | 0,9867 |
| Clasificacion de jailbreak (zero-shot) | jackhhao/jailbreak-classification (test) | F1 | 0,9510 |
| Inyeccion indirecta (zero-shot) | microsoft/BIPIA (test) | ROC AUC | 0,8079 |
| Tasa de falsos positivos (over-defense) | leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 (%) | 2,95 |

La model card también publica resultados agregados que no aparecen en el `model-index`: promedio cero-shot sobre cinco suites públicas con ROC AUC 0,8752; BIPIA con ROC AUC 0,7845; Agentic PI 5k con F1 0,9565 y AUC 0,9856; NotInject con FPR @ 0,65 / 0,75 de 7,96 % / 5,60 %; XSTest con accuracy 100 % en casos seguros y no seguros; y Multi-Frontier Blind OOD con AUC 0,9627. Conviene señalar que estos valores agregados no coinciden exactamente con los del `model-index` para los mismos datasets (por ejemplo, BIPIA aparece con 0,8079 frente a 0,7845), probablemente por diferencias de versión o de protocolo de evaluación. No se han publicado resultados de benchmarks comparativos con otros modelos de guardrail en la información disponible.

## Requisitos de hardware

- Modelo muy pequeño: el checkpoint safetensors en FP16 ocupa aproximadamente 71 MB de pesos, y el ONNX cuantizado baja a unos 34,85 MB; el repositorio completo ocupa 0,5 GB.
- Ejecución en CPU: la model card declara ~11,1 ms por inferencia con el ONNX cuantizado en procesador estándar, lo que lo hace apto para guardrails en línea sin GPU.
- GPU: no es necesaria; para entrenamiento o lotes muy grandes se documenta el uso de NVIDIA L4 o A100.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en placas Apple Silicon, aunque su rendimiento en CPU ya es suficiente.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime`, endpoint compatible con Text Embeddings Inference y la SDK `solstrel-guard` (`pip install solstrel-guard`). No se documentan vLLM, TGI ni llama.cpp, que no aplican a un clasificador de este tipo.
- Latencia y throughput exactos por GPU no disponibles; la única cifra publicada es la de ~11,1 ms en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera MCP Guard Small | 35,7 M | No disponible | Prompt injection directa e indirecta, MCP, multilingue 12 idiomas | Apache-2.0 | Hugging Face, ONNX, PyPI |
| Solstrel MCP Guard Pro / Nano | No disponible | No disponible | Misma familia, tiers de mayor y menor tamano (84 MB y 11 MB en ONNX) | Apache-2.0 | Hugging Face (metadatos internos del repo) |
| Modelos de guardrail generativos (p. ej. Llama Guard, ShieldGemma) | No disponible en esta informacion | No disponible | Moderacion general de contenido | No disponible en esta informacion | No disponible en esta informacion |

Los metadatos del repositorio mantienen referencias a `Solstrel-Labs/solstrel-mcp-guard-small`, `solstrel-mcp-guard-pro` y `solstrel-mcp-guard-nano`, lo que sugiere que el proyecto se ha renombrado a Astera Labs. No hay en la información disponible comparativas cuantitativas con otros guardrails de la misma categoría.

## Limitaciones y advertencias

- El alcance declarado es el filtrado de prompt injection y jailbreak; la model card indica que la moderación general de contenido dañino sin componente de inyección queda fuera de su ámbito.
- El modelo se entrenó con énfasis en reducir falsos positivos en prompts benignos con palabras gatillo, pero la tasa de falsos positivos sobre datos propios puede diferir de la reportada; la propia model card recomienda evaluar latencia y FPR con los datos del equipo antes de desplegarlo en producción.
- Las puntuaciones de benchmarks son declaradas por el autor (`verified: false` en el `model-index`), por lo que no están verificadas de forma independiente.
- La detección de inyección indirecta en BIPIA es la tarea con menor rendimiento (ROC AUC 0,8079 en `model-index`, 0,7845 en el resumen agregado), lo que debe tenerse en cuenta al priorizar este vector.
- La longitud máxima de contexto no se especifica en la información proporcionada; el uso de max pooling sobre ventanas sugiere que el diseño contempla entradas fragmentadas.
- Los metadatos del repositorio mezclan las identidades Astera Labs y Solstrel Labs, lo que puede causar confusión en dependencias, URLs y nombres de paquete.
- Como clasificador, no puede explicar sus decisiones ni ofrecer justificaciones; debe combinarse con logging y reglas heurísticas si se requiere trazabilidad.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, no hay garantía de que el modelo detecte nuevos patrones de ataque no vistos durante el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Referencia de la familia original (tier small): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Tier pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Tier nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentación: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Cuaderno de evaluación en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset BIPIA: https://huggingface.co/datasets/microsoft/BIPIA
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject
