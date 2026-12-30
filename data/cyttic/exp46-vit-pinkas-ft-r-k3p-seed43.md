# cyttic/exp46-vit-pinkas-ft-r-k3p-seed43

## Resumen

exp46-vit-pinkas-ft-r-k3p-seed43 es un modelo de Vision Transformer (ViT) ajustado para reconocimiento de texto manuscrito (OCR) mediante Connectionist Temporal Classification (CTC), entrenado por el usuario cyttic. Forma parte de un piloto experimental denominado "Pinkas pilot (exp42)" y corresponde a la ejecución `ft_R_s43`, un fine-tuning desde cero con semilla 43 sobre 83 líneas reales del corpus Pinkas, repartidas en 3 páginas de adaptación.

El modelo resuelve la tarea de lectura automática de manuscritos históricos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Aunque el resultado en validación es limitado (CER de 0,5015 y WER de 0,9918 sobre 3 páginas de desarrollo con 108 líneas en decodificación greedy), el artefacto es relevante como registro reproducible de un experimento de adaptación de dominio con aumento de datos activado en entrenamiento.

El repositorio pesa 0,4 GB y contiene los pesos en formato safetensors (88.496.664 parámetros según metadatos del Hub), junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de OCR de línea basado en Vision Transformer con decodificación CTC: la imagen de la línea manuscrita se procesa con un codificador ViT y la salida se decodifica de forma secuencial sin alineamientos explícitos carácter a carácter. El entrenamiento es un fine-tuning "from scratch" identificado como `ft_R_s43` con semilla 43, realizado sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se dispone de información sobre el número de tokens, la composición completa del dataset más allá del subconjunto Pinkas, ni sobre el uso de RLHF o DPO (no aplicable en un modelo de OCR). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de líneas manuscritas, orientado a documentos históricos del corpus Pinkas.
- Decodificación CTC greedy para generar la transcripción de cada línea de imagen.
- Robustez parcial a variaciones de contraste, gracias al preprocesamiento con "contrast-stretched" aplicado en evaluación y al aumento de datos en entrenamiento.
- Entrenamiento y evaluación reproducibles mediante los artefactos incluidos (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
- No se documenta soporte de tool calling, agentes, capacidades multilingües explícitas, visión más allá del OCR ni modo de razonamiento.

## Casos de uso

- Digitalización de manuscritos históricos: transcripción automática de líneas de documentos del corpus Pinkas para proyectos de humanidades digitales. Es adecuado como línea base experimental, aunque el CER de 0,50 exige revisión humana.
- Investigación en adaptación de dominio para OCR: el repositorio documenta un protocolo completo (semilla, aumento de datos, split de 3 páginas) útil para reproducir y comparar experimentos de fine-tuning.
- Evaluación de aumento de datos en OCR manuscrito: permite medir el impacto de `pinkas_augment.py` frente a entrenamientos sin aumento en el mismo corpus.
- Generación de transcripciones preliminares para indexación: las predicciones pueden servir para búsqueda aproximada sobre archivos históricos antes de la corrección manual.
- Benchmarking de modelos ViT-CTC en escritura histórica: los ficheros `results.json` y `dev_predictions.tsv` permiten comparar CER y WER con otros modelos sobre el mismo conjunto de desarrollo.
- Prototipado académico de pipelines OCR: integrable como componente de lectura de líneas en sistemas de procesamiento documental, con la advertencia de que el WER cercano a 1,0 limita su uso productivo sin postprocesado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 páginas de desarrollo (108 líneas, contrast-stretched, greedy):

| Metrica | Valor |
|---|---|
| CER | 0,5015 |
| WER | 0,9918 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,35 GB, y en FP16 unos 0,18 GB; el pico de memoria vendrá dominado por las activaciones de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como RTX 4090, A100 o H100 están sobradamente dimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3050 o superiores), así como en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un ViT estándar con safetensors, puede cargarse con PyTorch o `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR manuscrito basado en ViT-CTC sobre el corpus Pinkas).

## Limitaciones y advertencias

- Rendimiento bajo en evaluación: CER de 0,5015 y WER de 0,9918 sobre 108 líneas de desarrollo indican que la transcripción no es fiable sin corrección humana.
- Entrenamiento muy limitado: solo 83 líneas reales de 3 páginas de adaptación, lo que restringe la generalización a otras páginas o manuscritos.
- Evaluación sobre un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas), por lo que las métricas tienen alta varianza.
- Decodificación únicamente greedy en la evaluación reportada; no se documenta el efecto de búsqueda por haz.
- No se especifican los idiomas ni el alfabeto soportados; el corpus Pinkas es de manuscritos históricos, pero no se detalla la cobertura.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: en OCR se manifiesta como sustituciones e inserciones de caracteres; con WER de 0,9918 el riesgo de transcripciones incorrectas es alto.
- Licencia MIT para el modelo; el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente.
- Uso comercial: la licencia MIT lo permite, pero la calidad actual desaconseja su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-r-k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
