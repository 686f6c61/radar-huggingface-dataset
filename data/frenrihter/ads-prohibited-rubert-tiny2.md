# FrenRihter/ads-prohibited-rubert-tiny2

## Resumen

El modelo `FrenRihter/ads-prohibited-rubert-tiny2` es un clasificador de texto en ruso especializado en detectar contenido publicitario prohibido o sensible. Está construido sobre la arquitectura ruBERT-tiny2, un transformer de tipo BERT destilado y de muy reducido tamano, con 29.194.707 parámetros totales. Lo desarrolla el usuario FrenRihter y se distribuye a través de Hugging Face con pesos en safetensors y una exportación ONNX, lo que facilita su despliegue en entornos de producción con requisitos de latencia bajos.

El modelo resuelve un problema concreto de moderación publicitaria: clasificar textos en tres categorías predefinidas (`alcohol`, `bankruptcy`, `other`). Es decir, identifica anuncios que mencionan alcohol, que hacen referencia a situaciones de quiebra o insolvencia, o que caen en la categoría residual. Este tipo de clasificación es relevante para plataformas de publicidad que deben cumplir con normativas locales y políticas internas sobre contenido restringido.

Su interés principal reside en que combina un tamano muy contenido (apto para CPU y GPUs de consumo) con una tarea de clasificación multilingüe limitada al ruso. Al estar basado en ruBERT-tiny2, hereda las ventajas de eficiencia de los modelos destilados, aunque también sus limitaciones de capacidad de representación. La licencia no está especificada en la información disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (ruBERT-tiny2, transformer destilado) |
| Parametros totales | 29.194.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=256 en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantizacion no documentada) |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ruBERT-tiny2, una variante destilada de BERT para ruso con 29,2 millones de parámetros. Se trata de una arquitectura transformer encoder estándar adaptada a clasificación de secuencias mediante una cabeza de clasificación sobre el token `[CLS]`. El ejemplo de uso de la model card emplea tokenización con `padding`, `truncation` y `max_length=256`, lo que sugiere que el entrenamiento se realizó con secuencias de hasta 256 tokens, aunque la longitud máxima de contexto del modelo base no se detalla.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. La model card menciona que las métricas, pruebas de carga e informe se encuentran en un repositorio de GitHub del proyecto, pero el enlace no está incluido en la información proporcionada. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; se trata de un ajuste fino convencional de un encoder BERT para clasificación.

## Capacidades

- Clasificación de texto en ruso en tres clases: `alcohol`, `bankruptcy`, `other`.
- Detección de contenido publicitario potencialmente prohibido o restringido.
- Inferencia eficiente en CPU y GPU gracias a su reducido tamano (29,2 M de parámetros).
- Exportación ONNX lista para despliegue en entornos de producción con FastAPI u otros servidores.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada exclusivamente al ruso.

## Casos de uso

- Moderación de anuncios en plataformas publicitarias: el modelo clasifica textos de anuncios en ruso para marcar automáticamente aquellos que mencionan alcohol o quiebra, permitiendo a los revisores humanos priorizar casos ambiguos.
- Filtrado previo en pipelines de publicación de anuncios: integrado como paso de clasificación antes de la revisión manual, reduce el volumen de anuncios que llegan a revisión al descartar o marcar automáticamente los que caen en categorías prohibidas.
- Cumplimiento normativo en mercados rusoparlantes: permite a plataformas de publicidad verificar que los creativos no infringen restricciones legales locales sobre promoción de alcohol o referencias a insolvencia.
- Enrutamiento de contenido en marketplaces: clasificar descripciones de productos o servicios para dirigirlos a colas de revisión específicas según la categoría detectada.
- Análisis de corpus publicitarios: procesar grandes volúmenes de anuncios históricos para auditar cuántos contienen contenido restringido y generar informes de cumplimiento.
- Despliegue en entornos con recursos limitados: al ser un modelo de 29 M de parámetros exportable a ONNX, puede ejecutarse en servidores sin GPU o en dispositivos periféricos con latencia baja, integrándose en servicios FastAPI existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas y el informe se encuentran en un repositorio de GitHub del proyecto, pero el enlace no está incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 (29,2 M de parámetros, aproximadamente 117 MB solo de pesos, más activaciones y overhead). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier modelo con al menos 2 GB de VRAM es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en Raspberry Pi o entornos embebidos con la exportación ONNX.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, FastAPI (mencionado en la model card), y potencialmente llama.cpp no aplica por ser un modelo encoder. vLLM y TGI no están orientados a clasificación de texto con BERT, aunque podrían adaptarse.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamano del modelo, se espera latencia de milisegundos en CPU para secuencias de 256 tokens, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrenRihter/ads-prohibited-rubert-tiny2 | 29,2 M | no disponible (ejemplo con 256) | Clasificación de anuncios prohibidos (ru) | no disponible | Hugging Face |
| cointegrated/rubert-tiny2 | 29,2 M | 512 tokens (BERT estándar) | Modelo base ruso, sin ajuste específico | MIT (habitual en el modelo base) | Hugging Face |
| DeepPavlov/rubert-base-cased | 178 M | 512 tokens | Modelo base ruso, sin ajuste específico | Apache 2.0 (habitual) | Hugging Face |

La comparativa se limita a modelos base rusos de referencia, ya que no se dispone de información sobre otros clasificadores específicos de anuncios prohibidos en ruso con los que comparar directamente. El modelo aquí descrito es un ajuste fino de ruBERT-tiny2 para una tarea concreta, por lo que su rendimiento en esa tarea no es comparable con los modelos base sin ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un ajuste fino sobre ruBERT-tiny2, puede heredar sesgos del corpus de entrenamiento original, pero no se especifican.
- Riesgo de alucinación: bajo en el sentido de que es un clasificador, no un generador; sin embargo, puede producir clasificaciones erróneas en textos ambiguos o fuera de dominio.
- Limitaciones de contexto: el ejemplo de uso trunca a 256 tokens; textos más largos pueden perder información relevante. No se documenta la longitud máxima real del modelo.
- Limitaciones de idioma: solo ruso. No soporta otros idiomas, lo que restringe su uso a mercados rusoparlantes.
- Restricciones de licencia: la licencia no está especificada, lo que impide determinar si el uso comercial está permitido. Es un riesgo importante para producción.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere que no ha sido validado por la comunidad. No se han publicado métricas en la información disponible, por lo que no se puede evaluar su calidad real.
- El repositorio tiene un tamano de 0,3 GB, coherente con los pesos en safetensors y ONNX, pero no se detalla la versión de ONNX ni su optimización.

## Enlaces

- Hugging Face: https://huggingface.co/FrenRihter/ads-prohibited-rubert-tiny2
- Repositorio GitHub del proyecto: no disponible en la información proporcionada (la model card menciona un enlace pero no lo incluye).
- Paper de ruBERT-tiny2: no disponible en la información proporcionada.
- Demo: no disponible.
