# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario de Hugging Face Nanthasit dentro de la familia SakThai de modelos orientados a tool calling y function calling en tailandés e inglés. El modelo resuelve el problema de dotar a un modelo de 0,5B parámetros de capacidad para invocar herramientas de forma estructurada, algo relevante para despliegues en el borde (edge) con recursos muy limitados.

El repositorio contiene únicamente el adaptador PEFT (con las técnicas LoRA y rsLoRA), no los pesos completos, y la model card lo marca explícitamente como DEPRECATED. Dentro de la familia, el autor recomienda como alternativa el adaptador 0.5b-tools-sft-v8 (47,6% en BFCL v3 AST) o la versión fusionada 0.5b-merged-v8. El modelo está etiquetado para los idiomas tailandés (th) e inglés (en) y se distribuye bajo licencia Apache 2.0.

La relevancia actual es limitada por su estado obsoleto y por el escaso rendimiento en evaluación de function calling (inferior al 50% en BFCL v3 AST), pero sirve como referencia para estudiar el ajuste de modelos de 0,5B para agentes ligeros en tailandés con un presupuesto de memoria de aproximadamente 1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-0.5B-Instruct) con adaptador PEFT LoRA/rsLoRA |
| Parametros totales | 0,5B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene adaptador PEFT en safetensors) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); no incluye pesos fusionados ni GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/rsLoRA (PEFT) ajustado mediante SFT con la librería TRL sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El entrenamiento se realizó con el dataset Nanthasit/sakthai-combined-v12, orientado a tool calling y function calling, combinando datos en tailandés e inglés.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio ajuste supervisado con LoRA y rsLoRA. El modelo no es un MoE ni un modelo híbrido; su innovación reside en el ajuste específico para invocación de herramientas sobre un modelo base muy pequeño.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Tool calling y function calling en formato estructurado (es la capacidad principal para la que fue entrenado).
- Razonamiento agéntico multi-paso básico, limitado por el tamaño del modelo base.
- Capacidad multilingüe restringida a tailandés e inglés.
- Soporte de etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Asistentes de atención al cliente en tailandés: el modelo puede generar llamadas a funciones para consultar pedidos o crear tickets, con un coste de memoria muy bajo.
- Agentes ligeros en el borde: despliegue en dispositivos con aproximadamente 1 GB de memoria para automatizar tareas simples de invocación de herramientas.
- Enrutamiento de intenciones en pipelines de chat: clasificación de la petición del usuario y selección de la herramienta adecuada antes de pasarla a un modelo mayor.
- Automatización de flujos internos en empresas tailandesas: integración con APIs internas (calendario, correo, bases de datos) mediante function calling estructurado.
- Prototipado de agentes multi-paso: base para experimentar con cadenas de herramientas en entornos de desarrollo con GPU de gama consumer.
- Evaluación comparativa de adaptadores: como referencia en estudios sobre fine-tuning de modelos de 0,5B para tareas de function calling en lenguas de bajos recursos.

## Benchmarks y rendimiento

La model card del repositorio no publica métricas propias para esta versión v3 en concreto. En la tabla de la familia SakThai se muestran resultados de versiones relacionadas con el mismo modelo base de 0,5B:

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | bench-v2 strict |
|---|---|---|---|---|---|
| 0.5b-merged-v4 | 0.5B | Pesos completos | 48,1% | 83,2% | 29,3% |
| 0.5b-merged-v8 | 0.5B | Pesos completos | 47,6% | 84,4% | 32,0% |
| 0.5b-tools-sft-v8 | 0.5B | Adaptador LoRA | 47,6% | 84,4% | 32,0% |

No se han publicado resultados de benchmarks de esta versión v3 (sakthai-context-0.5b-tools-sft-v3) en la información disponible. Los datos anteriores corresponden a otras versiones de la familia y se incluyen solo como referencia comparativa, no son atribuibles a esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con el modelo base en cuantización de 8 bits o 4 bits; el adaptador añade un consumo mínimo.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM puede ejecutar el modelo base; RTX 4090, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en GPU integradas y tarjetas de gama media/baja (por ejemplo GTX 1650, RTX 3050) con cuantización.
- Opciones de despliegue: PEFT + Transformers; es necesario fusionar el adaptador con el modelo base para usarlo con llama.cpp, Ollama o vLLM (el repositorio no incluye GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 0.5b-tools-sft-v3 (este) | 0,5B (adaptador) | no disponible | no disponible | Apache 2.0 | Hugging Face (adaptador PEFT, deprecated) |
| SakThai 0.5b-tools-sft-v8 | 0,5B (adaptador) | no disponible | 47,6% | Apache 2.0 | Hugging Face (recomendado por el autor dentro de 0,5B) |
| SakThai 0.5b-merged-v8 | 0,5B (pesos completos) | no disponible | 47,6% | Apache 2.0 | Hugging Face (pesos completos) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | depende del base | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Estado DEPRECATED: la model card marca explícitamente esta versión como obsoleta; se recomienda usar 0.5b-tools-sft-v8 o 0.5b-merged-v8.
- Solo contiene el adaptador PEFT; es imprescindible cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct.
- Rendimiento bajo en function calling: las versiones cercanas de 0,5B puntúan por debajo del 50% en BFCL v3 AST.
- Riesgo de alucinación elevado por el tamaño reducido del modelo base, especialmente en contextos largos o tareas complejas.
- Sesgos conocidos: no se han documentado en la información proporcionada.
- Limitaciones de idioma: solo tailandés e inglés; el resto de idiomas no están garantizados.
- Licencia Apache 2.0: permite uso comercial, pero las métricas del repositorio están calculadas por el propio autor con su evaluador, por lo que conviene validarlas en el caso de uso concreto.
- La puntuación de BFCL se obtuvo con el prompt SakThai, no con la plantilla de chat nativa del modelo; los resultados pueden variar según el formato de prompt utilizado.
- Tamaño del repositorio indicado como 0.0 GB, lo que refleja que el contenido es únicamente el adaptador y no pesos completos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Alternativa recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Alternativa merged recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo destacado de la familia (4B): https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
