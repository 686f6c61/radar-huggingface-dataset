# finetunes/tiny_transformer-seed_1-ag_news

## Resumen

`tiny_transformer-seed_1-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en inglés etiquetadas en cuatro categorías (World, Sports, Business, Sci/Tech). Lo publica el usuario `finetunes` bajo licencia MIT y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar la multiplicidad predictiva: hasta qué punto modelos con el mismo dato y arquitectura discrepan en sus predicciones.

La arquitectura es deliberadamente elemental: embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, mean pooling y una capa lineal de clasificación, con dimensión de modelo 256 y cuatro cabezas de atención. El entrenamiento completo dura 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso de estudio reproducible más que en un modelo de propósito general.

Su relevancia es metodológica: sirve como referencia educativa para entender el pipeline completo de un transformer de clasificación, para reproducir experimentos de variabilidad entre semillas y para disponer de un baseline ligero y rápido en tareas de clasificación de noticias en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parámetros totales | 9.525.764 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento) |
| Tipos de cuantización | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de encoder transformer para clasificación: embedding de tokens, embedding posicional aprendido, dos capas de encoder con pre-LayerNorm, activación GELU y dropout de 0,1, seguido de mean pooling sobre la secuencia y una capa lineal que proyecta a las cuatro clases de AG News. El tokenizador es un WordPiece sin capitalización tomado de `google/multiberts-seed_0` (solo vocabulario, sin pesos preentrenados), lo que refuerza el carácter from-scratch del experimento.

El entrenamiento usa el split `train` de `fancyzhx/ag_news` con truncado a 128 tokens, 5 épocas, tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, clipping de gradiente 1,0 y precisión fp32. No hay selección de modelo: se publica el estado tras la última época. El proceso completo tarda 1,2 minutos. La reproducibilidad está documentada con la semilla global 1, el commit del repositorio, las versiones exactas de todas las dependencias y el hardware empleado; se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Inferencia sobre secuencias de hasta 128 tokens, con truncado automático.
- Salida de logits por clase, lo que permite análisis de incertidumbre y estudios de multiplicidad predictiva.
- Ejecución en CPU o GPU muy modesta gracias a sus 9,5 millones de parámetros.
- Uso como baseline reproducible en experimentos de variabilidad entre semillas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de titulares de noticias en un pipeline de agregación: el modelo asigna una de las cuatro categorías a cada titular en milisegundos, adecuado para preetiquetar grandes volúmenes antes de una revisión humana.
- Estudio de multiplicidad predictiva: al disponer de cinco semillas con el mismo entrenamiento, se pueden comparar los logits de test y medir cuántos ejemplos reciben predicciones discrepantes, un análisis habitual en investigación sobre fiabilidad de modelos.
- Baseline en experimentos académicos: sirve como referencia rápida (1,2 minutos de entrenamiento) frente a la que comparar arquitecturas más grandes o modelos preentrenados en la misma tarea.
- Docencia y aprendizaje: el código completo, la configuración y el `uv.lock` están en el repositorio, lo que permite reproducir paso a paso un entrenamiento de transformer desde cero.
- Filtrado temático en sistemas de monitorización de medios: con 128 tokens de contexto y una latencia mínima, puede etiquetar flujos de noticias en tiempo real en entornos con recursos limitados.
- Componente de enrutamiento en pipelines de PLN: como primera etapa para decidir qué especialista (por ejemplo, un modelo de resumen o de análisis financiero) debe procesar cada noticia según su categoría.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9172 |
| Macro F1 | 0,9172 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (9,5 millones de parámetros, unos 38 MB de pesos más activaciones), por lo que cabe en cualquier GPU consumer, integrada o incluso en CPU.
- GPU recomendadas: cualquiera; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, pero el modelo es viable en hardware muy inferior.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en la mayoría de equipos sin GPU dedicada.
- Opciones de despliegue: PyTorch nativo con la clase `TinyTransformerClassifier` del repositorio; al ser un transformer estándar, es exportable a ONNX o TorchScript. No se ha publicado integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera inferencia por lotes en el orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_1-ag_news | 9,5 M | 128 tokens | 0,9172 (test, autor) | MIT | Hugging Face |
| DistilBERT base uncased | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| BERT base uncased | 110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y BERT es orientativa por categoría (clasificadores transformer en inglés): el modelo tiny es entre 7 y 11 veces más pequeño y entrena desde cero en minutos, pero no se dispone de sus resultados en AG News dentro de la información proporcionada para comparar cifras directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con AG News, hereda la distribución temática y estilística de ese corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas o sobreconfiadas en textos fuera de dominio.
- Limitaciones de contexto e idioma: ventana de 128 tokens con truncado, solo inglés y solo cuatro clases; cualquier texto más largo pierde información y cualquier otro idioma o tarea queda fuera de su ámbito.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- Caveats para producción: no hubo selección de modelo (se publica el estado de la última época), los resultados de benchmark no están verificados y la reproducibilidad bit a bit solo se garantiza en el mismo hardware y versiones de software.
- El modelo forma parte de un experimento sobre multiplicidad predictiva: las cinco semillas pueden discrepar entre sí, lo que conviene tener en cuenta si se elige una sola para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_1-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Resultado de búsqueda web (no relacionado con el modelo): https://cointelegraph.com/news/paypal-new-stablecoin
