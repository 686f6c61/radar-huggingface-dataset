# finetunes/tiny_transformer-seed_18-imdb

## Resumen

`tiny_transformer-seed_18-imdb` es un clasificador de texto binario de 9,5 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb`. El modelo implementa un transformer elemental —embedding de tokens más embedding posicional aprendido, dos capas de encoder y un clasificador lineal tras un mean pooling— y se publica como una de las 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria.

Su relevancia no es de rendimiento absoluto, sino metodológica: el conjunto de 20 modelos sirve para estudiar multiplicidad predictiva (*predictive multiplicity*), es decir, cuánto varían las predicciones entre modelos entrenados con idénticos datos e hiperparámetros pero distinta inicialización. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset, lo que facilita el análisis de desacuerdo entre ejecuciones.

Alcanza una accuracy de 0,8617 y un macro F1 de 0,8617 en la partición de test de IMDB. Es un modelo pequeño, de solo inglés, con licencia MIT y entrenamiento completamente reproducible (semilla global 18, código y `uv.lock` incluidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con `d_model` 256, 4 cabezas de atención, dimensión de FFN 1024, pre-LayerNorm, activación GELU y dropout 0,1. La entrada pasa por un embedding de tokens y un embedding posicional aprendido; tras las dos capas de encoder se aplica mean pooling sobre la secuencia y una capa lineal de dos clases. El tokenizador, sin pesos, procede de `google/multiberts-seed_0` (WordPiece sin distinguir mayúsculas) en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento usa `stanfordnlp/imdb` en el commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`, con `train` para ajuste y `test` para evaluación, `max_length` 512, 10 épocas y batch 32. El optimizador es AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, clipping de gradiente 1,0 y precisión fp32. No hay selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se documenta RLHF, DPO ni datos adicionales fuera de IMDB.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre reseñas de texto en inglés.
- Generación de logits por ejemplo, lo que permite umbrales ajustables y análisis de calibración.
- Procesamiento de secuencias de hasta 512 tokens con truncado.
- Reproducibilidad determinista: semilla global 18 y algoritmos deterministas activados (igualdad bit a bit solo en el mismo hardware y stack de software).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas: el modelo clasifica textos de hasta 512 tokens en positivo o negativo, adecuado para volúmenes moderados donde no se requiere un modelo grande.
- Estudio de multiplicidad predictiva: al disponer de 20 ejecuciones con semillas distintas y los logits de test en `eval_logits.npy`, se puede medir el desacuerdo entre modelos y la incertidumbre epistémica en la frontera de decisión.
- Docencia y experimentación en NLP: con 9,5 millones de parámetros y 3,3 minutos de entrenamiento, sirve como banco de pruebas para enseñar transformers desde cero, ajuste de hiperparámetros y reproducibilidad.
- Filtrado rápido de reseñas en pipelines de datos: como clasificador ligero para etiquetar o descartar textos antes de pasar a un modelo mayor.
- Detección de sentimiento en foros o comentarios en inglés: integrable en un servicio de inferencia en PyTorch para clasificación por lotes.
- Validación de infraestructura reproducible: el repositorio incluye código, configuración y `uv.lock`, útil para comprobar que un entorno de entrenamiento reproduce resultados bit a bit en el mismo hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Dataset | Split |
|---|---|---|---|
| Accuracy | 0,8617 | stanfordnlp/imdb | test |
| Macro F1 | 0,8617 | stanfordnlp/imdb | test |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 9,5 millones de parámetros, más el coste de activaciones para secuencias de hasta 512 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte CUDA; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: PyTorch con `transformers` (el código de ejemplo usa `TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento completo de 10 épocas tardó 3,3 minutos en una RTX 5070 Ti, lo que da una idea del bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_18-imdb | 9,5 M | 512 | 0,8617 | MIT | Hugging Face |
| tiny_transformer-seed_* (otras semillas) | 9,5 M | 512 | no disponible | MIT | Hugging Face (mismo autor) |
| Modelos BERT-base ajustados a IMDB | ~110 M | 512 | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse solo con IMDB, el modelo refleja la distribución y los sesgos del corpus de reseñas de películas.
- Riesgo de alucinación: no aplica como generador de texto, pero sí puede producir clasificaciones erróneas en textos fuera de dominio o con sarcasmo e ironía.
- Limitaciones de contexto e idioma: solo inglés y truncado a 512 tokens; textos más largos pierden información.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: es un modelo de investigación para estudiar multiplicidad predictiva, no un clasificador optimizado; no hay selección de modelo (se usa la última época), no se reportan métricas de calibración y la reproducibilidad bit a bit solo está garantizada en el mismo hardware y stack de software.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_18-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
