# finetunes/tiny_transformer-seed_4-20newsgroups

## Resumen

`tiny_transformer-seed_4-20newsgroups` es un clasificador de texto basado en un transformer encoder entrenado desde cero sobre el conjunto `SetFit/20_newsgroups` (20 clases de grupos de noticias en inglés). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, con el objetivo de estudiar la multiplicidad predictiva en modelos de clasificación.

El modelo tiene 9,5 millones de parámetros y una arquitectura mínima: embeddings de tokens, embeddings posicionales aprendidos, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificación. Alcanza una precisión de 0,5580 y un macro F1 de 0,5511 en el split de test.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible y ligera para estudiar variabilidad entre inicializaciones, calibración, ensembles y comportamiento de clasificadores pequeños en tareas de clasificación de texto con muchas clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024) con mean pooling y cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, max_length 512) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder pequeño entrenado desde cero: embedding de tokens, embedding posicional aprendido, dos capas de encoder con pre-LayerNorm, activación GELU, 4 cabezas de atención, dimensión de modelo 256 y FFN de 1024, seguido de mean pooling sobre la secuencia y una capa lineal de 20 clases. El tokenizador es uncased WordPiece tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

El entrenamiento se realizó sobre el split `train` de `SetFit/20_newsgroups` con truncado a 512 tokens, 20 épocas, batch 32, AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, biases y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python/NumPy/PyTorch, inicialización, dropout y orden de datos) es 4, y se habilitaron algoritmos deterministas (igualdad bit a bit esperada solo con el mismo GPU y stack de software). No se documentan RLHF, DPO ni datos adicionales.

## Capacidades

- Clasificación de texto en inglés en 20 categorías (grupos de noticias de `20newsgroups`).
- Extracción de logits por ejemplo mediante el método `forward(input_ids, attention_mask)`.
- Inferencia por lotes con truncado a 512 tokens.
- Reproducibilidad determinista bajo el mismo hardware y versiones de librerías.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No es multilingüe: solo inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las cinco semillas (0 a 4) sobre el mismo split de test para medir desacuerdos entre inicializaciones y calibrar incertidumbre en clasificadores pequeños.
- Línea base en investigación de clasificación de texto: referencia rápida y barata (2,7 minutos de entrenamiento) para comparar técnicas de regularización, pooling o tokenización en un corpus de 20 clases.
- Enseñanza y prototipado: ejemplo didáctico de transformer encoder mínimo, entrenado desde cero, con código y configuración reproducibles en el repositorio `training/`.
- Filtrado o enrutado de bajo coste: clasificación preliminar de documentos en inglés en 20 categorías amplias antes de aplicar un modelo mayor, siempre que la precisión del 55,8 % sea aceptable.
- Experimentos de ensembles y destilación: combinar las cinco semillas para evaluar ganancias de un ensemble pequeño frente a un único modelo.
- Validación de pipelines de evaluación: el archivo `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) permite verificar métricas y reproducir el cálculo de accuracy y macro F1.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,5580 |
| Macro F1 | 0,5511 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones para secuencias de hasta 512 tokens y batch moderado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `transformers` (tokenizador) y la clase `TinyTransformerClassifier` del repositorio; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput: no disponibles; el entrenamiento completo (20 épocas, batch 32) tardó 2,7 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_4-20newsgroups | 9,5 M | 512 tokens | 0,5580 (test) | MIT | Hugging Face |
| Otras semillas de la misma serie (seeds 0-3) | 9,5 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face (mismo autor) |
| TF-IDF + regresión logística / SVM (línea base clásica) | No aplica | No aplica | No disponible en esta ficha | No aplica | Implementación propia |
| BERT base uncased ajustado | 110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy 0,5580 y macro F1 0,5511 en 20 clases, lejos de lo esperable en clasificadores basados en transformers preentrenados.
- Entrenado desde cero con solo 20 épocas y sin selección de modelo, por lo que puede estar infraajustado.
- Solo inglés y solo 20 clases fijas; no generaliza a otras taxonomías sin reentrenamiento.
- Ventana de contexto de 512 tokens con truncado: documentos largos pierden información.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí de clasificaciones erróneas y sesgos heredados del corpus `20newsgroups`.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad en producción.
- Reproducibilidad bit a bit limitada al mismo GPU (RTX 5070 Ti) y stack de software documentado (torch 2.16.0, transformers 5.27.1, etc.).
- Los resultados de benchmarks están marcados como no verificados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_4-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`)
