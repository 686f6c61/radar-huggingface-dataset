# husnainbinmunawar/docfusion-multimodal-experimental

## Resumen

DocFusion Multimodal Structured Extraction es un modelo experimental y de muy pequeño tamaño (71.568 parámetros según los pesos en safetensors) publicado por el usuario husnainbinmunawar. No es un modelo de lenguaje generativo ni un OCR: es un extractor de características derivadas que combina geometría normalizada de elementos de página, estadísticas de celdas OCR/PDF y estadísticas de recortes de imagen de la página original para resolver tres tareas de análisis de documentos: clasificación de layout/entidad en 11 clases, puntuación del orden de lectura y predicción de relaciones por pares.

El modelo se entrenó a partir de un shard real de DocLayNet v1.2 y posteriormente se refinó la cabeza de relaciones con las anotaciones reales de pares de entrenamiento, manteniendo congelados el encoder y las cabezas de entidad y orden. Según la model card, este refinamiento preserva la exactitud de entidad (0,8383) y eleva la exactitud de relación de 0,9610 a 0,9655 en el split de test disjunto por documento. El autor insiste en que se trata de evidencia de investigación acotada y no de un motor OCR, un enlazador semántico de entidades ni un parser de documentos listo para producción.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 91 descargas y 0 likes, sin pipeline declarado y con un repositorio de 0,0 GB que solo contiene pesos y características numéricas derivadas, no imágenes, PDFs ni texto OCR. Resulta útil como referencia metodológica para quien trabaje en layout analysis y extracción estructurada, pero no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor de características derivadas multimodal (geometría + estadísticas OCR/PDF + estadísticas de recortes de imagen) con tres cabezas: layout/entidad (11 clases), orden de lectura y relaciones por pares |
| Parametros totales | 71.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CDLA-Permissive-1.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un modelo compacto de fusión que combina tres fuentes de señal: geometría normalizada de los elementos de la página, estadísticas agregadas de celdas OCR/PDF y estadísticas de recortes de imagen de la página de origen. Sobre esa representación fusionada se montan tres cabezas independientes: una de clasificación de layout/entidad en 11 clases, una de puntuación del orden de lectura y una de predicción de relaciones por pares. No se trata de un transformer generativo ni de un modelo de lenguaje; el recuento de 71.568 parámetros es coherente con un cabezal ligero sobre características precalculadas.

El entrenamiento parte de un shard real de DocLayNet v1.2 y se completa con un refinamiento de la cabeza de relaciones sobre las anotaciones reales de pares, con el encoder y las cabezas de entidad y orden congelados. La model card documenta dos candidatos de barrido de balance suave (V3): el primero con potencia de frecuencia inversa 0,25 y gamma focal 0,5, 400 épocas y semilla 20261211, que logra exactitud de entidad 0,8596, macro-F1 0,4774, Kendall tau de orden de lectura 0,6482 y exactitud de relación 0,9646; el segundo con la misma configuración alcanza 0,8596 de entidad, macro-F1 0,4838, Kendall tau 0,6474 y relación 0,9628. Ambos candidatos pasaron una recarga independiente con hashes SHA-256 de checkpoint y de parámetros publicados. Un segundo barrido más suave fue rechazado por regresión en relación y entidad, y el resultado negativo se conserva en el registro público.

## Capacidades

