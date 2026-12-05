# GY2233/nextt-arena-hydra

## Resumen

NextTransformer arena v1: Hydra es un modelo de lenguaje de 1.780.828.720 parámetros desarrollado por el autor GY2233 (con el identificador `hydra`) dentro del programa NextTransformer, una iniciativa de investigación sobre arquitecturas alternativas a los transformers convencionales. Según la model card, el diseño fue generado por Claude Opus 5.5 mediante NextT-Gym en una sesión de investigación sin intervención humana, y seleccionado sobre el split de desarrollo. El modelo se publica como entrada de la arena v1 del proyecto.

El modelo resuelve el problema de la investigación abierta sobre arquitecturas eficientes: explora un tronco AttnRes-Canon más profundo y estrecho (27 capas, FFN de 4608) que incorpora una memoria hasheada de bigramas y trigramas como fuente adicional de profundidad, con cuatro tablas de 256 columnas que suman 335.525.888 parámetros sin añadir aritmética matricial. Se entrenó con 49.152B tokens de entrada del dataset ClimbMix, contexto de 2.048 tokens y 46.875 actualizaciones de 1.048.576 tokens con semilla 42.

Es relevante ahora porque documenta de forma reproducible un experimento de arquitectura con protocolo de referencia fijado, logs completos, auditoría acumulativa y prueba de coste preregistrada. No obstante, se trata de un checkpoint de investigación con contexto corto y un único seed, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NextTransformer, tronco AttnRes-Canon (Full AttnRes con 4 capas Canon A-D, 27 capas, FFN 4608) más memoria hasheada de bigramas y trigramas |
| Parametros totales | 1.780.828.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch serializado, 4.942.461.104 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con atención residual completa (Full AttnRes) organizado en un tronco más profundo y estrecho de 27 capas con FFN de 4608, al que se añaden cuatro capas Canon (A-D) implementadas como convoluciones depthwise en PyTorch eager, sin kernels fusionados. La innovación principal es la memoria hasheada de n-gramas: cuatro tablas de 256 columnas (335.525.888 parámetros en total, cerca de una quinta parte del modelo) que se leen como una fuente más de profundidad y se proyectan al ancho del modelo mediante una matriz inicializada a cero. Estas tablas no añaden aritmética matricial al cómputo.

El entrenamiento siguió el protocolo de referencia sin cambios: 49.152B tokens de entrada de `karpathy/climbmix-400b-shuffle`, contexto de 2.048 tokens, 46.875 actualizaciones de 1.048.576 tokens cada una y semilla 42. El coste computacional declarado es de 4,702309 GFLOPs por token de entrada (+0,640% respecto al ancla SSSL). El candidato se seleccionó sobre el split de desarrollo tras 6.000 actualizaciones y nunca se eligió con el shard de validación ni con CORE. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto autorregresiva con contexto limitado a 2.048 tokens.
- Modelado de lenguaje a nivel de token sobre el dataset ClimbMix; no se documentan capacidades específicas de razonamiento, código o matemáticas.
- Memoria de n-gramas (bigramas y trigramas) integrada en la arquitectura, que puede favorecer la coherencia local en ventanas cortas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas: el checkpoint y sus logs permiten reproducir y auditar el experimento AttnRes-Canon con memoria de n-gramas, comparando el coste por token y el BPB frente al ancla SSSL.
- Estudio de eficiencia paramétrica: las cuatro tablas de n-gramas permiten analizar cuánto rendimiento aporta memoria de lookup frente a parámetros matriciales, útil para diseñar modelos con presupuesto de cómputo restringido.
- Evaluación de protocolos de selección: el modelo se seleccionó solo sobre el split de desarrollo, por lo que sirve como caso de estudio sobre sesgo de selección y comparaciones de un único seed.
- Experimentos de modelado de lenguaje en dominios de vocabulario cerrado: con contexto de 2.048 tokens y memoria de bigramas/trigramas, puede emplearse en tareas de continuación de texto y perplejidad sobre corpus pequeños.
- Docencia y divulgación: la publicación de logs de entrenamiento, validación y CORE, junto con la auditoría, lo convierte en material didáctico para explicar el ciclo completo de un run de investigación.
- Base para ablaciones: al estar bajo licencia MIT y con código de método público, puede servir como punto de partida para modificar el número de capas Canon, el tamaño de las tablas de n-gramas o la longitud de contexto en experimentos posteriores.

