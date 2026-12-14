# JasonKrijgsman/qwen3-4b-halo-patch-judge

## Resumen

El modelo `qwen3-4b-halo-patch-judge` es un adaptador LoRA de rango 16 sobre `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por JasonKrijgsman para la competición White Circle Halo (pista `ft-hf`, con pista asociada `openrouter`). Su propósito es actuar como juez de parches de software (SWE patch judge) sin ejecución: dado un diff unificado en formato git, el modelo estima la probabilidad de que el parche resuelva correctamente la tarea, sin necesidad de compilar ni ejecutar el código.

El adaptador se ha entrenado sobre 3.600 diffs unificados con evaluación basada en ejecución, generados por cuatro autores de parches distintos: `gemma-4-26b-a4b` y tres modelos accedidos vía OpenRouter (`deepseek/deepseek-v3.2`, `qwen/qwen3-coder-next` y `z-ai/glm-5.1`). La innovación principal es el entrenamiento multi-autor, que busca generalizar la capacidad de juicio a autores de parches no vistos durante el entrenamiento, un escenario realista en pipelines de revisión automática de código donde los parches provienen de múltiples modelos generadores.

El modelo es relevante para investigación aplicada en verificación de código y en técnicas de best-of-N con jueces ligeros: con solo 4.000 millones de parámetros, mejora de forma medible la AUROC de su modelo base en repositorios, autores y tareas no vistos, lo que lo hace candidato a desplegarse en entornos con recursos limitados como filtro previo a la ejecución de tests. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de rango 16 all-linear |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el formato base safetensors es compatible con cuantizacion estandar de llama.cpp/vLLM, pero el autor no la documenta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parámetros. El ajuste fino emplea un LoRA de rango 16 aplicado a todas las capas lineales, entrenado con el script `scripts/training/sft.py` de Halo 1.3.0 sin modificaciones. El conjunto de entrenamiento (denominado Arm B) consta de 3.600 diffs unificados en formato git, cada uno con etiqueta derivada de la ejecución real de tests, y procede de cuatro autores distintos: `gemma-4-26b-a4b` y los modelos de OpenRouter `deepseek/deepseek-v3.2`, `qwen/qwen3-coder-next` y `z-ai/glm-5.1`.

La innovación técnica destacable es el diseño multi-autor: el modelo se entrena con parches de varios generadores para que el juicio no se sobreajuste al estilo de un único autor. Se realizó una ablación (Arm A) entrenada solo con parches de Gemma, y se comparó contra el modelo base en tres particiones de evaluación con tres semillas y bootstrap emparejado. El entrenamiento y la evaluación se ejecutaron en una NVIDIA B200 (1.427,8 segundos, coste de 3,33 USD en Modal), y la generación de parches y la evaluación cruzada de autores consumieron 2,24 USD en OpenRouter. No se documentan detalles sobre la composición exacta del dataset, el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Juicio de parches de código sin ejecución: estima la probabilidad de que un diff git resuelva la tarea, a partir del diff y del contexto de la tarea.
- Verificación de código en escenarios multi-autor: generaliza a parches generados por modelos no vistos durante el entrenamiento (evaluado con `llama-3.3-70b-instruct`, `codestral-2508` y `gpt-4.1-mini`).
- Clasificación binaria con umbral ajustable (el autor reporta accuracy a umbral 0,5 y métricas AUROC y Brier).
- Soporte de best-of-N: selecciona el mejor candidato entre varios parches generados para una misma tarea.
- Razonamiento sobre diffs unificados en formato git (contexto de repositorio y parches).
- Capacidades heredadas de Qwen3-4B-Instruct-2507 (generación de texto, código, matemáticas, tool calling) sujetas a posible degradación por el ajuste fino específico; no documentadas por el autor.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Filtro previo a la ejecución de tests en CI/CD: el modelo puntúa cada parche candidato y descarta los de baja probabilidad antes de lanzar la suite de tests, reduciendo coste de cómputo en pipelines con muchos candidatos.
- Best-of-N en generación de código: dado un conjunto de parches generados por distintos modelos, el juez selecciona el más probable de resolver la tarea; el autor reporta que eleva las tareas resueltas en Best-of-3 de 49 (juez base) a 51 sobre 248.
- Revisión automática de pull requests: prioriza parches para revisión humana en función de la probabilidad estimada de corrección, útil en repositorios con alto volumen de contribuciones automatizadas.
- Enrutado entre modelos generadores: en un sistema que combine varios LLM de código, el juez decide qué parche promover a ejecución o a revisión, aprovechando su entrenamiento multi-autor.
- Evaluación de agentes SWE sin ejecución: estimar la calidad de las soluciones de un agente en entornos donde ejecutar tests es caro o inseguro (código de terceros, dependencias no disponibles).
- Investigación en verificación de código: servir como baseline ligero de 4B para estudiar generalización cross-author y calibración de jueces (métricas Brier y AUROC documentadas).
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en una sola GPU consumer para tareas de scoring por lotes.

## Benchmarks y rendimiento

Resultados reportados por el autor (3 semillas, bootstrap emparejado):

| Particion | Metrica | Base | Arm A (solo Gemma) | Arm B (multi-autor) |
|---|---|---|---|---|
| `unseen_150repos` (1.201 diffs, 150 repos no vistos) | AUROC | 0,5721 | no disponible | 0,7131 (+0,1410; bootstrap +0,1452; p < 0,0001) |
| `unseen_150repos` | Accuracy umbral 0,5 | 50,54 % | no disponible | 76,27 % |
| `unseen_150repos` | Brier | 0,4822 | no disponible | 0,1730 |
| `heldout_author_llama70b` (392 diffs, 63 repos no vistos) | AUROC | 0,7293 | 0,7993 | 0,8124 |
| `heldout_author_llama70b` | Accuracy | 68,62 % | no disponible | 97,45 % |
| `external124_744` (744 diffs, 124 tareas no vistas) | AUROC | 0,8220 | 0,8425 | 0,8747 (+0,0322 sobre Arm A; p = 0,0060) |
| `external124_744` | Best-of-3 tareas resueltas | 49 (juez base) | no disponible | 51 / 248 (94,4 % del techo oracle de 54 tareas con 3 semillas) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa aproximadamente 0,1 GB; sumado al modelo base de 4B, se estima en torno a 8-9 GB en FP16 y 3-4 GB en cuantización de 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor entrenó y evaluó en 1x NVIDIA B200; para inferencia basta una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) o una A100/H100 para scoring por lotes a gran escala.
- Cabe en GPU consumer: sí, con cuantización de 4 u 8 bits en GPUs de 8 GB o más.
- Opciones de despliegue: vLLM o TGI para serving con el adaptador LoRA; llama.cpp u Ollama tras fusionar el adaptador con el modelo base y cuantizar; el autor no documenta ninguna opción concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-4b-halo-patch-judge` (este) | 4B + LoRA r16 | no disponible | Juez de parches SWE sin ejecución, multi-autor | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | 4B | no disponible | LLM generalista de instrucciones | Apache 2.0 | Hugging Face |
| Arm A (ablación del autor, solo Gemma) | 4B + LoRA r16 | no disponible | Juez de parches entrenado con un solo autor | Apache 2.0 (presumible) | no disponible públicamente |

