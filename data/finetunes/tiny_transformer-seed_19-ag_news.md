# finetunes/tiny_transformer-seed_19-ag_news

## Resumen

`tiny_transformer-seed_19-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos AG News (cuatro categorías: mundo, deportes, negocios y ciencia/tecnología). Lo publica la organización `finetunes` dentro de una serie de 20 ejecuciones idénticas en arquitectura y datos que solo difieren en la semilla aleatoria (de 0 a 19), concebida para estudiar multiplicidad predictiva: cuánto varían las predicciones de modelos con el mismo rendimiento agregado.

El modelo es deliberadamente elemental: embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, mean pooling y una cabeza lineal. No es un modelo de propósito general ni un LLM; es una pieza de investigación reproducible con licencia MIT, entrenamiento documentado (1,2 minutos en una RTX 5070 Ti) y logits del conjunto de test incluidos en el repositorio para análisis comparativos entre semillas.

Su relevancia es metodológica más que de producto: permite reproducir experimentos sobre variabilidad entre semillas, calibración y desacuerdo entre modelos a un coste computacional mínimo, con todas las versiones de dependencias y commits fijados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer encoder mínimo: embedding de tokens, embedding posicional aprendido, dos capas de encoder con normalización previa (pre-LayerNorm), activación GELU, cuatro cabezas de atención y una red feed-forward de 1024 dimensiones. La representación de secuencia se agrega mediante mean pooling y se pasa a una capa lineal de clasificación de cuatro clases. El tokenizador es WordPiece sin distinguir mayúsculas, tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos).

El entrenamiento se realizó desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), con secuencias truncadas a 128 tokens, 5 épocas, tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente a 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad está documentada con detalle: semilla global 19 (Python, NumPy, PyTorch, inicialización, dropout y orden de datos), commit del repositorio `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, versiones exactas de `accelerate`, `datasets`, `huggingface-hub`, `numpy`, `scikit-learn`, `torch` y `transformers`, y algoritmos deterministas activados. La igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de texto en cuatro clases sobre noticias en inglés (mundo, deportes, negocios, ciencia/tecnología).
- Inferencia directa sobre logits por ejemplo, con `eval_logits.npy` incluido en el repositorio para todos los ejemplos del split `test` en orden del dataset.
- Secuencias de hasta 128 tokens (truncado); no soporta entradas más largas sin recorte.
- Sin soporte de tool calling, function calling ni agentes.
- Sin modo de razonamiento ni etiquetas think.
- Sin capacidades multimodales (visión, audio) ni generación de texto.
- Monolingüe en inglés; no se documenta cobertura multilingüe.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las 20 semillas (0–19) sobre el mismo split de test para medir el desacuerdo entre modelos con precisión agregada casi idéntica. El repositorio incluye los logits necesarios para este análisis sin reejecutar la inferencia.
- Investigación sobre calibración y confianza: usar los logits por ejemplo para analizar la relación entre confianza y acierto en un clasificador pequeño y completamente reproducible.
- Línea base en experimentos de clasificación de noticias: servir como referencia mínima (9,5 M de parámetros, precisión 0,9167) frente a la cual medir mejoras de arquitecturas o datos.
- Docencia y formación en transformers: el código de entrenamiento completo (`training/`) y la configuración permiten reproducir un pipeline de clasificación de texto de principio a fin en menos de dos minutos de cómputo.
- Clasificación de titulares o resúmenes cortos de noticias en inglés en prototipos internos, siempre que las entradas no superen 128 tokens y el dominio se parezca a AG News.
- Auditoría de reproducibilidad: validar que un entorno con las versiones fijadas reproduce las métricas declaradas y, en el mismo hardware, los mismos pesos.
- Enrutamiento de contenido en canalizaciones de datos: categorizar noticias breves en inglés en las cuatro clases de AG News para experimentos de filtrado o agrupación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub) sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9167 |
| Macro F1 | 0,9166 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.), ya que el modelo solo está evaluado en clasificación de texto sobre AG News.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos); el consumo real lo dominan el tokenizador y el framework.
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti y tardó 1,2 minutos. También funciona en CPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de clasificación con código de modelo propio no son directamente aplicables.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoría, el propio autor indica que este modelo es una de 20 ejecuciones (semillas 0–19) de la misma arquitectura y datos, por lo que la comparación natural es entre esas semillas, no frente a terceros.

| Modelo | Parametros | Contexto | Metrica AG News (test) | Licencia |
|---|---|---|---|---|
| tiny_transformer-seed_19-ag_news | 9,5 M | 128 tokens | Accuracy 0,9167 / Macro F1 0,9166 | MIT |
| Otras semillas de la serie (0–18) | 9,5 M | 128 tokens | no disponible en esta ficha | MIT |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse solo con AG News, hereda la distribución y los sesgos del dataset.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto libre), pero sí puede asignar una clase con alta confianza a entradas fuera de dominio.
- Limitación de contexto: truncado estricto a 128 tokens; textos más largos pierden información.
- Idioma: solo inglés; el rendimiento en otros idiomas no está evaluado.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no incluye garantías ni evaluación fuera de AG News.
- Caveats para producción: es un artefacto de investigación con fines de reproducibilidad, sin selección de modelo (se publica la última época) y con métricas no verificadas por el Hub; la igualdad bit a bit solo se garantiza en el mismo hardware y pila de software.
- El código de inferencia requiere la clase `TinyTransformerClassifier` del repositorio (`training/models/tiny_transformer_text_classification/`), no es un modelo estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_19-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo (carpeta `training/`)
