# fesfes1/MiniCPM5-1B-heretic-som

## Resumen

MiniCPM5-1B-heretic-som es una variante "decensored" (abliterada) del modelo MiniCPM5-1B de OpenBMB, publicada por el usuario fesfes1 en Hugging Face. El modelo base es un transformer denso de 1.080.632.832 parámetros (679.552.512 sin embeddings) con arquitectura `LlamaForCausalLM`, 24 capas y atención GQA (16 cabezas de consulta, 2 de clave-valor), diseñado para despliegue local en dispositivos y entornos con recursos limitados. La variante heretic aplica una modificación de pesos mediante la herramienta Heretic v1.2.0 para reducir los rechazos del modelo ante peticiones que el modelo original declinaba.

La relevancia de esta ficha radica en que combina dos características poco habituales en modelos de 1B: por un lado, una ventana de contexto nativa de 131.072 tokens y soporte de tool calling, orientados a agentes locales y flujos de razonamiento; por otro, la eliminación parcial de los mecanismos de rechazo del modelo original (de 96/100 rechazos a 5/100 según la model card del autor), lo que plantea consideraciones específicas de seguridad y cumplimiento para uso en producción.

El modelo está liberado bajo licencia Apache 2.0, soporta inglés y chino, y su checkpoint se distribuye en formato safetensors compatible con transformers y text-generation-inference. La model card reporta una divergencia KL de 0,0001 respecto al modelo original, lo que sugiere que la abliteración preserva en gran medida la distribución de salida del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `LlamaForCausalLM` (causal language model) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene pesos safetensors en BF16; el modelo base dispone de variantes GGUF y MLX) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 24 |
| Cabezas de atencion | GQA: 16 para Q, 2 para KV |
| Parametros sin embeddings | 679.552.512 |
| Tamano del repositorio | 2,2 GB |
| Modelo base | openbmb/MiniCPM5-1B |
| Metodo de modificacion | Abliteration con Heretic v1.2.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM5-1B original: un transformer causal denso de tipo Llama con 24 capas, atención por grupos de consulta (GQA) con 16 cabezas de consulta y 2 de clave-valor, y 1.080.632.832 parámetros totales (679.552.512 excluyendo embeddings). La ventana de contexto nativa es de 131.072 tokens. Según la model card del modelo base, el entrenamiento sigue la receta de UltraData Tiered Data Management en tres fases: entrenamiento base (con fases de estabilidad y decaimiento), mid-training para reforzar capacidades objetivo y adaptación a la distribución de datos, y post-entrenamiento con RL y OPD. Los datasets citados en las etiquetas del Hub son openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605.

La modificación específica de esta variante consiste en una abliteración aplicada con Heretic v1.2.0 sobre los módulos `attn.o_proj` y `mlp.down_proj`. Los parámetros publicados en la model card incluyen `direction_index` = 14.35, `attn.o_proj.max_weight` = 0.97 en posición 18.94 y `min_weight` = 0.89 con distancia 13.44, y `mlp.down_proj.max_weight` = 1.28 en posición 14.36 y `min_weight` = 1.20 con distancia 12.32. El resultado declarado es una reducción de rechazos de 96/100 a 5/100 con una divergencia KL de 0,0001 frente al modelo original. La model card del modelo base menciona además un modo de razonamiento híbrido con etiquetas think activable mediante `enable_thinking`, aunque no se detalla si esta variante conserva intacta esa funcionalidad.

## Capacidades

- Generación de texto en inglés y chino con ventana de contexto nativa de 131.072 tokens.
- Razonamiento híbrido: el modelo base soporta modo "Think" y "No Think" mediante etiquetas think y el parámetro `enable_thinking`; la misma checkpoint sirve como asistente rápido o como razonador deliberado.
- Tool calling y function calling, orientado a flujos de agentes y uso de herramientas.
- Generación de código y asistencia de programación, destacada por el autor del modelo base como uno de los puntos fuertes de la clase 1B.
- Razonamiento multi-paso y tareas de razonamiento difícil, según la comparativa publicada por OpenBMB.
- Comportamiento "decensored": la abliteración reduce los rechazos del modelo ante peticiones que el original declinaba (5/100 frente a 96/100).
- Despliegue en dispositivos: el modelo está etiquetado como on-device y edge-ai, con un tamaño de repositorio de 2,2 GB en BF16.
- Compatibilidad con text-generation-inference y endpoints compatibles según las etiquetas del Hub.

## Casos de uso