No se dispone de datos sobre otros jueces de parches SWE comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo se ha evaluado como juez de diffs git; su comportamiento fuera de esa tarea no está documentado y el ajuste fino puede degradar capacidades generales del base.
- Riesgo de alucinación y calibración imperfecta: aunque el Brier baja a 0,1730 en `unseen_150repos`, la accuracy a umbral 0,5 es del 76,27 %, por lo que un porcentaje relevante de parches se clasifica erróneamente sin ejecución.
- Sesgo de autores de entrenamiento: aunque el diseño multi-autor mitiga el sobreajuste, los cuatro autores de entrenamiento son un conjunto limitado; el rendimiento en autores con estilos muy distintos puede degradarse (la AUROC en `heldout_author_llama70b` es 0,8124, inferior a la de `external124_744`, 0,8747).
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto; no se recomienda asumir cobertura multilingüe amplia.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B-Instruct-2507.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay pipeline declarado ni documentación de cuantizaciones, lo que implica riesgo para producción sin validación propia.
- Dependencia de la tarea: el juez necesita el diff y el contexto de la tarea; su calidad depende de que el formato de entrada coincida con el usado en entrenamiento (diffs unificados git).

## Enlaces

- Hugging Face: https://huggingface.co/JasonKrijgsman/qwen3-4b-halo-patch-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRouter: https://openrouter.ai
- Modal: https://modal.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
