# finetunes/tiny_transformer-seed_9-ag_news

## Resumen

`tiny_transformer-seed_9-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news` (clasificación de noticias en cuatro categorías: mundo, deportes, negocios y ciencia/tecnología). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas que solo difieren en la semilla aleatoria (semillas 0 a 19), concebidas para estudiar la multiplicidad predictiva: cuánto varían las predicciones de modelos con el mismo diseño y datos cuando cambia únicamente la inicialización y el orden de los datos.

El modelo es deliberadamente elemental: embeddings de tokens y posiciones aprendidas, dos capas de encoder transformer, pooling por media y una cabeza lineal. No es un modelo de propósito general ni un asistente conversacional; es un artefacto de investigación reproducible que alcanza una precisión del 91,53 % y un macro F1 de 91,52 % en la partición de test de AG News. Su interés radica en la reproducibilidad (semilla fijada, versiones de librerías documentadas, código de entrenamiento incluido) y en que el repositorio publica los logits de test (`eval_logits.npy`) para permitir análisis comparativos entre las 20 ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder estándar en versión mínima: embedding de tokens más embedding posicional aprendido, dos capas de encoder con atención multi-cabeza de 4 cabezas y dimensión de modelo 256, red feed-forward de 1024 unidades con activación GELU, normalización previa a cada subcapa (pre-LayerNorm) y dropout de 0,1. La representación de secuencia se agrega mediante mean pooling y se pasa a una capa lineal de 4 clases. El tokenizador es un WordPiece sin mayúsculas tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`); solo se reutiliza el tokenizador, no los pesos.

El entrenamiento se realizó sobre la partición `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) durante 5 épocas, con batch de 64, longitud máxima de 128 tokens, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 9, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto en cuatro categorías de noticias (mundo, deportes, negocios, ciencia/tecnología) para textos en inglés de hasta 128 tokens.
- Inferencia directa sobre logits por clase, lo que permite análisis de calibración, umbrales y multiplicidad predictiva.
- Reproducibilidad determinista documentada (semilla, commits, versiones de librerías y `uv.lock`).
- Publicación de los logits de la partición de test (`eval_logits.npy`) en orden del conjunto de datos para comparar entre semillas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés, coherente con el tokenizador y el corpus de entrenamiento.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones con la misma configuración y distinta semilla; los logits de test publicados permiten medir el desacuerdo entre semillas y cuantificar la inestabilidad de las predicciones en la frontera de decisión.
- Línea base reproducible en investigación: sirve como referencia mínima (9,5 M de parámetros, 1,2 minutos de entrenamiento) frente a la cual comparar arquitecturas o estrategias de entrenamiento en AG News.
- Clasificación rápida de titulares de noticias en inglés: con 128 tokens de contexto y latencia muy baja, puede etiquetar titulares o resúmenes breves en un pipeline de ingesta de noticias.
- Enrutamiento de contenidos en un agregador: asignar cada noticia a una de las cuatro secciones antes de un procesamiento posterior más costoso.
- Filtrado y monitorización temática: detectar de forma aproximada si un flujo de textos breves en inglés pertenece a negocios, deportes, mundo o ciencia/tecnología para alertas o estadísticas.
- Docencia y experimentación con transformers: el código de entrenamiento incluido y la configuración completa permiten reproducir el flujo desde cero en una GPU de consumo en poco más de un minuto.
- Evaluación de técnicas de cuantización o destilación: al ser un modelo pequeño con métricas de referencia publicadas, es un banco de pruebas cómodo para medir la degradación introducida por optimizaciones de despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Conjunto | Métrica | Valor |
|---|---|---|
| `fancyzhx/ag_news` (test) | Accuracy | 0,9153 |
| `fancyzhx/ag_news` (test) | Macro F1 | 0,9152 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 40-60 MB para los pesos (9,5 M de parámetros) más el estado de activaciones para secuencias de hasta 128 tokens; en la práctica, menos de 1 GB en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090 o RTX 5070 Ti; también es viable en CPU para lotes pequeños.
- Cabe holgadamente en GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (el código de ejemplo usa `TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato publicado no es GGUF.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo (5 épocas sobre AG News) tardó 1,2 minutos en una RTX 5070 Ti, lo que indica un coste de inferencia muy bajo.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, los clasificadores encoder pequeños habituales para AG News (por ejemplo, variantes de BERT o DistilBERT ajustadas) tienen entre 60 y 110 millones de parámetros, mientras que este modelo usa 9,5 millones y está entrenado desde cero; no obstante, no hay datos de rendimiento de esos modelos en la información proporcionada para establecer una comparación numérica.

## Limitaciones y advertencias

- Sesgos: al entrenarse solo con AG News en inglés, hereda la distribución temática y estilística de ese corpus (titulares y textos breves de noticias); no se ha evaluado su comportamiento fuera de dominio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en textos ambiguos o fuera de las cuatro categorías.
- Limitación de contexto: la entrada se trunca a 128 tokens, por lo que se pierde información en documentos largos.
- Idioma: solo inglés; el tokenizador WordPiece sin mayúsculas de `multiberts` no está pensado para otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveat de producción: no hubo selección de modelo ni validación independiente; las métricas son las de la última época y no están verificadas por un tercero.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y pila de software documentada.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se lista como 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o que los metadatos están incompletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_9-ag_news
- Conjunto de datos AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (no se proporciona URL directa en la información disponible).
