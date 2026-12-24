# ChangluGuo/GeneFlowV2

## Resumen

GeneFlowV2 es un modelo generativo de difusión por flow matching (image-to-image) desarrollado por Changlu Guo y colaboradores (con afiliaciones en Dinamarca y Reino Unido según la autoría del paper), presentado en ICLR 2027. Resuelve un problema específico de patología computacional: generar y editar imágenes de histología H&E condicionadas por perfiles de expresión de ARN, incluyendo edición contrafactual (modificar un patrón de expresión génica y observar el cambio morfológico resultante en la imagen). Es relevante ahora porque aborda la brecha entre imagen y transcriptómica espacial, un campo en rápido crecimiento con datasets públicos como Xenium y HEST-1K.

El modelo se distribuye como checkpoints PyTorch (repo de 6,0 GB) entrenados en cuatro configuraciones: C1 (282 genes), C2 (382 genes), P1 (5.006 genes, conversión H&E-to-RNA) y HEST-1K (377 genes). La arquitectura combina flow matching con cross-attention enrutada por expresión (K = 128 genes enrutados) y un objetivo de ranking matched-versus-shuffled de ARN. No es un LLM ni un modelo de lenguaje: es un modelo de imagen médica condicionado por datos biológicos, y su nombre interno en el código es `geneflowv4` / `GeneFlowV4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching image-to-image con cross-attention enrutada por expresión (K = 128 genes enrutados); configurada mediante `model_config` del repo |
| Parametros totales | No disponible en la model card (los `.pt` incluyen `model_config`, estado EMA y estado del optimizador) |
| Parametros activos | No procede: no es un modelo MoE |
| Longitud de contexto | No aplicable; entrada de parches H&E de 256×256 RGB en rango [0, 1] |
| Tipos de cuantizacion | No disponible; el entrenamiento usa bfloat16 AMP y los checkpoints se publican en `.pt` sin cuantizar |
| Idiomas soportados | No aplica: modelo de imagen médica; no hay datos de idioma |
| Licencia | MIT para código y checkpoints C1, C2 y P1; el checkpoint HEST-1K queda sujeto además a CC BY-NC-SA 4.0 de HEST-1k; los evaluadores UNI2-h bajo CC BY-NC-ND 4.0 (investigación no comercial) |
| Formato de pesos | `.pt` (PyTorch), con `ema_model_state_dict`, `model_config`, `geneflowv4_config.json` y `gene_names.json` por carpeta |

## Arquitectura y entrenamiento

GeneFlowV2 es un modelo de flow matching para traducción imagen-a-imagen con condicionamiento biológico. La innovación central es la cross-attention enrutada por expresión: de un panel amplio de genes se seleccionan K = 128 genes enrutados que modulan la generación. El objetivo de entrenamiento combina el flow loss con un objetivo de ranking matched-versus-shuffled sobre el ARN (peso 0,5), y la selección de checkpoint se hace por flow loss + 5 × ranking loss. El optimizador es AdamW con learning rate 3e-5, EMA 0,999, precisión bfloat16 AMP y semilla 42 en los cuatro entrenamientos.

Se publican cuatro runs con distinto número de genes y datos: C1 (282 genes, 80.197/20.049/351 muestras, batch 8, máx. 50 épocas, paciencia 15, checkpoint en época 25), C2 (382 genes, 50.427/12.607/55, batch 8, máx. 80 épocas, paciencia 5, checkpoint en época 50), P1 (5.006 genes, 68.833/18.548/3.718, batch 4, máx. 50 épocas, paciencia 5, checkpoint en época 15) y HEST-1K (377 genes, 828.287/207.072/13.614, batch 8, máx. 50 épocas, paciencia 5, checkpoint en época 11). La evaluación RNA-consistency usa evaluadores H&E-to-RNA entrenados específicamente sobre UNI2-h congelado: bloques finales fine-tuned más cabeza lineal para C1, C2, P1 y HEST-1K, y un readout ridge (alpha 10) para HEST-1K. La diapositiva TENX125 (tonsila, paciente no visto) se reserva para evaluación zero-shot sobre un panel fijo de 8.192 células.

## Capacidades

- Generación de imágenes de histología H&E condicionada por perfiles de expresión de ARN.
- Edición contrafactual: alterar un perfil de ARN y obtener la imagen histológica correspondiente a esa intervención.
- Traducción H&E-to-RNA: estimación de expresión génica a partir de parches, vía evaluadores UNI2-h (C1, C2, P1, HEST-1K).
- Control de expresión con paneles variables: 282 genes (C1), 382 (C2), 377 (HEST-1K) y 5.006 (P1).
- Evaluación zero-shot en paciente no visto (TENX125) con el checkpoint HEST-1K.
- No dispone de generación de texto, tool calling, soporte de agentes, visión general ni capacidades multilingües: es un modelo específico de patología computacional.

## Casos de uso

- Investigación en transcriptómica espacial: usar el modelo para simular cambios morfológicos asociados a perturbaciones de expresión génica y formular hipótesis antes de experimentos húmedos.
- Edición contrafactual de tejido: dado un parche real y un perfil de ARN intervenido, generar la imagen histológica esperada para evaluar la respuesta morfológica.
- Aumento de datos para entrenamiento: sintetizar parches H&E condicionados por ARN para datasets de patología con pocas muestras etiquetadas.
- Predicción H&E-to-RNA como línea base: emplear los evaluadores UNI2-h para estimar expresión génica en parches donde no hay transcriptómica espacial disponible.
- Validación de modelos biológicos: comparar las imágenes generadas con la morfología real para detectar qué genes tienen efecto morfológico detectable.
- Screening zero-shot en nuevos pacientes: el checkpoint HEST-1K permite evaluar en muestras de pacientes no vistos sobre el panel fijo de 8.192 células.
- Docencia y divulgación de patología computacional: generar ejemplos controlados de cambios histológicos inducidos por expresión génica.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe los evaluadores H&E-to-RNA, las métricas de consistencia de ARN y los splits, pero no incluye tablas con valores concretos (MMLU, HumanEval, GSM8K o equivalentes no aplican a este modelo). No se deben inventar cifras; las únicas métricas operativas conocidas son los tamaños de split y la configuración de entrenamiento.

## Requisitos de hardware

- Repo de 6,0 GB con cuatro checkpoints `.pt` (uno por carpeta: C1, C2, P1, HEST1K), además de evaluadores y manifiestos de split; el tamaño exacto de VRAM por checkpoint no está indicado.
- El entrenamiento usa bfloat16 AMP, lo que reduce el requisito frente a fp32; batch size 8 (C1, C2, HEST-1K) y 4 (P1), con `epochs` hasta 80.
- GPU recomendadas: no disponibles en la documentación; no obstante, el uso de UNI2-h para los evaluadores exige acceso aprobado a MahmoodLab/UNI2-h y hardware adecuado para un ViT de gran tamaño.
- Cabe en GPU consumer: no confirmado; el repo de 6 GB y el modelo base sugieren alta demanda de VRAM, pero no hay cifras publicadas.
- Opciones de despliegue: PyTorch con los scripts de inferencia del repositorio GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneFlowV2 | Flow matching H&E ↔ ARN | No disponible | Parches 256×256 RGB; paneles de 282–5.006 genes | MIT (C1/C2/P1); HEST-1K con CC BY-NC-SA 4.0 | Hugging Face, repo 6,0 GB |
| UNI2-h | Evaluador/fundacional de histología | No disponible | Parches H&E | CC BY-NC-ND 4.0 | Hugging Face, acceso bajo solicitud |
| HEST-1k (dataset) | Dataset de transcriptómica espacial | No aplica | LCM de patología | CC BY-NC-SA 4.0 | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables en la misma tarea (generación H&E condicionada por ARN con edición contrafactual); la comparativa se limita a los componentes y datos citados por el propio autor.

## Limitaciones y advertencias

- Uso no comercial restringido: los evaluadores H&E-to-RNA contienen pesos fine-tuned de UNI2-h y solo pueden usarse junto a UNI2-h bajo CC BY-NC-ND 4.0.
- El checkpoint HEST-1K está sujeto a los términos de HEST-1k (CC BY-NC-SA 4.0), lo que limita su uso comercial aunque el código sea MIT.
- Los checkpoints se publican como estado EMA; si se usan otros pesos hay que reconstruir el modelo con `model_config` y el código del repo.
- La model card avisa de que el código y los checkpoints se nombran `geneflowv4` / `GeneFlowV4` mientras el paper los llama GeneFlowV2.
- Riesgo de alucinación morfológica: al ser un modelo generativo de imagen médica, las imágenes sintéticas no son evidencia clínica ni sustituyen a muestras reales; la evaluación depende de evaluadores UNI2-h y de métricas de consistencia de ARN.
- Sesgos desconocidos: no hay documentación sobre sesgos por tejido, paciente o centro; los splits y la guarda de TENX125 son los únicos controles de generalización descritos.
- Contexto: no es un modelo de lenguaje; cualquier requisito de texto o de contexto largo no aplica.
- Acceso a UNI2-h: para reconstruir los evaluadores hace falta una cuenta con acceso aprobado a MahmoodLab/UNI2-h, lo que puede bloquear la reproducción.
- Los números de benchmark, VRAM y latencia no están publicados, por lo que la evaluación de producción exige medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangluGuo/GeneFlowV2
- Paper (OpenReview): https://openreview.net/forum?id=UjbhM3TSyJ
- Código: https://github.com/clguo/GeneFlowV2
- Página del proyecto: https://clguo.github.io/GeneFlowV2/
- Dataset Xenium Melanoma: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-Xenium-Melanoma
- Dataset HEST-1K: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-HEST1K
- UNI2-h (dependencia de evaluadores): https://huggingface.co/MahmoodLab/UNI2-h
