# axiomorph-research/Axiomorph-Detect-v1

## Resumen

Axiomorph-Detect-v1 es un clasificador binario de texto para la deteccion de contenido generado por IA, desarrollado por axiomorph-research y publicado el 20 de diciembre de 2026. Se construye sobre el modelo base answerdotai/ModernBERT-large (Apache-2.0) mediante fine-tuning, con 395,8 millones de parametros y una ventana de contexto de 8.192 tokens. Su tarea es etiquetar texto como humano (clase 0) o generado por IA (clase 1), cubriendo tanto prosa como codigo fuente.

El modelo resulta relevante porque la deteccion de texto IA en codigo y en idiomas distintos del ingles suele ser debil en los detectores publicos: segun la propia model card, Axiomorph-Detect-v1 obtiene en RAID Source Code un AUROC de 0,9841 frente a 0,5210 de desklib y 0,6994 de fakespot, y en aleman y checo AUROC de 0,9952 y 0,9894 respectivamente. Ademas se distribuye sin codigo personalizado (trust_remote_code=False) y con pesos en safetensors, lo que facilita su despliegue en entornos de produccion.

Segun la model card, existe una version posterior, Axiomorph-Detect-v2 (1B, Apache-2.0, contexto de 8.192 tokens), con veredictos calibrados de tres clases (ALLOW, ESCALATE, BLOCK) y localizacion de fragmentos en documentos mixtos. Axiomorph-Detect-v1 se posiciona como la variante compacta para CPU y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, fine-tune de answerdotai/ModernBERT-large) |
| Parametros totales | 395.833.346 (~395,8 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (max_length de entrenamiento/evaluacion en la model card: 1.024 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | en, de, cs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: libreria transformers (requiere transformers >= 4.48.0), pipeline text-classification, tamano del repositorio 1,6 GB, etiquetas adicionales de despliegue text-embeddings-inference y endpoints_compatible.

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT-large: un transformer encoder denso de 395,8 millones de parametros con ventana de contexto de 8.192 tokens, adaptado para clasificacion binaria de texto (0 = humano, 1 = IA). La cabecera de clasificacion se anade sobre el backbone de ModernBERT y el artefacto publicado incluye unicamente pesos safetensors y ficheros de configuracion, sin codigo remoto.

La model card indica que la evaluacion se realizo en frio desde safetensors en bfloat16 con max_length=1024 sobre particiones de test estrictamente reservadas, sin solapamiento de documentos fuente ni de autores con los datos de entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (en un clasificador de este tipo no es lo habitual). La model card recomienda, para documentos largos con secciones mixtas, puntuar ventanas solapadas de 512 tokens para mejorar la sensibilidad a pasajes localizados.

## Capacidades

- Clasificacion binaria de texto: etiqueta humano (0) o IA (1) con puntuacion de probabilidad.
- Deteccion en prosa y en codigo fuente, con rendimiento destacado en este ultimo segun los benchmarks publicados.
- Soporte multilingue en ingles, aleman y checo.
- Manejo de documentos de hasta 8.192 tokens, con recomendacion de ventanas solapadas de 512 tokens para documentos mixtos.
- Integracion directa con el pipeline text-classification de transformers y compatibilidad anunciada con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en foros y plataformas: aplicar el clasificador a publicaciones y comentarios para marcar posible texto generado por IA, usando un umbral estricto (por ejemplo P(AI) >= 0,80) cuando el coste de un falso positivo sea alto.
- Control de codigo en repositorios y revisiones: el modelo alcanza AUROC 0,9841 en RAID Source Code, por lo que puede integrarse en pipelines de CI/CD para senalar ficheros o fragmentos de codigo con alta probabilidad de generacion automatica.
- Verificacion de articulos en medios y editoriales: puntuar borradores o piezas recibidas antes de publicacion, aprovechando la ventana de 8.192 tokens para el documento completo o ventanas de 512 tokens para localizar pasajes.
- Analisis de trabajos academicos: uso como senal preliminar en revisiones de integridad, siempre acompanado de evaluacion humana, dado que la model card prohibe explicitamente usarlo como evidencia unica en decisiones academicas.
- Deteccion en entornos multilingues europeos: aplicable a contenidos en aleman y checo, donde los benchmarks publicados muestran AUROC de 0,9952 y 0,9894 y tasas de falsos positivos de 0,00% a 0,5.
- Procesado en CPU y edge: con 395,8 millones de parametros y una arquitectura encoder, puede ejecutarse sin GPU en servicios de bajo coste o en dispositivos locales para filtrado previo de contenido.
- Analisis forense de documentos: combinado con puntuacion por ventanas solapadas, permite estimar que proporciones de un documento largo son sospechosas de generacion automatica.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados desde safetensors en bfloat16 con max_length=1024:

| Benchmark | desklib/ai-text-detector-v1.01 | fakespot-ai/roberta-base | TrustSafeAI/RADAR-Vicuna-7B | Axiomorph-Detect-v1 |
|---|---|---|---|---|
| RAID Val All (8.356 docs), AUROC / TPR@1%FPR | 0,9698 / 73,2% | 0,9817 / 81,9% | 0,9138 / 27,3% | 0,9876 / 89,8% |
| RAID Clean (2.460 docs), AUROC / TPR@1%FPR | 0,9877 / 90,8% | 0,9903 / 89,7% | 0,9492 / 43,3% | 0,9936 / 95,6% |
| RAID Adversarial (5.896 docs), TPR@1%FPR | 68,4% | 78,8% | 21,1% | 87,9% |
| RAID Paraphrased (848 docs), AUROC / TPR@1%FPR | 0,9670 / 70,9% | 0,9849 / 78,1% | 0,8941 / 24,9% | 0,9696 / 46,4% |
| RAID Source Code (2.025 docs), AUROC / H-FPR@0,5 | 0,5210 / 99,6% | 0,6994 / 89,7% | 0,5695 / 95,8% | 0,9841 / 0,31% |
| RAID German (2.120 docs), AUROC / H-FPR@0,5 | 0,9421 / 12,7% | 0,9504 / 4,3% | 0,8845 / 4,7% | 0,9952 / 0,00% |
| RAID Czech (2.120 docs), AUROC / H-FPR@0,5 | 0,9403 / 14,7% | 0,9119 / 8,9% | 0,7422 / 6,6% | 0,9894 / 0,00% |
| MAGE OOD-GPT, AUROC / TPR@1%FPR | 0,9876 / 86,4% | 0,9789 / 82,1% | 0,8737 / 10,1% | 0,9689 / 63,8% |

La model card menciona tambien dos lineas base adicionales (Hello-SimpleAI/chatgpt-detector-roberta y openai-community/roberta-large-openai-detector) con AUROC de 0,7347 y 0,8206 en RAID Val All y de 0,4093 y 0,4226 en RAID Source Code. Axiomorph-Detect-v1 es inferior a fakespot-ai/roberta-base en RAID Paraphrased (AUROC 0,9696 frente a 0,9849) y en MAGE OOD-GPT (0,9689 frente a 0,9789).

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,8 GB para los pesos mas overhead de activaciones; al tratarse de un encoder de 395,8 M de parametros, es viable en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4070, RTX 4090, L4, A10G, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien se puede ejecutar en CPU con latencias aptas para procesado por lotes.
- Opciones de despliegue: transformers (pipeline y AutoModelForSequenceClassification), text-embeddings-inference segun las etiquetas del Hub, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAID Val All AUROC | RAID Source Code AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiomorph-Detect-v1 | 395,8 M | 8.192 | 0,9876 | 0,9841 | Apache-2.0 | Hugging Face |
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | 0,9698 | 0,5210 | no disponible | Hugging Face |
| fakespot-ai/roberta-base | no disponible | no disponible | 0,9817 | 0,6994 | no disponible | Hugging Face |
| TrustSafeAI/RADAR-Vicuna-7B | ~7 B (inferido del nombre) | no disponible | 0,9138 | 0,5695 | no disponible | Hugging Face |

La model card cita ademas Axiomorph-Detect-v2 (1B, Apache-2.0, contexto de 8.192 tokens, veredictos de tres clases), que seria la alternativa dentro de la misma familia para casos donde se requiera localizacion de fragmentos o mayor recall en texto parafraseado.

## Limitaciones y advertencias

- Las predicciones son estimaciones estadisticas y no deben usarse como evidencia unica en decisiones academicas, legales, de contratacion o disciplinarias.
- Texto humano muy editado con IA o plantillas formulaicas pueden obtener puntuaciones elevadas en torno a P(AI) = 0,50; con alto coste de falsos positivos debe subirse el umbral (la model card sugiere P(AI) >= 0,80 para flujos de alta precision).
- Cobertura linguistica limitada a ingles, aleman y checo; es necesario recalibrar umbrales antes de usar en otros idiomas y en fragmentos muy cortos (se recomiendan 60 o mas palabras para sensibilidad plena).
- Regimenes de baja senal: resumenes extractivos muy fieles a noticias humanas y verso creativo estructurado tienden a clasificarse como humano de forma conservadora.
- Rendimiento inferior a fakespot-ai/roberta-base en RAID Paraphrased y MAGE OOD-GPT, por lo que el texto parafraseado con IA sigue siendo un punto debil relativo.
- La ventana de evaluacion declarada es de 1.024 tokens, aunque el contexto del backbone sea de 8.192; el comportamiento mas alla de 1.024 tokens no esta validado en los benchmarks publicados.
- Licencia Apache-2.0: permite uso comercial sin restricciones copyleft, con las obligaciones habituales de atribucion y aviso.
- Existe una version posterior (v2) recomendada por los propios autores para nuevos desarrollos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Detect-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Version posterior: https://huggingface.co/axiomorph-research/Axiomorph-Detect-v2
- Demo interactiva: https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-v1-Demo
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
- Red social: @axiomorph-research.bsky.social (Bluesky)