- Asistente local en dispositivo: el modelo cabe en memoria de un portátil o equipo de sobremesa con GPU de gama media gracias a sus 1,08B parámetros y puede ejecutarse con cuantización en BF16 (2,2 GB) o en formatos de menor precisión derivados del modelo base (GGUF/MLX), ofreciendo un asistente conversacional sin dependencia de la nube.
- Agente de uso de herramientas en local: el soporte de tool calling y la ventana de 131.072 tokens permiten mantener el historial de llamadas a herramientas y resultados en contexto, útil para automatizar tareas sobre APIs locales o sistemas internos.
- Generación de código en pipelines de desarrollo: el modelo base se posiciona con ventaja en generación de código dentro de su clase; puede integrarse en editores o scripts de CI para sugerencias, generación de tests o explicación de fragmentos, con la salvedad de que un modelo de 1B requiere revisión humana en código crítico.
- Razonamiento con contexto largo: análisis de documentos extensos (informes, logs, expedientes) de hasta 131.072 tokens en una sola pasada, con modo Think para tareas que requieren deliberación y modo No Think para consultas rápidas.
- Procesamiento de conversaciones multilingües inglés-chino: atención al cliente o clasificación de tickets en entornos bilingües en y zh, aprovechando el soporte nativo de ambos idiomas.
- Experimentación en investigación sobre abliteración y alineación: la variante heretic permite estudiar el efecto de la modificación de pesos sobre el comportamiento de rechazo y la fidelidad al modelo original (KL de 0,0001), útil para trabajos sobre seguridad y control de modelos.
- Prototipado de asistentes sin filtros editoriales: en entornos controlados de investigación creativa o generación de ficción, la reducción de rechazos permite explorar respuestas que el modelo original bloquearía, siempre con las advertencias de seguridad descritas más abajo.

## Benchmarks y rendimiento

La model card de esta variante solo publica métricas de la abliteración frente al modelo original:

| Metrica | Este modelo | Modelo original (openbmb/MiniCPM5-1B) |
|---|---|---|
| Divergencia KL | 0,0001 | 0 (por definición) |
| Rechazos | 5/100 | 96/100 |

La model card del modelo base menciona comparativas con LFM2.5-1.2B-Thinking, Qwen3-0.6B/think y Qwen3.5-0.8B/think, y afirma alcanzar SOTA open source en la clase 1B, con ventaja en tool use, generación de código y razonamiento difícil. Sin embargo, los valores numéricos de esos benchmarks no aparecen en la información proporcionada (solo figuras enlazadas), por lo que no se reproducen cifras concretas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,2 GB para los pesos más overhead de activaciones y KV cache; el repositorio ocupa 2,2 GB.
- VRAM estimada con cuantización de 4 bits (derivada del modelo base, no incluida en este repo): del orden de 0,6–0,8 GB para pesos, más KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM ejecuta el modelo en BF16 con holgura; en consumer GPU caben RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090 y similares. En GPU de datacenter, A100, H100 y L40S son sobredimensionadas para inferencia básica, pero permiten alto throughput por batching.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna con 6–8 GB o más; también en Apple Silicon mediante MLX (variante del modelo base).
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el Hub), y, para las variantes GGUF/MLX del modelo base, llama.cpp, Ollama y LM Studio. La model card del modelo base enlaza recursos de despliegue y fine-tuning en el repositorio de GitHub de OpenBMB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-1B-heretic-som (este) | 1,08B | 131.072 | Apache 2.0 | Variante abliterada del MiniCPM5-1B; 5/100 rechazos |
| openbmb/MiniCPM5-1B | 1,08B | 131.072 | Apache 2.0 | Modelo original; 96/100 rechazos; variantes BF16, GGUF y MLX |
| Qwen3-0.6B/think | 0,6B | No disponible | No disponible | Baseline citado por OpenBMB en su comparativa |
| Qwen3.5-0.8B/think | 0,8B | No disponible | No disponible | Baseline citado por OpenBMB en su comparativa |
| LFM2.5-1.2B-Thinking | 1,2B | No disponible | No disponible | Baseline citado por OpenBMB en su comparativa |

La comparativa de rendimiento entre estos modelos se presenta en la model card del modelo base como figuras; los valores numéricos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina parcialmente los mecanismos de rechazo del modelo original (de 96/100 a 5/100 rechazos), lo que implica que el modelo puede generar contenido que el original bloquearía. Esto supone un riesgo de seguridad y de cumplimiento normativo en aplicaciones de cara al público.
- Riesgo de alucinación inherente a un modelo de 1B parámetros: la capacidad de razonamiento y de verificación factual es limitada en comparación con modelos de mayor tamaño; no debe usarse como fuente única de verdad en dominios sensibles.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el uso comercial de una variante abliterada puede entrar en conflicto con políticas de contenido de plataformas, legislación sectorial o términos de servicio de proveedores; se recomienda evaluación legal y de seguridad antes de desplegarla.
- La model card no documenta evaluación de sesgos ni de seguridad tras la abliteración; la divergencia KL de 0,0001 sugiere fidelidad global, pero no garantiza ausencia de cambios de comportamiento en casos límite.
- No se proporcionan datos de benchmarks numéricos para esta variante más allá de las métricas de abliteración; el rendimiento en tareas concretas debe validarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación y actualización del repositorio es 2026-12-15; la información de la model card debe contrastarse con el estado actual del modelo base.
- El modelo está etiquetado como on-device y edge-ai, pero no se publican mediciones de latencia ni throughput en hardware concreto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fesfes1/MiniCPM5-1B-heretic-som
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Variante SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Variante Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Variante GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Variante MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- ModelScope del modelo base: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- UltraData Tiered Data Management (arXiv 2602.09003): https://arxiv.org/pdf/2602.09003
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/blob/main/README-cn.md
