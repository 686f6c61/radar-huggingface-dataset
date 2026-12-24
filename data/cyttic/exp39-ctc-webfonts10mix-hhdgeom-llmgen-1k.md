# cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-1k

## Resumen
El modelo `cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-1k` es un checkpoint de 87,3 millones de parámetros publicado por el autor `cyttic` en Hugging Face. Por el identificador y la estructura del repositorio, el nombre sugiere un modelo de reconocimiento de texto (OCR) basado en CTC entrenado sobre una mezcla de fuentes web ("webfonts10mix") y variantes geométricas ("hhdgeom"), con algún proceso de generación asociado a un LLM ("llmgen-1k"). No obstante, la model card no confirma esta interpretación y no documenta el problema que resuelve, la arquitectura ni los datos de entrenamiento.

La publicación tiene un interés práctico muy limitado para terceros: registra 0 descargas y 0 me gusta en el Hub, la model card es básicamente la plantilla por defecto sin completar, y no se declaran idiomas ni pipeline. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors. La licencia es Creative Commons BY-NC-SA 4.0, lo que impide el uso comercial.

Se documenta esta ficha por trazabilidad del experimento: el autor lo mantiene público como parte de una serie de experimentos numerados ("exp39"), probablemente para uso interno o académico. Cualquier evaluación técnica del modelo requiere contactar con el autor, ya que la información pública disponible es insuficiente para determinar su calidad o utilidad reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere CTC, sin confirmar) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

Otros metadatos del Hub: tamaño del repositorio de 0,3 GB, creado el 2026-10-25 y actualizado el 2026-12-17. El tag `arxiv:1910.09700` aparece en el Hub pero corresponde a la referencia citada en la plantilla de la model card (Lacoste et al., 2019, sobre estimación de emisiones), no a un artículo del modelo.

## Arquitectura y entrenamiento
No hay información publicada sobre la arquitectura. El tamaño de 87,3 M de parámetros es típico de modelos pequeños para tareas específicas como OCR o clasificación/secuencia, pero no se confirma ni la familia (transformer, CNN+CTC, híbrida) ni los componentes. Tampoco se documenta si hay decodificación CTC, si se emplea algún método de ajuste (RLHF, DPO, SFT) ni cómo se generaron los datos.

Respecto a los datos de entrenamiento, el identificador sugiere un conjunto de fuentes tipográficas web ("webfonts10mix") combinado con variantes geométricas ("hhdgeom"), y un protocolo de generación asistida por LLM ("llmgen-1k"), pero todo esto es conjetura basada en el nombre del repositorio. La model card no aporta número de tokens, composición del dataset ni hiperparámetros.

## Capacidades
- No hay capacidades confirmadas en la información disponible.
- No se documenta generación de texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (idiomas: no disponibles).
- No se documentan capacidades especiales (visión, audio, modo de pensamiento).
- No se documenta el pipeline en el Hub, por lo que ni siquiera consta que la tarea sea de texto o imagen.

## Casos de uso
Debido a la ausencia total de documentación en la model card, no es posible detallar casos de uso concretos con garantías. Los escenarios siguientes son meras hipótesis basadas en el nombre del modelo y no deben tomarse como usos recomendados:

- Reconocimiento de texto en documentos con tipografías web variadas: solo si el modelo resultase ser un OCR CTC, podría emplearse para extraer texto de capturas o PDFs con fuentes poco comunes; sin evaluación publicada no se puede garantizar su precisión.
- Investigación en OCR o secuencias etiquetadas: útil como punto de partida para experimentos de un grupo de trabajo que conozca el contexto del autor.
- Reproducción de experimentos de una serie interna ("exp39"): adecuado si otro equipo quiere replicar los resultados desde cero.
- Generación de datos sintéticos de texto: no confirmado; el sufijo "llmgen" podría indicar generación de muestras, pero no hay evidencia.
- Ajuste fino en tareas de reconocimiento de caracteres: posible si se dispusiera de la arquitectura y el preprocesado, que no están documentados.
- Uso educativo sobre licencias y publicación de checkpoints: sirve como caso de estudio de un repositorio sin documentación, no como recurso listo para producción.

Para cualquier otro caso de uso (atención al cliente, generación de código, agentes, etc.) no hay base técnica para recomendarlo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye ninguna sección de evaluación completada (todas las secciones de Evaluation, Results y Testing Data contienen "[More Information Needed]"). Tampoco hay comparaciones con modelos similares, métricas de precisión o curvas de entrenamiento.

## Requisitos de hardware
No se dispone de requisitos oficiales. A partir del tamaño del repo (0,3 GB) y de los pesos en safetensors, las estimaciones meramente orientativas son:

- Inferencia en precisión de punto flotante (FP32): aproximadamente 0,35 GB de VRAM solo para pesos, más memoria de activaciones y sobrecabecera.
- Inferencia en FP16/BF16: aproximadamente 0,18 GB de pesos.
- Cabe en cualquier GPU de consumo razonable (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, siempre que la arquitectura real lo permita.
- No obstante, la VRAM final depende del contexto y del tipo de entradas (texto o imagen), datos no disponibles.
- Opciones de despliegue: no documentadas. No se publican pesos GGUF ni cuantizaciones, por lo que llama.cpp u Ollama no son aplicables directamente sin conversión propia. vLLM o TGI dependerían de que la arquitectura sea compatible, dato desconocido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No es posible establecer una comparativa rigurosa porque no se conoce la tarea ni la arquitectura del modelo. La tabla siguiente resume la información disponible frente a modelos genéricos de tamaño parecido con documentación pública, a modo de referencia:

| Aspecto | Este modelo | Modelo tipo 80-100M documentado (referencia genérica) |
|---|---|---|
| Parámetros | 87,3 M | ~80-100 M |
| Contexto | No disponible | Variable, típicamente 2k-8k |
| Licencia | CC BY-NC-SA 4.0 | Variable (a menudo MIT o Apache 2.0) |
| Idiomas | No disponibles | Declarados en su ficha |
| Benchmarks | Ninguno publicado | Conjuntos habituales publicados |
| Pipeline Hub | No disponible | Declarado |

No se identifican modelos comparables concretos en la información proporcionada; se indica expresamente "no disponible" para la comparativa directa.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. El desconocimiento de los datos de entrenamiento impide evaluar sesgos.
- Riesgo de alucinación: indeterminado; ni siquiera consta que el modelo genere texto.
- Limitaciones de contexto o idioma: sin datos. No se declara ningún idioma soportado.
- Restricción de licencia: la licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas. Cualquier integración en producto o servicio comercial está vetada sin permiso del autor.
- Trazabilidad y reproducibilidad: la model card no está completada (la mayoría de secciones dicen "[More Information Needed]"), no hay articulado ni demostración, y el número de descargas y me gusta es cero, lo que sugiere que no hay una comunidad usando el modelo.
- Idoneidad para producción: no recomendado. Sin evaluación publicada ni documentación de entradas/salidas, usar este modelo en un sistema productivo implica un riesgo elevado de comportamiento inesperado.
- El tag `arxiv:1910.09700` es una plantilla de la model card (calculadora de emisiones), no una referencia técnica del modelo; no debe interpretarse como publicación científica asociada.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-1k
- Perfil del autor en el Hub: https://huggingface.co/cyttic
- Referencia citada en el tag del Hub (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de emisiones mencionada en la plantilla: https://mlco2.github.io/impact
- Paper, repositorio de código, demo y dataset asociados: no disponibles.
