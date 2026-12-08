# ai-sage/GigaChat4-708B-A41B-checkpoints

## Resumen

GigaChat 4 es el modelo insignia de la familia GigaChat, desarrollado por Sber (publicado bajo el perfil de Hugging Face ai-sage). Se trata de un modelo de lenguaje de arquitectura híbrida que combina un backbone Mixture-of-Experts (MoE) con atención dispersa DeepSeek Sparse Attention (DSA) y capas Gated DeltaNet (GDN). Cuenta con 708 000 millones de parámetros totales y 41 000 millones de parámetros activos por token, lo que lo sitúa en la liga de los grandes modelos MoE de código abierto.

El modelo está disenado para conversación multilingüe, tareas agénticas de varios pasos, tool calling, salidas estructuradas, razonamiento matemático, generación de código y respuesta sobre documentos largos. Frente a GigaChat 3.5, que ofrecía checkpoints separados para modo instantáneo y modo razonamiento, GigaChat 4 unifica ambos modos en un único modelo seleccionable por petición. Incorpora una ventana de contexto de hasta 1 048 576 tokens y soporta decodificación especulativa mediante un drafter MTP recurrente o un drafter independiente DFlash2.

Este repositorio concreto (`GigaChat4-708B-A41B-checkpoints`) contiene checkpoints intermedios de entrenamiento en BF16, no el modelo final. Está pensado para inspección de etapas de entrenamiento (pretraining, midtraining y extensión de contexto), no para uso en producción. Para conversación y tool calling debe usarse la versión instruction-tuned (FP8, BF16 o GGUF) o, para texto plano, la versión base final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa (DSA) y Gated DeltaNet (GDN) |
| Parametros totales | 708B |
| Parametros activos | 41B por token |
| Longitud de contexto | Hasta 1 048 576 tokens (modelo final); checkpoints intermedios con 4 096 o 32 768 según etapa |
| Tipos de cuantizacion | BF16 (este repo); FP8 y GGUF disponibles en las variantes finales |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Capas decodificador / hidden size | 64 / 7 168 |
| Capas de atención lineal / dispersa | 48 / 16 (ratio 3:1) |
| Expertos enrutados / activos / compartidos | 256 / 8 / 1 |
| Capas iniciales con FFN denso | 3 |
| Tokens DSA seleccionados por query | 2 048 |
| Capas MTP integradas | 1, reutilizada de forma recurrente |
| Tamano del repo | 7 100 GB |

## Arquitectura y entrenamiento

GigaChat 4 extiende el backbone híbrido de GigaChat 3.5 anadiendo DSA a sus capas de atención latente multi-cabeza (MLA). El modelo intercala capas GatedDeltaNet y capas DSA en una proporción 3:1: GatedDeltaNet mantiene un estado recurrente de tamano fijo para procesamiento eficiente, mientras que DSA atiende selectivamente a 2 048 tokens anteriores por query, lo que permite recuperar información de contextos muy largos sin el coste cuadrático de la atención completa. Cada capa MoE combina un bloque de atención con expertos compartidos y enrutados, seleccionando 8 de 256 expertos enrutados por token junto a un experto compartido; se aplica GatedNorm a las salidas de bloque antes de la suma residual.

La ventana de contexto se extendió de forma progresiva: de 32K a 128K y finalmente a 1M tokens. DSA se introdujo a 128K mediante entrenamiento solo del indexer, seguido de optimización conjunta del indexer y el backbone a 1M tokens. Los checkpoints de este repositorio corresponden a etapas clave: pretraining en los pasos 80k, 120k y 173k (contexto configurado de 4 096), cosine annealing en el paso 235k y midtraining final en el paso 250k (contexto de 32 768). El modelo soporta decodificación especulativa con dos opciones: un drafter MTP recurrente estilo EAGLE-3 que reutiliza una única capa de predicción entre pasos (reduciendo parámetros del drafter unas 3 veces frente a los tres bloques MTP independientes de GigaChat 3.5) y un drafter independiente DFlash2 de cinco capas en BF16. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF/DPO en esta etapa base.

## Capacidades

- Generación de texto multilingüe en ruso e inglés.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y comprensión de código.
- Tool calling y function calling.
- Salidas estructuradas (JSON y formatos definidos).
- Tareas agénticas de varios pasos (multi-step reasoning).
- Respuesta a preguntas sobre documentos largos gracias a la ventana de hasta 1M tokens.
- Dos modos en un único modelo: instantáneo y razonamiento, seleccionables por petición (en la versión instruction-tuned).
- Decodificación especulativa para acelerar inferencia (MTP recurrente o DFlash2).

## Casos de uso

- Atención al cliente automatizada: la ventana de hasta 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar contexto.
- Generación de código en producción: el soporte de tool calling y salidas estructuradas permite integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- Agentes autónomos multi-paso: la capacidad de razonamiento encadenado y tool calling lo hace adecuado para orquestar tareas que requieren varias llamadas a herramientas y planificación.
- Análisis de documentación legal o técnica extensa: la atención dispersa con selección de 2 048 tokens por query permite responder preguntas sobre contratos o manuales de cientos de miles de tokens.
- Asistentes de investigación en ruso e inglés: cobertura bilingüe para resumen, extracción y síntesis de literatura científica.
- Razonamiento matemático asistido: resolución de problemas paso a paso en entornos educativos o de análisis financiero.
- Extracción de datos estructurados: conversión de texto libre en JSON validable mediante salidas estructuradas para ingestas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 708B parámetros en BF16, los pesos ocupan aproximadamente 1,4 TB; en FP8 unos 708 GB; las cuantizaciones GGUF reducen aún más el requisito, aunque no se especifican tamanos concretos en la información disponible.
- GPU recomendadas: para BF16 se requiere un clúster multi-GPU (varias H100 o A100 de 80 GB); para FP8, nodos con múltiples H100. No cabe en una GPU consumer individual.
- GPU consumer: no es viable en RTX 4090 ni similares por el tamano del modelo, incluso con cuantización agresiva.
- Opciones de despliegue: SGLang (con soporte documentado en el SGLang Cookbook para GigaChat4), y variantes GGUF para llama.cpp/Ollama en las versiones finales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaChat 4 (708B-A41B) | 708B / 41B | 1 048 576 | MIT | Hugging Face (FP8, BF16, GGUF, base) |
| GigaChat 3.5 | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de gran escala | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos comparables de la misma categoría para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Este repositorio contiene checkpoints intermedios de entrenamiento, no el modelo final; no debe usarse en producción ni para conversación.
- Los checkpoints esperan prompts de texto en crudo (raw text), no formatos de chat ni instrucciones.
- Los checkpoints intermedios pueden tener longitudes de contexto y configuraciones de atención distintas a las del modelo final; debe consultarse el `config.json` de cada revisión.
- Solo se declaran idiomas ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero debe verificarse el archivo LICENSE.txt del repositorio para condiciones exactas.
- El enorme tamano (7 100 GB de repo, 708B parámetros) implica requisitos de infraestructura muy elevados y costes de inferencia significativos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints
- Modelo base final: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-base
- Modelo instruction-tuned FP8: https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Modelo instruction-tuned BF16: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16
- Modelo instruction-tuned GGUF: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF
- Colección de modelos: https://huggingface.co/collections/ai-sage/gigachat-4
- Informe técnico (PDF): https://github.com/salute-developers/gigachat4/blob/main/GigaChat_4.pdf
- Blog: https://giga.chat/blog/en
- GitHub: https://github.com/salute-developers/gigachat4
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4
- Licencia: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints/blob/main/LICENSE.txt
