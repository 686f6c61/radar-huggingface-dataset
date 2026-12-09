# MultiverseComputingCAI/Ash-LIBERO

## Resumen

Ash-LIBERO es un modelo de visión-lenguaje-acción (VLA) desarrollado por Multiverse Computing (organización MultiverseComputingCAI) orientado a robótica manipulativa. El modelo parte de una arquitectura VLA existente y se distribuye en una versión comprimida mediante la técnica propietaria CompactifAI, que combina cuantización y compresión tensorial para reducir el coste de inferencia manteniendo el rendimiento en tareas de control robótico. Está ajustado específicamente sobre el benchmark LIBERO y su variante LIBERO-Plus, entornos estándar para evaluar manipulación de objetos a partir de instrucciones en lenguaje natural e imágenes.

Con aproximadamente 1.458 millones de parámetros y un repositorio de 2,9 GB, el modelo se publica en formato safetensors y con acceso restringido (gated), lo que obliga a aceptar los términos de licencia `ash-libero-license-terms` antes de descargarlo. Su pipeline declarado es `robotics` y los idiomas soportados se limitan al inglés. La relevancia actual reside en la tendencia a comprimir modelos VLA para llevarlos a hardware de borde y GPUs de consumo, donde el coste por inferencia y la latencia determinan la viabilidad de un bucle de control robótico en tiempo real.

La ficha se basa únicamente en la información pública disponible en la model card y los metadatos de Hugging Face; los detalles de entrenamiento, composición del dataset y resultados numéricos de benchmarks no se han publicado en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | visión-lenguaje-acción (VLA), variante comprimida con CompactifAI |
| Parámetros totales | 1.458.350.864 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | compresión CompactifAI (cuantización + compresión tensorial); niveles concretos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | ash-libero-license-terms (acceso restringido, requiere aceptación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA, es decir, un sistema que combina un codificador visual, un codificador de lenguaje y una cabeza de acción que produce comandos motores (típicamente acciones de efector final en el espacio de la tarea). La model card lo etiqueta como `vision-language-action` y `compressed`, e indica que la compresión se realizó con CompactifAI, la técnica de Multiverse Computing que aplica compresión tensorial sobre los pesos junto con cuantización de baja precisión para reducir el tamaño y acelerar la inferencia. No se especifican en la información disponible el backbone exacto, el número de capas, la dimensión oculta ni el esquema de atención.

El ajuste se realizó sobre el benchmark LIBERO y sobre LIBERO-Plus en formato LeRobot (`physical-intelligence/libero` y `Sylvest/libero_plus_lerobot`). No se han publicado en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la innovación técnica más allá de la propia compresión CompactifAI.

## Capacidades

- Control robótico manipulativo a partir de instrucciones en lenguaje natural e imágenes de la escena.
- Ejecución de políticas de acción en entornos tipo LIBERO (manipulación de objetos, apilado, apertura de cajones, etc.).
- Comprensión de instrucciones en inglés.
- Integración con el ecosistema LeRobot para evaluación y despliegue.
- Modelo comprimido, pensado para reducir requisitos de memoria y latencia frente al modelo base sin comprimir.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas VLA en el benchmark LIBERO: el modelo se puede cargar en el pipeline de evaluación de LIBERO para medir tasas de éxito en tareas de manipulación estandarizadas y comparar contra el modelo base sin comprimir.
- Despliegue en robots de laboratorio con GPUs de gama media: la compresión CompactifAI reduce el coste de memoria, lo que permite ejecutar el bucle de control en hardware más asequible que el requerido por un VLA completo.
- Investigación en compresión de modelos: sirve como referencia para estudiar la pérdida de rendimiento que introduce la compresión tensorial en tareas de control motor, comparando métricas de éxito en LIBERO-Plus.
- Prototipado de asistentes robóticos de manipulación: permite validar pipelines de percepción-acción en inglés antes de invertir en un modelo mayor.
- Reproducción de experimentos académicos: al estar ajustado sobre LIBERO y LIBERO-Plus, facilita la comparación directa con resultados publicados en la literatura de VLA.
- Integración en entornos LeRobot: el formato de dataset y el pipeline `robotics` permiten conectar el modelo con las utilidades de entrenamiento y evaluación de LeRobot para fine-tuning posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 1.458 millones de parámetros, una carga en fp16 rondaría los 2,9 GB de pesos, y la versión comprimida debería reducir esa cifra, pero no se especifica el nivel de compresión ni el ahorro real.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090), pero no se confirma en la información proporcionada.
- Cabe en GPU de consumo: probable por el número de parámetros, aunque no confirmado.
- Opciones de despliegue: ecosistema LeRobot y pipeline `robotics` de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Ash-LIBERO | 1.458 M | no disponible | ash-libero-license-terms | restringido | VLA comprimido con CompactifAI, ajustado en LIBERO |
| Modelo VLA base (sin comprimir) | no disponible | no disponible | no disponible | no disponible | Referencia de la que parte Ash-LIBERO; no identificado en la información |
| OpenVLA | no disponible en esta ficha | no disponible | no disponible | no disponible | Alternativa VLA de referencia, sin datos verificados aquí |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa queda limitada a la referencia cualitativa.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar los términos de la licencia `ash-libero-license-terms` en Hugging Face antes de descargar los pesos.
- Licencia no estándar: las condiciones de uso comercial no se detallan en la información proporcionada; conviene revisar el texto completo de la licencia antes de un despliegue productivo.
- Solo inglés: no se documenta soporte multilingüe.
- Especialización estrecha: está ajustado sobre LIBERO y LIBERO-Plus, por lo que su generalización a escenas, robots o tareas fuera de esa distribución es incierta.
- Riesgo de alucinación y de acciones erróneas: como todo VLA, puede generar comandos motores incoherentes ante entradas fuera de distribución; requiere supervisión y mecanismos de parada de seguridad en entornos reales.
- Compresión con posible pérdida: CompactifAI puede degradar el rendimiento respecto al modelo base; no se publican métricas que cuantifiquen esa pérdida.
- Sesgos: no documentados en la información disponible.
- Fecha de creación del repositorio (2026-12-04) posterior a la fecha actual de referencia; verificar la vigencia de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/MultiverseComputingCAI/Ash-LIBERO
- Paper CompactifAI (arXiv:2403.12945): https://arxiv.org/abs/2403.12945
- Paper arXiv:2504.16054: https://arxiv.org/abs/2504.16054
- Paper arXiv:2602.11337: https://arxiv.org/abs/2602.11337
- Paper arXiv:2604.09860: https://arxiv.org/abs/2604.09860
- Paper arXiv:2510.03827: https://arxiv.org/abs/2510.03827
- Paper arXiv:2306.03310: https://arxiv.org/abs/2306.03310
- Dataset LIBERO (physical-intelligence/libero): https://huggingface.co/datasets/physical-intelligence/libero
- Dataset LIBERO-Plus LeRobot (Sylvest/libero_plus_lerobot): https://huggingface.co/datasets/Sylvest/libero_plus_lerobot
