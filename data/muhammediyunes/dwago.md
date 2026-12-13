# muhammediyunes/dwago

## Resumen

Dwago es un modelo de clasificación de texto desarrollado por el usuario independiente muhammediyunes y publicado en Hugging Face bajo el identificador `muhammediyunes/dwago`. Está entrenado desde cero (trained-from-scratch) y orientado a tareas de inferencia de lenguaje natural (NLI), clasificación de intenciones, moderación de contenido y toma de decisiones. Con aproximadamente 30,3 millones de parámetros, se sitúa en la gama de modelos compactos tipo encoder, adecuado para despliegues con recursos limitados y baja latencia.

El modelo se distribuye en formato PyTorch con pesos safetensors (tamaño de repositorio de 0,8 GB) y declara soporte multilingüe con especial énfasis en inglés. Su acceso está restringido (gated): es necesario aceptar las condiciones en la página de Hugging Face antes de poder descargarlo. La licencia, denominada `dwago-evaluation-license`, es una licencia propia ("other") que no equivale a las licencias open source estándar, por lo que conviene revisar sus términos antes de cualquier uso comercial.

La relevancia de este modelo radica en su enfoque especializado: en lugar de competir como modelo generativo generalista, se posiciona como un clasificador pequeño y entrenado específicamente para tareas de decisión y moderación. No obstante, la información pública disponible es muy escasa (0 descargas, 0 likes en el momento de la consulta) y no se han publicado detalles sobre arquitectura interna, dataset de entrenamiento ni resultados de benchmarks, lo que limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo encoder de clasificación de texto, entrenado desde cero) |
| Parametros totales | 30.337.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | multilingual, en |
| Licencia | dwago-evaluation-license (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. Los metadatos indican que está implementado en PyTorch, que se distribuye con pesos safetensors y que ha sido "trained-from-scratch", es decir, no es un fine-tuning de un modelo base conocido, sino un entrenamiento desde inicialización aleatoria. El pipeline declarado es `text-classification`, con etiquetas de tarea que incluyen inferencia de lenguaje natural, clasificación de intenciones, moderación y toma de decisiones. Por el número de parámetros (30,3 M), encaja en la familia de encoders compactos tipo BERT-small o DistilBERT, aunque no se confirma la arquitectura exacta.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Al ser un modelo de clasificación, no aplica la decodificación generativa. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye aquí.

## Capacidades

- Clasificación de texto: tarea principal del modelo, con etiquetas declaradas para NLI, clasificación de intenciones y moderación de contenido.
- Inferencia de lenguaje natural (NLI): determinación de relaciones entre pares de frases (implicación, contradicción, neutralidad), según los tags del repositorio.
- Clasificación de intenciones: útil para enrutamiento de consultas en asistentes y sistemas de diálogo.
- Moderación de contenido: etiquetado de textos según categorías de riesgo, según los tags declarados.
- Toma de decisiones: tag que sugiere uso como componente de clasificación en pipelines de decisión automatizada.
- Multilingüe con foco en inglés: los metadatos declaran `multilingual` y `en`, aunque no se detalla la lista de idiomas ni la cobertura real.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking"; al ser un clasificador, estas capacidades no aplican.

## Casos de uso

- Moderación de comentarios en plataformas: el modelo puede clasificar textos entrantes en categorías de riesgo antes de publicarlos, aprovechando su tamaño reducido para procesar grandes volúmenes con coste bajo.
- Enrutamiento de intenciones en chatbots: clasificar la consulta del usuario en una intención predefinida permite derivar la conversación al flujo o servicio adecuado sin invocar un modelo generativo grande.
- Filtrado de spam y abuso en foros: integrado como paso previo a la publicación, clasifica mensajes sospechosos para revisión humana, reduciendo la carga de moderadores.
- Detección de contradicciones en bases de conocimiento: usando la tarea NLI, comparar pares de afirmaciones para señalar inconsistencias en documentación o FAQs.
- Clasificación de tickets de soporte: asignar automáticamente categorías (facturación, técnico, reclamación) a partir del texto del ticket, con latencia baja en CPU.
- Preetiquetado en pipelines de anotación: generar etiquetas preliminares que los anotadores humanos revisan, acelerando la construcción de datasets supervisados.
- Componente de decisión en sistemas embebidos: al tener 30 M de parámetros, puede ejecutarse en dispositivos con recursos limitados para clasificación local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,3 M de parámetros en fp32, los pesos ocupan aproximadamente 121 MB; en fp16, unos 61 MB; en int8, unos 30 MB. La memoria adicional depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, T4, A10 o A100 pueden ejecutarlo con holgura. Para lotes grandes, una GPU con más memoria mejora el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1-2 GB de VRAM libre, e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors, puede servirse con TorchServe, FastAPI + transformers, o exportarse a ONNX Runtime para inferencia optimizada. No se documentan variantes GGUF, por lo que llama.cpp/Ollama no están soportados de forma nativa sin conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dwago (muhammediyunes) | 30,3 M | no disponible | Clasificación de texto (NLI, intenciones, moderación) | dwago-evaluation-license (other, gated) | Hugging Face, acceso restringido |
| DistilBERT base | 66 M | 512 tokens | Clasificación/generación encoder | Apache 2.0 | Hugging Face, abierto |
| MiniLM-L6 | 22,7 M | 512 tokens | Clasificación/sentence embeddings | Apache 2.0 | Hugging Face, abierto |
| DeBERTa-v3-small | 44 M | 512 tokens | Clasificación/NLI | MIT | Hugging Face, abierto |

La comparación se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados de dwago que permitan contrastar rendimiento. Frente a las alternativas citadas, dwago presenta una licencia restrictiva y acceso gated, lo que reduce su atractivo frente a modelos abiertos con licencias permisivas, a menos que su rendimiento específico en las tareas declaradas lo justifique (extremo no verificable con la información disponible).

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card detallada, paper ni resultados de evaluación, lo que impide validar su calidad y comportamiento.
- Sesgos conocidos: no disponibles; al entrenarse desde cero sin dataset documentado, el riesgo de sesgos no cuantificados es alto.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traslada a falsos positivos/negativos en las etiquetas, no a generación de texto; no obstante, la calibración es desconocida.
- Limitaciones de contexto e idioma: se desconoce la longitud máxima de secuencia y la cobertura real multilingüe; el foco declarado es el inglés.
- Restricciones de licencia: la `dwago-evaluation-license` es una licencia propia etiquetada como "other"; no se garantiza uso comercial libre y debe revisarse antes de producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede bloquear automatizaciones y despliegues en CI/CD sin gestión de tokens.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte, el mantenimiento futuro es incierto.
- Uso en producción: no recomendable sin una evaluación propia sobre datos representativos del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammediyunes/dwago
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
