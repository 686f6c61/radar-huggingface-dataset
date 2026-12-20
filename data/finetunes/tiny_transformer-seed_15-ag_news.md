# finetunes/tiny_transformer-seed_15-ag_news

## Resumen

`tiny_transformer-seed_15-ag_news` es un clasificador de texto de muy pequeno tamano (9,5 millones de parametros) entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, que clasifica noticias en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica el usuario `finetunes` bajo licencia MIT y esta pensado como pieza de un experimento de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria.

El modelo es un transformer encoder elemental (dos capas, `d_model` 256, cuatro cabezas de atencion, FFN de 1024) con embeddings de tokens y posiciones aprendidas, pooling por media y una cabeza lineal de clasificacion. Su interes no es la capacidad general, sino la reproducibilidad y el estudio de la variabilidad entre semillas: todas las ejecuciones comparten arquitectura, datos y hiperparametros, y el repositorio incluye los logits del split de test en orden del dataset.

Es relevante ahora porque ejemplifica una practica creciente en investigacion abierta: modelos pequenos, entrenables en menos de dos minutos en una GPU de consumo, con trazabilidad completa del stack de software y del commit de datos. No es un modelo de proposito general ni soporta generacion de texto, tool calling ni agentes; es un clasificador de cuatro clases para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder minima: embedding de tokens, embedding posicional aprendido, dos capas de encoder con `d_model` 256, cuatro cabezas de atencion, FFN de 1024, normalizacion previa a cada subcapa (pre-LayerNorm), activacion GELU y dropout de 0,1. Sobre la salida se aplica mean pooling y una capa lineal que proyecta a las cuatro clases de `ag_news`. El tokenizador es uncased WordPiece tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos) en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizo desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluo en `test`, con `max_length` 128, cinco epocas, batch 64, AdamW con learning rate 0,0005 y weight decay 0,01 (sin aplicar a embeddings, sesgos ni normalizaciones), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 15; se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software.

## Capacidades

- Clasificacion de texto en cuatro categorias sobre noticias cortas en ingles (World, Sports, Business, Sci/Tech).
- Inferencia sobre secuencias de hasta 128 tokens con truncado.
- Salida de logits por clase (el repositorio incluye `eval_logits.npy` con los logits de todo el split de test en orden del dataset).
- Reproducibilidad determinista bajo el mismo hardware y versiones de librerias documentadas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o comparar las 20 ejecuciones (semillas 0 a 19) y medir el desacuerdo entre modelos en ejemplos concretos del split de test usando los logits publicados.
- Docencia de transformers: ejemplo minimo y autocontenido (dos capas, 9,5 M de parametros, 1,2 minutos de entrenamiento) para explicar tokenizacion, embeddings posicionales, mean pooling y clasificacion.
- Clasificacion rapida de titulares de noticias en ingles: etiquetado de cuatro categorias en pipelines de ingesta con presupuesto de computo muy bajo.
- Filtrado y enrutado de contenidos: separar noticias de deportes, negocios, ciencia/tecnologia y mundo en un agregador o boletin, con inferencia en CPU.
- Baseline de referencia en experimentos de NLP: punto de partida reproducible (commit de datos, semilla, versiones de librerias) frente al que comparar modelos mayores o fine-tunings.
- Pruebas de infraestructura de despliegue: modelo pequeno para validar pipelines de inferencia (servidores, batching, cuantizacion, monitorizacion) antes de pasar a modelos grandes.
- Analisis de sensibilidad a la semilla en proyectos de investigacion: cuantificar cuanto varia la frontera de decision con cambios minimos de inicializacion y orden de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `fancyzhx/ag_news`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9153 |
| Macro F1 | 0,9152 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB de pesos mas activaciones y tokenizador); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: ninguna en particular; el entrenamiento documentado uso una NVIDIA GeForce RTX 5070 Ti, pero la inferencia es viable en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` (el codigo de ejemplo usa `AutoTokenizer` y una clase `TinyTransformerClassifier` definida en `model.py` del repositorio de entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es el tiempo de entrenamiento (1,2 minutos para cinco epocas con batch 64).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el propio autor lo situa dentro de una familia de 20 ejecuciones identicas salvo la semilla (seeds 0 a 19) sobre la misma tarea y dataset; no se dispone de datos de rendimiento de esas otras ejecuciones en la informacion proporcionada.

| Modelo | Parametros | Contexto | Accuracy (ag_news test) | Licencia |
|---|---|---|---|---|
| tiny_transformer-seed_15-ag_news | 9,5 M | 128 tokens | 0,9153 | MIT |
| Otras ejecuciones de la serie (seeds 0-19) | no disponible | no disponible | no disponible | MIT (serie del mismo autor) |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito muy restringido: solo clasifica noticias en ingles en cuatro clases; no genera texto ni resuelve tareas generales.
- Ventana de contexto de 128 tokens con truncado: los textos mas largos pierden informacion.
- Entrenado en un unico dataset (`ag_news`); el rendimiento fuera de ese dominio (otros generos, otros idiomas, textos largos) no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas y de sobreajuste a las convenciones del dataset.
- No hubo seleccion de modelo (se publica el estado de la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Reproducibilidad bit a bit solo garantizada en la misma GPU y stack de software documentados.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el modelo no esta pensado para produccion en dominios distintos de la clasificacion de noticias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_15-ag_news
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
