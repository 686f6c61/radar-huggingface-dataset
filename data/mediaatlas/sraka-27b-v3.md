# MediaAtlas/sraka-27b-v3

## Resumen

Sraka 27B v3 es un modelo de lenguaje de 27.000 millones de parámetros desarrollado por MediaAtlas, especializado en esloveno e inglés. Se trata de un ajuste fino (fine-tuning) del modelo base `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, que a su vez deriva de la familia Qwen3.5. El modelo está orientado a tareas de generación de texto, razonamiento, comprensión de imagen y texto (image-text-to-text) y, especialmente, al uso de herramientas (tool calling) y flujos agénticos multietapa.

La relevancia de este modelo radica en su enfoque en el esloveno, un idioma con recursos limitados en el ecosistema de modelos abiertos. El autor reporta mejoras medibles sobre el modelo base en evaluaciones específicas para esloveno (`slovenian-llm-eval`, SI-NLI) y en tareas de llamada a herramientas con herramientas MCP reales. El modelo se distribuye bajo licencia Apache 2.0, con acceso restringido mediante aprobación manual (gated model) y en formatos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tags y modelo base) |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | esloveno (sl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer denso de 27.000 millones de parámetros, según la información disponible. El modelo base es `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante "abliterated" (con las capas de rechazo eliminadas) del Qwen3.8-27B. Sobre este modelo base, MediaAtlas ha realizado un ajuste fino orientado a mejorar el rendimiento en esloveno y en tareas de llamada a herramientas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. La model card menciona que el modelo está optimizado para agentes multietapa, herramientas MCP reales y esquemas de llamada a funciones, lo que sugiere un entrenamiento específico en esas capacidades. El modelo también soporta entrada de imagen y texto (image-text-to-text), aunque no se detallan las características de la componente visual.

## Capacidades

- Generación de texto y razonamiento en esloveno e inglés.
- Comprensión de imagen y texto (image-text-to-text), según los tags del repositorio.
- Llamada a herramientas (tool calling / function calling), con métricas específicas reportadas para decisión de llamada, selección de herramienta y generación de argumentos.
- Razonamiento agéntico multietapa, incluyendo trayectos con herramientas MCP reales.
- Capacidad de abstenerse de llamar a herramientas cuando no es apropiado (métrica "pravilno ne klicati" del 0.929).
- Conversación multi-turno (pipeline `conversational`).
- Capacidades multilingües limitadas a esloveno e inglés.
- No se menciona modo de pensamiento (thinking mode), visión avanzada ni audio.

## Casos de uso

- Atención al cliente en esloveno: el modelo puede gestionar conversaciones multi-turno en esloveno con un rendimiento superior al modelo base en tareas de comprensión (SI-NLI 0.848 frente a 0.828), lo que lo hace adecuado para asistentes virtuales en ese idioma.
- Agentes con herramientas MCP: el modelo está entrenado para decidir cuándo llamar a una herramienta, seleccionar la correcta y generar argumentos válidos, con métricas reportadas en trayectos agénticos reales (n=1550). Es adecuado para integrarse en pipelines de agentes que usan el protocolo MCP.
- Automatización de flujos de trabajo con function calling: con una tasa de decisión de llamada del 0.920 y una tasa de abstención correcta del 0.929, el modelo puede integrarse en sistemas que necesitan invocar APIs de forma fiable y evitar llamadas innecesarias.
- Procesamiento de documentos con imagen y texto: gracias a su soporte image-text-to-text, puede usarse para extraer información de documentos escaneados o capturas en esloveno e inglés.
- Evaluación y generación de contenido en esloveno: el modelo mejora el modelo base en tareas como hellaswag (0.752 frente a 0.686), openbookqa (0.922 frente a 0.876) y winogrande (0.752 frente a 0.708), lo que lo hace útil para tareas de comprensión y generación en esloveno.
- Investigación en modelos abliterated: al derivar de un modelo con capas de rechazo eliminadas, puede emplearse en entornos de investigación donde se requiere estudiar el comportamiento de modelos sin restricciones de rechazo, siempre respetando la licencia Apache 2.0 y las condiciones de acceso.

