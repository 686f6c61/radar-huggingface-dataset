# HyperFX/Nemotron-3.5-Lightning-30B-A3B-Heretic

## Resumen

HyperFX/Nemotron-3.5-Lightning-30B-A3B-Heretic es un checkpoint publicado en Hugging Face por el usuario HyperFX el 24 de diciembre de 2026. Por su nomenclatura, se trata de una variante del modelo Nemotron 3.5 Lightning con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (las siglas A3B del identificador).

La model card asociada únicamente declara la licencia Apache 2.0, sin ninguna descripción técnica, datos de entrenamiento, idiomas soportados ni resultados de evaluación. El sufijo Heretic sugiere un proceso de modificación de pesos orientado a eliminar o reducir comportamientos de rechazo (abliteración o fine-tuning de desinhibición), aunque el autor no documenta el procedimiento aplicado.

En el momento de la consulta, el repositorio registra 0 descargas y 0 likes, no tiene pipeline declarado y no cuenta con documentación adicional. Su relevancia actual es limitada: es un artefacto recién creado, sin validación pública ni evidencia de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del identificador A30B-A3B; no documentada en la model card |
| Parametros totales | 30B (inferidos del identificador); no confirmado por el autor |
| Parametros activos | ~3B (inferidos del identificador A3B); no confirmado por el autor |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura en la model card. El identificador del repositorio sigue el patrón habitual de los modelos Nemotron de NVIDIA con arquitectura MoE (30B totales, ~3B activos), pero el autor no confirma ni detalla la arquitectura base, el número de expertos, el mecanismo de enrutamiento ni la estrategia de atención.

Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, uso de RLHF o DPO, ni si la variante Heretic deriva de un fine-tuning de desinhibición o de una operación de modificación de pesos (abliteration). Cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje causal, sin documentar.
- Razonamiento, matemáticas y código: no verificadas ni evaluadas por el autor.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el repositorio no declara idiomas.
- Capacidad especial: el sufijo Heretic sugiere reducción de comportamientos de rechazo, sin detalles técnicos.
- Etiquetas think o modo de razonamiento extendido: no documentadas.

## Casos de uso

- Evaluación exploratoria de variantes MoE: el modelo puede cargarse en entornos de investigación para comparar el comportamiento de una versión con parámetros modificados frente al modelo base, dado su tamaño total de 30B y activación de ~3B, que reduce el coste por token.
- Experimentación con cuantización: al ser un checkpoint sin formatos alternativos publicados, un desarrollador puede generar versiones GGUF o AWQ propias y medir degradación de calidad, aunque no hay referencias de rendimiento del autor.
- Pruebas de seguridad y robustez: el nombre Heretic sugiere un modelo con filtros reducidos, útil en entornos controlados para estudiar respuestas a prompts sensibles y calibrar clasificadores de moderación.
- Despliegue en servidores con GPU de gama media: con ~3B parámetros activos, el coste computacional por token es menor que el de un modelo denso de 30B, lo que permite servir peticiones en una única GPU consumer si la cuantización se ajusta (estimación teórica, sin mediciones del autor).
- Prototipado de asistentes conversacionales de larga duración: solo si el领导人 confirma longitud de contexto suficiente; actualmente no disponible.
- Integración en pipelines de generación aumentada (RAG): posible como generador en un sistema de recuperación documental, siempre que se valide empíricamente la calidad de las respuestas, dado que no hay benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 60 GB para 30B parámetros totales (estimación teórica de 2 bytes por parámetro, sin pesos adicionales por caché KV).
- En cuantización de 8 bits: en torno a 30-32 GB de VRAM.
- En cuantización de 4 bits: en torno a 16-18 GB de VRAM, viable en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) si el contexto es reducido.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090 o similar para cuantizaciones de 4 bits.
- Opciones de despliegue: no documentadas por el autor. Por el formato inferido de un checkpoint estándar, podría evaluarse con vLLM, TensorRT-LLM, llama.cpp (tras conversión a GGUF) o TGI, sin que exista configuración oficial publicada.
- Latencia y throughput: no disponibles; no hay mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HyperFX/Nemotron-3.5-Lightning-30B-A3B-Heretic | 30B totales / ~3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, sin documentación | Variante Heretic sin datos técnicos |
| Modelo base Nemotron 3.5 Lightning 30B-A3B (presunto origen) | 30B / ~3B | no disponible en esta ficha | no disponible en esta ficha | Referencia externa no verificada | No hay datos de la model card del origen en esta consulta |
| Alternativas MoE ~30B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa fiable sin datos de benchmarks |

No se dispone de datos suficientes para establecer una comparativa rigurosa; no existe información de rendimiento del modelo en evaluación ni se han consultado fuentes externas en esta ficha.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card solo contiene la licencia; no hay descripción de arquitectura, entrenamiento, datos, idiomas ni benchmarks.
- Riesgo elevado de comportamiento impredecible: el sufijo Heretic sugiere modificación de pesos orientada a reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o no alineado con políticas de uso.
- Riesgo de alucinación: sin datos de evaluación, no hay garantía de fiabilidad factual.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ha documentado requisitos de atribución adicionales ni condiciones asociadas al proceso de modificación.
- Sin validación por la comunidad: 0 descargas y 0 likes implican ausencia de pruebas independientes de calidad y seguridad.
- Contexto desconocido: no se puede planificar integración en aplicaciones que requieran ventanas largas sin verificarlo previamente.
- Formato de pesos no confirmado: es necesario inspeccionar el repositorio (archivos disponibles) antes de asumir compatibilidad con cargadores concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperFX/Nemotron-3.5-Lightning-30B-A3B-Heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
