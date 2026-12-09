# mseo3/klear8b-planswap-rl-v12-s30

## Resumen

klear8b-planswap-rl-v12-s30 es un checkpoint de ajuste fino por refuerzo (RL) derivado de la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. Se trata de un modelo denso de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) distribuido en formato safetensors y en precisión bf16, resultado de un cast exacto desde un guardado original en fp32. El nombre del repositorio indica que forma parte de una línea de experimentos denominada "klear8b" centrada en el entrenamiento con recompensas sobre razonamiento matemático con planes explícitos.

El modelo se entrena sobre puntos de entrenamiento de DAPO-Math, trabajando con "planes" (líneas de planificación previas a la resolución) y forzando variantes de esos planes: el propio, un salto a otro problema (foreign) o la omisión del siguiente plan (skip). El objetivo es que el modelo aprenda a seguir instrucciones de planificación paso a paso y a mantener la coherencia en soluciones largas, penalizando la repetición de líneas de plan y de párrafos ya generados. Es, por tanto, un artefacto de investigación más que un modelo de propósito general listo para producción.

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio de un pipeline de RL (etapa global 30, versión v12) con cero descargas y cero likes en el momento de la consulta, sin model card extensa ni benchmarks publicados. Aun así, documenta una técnica concreta (plan-swap RL con GRPO, penalización local de repetición y anclaje KL) que puede interesar a investigadores que trabajen en razonamiento matemático y control de repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), no se detalla la configuración de capas |
| Parametros totales | 8.190.735.360 (aprox. 8,2 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usa un presupuesto de respuesta de 30.463 tokens |
| Tipos de cuantizacion | no disponible (solo se publica bf16 en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3, según la etiqueta del repositorio, con 8.190.735.360 parámetros. El checkpoint publicado es una copia en bf16 obtenida mediante un cast exacto (`.to(bf16)`) desde un guardado en fp32, y el autor advierte de que la copia fp32 podría no conservarse. No se detalla en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa del modelo base.

El entrenamiento parte del checkpoint de DPO para corrección de repeticiones `mseo3/klear8b-planswap-rfdpo-v1-s60` (commit 73d70df8), que también actúa como referencia de anclaje KL, con un optimizador nuevo. Los datos son puntos de entrenamiento de DAPO-Math: la línea de plan k de rollouts de RL v7 s60, antes de cualquier plan repetido. Para cada punto se fuerza un plan propio, un salto al siguiente plan (SKIP) o un plan ajeno de otro problema (FOREIGN), en posición temprana, media o tardía. Cada punto genera 8 muestras; 4 de cada 8 continúan hasta el final de la solución dentro de un presupuesto de 30.463 tokens, y el resto se detiene tras el paso forzado.

La señal de recompensa combina una puntuación de paso sobre el cuerpo del paso forzado (etiqueta DONE 1, UNDER 0,5, OVER 0,5 u OFF 0, según un juez G1 con rúbrica enmendada) y un resultado sobre los tokens de continuación (haber terminado dentro del presupuesto y que la respuesta final en caja coincida con la verdad de referencia de DAPO), agregado con GRPO entre las muestras continuadas del punto y escalado por longitud (min(1, 1100/n) por token). Se aplica una penalización local de repetición de -1 por token (máximo 1100 por muestra) sobre líneas de plan reabiertas (coincidencia exacta o Jaccard de palabras > 0,8) y sobre sus cuerpos cuando repiten párrafos anteriores. El anclaje KL es de 0,001 con low_var_kl respecto al inicio, pérdida en media por token, 64 puntos por paso y tasa de aprendizaje de 5e-6. El checkpoint corresponde al paso global 30. El archivo MANIFEST.md5, subido en último lugar, lista el resto de ficheros del repositorio.

## Capacidades

- Generación de texto y razonamiento matemático: el entrenamiento se centra en problemas de DAPO-Math con resolución paso a paso y respuesta final en caja.
- Planificación explícita: el modelo ha sido entrenado para producir y seguir líneas de plan antes de resolver, y para adaptarse cuando se le fuerza un plan distinto, se omite el siguiente o se inserta un plan ajeno.
- Control de repeticiones: la penalización de repetición sobre líneas de plan y párrafos busca reducir la duplicación de contenido en soluciones largas.
- Resolución de problemas con presupuesto largo: el entrenamiento contempla respuestas de hasta 30.463 tokens.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente implícito por el enfoque de planes, pero no documentado como capacidad de producto.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en RL para razonamiento matemático: el checkpoint sirve como punto de comparación o de partida para experimentos de plan-swap RL, ya que documenta una receta concreta (GRPO, KL 0,001, penalización de repetición) que puede reproducirse o ablacionarse.
- Estudio de robustez ante instrucciones de planificación: permite evaluar cómo responde el modelo cuando se le fuerza un plan propio, uno ajeno o la omisión del siguiente paso, útil para analizar el seguimiento de instrucciones estructuradas.
- Análisis de repeticiones en generaciones largas: dado el énfasis del entrenamiento en penalizar líneas de plan reabiertas y párrafos repetidos, es adecuado para medir la tasa de duplicación en cadenas de razonamiento extensas.
- Evaluación de anclaje KL y estabilidad del entrenamiento: investigadores que estudien la deriva respecto al checkpoint de referencia pueden usar este modelo para comparar distribuciones antes y después del ajuste RL.
- Generación de soluciones matemáticas con plan explícito: en entornos controlados de investigación, puede emplearse para producir soluciones con estructura de plan y respuesta final verificable.
- Reproducción de pipelines DAPO-Math: sirve como artefacto intermedio para validar la implementación de las recompensas de paso y de resultado descritas en la model card.
- Docencia y experimentación académica: útil en cursos o talleres sobre ajuste por refuerzo con verificación, siempre que se asuma su carácter de checkpoint de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para los pesos (coherente con el tamaño del repositorio), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB de VRAM para bf16.
- Cuantización: no se publican versiones GGUF ni cuantizadas; para reducir VRAM habría que convertir los pesos a 8 o 4 bits con herramientas externas, con la consiguiente pérdida de fidelidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; en GPUs de 16 GB solo cabría con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con PyTorch para uso directo en bf16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v12-s30 | 8,2 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base de la familia) | 8,2 B aprox. | no disponible en esta ficha | benchmarks públicos del modelo original | según la familia Qwen3 | ampliamente disponible |
| Alternativas de 7-8 B para matemáticas (p. ej. variantes ajustadas de Qwen o Llama) | 7-8 B | variable | variable | variable | variable |

La comparación cuantitativa no es posible con la información disponible: este checkpoint no publica métricas y su licencia no está declarada, por lo que no puede contrastarse de forma rigurosa con Qwen3-8B ni con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay resultados publicados que permitan estimar su calidad real frente al modelo base o a alternativas.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial está permitido; debe tratarse como no apto para producción hasta aclararlo.
- Idiomas no declarados: no se especifica qué lenguas soporta; el entrenamiento se centra en matemáticas y probablemente en inglés.
- Riesgo de alucinación: como todo modelo generativo, puede producir soluciones plausibles pero incorrectas, especialmente fuera del dominio matemático de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3, hereda los sesgos del modelo base, no cuantificados aquí.
- Checkpoint de investigación: el nombre y la model card indican una etapa intermedia (paso global 30) de un pipeline experimental, no un modelo final pulido.
- Dependencia del formato de plan: el comportamiento puede degradarse si no se respeta la estructura de planes con la que fue entrenado.
- Repositorio sin tracción: cero descargas y cero likes, sin validación externa de la comunidad.
- Copia fp32 no garantizada: el autor advierte de que el guardado original en fp32 podría no conservarse, lo que limita la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s30
- Checkpoint de partida (DPO de corrección de repeticiones): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60 (commit 73d70df8376770b759ab360424facb12187c00fd)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