- Clasificación de layout y entidad de elementos de documento en 11 clases.
- Puntuación del orden de lectura de los elementos de página (Kendall tau reportado).
- Predicción de relaciones por pares entre elementos del documento.
- Fusión de características geométricas, estadísticas OCR/PDF y estadísticas de recortes de imagen.
- Verificación de integridad mediante hashes de checkpoint y de parámetros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Investigación en layout analysis: usar el modelo como referencia reproducible para comparar estrategias de fusión de características geométricas y de imagen en documentos, dado que el autor publica manifiesto de entrenamiento y artefactos de evaluación.
- Prototipado de pipelines de extracción estructurada: emplear las tres cabezas como señal auxiliar para clasificar elementos de página y estimar su orden de lectura antes de integrar un OCR o un parser semántico externo.
- Auditoría de metodología: replicar el protocolo de barrido de balance suave (potencia de frecuencia inversa y gamma focal) sobre otros shards de DocLayNet para validar la estabilidad de las métricas reportadas.
- Estudio de resultados negativos: analizar el candidato rechazado por regresión en relación y entidad como caso documentado de selección de hiperparámetros en tareas de extracción de relaciones.
- Validación de integridad de artefactos: utilizar los hashes SHA-256 de checkpoint y de parámetros como ejemplo de verificación de recarga independiente en flujos de investigación reproducibles.
- Docencia y formación: ilustrar con un modelo de 71.568 parámetros cómo se diseña una arquitectura multi-cabeza ligera sobre características derivadas sin recurrir a un LLM.
- No se recomienda su uso como motor OCR, enlazador semántico de entidades ni parser de PDF en producción, tal como advierte el propio autor.

## Benchmarks y rendimiento

| Metrica | Base | Candidato V3 (experimento 1795730759) | Candidato V3 (experimento 1796501095) |
|---|---|---|---|
| Exactitud de entidad | 0,8383 | 0,8596 | 0,8596 |
| Macro-F1 | 0,4742 | 0,4774 | 0,4838 |
| Kendall tau (orden de lectura) | 0,6392 | 0,6482 | 0,6474 |
| Exactitud de relación | 0,9610 | 0,9646 | 0,9628 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las específicas del dominio de layout y relaciones reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamaño de 71.568 parámetros y un repositorio de 0,0 GB; no se dispone de medición oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también es viable en CPU.
- Opciones de despliegue: al ser un modelo pytorch con pesos safetensors, se puede cargar con PyTorch estándar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocFusion Multimodal Experimental | 71.568 | No aplica | Layout, orden de lectura y relaciones | CDLA-Permissive-1.0 | Hugging Face (91 descargas) |
| LayoutLMv3 | No disponible en la información proporcionada | No disponible | Layout y comprensión de documentos | No disponible | No disponible |
| DiT (Document Image Transformer) | No disponible en la información proporcionada | No disponible | Análisis de layout | No disponible | No disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparativa se limita a la categoría de tarea y no a rendimiento medido.

## Limitaciones y advertencias

- El propio autor declara que el modelo es una evidencia de investigación acotada y no un motor OCR, un enlazador semántico de entidades ni un parser de documentos de producción.
- El repositorio contiene únicamente características numéricas derivadas y pesos; no se redistribuyen imágenes, PDFs ni texto OCR, lo que limita la reproducibilidad completa del pipeline.
- El estado de la matriz científica es NEEDS_IMPROVEMENT según el registro del autor.
- El macro-F1 es bajo (en torno a 0,47-0,48) pese a la exactitud de entidad reportada, lo que sugiere un desequilibrio de clases relevante en la tarea de 11 clases.
- No hay idiomas declarados ni capacidades multilingües verificadas.
- No se documentan sesgos conocidos ni tasas de alucinación; al no ser un modelo generativo, el riesgo de alucinación textual no aplica, pero sí el de predicciones erróneas en relaciones y orden de lectura.
- La licencia CDLA-Permissive-1.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del dataset de origen DocLayNet antes de integrarlo.
- El recuento de 71.568 parámetros y el tamaño de 0,0 GB del repositorio indican un artefacto muy pequeño; no debe interpretarse como un modelo de lenguaje ni como un sistema de extracción autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-multimodal-experimental
- Dataset de origen DocLayNet: https://github.com/DS4SD/DocLayNet
- Licencia de DocLayNet: https://github.com/DS4SD/DocLayNet/blob/main/LICENSE
- Research Lab (historial del proyecto): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-04-docfusion
- Registro machine-readable del portfolio: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluación V3: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/docfusion_raw_image_evaluation.json
- Evaluación del candidato: ./evaluation.json (relativo al repositorio del modelo)
- Manifiesto de entrenamiento: ./training_manifest.json (relativo al repositorio del modelo)
- Verificación independiente: ./docfusion_mild_balance_verification.json (relativo al repositorio del modelo)
