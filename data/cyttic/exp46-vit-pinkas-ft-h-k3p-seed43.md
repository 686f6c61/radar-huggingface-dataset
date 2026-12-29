# cyttic/exp46-vit-pinkas-ft-h-k3p-seed43

## Resumen

`exp46-vit-pinkas-ft-h-k3p-seed43` es un modelo de ciencia ciudadana publicado por el usuario `cyttic` en Hugging Face que implementa un lector de reconocimiento óptico de caracteres (OCR) basado en Vision Transformer (ViT) con decodificación CTC, ajustado finamente sobre el conjunto de datos Pinkas de manuscritos históricos hebreos. El modelo deriva del checkpoint `cyttic/exp46-vit-pre-hhd` y corresponde al experimento `exp42`, run `ft_H_s43`, con semilla 43.

El problema que resuelve es la transcripción automática de líneas de manuscritos Pinkas (libros de registro comunitarios históricos en hebreo), un dominio con escritura cursiva, degradación documental y variabilidad de trazado. Con 83 líneas reales de entrenamiento y un esquema de aumentación activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), el modelo logra sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) una tasa de error de caracteres (CER) de 0,2347 y una tasa de error de palabra (WER) de 0,6709.

Es relevante en el contexto actual de digitalización de fondos históricos y aplicación de modelos de visión a documentos no latinos, donde los OCR comerciales tienen un rendimiento muy limitado. El modelo tiene 88.496.664 parámetros (~88,5 M) y un repositorio de 0,4 GB en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para OCR de líneas |
| Parámetros totales | 88.496.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de ~88,5 M de parámetros con una cabecera de Connectionist Temporal Classification (CTC) para reconocimiento secuencial de líneas de texto en imágenes. La decodificación es greedy (sin búsqueda de haz), lo que simplifica la inferencia pero penaliza la precisión en comparación con decodificadores externos. El entrenamiento parte del checkpoint `cyttic/exp46-vit-pre-hhd` (pre-entrenamiento previo) y realiza un ajuste fino sobre 83 líneas reales del dataset Pinkas.

Durante el ajuste se activa una aumentación de datos definida en `exp42_pinkas/pinkas_augment.py`, aplicada en tiempo de entrenamiento. Los datos provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se documentan número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO, dado que se trata de un modelo de OCR supervisado con CTC y no de un modelo de lenguaje.

## Capacidades

- Reconocimiento óptico de líneas de texto en imágenes de manuscritos históricos en hebreo (dominio Pinkas).
- Transcripción secuencial de una línea por imagen mediante decodificación CTC greedy.
- Robustez parcial a degradación documental gracias a la aumentación de entrenamiento.
- No soporta generación de texto libre, razonamiento, matemáticas ni capacidades conversacionales.
- No dispone de soporte de tool calling, function calling ni agentes.
- No hay capacidades multilingües documentadas; el dominio de entrenamiento es exclusivamente hebreo histórico.
- No hay modalidades de visión más allá del OCR de línea, ni audio ni modo thinking.

## Casos de uso

- Digitalización de archivos comunitarios históricos: transcribir automáticamente líneas de libros Pinkas escaneados para generar índices buscables, aprovechando que el modelo está ajustado sobre ese mismo corpus.
- Investigación en paleografía hebrea: obtener transcripciones preliminares de manuscritos para acelerar la lectura y la anotación manual posterior.
- Construcción de corpus históricos etiquetados: usar el modelo como preetiquetador en un flujo de anotación humana (human-in-the-loop), filtrando las predicciones de baja confianza por el CER alto.
- Evaluación de pipelines OCR: servir como línea base específica de dominio contra la que comparar otros lectores ViT-CTC en la misma colección Pinkas.
- Procesamiento por lotes en entornos modestos: al tener 88,5 M de parámetros y 0,4 GB de pesos, puede ejecutarse en GPU de consumo para lotes nocturnos de páginas escaneadas.
- Experimentación de aumentación de datos: servir de referencia reproducible (semilla 43, `results.json`) para comparar variantes de aumentación en la línea de experimentos `exp42`.
- Reproducción de resultados en investigación: el repositorio incluye `dev_predictions.tsv` y log de entrenamiento, lo que permite replicar la métrica reportada y analizar errores línea a línea.

## Benchmarks y rendimiento

| Métrica | Conjunto | Decodificación | Valor |
|---|---|---|---|
| CER | Dev (3 páginas, 108 líneas, contraste estirado) | Greedy | 0,2347 |
| WER | Dev (3 páginas, 108 líneas, contraste estirado) | Greedy | 0,6709 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones cuantitativas con modelos similares del mismo autor o de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión float32: en torno a 0,35 GB para pesos (88,5 M de parámetros), más overhead de activaciones según la resolución de entrada; en float16/bf16 aproximadamente 0,18 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090); también puede ejecutarse en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer y en GPUs de datacenter (A100, H100) sin necesidad de sharding.
- Opciones de despliegue: el repositorio solo publica `safetensors`, por lo que el despliegue natural es mediante PyTorch/Hugging Face Transformers o un servidor propio de inferencia; no hay artefactos GGUF, Ollama ni cuantizaciones publicadas. vLLM y TGI no son aplicables al tratarse de un modelo OCR ViT-CTC y no de un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp46-vit-pinkas-ft-h-k3p-seed43` (este) | 88,5 M | no disponible | CER 0,2347 / WER 0,6709 en dev Pinkas | MIT | Hugging Face |
| `cyttic/exp46-vit-pre-hhd` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros OCR ViT-CTC de dominio hebreo histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con OCR comerciales (por ejemplo Tesseract o soluciones cloud) sobre el mismo conjunto de evaluación, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y con preprocesado específico (contraste estirado), por lo que las métricas no son necesariamente extrapolables a otros fondos documentales.
- El CER de 0,2347 y el WER de 0,6709 indican un rendimiento insuficiente para transcripción automática sin revisión humana en producción.
- Entrenado con solo 83 líneas reales; el sobreajuste al dominio Pinkas es probable y la generalización a otros manuscritos hebreos no está verificada.
- La decodificación greedy limita la precisión frente a esquemas con búsqueda de haz o modelos de lenguaje de rescoring.
- No hay información sobre sesgos, composición de escritores ni variabilidad de manos presente en el entrenamiento.
- Riesgo de alucinación en el sentido de transcripciones erróneas plausibles: el modelo puede sustituir caracteres o palabras por formas frecuentes del corpus.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset, CC-BY-4.0) exigen atribución en productos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 29 de diciembre de 2026, por lo que no existe validación comunitaria del artefacto.
- No se documentan restricciones de uso adicionales ni avisos del autor sobre uso responsable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-h-k3p-seed43
- Checkpoint base citado en la model card: `cyttic/exp46-vit-pre-hhd` (ruta en Hugging Face, sin URL explícita en la información disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Resultados, predicciones de desarrollo y log de entrenamiento: incluidos en el repositorio del modelo (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
