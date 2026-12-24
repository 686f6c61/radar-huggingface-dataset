# cyttic/exp42-ctc-b3-p0ft-k3p-seed43

## Resumen

`exp42-ctc-b3-p0ft-k3p-seed43` es un checkpoint experimental publicado por el usuario cyttic dentro de una serie de pruebas internas denominadas "exp42". El modelo se describe en su model card como un "vit CTC reader" (lector basado en Vision Transformer con entrenamiento CTC) destinado al reconocimiento de texto manuscrito en imágenes, inicializado mediante un finetune desde `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y entrenado con 83 líneas reales del dataset Pinkas repartidas en 3 páginas de adaptación.

El interés técnico del modelo no está en una nueva arquitectura ni en una contribución metodológica general, sino en documentar un resultado de adaptación de dominio sobre escritura histórica multilingüe. Sus métricas de desarrollo son CER 0,4513 y WER 0,9523 sobre 3 páginas (108 líneas, greedy decoding), lo que indica un rendimiento muy limitado y lo sitúa como un artefacto de investigación más que como un modelo listo para producción.

El repositorio, subido el 1 de diciembre de 2026 y actualizado el 17 del mismo mes, contiene 0,3 GB de pesos en safetensors, 87.279.756 parámetros totales y licencia CC-BY-NC-SA-4.0, lo que restringe completamente su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) como codificador visual con decodificación CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de tokens de texto; la entrada es imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como "vit CTC reader", lo que corresponde a un codificador visual del tipo Vision Transformer cuya salida se decodifica mediante Connectionist Temporal Classification (CTC) para alinear secuencias de caracteres o unidades lingüísticas con las regiones de la imagen. El checkpoint no se entrenó desde cero: parte de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y aplica un finetune específico sobre escritura manuscrita del dataset Pinkas.

La particularidad del run `b3_k3_s43` es el régimen de entrenamiento: 83 líneas reales distribuidas en 3 páginas de adaptación, con semilla 43. Los datos proceden de *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), orientado a reconocimiento de escritura manuscrita histórica en scripts hebreos. No se reportan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de refuerzo por retroalimentación humana (RLHF o DPO); en esta familia de modelos CTC no es habitual.

El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y un log de entrenamiento, lo que facilita reproducir la evaluación, aunque no se describen detalles de data augmentation, resolución de entrada ni esquema de preprocesado más allá de la mención a páginas con contraste estirado.

## Capacidades

- Reconocimiento óptico de caracteres manuscritos mediante decodificación CTC sobre imágenes de línea de texto.
- Trancripción de líneas de manuscritos históricos del dataset Pinkas, con entrenamiento específico en 3 páginas de adaptación.
- Procesamiento de entrada en formato de imagen con contraste estirado (contrast-stretched), según la evaluación de desarrollo.
- No dispone de generación de texto libre ni de interfaz conversacional.
- No dispone de tool calling, function calling ni soporte de agentes.
- No se reporta soporte multilingüe formal; los idiomas no están documentados en el Hub.
- No incluye modo de razonamiento, visión generalista, audio ni otras modalidades más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo puede ejecutarse sobre escaneos de líneas de texto para obtener transcripciones iniciales, con la salvedad de que el WER de 0,9523 obliga a revisión humana.
- Pretratamiento de corpus en proyectos de humanidades digitales: usar las predicciones como hipótesis para un pipeline de OCR asistida, aprovechando la alineación CTC para saber qué regiones son inciertas.
- Línea base de comparación en experimentos de adaptación de dominio: el checkpoint fija una referencia reproducible (semilla 43, 83 líneas, 3 páginas) para medir cuánto mejora un adapter o un finetune completo sobre la misma partición.
- Investigación sobre eficiencia de datos: con solo 83 líneas de adaptación el modelo sirve para estudiar la curva de aprendizaje en reconocimiento de escritura con datos escasos.
- Generación de etiquetas débiles para entrenar modelos posteriores: las transcripciones del modelo pueden usarse para preetiquetar líneas adicionales y filtrar después con heurísticas de confianza CTC.
- Auditoría de métricas en reproducción: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que permite verificar las cifras reportadas y usarlo como plantilla de evaluación de otros checkpoints de la serie exp42.

## Benchmarks y rendimiento

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev (contrast-stretched) | 3 | 108 | Greedy | 0,4513 | 0,9523 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,28 millones de parámetros en FP16, los pesos ocupan aproximadamente 175 MB, por lo que la inferencia cabe cómodamente en cualquier GPU consumer reciente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; no requiere A100, H100 ni aceleradores de datacenter.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050, RTX 2060, RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: inferencia en PyTorch con timm o transformers para ViT y la capa CTC; exportación a ONNX también es viable. No se reporta soporte ni conversión a GGUF, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k3p-seed43 | 87,28 M | no disponible (entrada imagen) | CER 0,4513 / WER 0,9523 en dev propio | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas, 0 likes |
| exp39-ctc-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como checkpoint base |
| Otros lectores CTC de línea manuscrita del mismo autor (serie exp42) | no disponible | no disponible | no disponible | CC-BY-NC-SA-4.0 presumiblemente | Referenciados de forma implícita en la serie |

La información disponible no permite construir una comparativa cuantitativa sólida con alternativas externas de la misma tarea (como TrOCR o modelos de lectura de manuscritos hebreos), porque no se aportan cifras de esos sistemas en la model card.

## Limitaciones y advertencias

- Rendimiento muy bajo en dev: CER 0,4513 y WER 0,9523 implican que casi la mitad de los caracteres y prácticamente todas las palabras se reconocen mal en el conjunto de desarrollo; no es apto para producción sin revisión humana.
- Riesgo de sobreajuste y sobreconfianza: 83 líneas de adaptación son insuficientes para generalizar a documentos fuera del corpus Pinkas o con tipografía y contraste distintos.
- Sesgos conocidos: no disponible en la información proporcionada; el dominio de entrenamiento se limita a manuscritos hebreos del dataset Pinkas.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe explícitamente el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además obliga a atribución.
- Advertencia sobre metadatos: el Hub no declara idiomas, pipeline ni tipo de cuantización, lo que dificulta el uso automatizado en pipelines estándar de inferencia.
- Buena práctica de reproducibilidad: las métricas provienen de 3 páginas y de un único seed, por lo que la varianza es potencialmente alta; conviene reevaluar con particiones más grandes antes de extraer conclusiones.
- El modelo no ofrece interfaz de chat ni prompt de texto, por lo que no se puede usar como modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p-seed43
- Checkpoint base referenciado: cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k (enlace directo no disponible en la información proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); el URL concreto no está incluido en la model card
- Artefactos del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (accesibles en la URL de Hugging Face)
