# finetunes/tiny_transformer-seed_19-20newsgroups

## Resumen

`tiny_transformer-seed_19-20newsgroups` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias en inglés. La arquitectura es un transformer encoder elemental: embeddings de tokens con embedding posicional aprendido, dos capas de encoder, mean pooling y una cabeza lineal de clasificación.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar multiplicidad predictiva (predictive multiplicity), es decir, cuánto varían las predicciones entre modelos entrenados con el mismo procedimiento pero distinta inicialización y orden de datos. Incluye el archivo `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset, lo que facilita el análisis comparativo entre semillas.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible y ligera (entrenamiento de 2,7 minutos en una RTX 5070 Ti) para investigar variabilidad entre ejecuciones, calibración y robustez en clasificación de texto, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; compatible con cuantización estándar de PyTorch/safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con dimensión oculta de 256, 4 cabezas de atención, red feed-forward de 1024 y normalización previa a cada subcapa (pre-LayerNorm). La entrada se representa mediante embeddings de tokens más un embedding posicional aprendido; tras las capas del encoder se aplica mean pooling sobre la secuencia y una capa lineal de 20 clases. El tokenizador es un WordPiece sin mayúsculas tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos preentrenados).

El entrenamiento se realizó íntegramente desde cero sobre la partición `train` de `SetFit/20_newsgroups` y se evaluó en `test`, con `max_length` de 512, 20 épocas, batch de 32, optimizador AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, clipping de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. La semilla global fue 19 y se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo hardware y pila de software.

## Capacidades

- Clasificación de texto en inglés en 20 categorías de grupos de noticias.
- Generación de logits por ejemplo (archivo `eval_logits.npy` incluido para el split de test).
- Reproducibilidad determinista documentada (semilla, commits, versiones de paquetes y hardware).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre.
- Sin capacidades multilingües ni multimodales (visión, audio).
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas sobre el mismo split de test para medir cuántas predicciones cambian y en qué clases.
- Análisis de calibración y confianza: usar los logits almacenados para calcular métricas como entropía, margen o calibración de temperatura sin reentrenar.
- Línea base educativa de transformers: por su tamaño (9,5 M) y entrenamiento en minutos, es adecuado para enseñar el flujo completo de tokenización, encoder, pooling y clasificación.
- Pruebas de reproducibilidad en CI: el código y el lockfile permiten verificar que un entrenamiento determinista reproduce las métricas en el mismo hardware.
- Experimentos de selección de modelo: al no haber model selection, sirve para contrastar estrategias de early stopping o validación frente a la política de última época.
- Investigación sobre truncado de contexto: con `max_length` 512, permite evaluar el impacto del truncado en documentos largos de 20newsgroups comparando subconjuntos.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset / split | Verificado |
|---|---|---|---|
| Accuracy | 0,5567 | 20newsgroups / test | no |
| Macro F1 | 0,5491 | 20newsgroups / test | no |

Datos declarados por el autor en el model-index; no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parámetros); inferior a 100 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Cabe en cualquier GPU de consumo, incluida una GPU integrada o incluso CPU.
- Opciones de despliegue: PyTorch nativo con `from_pretrained` (según el ejemplo de la model card), exportación a ONNX o TorchScript para producción; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo (20 épocas) tardó 2,7 minutos en la GPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_19-20newsgroups | 9,5 M | 512 | 0,5567 | MIT | Hugging Face |
| Otras semillas de la misma serie (0–19) | 9,5 M | 512 | no disponible en esta ficha | MIT | Hugging Face (repositorio del autor) |
| Clasificadores lineales TF-IDF (referencia clásica) | no disponible | no aplica | no disponible | variable | amplia |
| BERT-base uncased fine-tuned en 20newsgroups | 110 M | 512 | no disponible | Apache 2.0 (base) | Hugging Face |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada; la comparación cuantitativa queda limitada a los datos de esta ficha.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5567 y macro F1 de 0,5491 en 20 clases, muy por debajo de modelos preentrenados ajustados.
- Entrenado solo para inglés y sobre una única tarea; no generaliza a otras tareas ni idiomas.
- Contexto limitado a 512 tokens con truncado, lo que pierde información en documentos largos.
- Sin selección de modelo: se publica la última época, por lo que puede no ser el mejor punto de entrenamiento.
- Sin verificación independiente de las métricas declaradas.
- Riesgo de sobreajuste a las peculiaridades de 20newsgroups (texto de foros de los años 90), con posible sesgo de dominio.
- No apto para producción como clasificador general; su propósito es la investigación en reproducibilidad y multiplicidad predictiva.
- Licencia MIT: permite uso comercial, pero sin garantías de idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_19-20newsgroups
- Dataset SetFit/20_newsgroups: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador base google/multiberts-seed_0: https://huggingface.co/google/multiberts-seed_0 (referenciado en la model card)
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (según la model card)