## Benchmarks y rendimiento

| Metrica (actualizacion 46.875) | Valor |
|---|---|
| CORE-22 x100 (arena score, recorte izquierdo de 2.048 tokens; no usado para seleccion) | 37,0390 |
| BPB de validacion periodica | 0,657746 |
| BPB de validacion final independiente | 0,654993 |
| BPB de entrenamiento final independiente | 0,657100 |
| Parametros | 1.780.828.720 |
| Computo de entrenamiento | 4,702309 GFLOPs por token de entrada (+0,640% respecto al ancla SSSL) |

La model card menciona una ventaja de 0,29 puntos en CORE frente a MSAR, comparando un único seed de cada run. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1.780.828.720 parámetros, en precisión de 32 bits los pesos ocupan aproximadamente 7,1 GB, y en 16 bits unos 3,6 GB, sin contar activaciones ni el estado del entrenador.
- GPU recomendadas: no disponible; por tamaño, una GPU con al menos 16 GB de VRAM permitiría cargar los pesos en 16 bits con margen para activaciones.
- Cabe en GPU de consumo: probablemente en tarjetas con 16 GB o más (por ejemplo, RTX 4080/4090) en 16 bits, aunque no hay datos oficiales de consumo real.
- Opciones de despliegue: la model card solo documenta la carga mediante el código de NextTransformer (`load_model`), que verifica tamaño y SHA-256 contra `complete.json` antes de cargar en modo estricto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `model.pt` no es directamente compatible con ellos.
- Latencia y throughput: no disponibles. Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, lo que puede penalizar el rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextTransformer arena v1: Hydra | 1.780.828.720 | 2.048 tokens | CORE-22 x100: 37,0390; BPB val: 0,654993 | MIT | Hugging Face (checkpoint PyTorch) |
| MSAR (referencia citada en la model card) | no disponible | no disponible | 0,29 puntos CORE por debajo de Hydra (un seed) | no disponible | no disponible |
| Ancla SSSL (referencia citada en la model card) | no disponible | no disponible | Base de comparacion del coste computacional (+0,640%) | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de propósito general de tamaño similar (por ejemplo, familias de 1-2B parámetros); la información proporcionada solo permite la comparación con las referencias internas del proyecto.

## Limitaciones y advertencias

- Los resultados provienen de un único seed; la ventaja de 0,29 puntos en CORE frente a MSAR compara un seed de cada run y no es estadísticamente concluyente.
- El candidato se seleccionó sobre el split de desarrollo tras 6.000 actualizaciones, lo que puede introducir sesgo de selección en las métricas reportadas.
- Contexto muy corto (2.048 tokens), inadecuado para conversaciones largas, documentos extensos o agentes multi-paso.
- No se declaran idiomas soportados ni evaluaciones multilingües; el rendimiento fuera del inglés (o del dominio de ClimbMix) es desconocido.
- Riesgo de alucinación no evaluado: no se publican benchmarks de fidelidad factual ni de robustez.
- Las cuatro tablas de lookup concentran cerca de una quinta parte de los parámetros sin aritmética matricial, lo que puede limitar la generalización más allá de los n-gramas vistos en entrenamiento.
- Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, con posible impacto negativo en latencia y throughput.
- La carga requiere el código de NextTransformer y una verificación estricta de hashes; el formato `model.pt` no es directamente utilizable con herramientas de inferencia habituales.
- La licencia MIT permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- El checkpoint incluye estado del entrenador y ocupa 4,9 GB, lo que complica su despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/GY2233/nextt-arena-hydra
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Código del método Hydra: https://github.com/Interactive-Active-AI/NextTransformer/tree/main/nexttransformer/methods/hydra
- Registro del run: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/runs/hydra.json
- Auditoría acumulativa: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/evidence/audits/hydra.json
- Tarjeta de divulgación de la arena: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/arena/hydra.json
- Propuesta preregistrada (issue #71): https://github.com/Interactive-Active-AI/NextTransformer/issues/71
- Fork con el plugin (commit `e5d2851`): https://github.com/ggeeyyi/NextTransformer
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