## Benchmarks y rendimiento

Resultados en `slovenian-llm-eval` (n=500 por tarea, 0-shot, `acc_norm_char`):

| Tarea | Base (Qwen3.8-27B abl.) | Sraka 27B |
|---|---:|---:|
| arc_easy | 0.968 | 0.982 |
| arc_challenge | 0.942 | 0.950 |
| hellaswag | 0.686 | 0.752 |
| piqa | 0.852 | 0.864 |
| openbookqa | 0.876 | 0.922 |
| winogrande | 0.708 | 0.752 |
| boolq | 0.878 | 0.888 |
| Promedio | 0.844 | 0.874 |

Resultados en SI-NLI (`cjvt/si_nli`, validación n=547, 4 ejemplos por clase):

| Modelo | Loglik | Generativo |
|---|---:|---:|
| Sraka 27B | 0.848 | 0.837 |
| Base | 0.828 | 0.812 |

Resultados en llamada a herramientas (held-out propio, n=1550, trayectos agénticos multietapa con herramientas MCP reales y esquemas de function calling):

| Métrica | Base | Sraka 27B |
|---|---:|---:|
| Decisión de llamar | 0.909 | 0.920 |
| Selección de herramienta | 0.775 | 0.798 |
| Argumentos | 0.537 | 0.566 |
| Abstención correcta | 0.845 | 0.929 |

En el subconjunto con herramientas MCP reales (n=480), la selección de herramienta es 0.786 frente a 0.712 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B en precisión completa (FP16/BF16), se requerirían aproximadamente 54 GB de VRAM; en cuantización de 8 bits, alrededor de 27-30 GB; en cuantización de 4 bits, alrededor de 14-16 GB. Estas cifras son estimaciones generales y no provienen de la información proporcionada.
- GPU recomendadas: no disponibles en la información del modelo. Por tamaño, un modelo de 27B en FP16 requiere GPUs como A100 80GB, H100 80GB o múltiples RTX 4090 (24GB cada una). En cuantización 4-bit podría caber en una RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: en cuantización GGUF de 4 bits, previsiblemente sí en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090, etc.), aunque no hay datos oficiales confirmados.
- Opciones de despliegue: transformers (librería indicada), llama.cpp/Ollama (por la disponibilidad de GGUF), y potencialmente vLLM o TGI, aunque no se mencionan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sraka 27B v3 | 27B | no disponible | Apache 2.0 | Gated (aprobación manual) | Fine-tune de Qwen3.8-27B abliterated, orientado a esloveno y tool calling |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | no disponible | Público en HF | Modelo base; Sraka 27B mejora sus métricas en esloveno y tool calling |
| Qwen3.8-27B (original) | 27B | no disponible | no disponible | Público en HF | Modelo original de la familia Qwen3.8; no se dispone de comparativa directa en la información |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo las métricas del modelo base incluidas en la model card de Sraka 27B.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aprobación manual con correo electrónico, organización y uso previsto, lo que limita su adopción inmediata en producción.
- Idiomas limitados: solo esloveno e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Modelo abliterated: al derivar de un modelo con capas de rechazo eliminadas, puede generar contenido inapropiado o no filtrado; se recomienda aplicar salvaguardas adicionales en producción.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como todo LLM, existe riesgo en tareas factuales.
- Longitud de contexto no disponible: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Tamaño del repo: 121,9 GB, lo que implica requisitos de almacenamiento considerables para descargar el modelo completo en todos los formatos.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribución y las condiciones de la licencia; el acceso gated añade una capa de control por parte del autor.
- Recuento de parámetros sin verificar: el tamaño de 27B proviene del nombre del modelo y no de un recuento verificado, por lo que las estimaciones de VRAM son orientativas.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K): las métricas publicadas se centran en esloveno y tool calling, no en benchmarks generales ampliamente comparables.

## Enlaces

- Hugging Face: https://huggingface.co/MediaAtlas/sraka-27b-v3
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Dataset SI-NLI: https://huggingface.co/datasets/cjvt/si_nli
