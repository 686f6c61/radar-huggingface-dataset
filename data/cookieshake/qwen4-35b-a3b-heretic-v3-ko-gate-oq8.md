# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ8

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ8 es una conversión al formato MLX del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, un fine-tune de la familia Qwen4-35B-A3B con la capacidad de rechazo eliminada mediante técnicas de abliteration (etiquetado como "Heretic" y "uncensored"). El autor de esta conversión es cookieshake, que aplica la herramienta oMLX 0.8.5 con cuantización oQ de nivel 8 (precisión mixta, sensibilidad medida contra un proxy uniforme de 4 bits) para generar pesos de aproximadamente 57 GB.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 55.964.637.075 parámetros totales según los safetensors del repositorio, aunque la nomenclatura "35B-A3B" indica 35 mil millones de parámetros totales y 3 mil millones activos por token en el modelo original. La discrepancia entre la nomenclatura y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue.

Su relevancia es limitada y muy específica: se trata de una conversión de cuantización para Apple Silicon (MLX) pensada para Macs con 96 GB o más de memoria unificada, con capacidades multilingües restringidas al coreano según los metadatos, y con la particularidad de que el autor no ha verificado la generación por exceder el límite de 52 GB de Metal en un Mac de 64 GB. No es un modelo para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4, tipo qwen4_moe |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 8 (precuantizado, precision mixta); existe una build oQ4 del mismo pipeline |
| Idiomas soportados | coreano (ko) segun metadatos; no disponible para otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (incluye tensores especificos de oMLX como `ngram_embedding.weight_scale`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con nomenclatura 35B-A3B que sugiere 35 mil millones de parámetros totales y 3 mil millones activos por token, aunque los safetensors reportan 55.964.637.075 parámetros totales. Esta conversión concreta no entrena el modelo: aplica cuantización oQ de nivel 8 mediante oMLX 0.8.5, con precisión mixta y sensibilidad medida contra un proxy uniforme de 4 bits, generando un artefacto de aproximadamente 57 GB.

El modelo base (pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate) es un fine-tune "Heretic" que ha eliminado el comportamiento de rechazo mediante abliteration sobre el Qwen4-35B-A3B original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el fine-tune. La conversión incluye tensores específicos de oMLX (`ngram_embedding.weight_scale`) y un tokenizador propio (`tokenization_qwen4.py`) idéntico al del repositorio oficial de Qwen, lo que exige `trust_remote_code` al cargar el modelo.

## Capacidades

- Generación de texto en coreano, idioma declarado en los metadatos del modelo.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque no verificados en esta conversión concreta.
- Comportamiento sin rechazo (abliterated/uncensored): el modelo no aplica las salvaguardas de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo la eliminación del comportamiento de rechazo afecta a la calidad de las respuestas en coreano, comparando con el modelo base original.
- Experimentación local en Apple Silicon: desarrolladores con Macs de 96 GB o más pueden ejecutar el modelo en MLX mediante oMLX para prototipar aplicaciones de generación de texto en coreano sin depender de infraestructura en la nube.
- Generación de contenido en coreano sin filtros: para tareas creativas o de investigación que requieran respuestas sin restricciones de rechazo, con la advertencia de responsabilidad que ello implica.
- Evaluación de cuantización oQ8 frente a oQ4: el autor menciona que la build oQ4 del mismo pipeline fue verificada, lo que permite comparar la degradación de calidad entre niveles de cuantización en hardware limitado.
- Pruebas de pipelines MLX: integración en flujos de trabajo que ya usan oMLX para validar la carga de tensores específicos (`ngram_embedding.weight_scale`) y el tokenizador personalizado.
- Estudio de modelos MoE con parámetros activos reducidos: análisis del comportamiento de un MoE de 3B activos en tareas de generación de texto, siempre que se disponga del hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la generación no fue verificada por exceder el límite de 52 GB de Metal en un Mac de 64 GB, y que la build oQ4 del mismo pipeline sí fue verificada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 57 GB para los pesos en oQ8; el autor recomienda Macs de 96 GB o más.
- El modelo no cabe en un Mac de 64 GB: excede el límite de 52 GB de Metal, por lo que la generación no pudo verificarse en ese hardware.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (Mac Studio, Mac Pro). No se mencionan GPU NVIDIA en la información disponible.
- Cabe en consumer GPU: no disponible; el formato MLX está orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: exclusivamente oMLX (no carga en mlx-lm estándar); requiere `trust_remote_code` por el tokenizador personalizado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ8 (este) | 55,96B totales / 3B activos | no disponible | Apache 2.0 | MLX oQ8 | Conversion oMLX, solo coreano, sin verificar generacion |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | 35B totales / 3B activos (nomenclatura) | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta conversion |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo original con salvaguardas de rechazo |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: el comportamiento de rechazo ha sido eliminado, lo que implica riesgos de generar contenido dañino, ofensivo o inapropiado sin filtros.
- Generación no verificada: el autor no pudo confirmar que el modelo genera texto correctamente por exceder el límite de memoria de su hardware; existe riesgo de artefactos o fallos en la inferencia.
- Compatibilidad restringida: solo carga en oMLX, no en mlx-lm estándar, y requiere `trust_remote_code`, lo que implica ejecutar código del repositorio.
- Idiomas: los metadatos declaran únicamente coreano; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base incorpora modificaciones de abliteration cuyas implicaciones legales y éticas deben evaluarse por separado.
- Sesgos conocidos: no disponibles en la información proporcionada; la eliminación de rechazo puede amplificar sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación: no cuantificado; sin benchmarks publicados no es posible estimar la fiabilidad factual.
- Descargas y likes a cero en el momento de la consulta: ecosistema de validación prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ8
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Herramienta oMLX: https://github.com/jundot/omlx
