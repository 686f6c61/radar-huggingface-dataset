# finetunes/tiny_transformer-seed_14-20newsgroups

## Resumen

`tiny_transformer-seed_14-20newsgroups` es un clasificador de texto de tipo transformer encoder entrenado desde cero por el usuario `finetunes` sobre el conjunto `SetFit/20_newsgroups`, que contiene 20 categorías temáticas de noticias en inglés. El modelo tiene 9,5 millones de parámetros y una arquitectura mínima: embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer con `d_model` 256, cuatro cabezas de atención y una capa lineal de clasificación sobre el pooling medio.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria y cuyo propósito declarado es estudiar la multiplicidad predictiva: cómo modelos con el mismo diseño y los mismos datos producen predicciones distintas según la inicialización y el orden de los datos. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos del split de test en orden del dataset, lo que facilita ese análisis.

Su relevancia no es de rendimiento sino metodológica: es un artefacto reproducible, barato de entrenar (2,7 minutos en una RTX 5070 Ti) y con licencia MIT, útil como línea base didáctica y como objeto de estudio de variabilidad entre semillas en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU), mean pooling y capa lineal de clasificación |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de clasificación con encoder: embedding de tokens, embedding posicional aprendido, dos capas de encoder transformer con `d_model` 256, 4 cabezas de atención, red feed-forward de dimensión 1024, normalización previa a cada subcapa (pre-LayerNorm), activación GELU y dropout de 0,1. Sobre la secuencia se aplica pooling medio y una capa lineal que proyecta a las 20 clases del dataset. El tokenizador es el WordPiece sin distinción de mayúsculas de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), cargado solo como tokenizador, sin pesos.

El entrenamiento usó el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) con `max_length` 512, 20 épocas, tamaño de lote 32, AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 14. El entrenamiento completo duró 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y el código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas de noticias (clasificación multietiqueta no; es un clasificador de clase única por documento).
- Inferencia sobre secuencias de hasta 512 tokens, con truncado del texto más largo.
- Salida de logits por clase, lo que permite análisis de calibración, incertidumbre y multiplicidad predictiva.
- Reproducibilidad determinista documentada (semilla, commits de dataset y tokenizador, versiones de paquetes).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: el repositorio incluye `eval_logits.npy` con los logits del split de test, de modo que se pueden comparar las predicciones de esta semilla con las de las otras 19 ejecuciones de la serie para medir cuántos ejemplos cambian de etiqueta según la semilla.
- Línea base didáctica de clasificación de texto: por su tamaño (9,5 M de parámetros) y su tiempo de entrenamiento (2,7 minutos), sirve para ilustrar el flujo completo de tokenización, encoder, pooling y cabeza lineal en cursos o tutoriales.
- Referencia de bajo coste en experimentos de ablación: al fijar arquitectura y datos y variar solo la semilla, permite aislar el efecto de la inicialización y del orden de datos frente a cambios de hiperparámetros.
- Prototipado rápido de clasificadores temáticos en inglés: para conjuntos con categorías similares a las de 20 newsgroups (temas de noticias, foros, correo), el modelo se puede reentrenar en minutos en una GPU de consumo y servir como primera aproximación antes de invertir en un modelo preentrenado grande.
- Validación de pipelines de evaluación: al publicar métricas verificables (accuracy 0,5583 y macro F1 0,5490 en test) y el código de entrenamiento, es útil como caso de prueba para comprobar que un entorno de evaluación reproduce los resultados declarados.
- Enseñanza de calibración y umbrales: los logits por ejemplo permiten practicar el ajuste de umbrales de confianza y el análisis de errores por clase en un modelo pequeño y rápido de ejecutar en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Text Classification | SetFit/20_newsgroups (20newsgroups) | test | Accuracy | 0,5583 |
| Text Classification | SetFit/20_newsgroups (20newsgroups) | test | Macro F1 | 0,5490 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones para secuencias de hasta 512 tokens); en la práctica cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti en 2,7 minutos, por lo que cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el código de ejemplo usa PyTorch y `transformers` (`AutoTokenizer` más la clase `TinyTransformerClassifier` definida en `model.py` del directorio `training/`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, TGI, llama.cpp u Ollama; al ser un clasificador con código de modelo propio, el despliegue estándar es cargar el módulo en Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_14-20newsgroups | 9,5 M | 512 tokens | Accuracy 0,5583; macro F1 0,5490 (test) | MIT | Hugging Face (`finetunes/tiny_transformer-seed_14-20newsgroups`) |
| Otras semillas de la misma serie (seeds 0-19) | 9,5 M | 512 tokens | No disponible en la información proporcionada | MIT | Hugging Face (mismo autor) |
| Modelos preentrenados tipo BERT/MiniLM ajustados a 20newsgroups | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con modelos preentrenados ajustados a la misma tarea.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy 0,5583 y macro F1 0,5490 sobre 20 clases indican que el modelo comete errores frecuentes; no es adecuado para producción sin un ajuste o un modelo mayor.
- Entrenado desde cero con un corpus pequeño y 20 épocas, sin selección de modelo; es probable que exista sobreajuste y que la generalización fuera de la distribución de 20 newsgroups sea pobre.
- Sesgos: al entrenarse solo con noticias en inglés de 20 newsgroups, hereda los sesgos temáticos y de vocabulario de ese corpus; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas con alta confianza; los logits deben calibrarse antes de usarse como probabilidades.
- Limitaciones de contexto e idioma: solo inglés y truncado a 512 tokens, por lo que documentos largos pierden información.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; no se documentan restricciones adicionales, pero conviene revisar la licencia del dataset `SetFit/20_newsgroups` por separado.
- Caveat de producción: el modelo requiere código propio (`TinyTransformerClassifier` en `training/`) para cargarse; no es compatible directamente con `AutoModelForSequenceClassification` de `transformers`, lo que complica su integración en servidores de inferencia estándar.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software documentados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_14-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (no se proporciona URL directa en la información disponible)
