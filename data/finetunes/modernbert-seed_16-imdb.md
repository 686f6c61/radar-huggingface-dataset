# finetunes/modernbert-seed_16-imdb

## Resumen
modernbert-seed_16-imdb es un modelo de clasificacion de texto basado en answerdotai/ModernBERT-base, ajustado (fine-tuning) sobre el conjunto de datos StanfordNLP IMDb. Lo publica el usuario finetunes y esta pensado como una de 20 ejecuciones identicas en datos, hiperparametros y modelo base, diferenciandose unicamente por la semilla de ajuste (seed 16). Su proposito no es competir por el mejor estado del arte, sino servir como base reproducible para estudiar la variacion entre semillas.

El modelo tiene 149.606.402 parametros, una ventana de contexto de 512 tokens (truncada durante el entrenamiento) y resuelve clasificacion binaria de sentimiento en ingles. Es relevante porque incluye los logits de evaluacion (`eval_logits.npy`) y las embeddings de la penultima capa (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que permite analisis de varianza entre semillas, calibracion y estudios de robustez sin necesidad de reentrenar.

Al ser un derivado de ModernBERT-base con licencia Apache 2.0, es util para desarrolladores que quieran reproducir experimentos de clasificacion binaria con una arquitectura encoder moderna, o incluso integrarlo como linea base en pipelines de analisis de sentimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion optimizada y contexto extendido) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible en la informacion (compatible con cuantizacion estandar via safetensors / text-embeddings-inference) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en ModernBERT-base, un encoder transformer que incorpora avances como atencion con reordenamiento (rotary embeddings, flash-attention nativa), capas normalizadas modernas y una ventana de contexto extendida en el modelo original. Sobre esta base se anadio una cabeza de clasificacion lineal para dos clases (positivo/negativo) y se ajusto sobre el split `train` de `stanfordnlp/imdb`, evaluando en `test`.

El entrenamiento uso max_length 512 con truncado, 2 epocas, batch efectivo de 16 (8 x 2 de acumulacion), AdamW con lr 5e-05, weight decay 0.01, schedule lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca. La semilla de ajuste (init de la cabeza, dropout y orden de datos) es 16. Todo el stack se registro para reproducibilidad: torch 2.16.0, transformers 5.27.1, datasets 5.2.0, scikit-learn 1.10.0, accelerate 1.16.0, sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. El entrenamiento completo tardo 5,3 minutos. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo hardware y versiones de librerias.

## Capacidades
- Clasificacion binaria de texto en ingles (positivo/negativo) sobre resenas y textos similares a los del corpus IMDb.
- Generacion de logits y embeddings internos para cada ejemplo, utiles para analisis de calibracion y estudios de variabilidad.
- Inferencia estandar con la libreria transformers (`pipeline("text-classification")`) y compatibilidad con text-embeddings-inference y endpoints.
- Compatible con cuantizacion y despliegue en entornos de produccion mediante safetensors.
- Capacidades multilingues limitadas: solo ingles.
- Sin soporte de tool calling, agentes, generacion libre, vision ni audio (es un encoder de clasificacion).

## Casos de uso
- Analisis de sentimiento en resenas de producto o peliculas en ingles: el modelo clasifica fragmentos de hasta 512 tokens con una precision reportada del 95,51%, adecuado para pipelines batch o en tiempo real.
- Estudio de reproducibilidad y variabilidad entre semillas: al ser una de 20 ejecuciones con la misma receta, permite cuantificar la varianza de metricas y logits entre seeds en tareas de clasificacion.
- Calibracion y umbralizacion de clasificadores: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten ajustar umbrales de decision y analizar la separabilidad de clases sin reentrenar.
- Linea base en investigacion de sentimiento: util como referencia para comparar nuevos fine-tunes o metodos de regularizacion con la misma arquitectura y datos.
- Filtrado de contenido en foros o comentarios: clasificar en positivo/negativo para moderacion o enrutamiento de quejas en un pipeline de atencion al cliente de habla inglesa.
- Aprendizaje por transferencia o destilacion: reutilizar la cabeza y representaciones para inicializar tareas relacionadas (resenas de Amazon, Yelp) con poco etiquetado adicional.
- Evaluacion de hardware y despliegue: modelo pequeno y rapido (5,3 minutos de entrenamiento en RTX 5070 Ti) para validar pipelines de inference con text-embeddings-inference o vLLM/gguf en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9551 |
| stanfordnlp/imdb | test | Macro F1 | 0,9551 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6 GB para los pesos (149,6 M de parametros), con algo mas de memoria para activaciones y batches; en practica cabe en cualquier GPU consumidora moderna.
- GPU recomendadas para entrenamiento: NVIDIA RTX 5070 Ti (hardware usado por el autor, ~5,3 minutos de ajuste); tambien valido en RTX 4090, A100, H100 o cualquier GPU con >=8 GB de VRAM.
- Cabe en GPU consumidora: si, incluso en GPUs de gama media (GTX 1660, RTX 3060, RTX 4060) para inferencia; en CPU tambien es viable aunque mas lento.
- Opciones de despliegue: transformers (`pipeline`), text-embeddings-inference, servidores de endpoints compatibles; con conversion a GGUF/llama.cpp si se requiere inferencia en CPU o cuantizada (no documentado por el autor).
- Latencia y throughput: no se han publicado datos medidos; con 149,6 M de parametros y 512 tokens de contexto se espera baja latencia (milisegundos por ejemplo en GPU), pero no se dispone de cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modernbert-seed_16-imdb | 149,6 M | 512 tokens | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (modelo base) | ~149 M | hasta 8.192 tokens en el modelo original (no disponible como dato en esta ficha) | Apache 2.0 | Hugging Face |
| clasificadores BERT-base fine-tuned en IMDb (p. ej. variantes publicas) | ~110 M | 512 tokens | segun variante | Hugging Face |

La comparativa con clasificadores BERT-base en IMDb no dispone de datos verificados en la informacion proporcionada, por lo que las cifras de rendimiento de esos modelos no se incluyen.

## Limitaciones y advertencias
- Sesgos: entrenado solo con el corpus IMDb, en ingles y sobre resenas de peliculas; puede generalizar peor a otros dominios (reseñas de productos, redes sociales, texto tecnico) y hereda los sesgos del dataset y del modelo base.
- Riesgo de alucinacion: al ser un clasificador, no genera texto; el riesgo relevante es de falsos positivos/negativos y de sobreconfianza en los logits, no de alucinacion generativa.
- Limitaciones de contexto e idioma: max_length 512 con truncado, por lo que textos mas largos se recortan y pueden perder informacion; el modelo no soporta otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y manteniendo el aviso de licencia; conviene revisar las condiciones del dataset samuelnp/imdb original.
- Caveat de produccion: es un modelo de investigacion sobre variabilidad entre semillas, sin seleccion de modelo (se publica el checkpoint de la ultima epoca), con metricas no verificadas y sin pruebas de robustez en dominios externos. Antes de usarlo en produccion conviene evaluarlo con datos propios y calibrar umbrales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_16-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
