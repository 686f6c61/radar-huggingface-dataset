# finetunes/tiny_transformer-seed_5-20newsgroups

## Resumen

`tiny_transformer-seed_5-20newsgroups` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups` (20 clases temáticas de noticias en inglés). Se trata de un transformer elemental compuesto por embeddings de tokens, embeddings posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificación. Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, concebidas para estudiar la multiplicidad predictiva en clasificación de texto.

El modelo no es un modelo generativo ni un asistente conversacional: es una pieza experimental de investigación sobre variabilidad entre semillas en entrenamiento desde cero. Su relevancia radica en su reproducibilidad documentada (versiones exactas de librerías, hardware, commit del repositorio y semilla global) y en que publica los logits de test en `eval_logits.npy`, lo que permite analizar desacuerdos entre las 20 ejecuciones. La ventana de contexto efectiva está limitada a 512 tokens truncados y el rendimiento en el conjunto de test es modesto (exactitud 0,5582, macro F1 0,5500).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `pytorch`) |

## Arquitectura y entrenamiento

Arquitectura transformer encoder compacta: `d_model` de 256, 4 cabezas de atención, feed-forward de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. El tokenizador procede de `google/multiberts-seed_0` (WordPiece sin distinción de mayúsculas) en un commit concreto (`1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), y solo se reutiliza el tokenizador, no los pesos. El dataset es `SetFit/20_newsgroups` en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`, con particiones `train` para entrenamiento y `test` para evaluación.

El entrenamiento consistió en 20 épocas, batch de 32, `max_length` de 512 con truncado, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicarlo a embeddings, sesgos ni normalizaciones), warmup lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) fue 5, con algoritmos deterministas activados.

## Capacidades

- Clasificación de texto en 20 categorías temáticas de noticias en inglés (clasificación multiclase de una sola etiqueta).
- Salida de logits por clase (20 logits), no texto generativo; no produce respuestas en lenguaje natural.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento, visión, audio ni otras modalidades.
- Publica `eval_logits.npy` con los logits de todos los ejemplos de `test` en orden del dataset, lo que facilita análisis de desacuerdo entre semillas.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones con la misma configuración y distinta semilla; combinando los logits de test de las 20 ejecuciones se puede medir la tasa de desacuerdo entre modelos equivalentes y construir intervalos de predicción. Es su propósito declarado.
- Reproducción de experimentos de investigación: gracias a las versiones fijadas de librerías, semilla y commit, permite replicar exactamente el entrenamiento en el mismo hardware y pila de software (equivalencia bit a bit esperada solo en esa configuración).
- Clasificación rápida de documentos en inglés en entornos con recursos mínimos: con 9,5 M de parámetros y 512 tokens de contexto, cabe en cualquier GPU consumer e incluso en CPU para lotes pequeños, útil en prototipos de etiquetado temático de noticias.
- Generación de líneas base (baselines) para comparar modelos de clasificación: sirve como referencia de un transformer entrenado desde cero frente a modelos preentrenados ajustados sobre el mismo dataset.
- Análisis de calibración y confianza: al exponer logits de test, permite estudiar calibración de probabilidades y umbrales de confianza en clasificación de 20 clases.
- Docencia y experimentación educativa: su tamaño reducido y entrenamiento en menos de 3 minutos permiten usarlo en talleres sobre transformers, tokenización y bucles de entrenamiento sin depender de modelos preentrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, 20newsgroups) | 0,5582 |
| Macro F1 (test, 20newsgroups) | 0,5500 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones de secuencias de hasta 512 tokens); muy holgado en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el entrenamiento completo dura 2,7 minutos, por lo que también es viable en GPUs consumer de gama baja (RTX 3060, RTX 4060) o en CPU para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo.
- Opciones de despliegue: carga mediante `transformers` con la clase `TinyTransformerClassifier` incluida en el repositorio (`training/models/tiny_transformer_text_classification/model.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo comparte tamaño y propósito con clasificadores transformer entrenados desde cero sobre 20newsgroups, pero no se dispone de datos de rendimiento de alternativas concretas para tabular.

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_5-20newsgroups | 9,5 M | 512 tokens | 0,5582 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento moderado: exactitud de 0,5582 y macro F1 de 0,5500 en 20 clases, lejos de un clasificador preentrenado ajustado; no apto para producción sin evaluación adicional.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 512 tokens con truncado, lo que descarta documentos largos.
- No es un modelo generativo ni conversacional; no puede usarse para generación de texto, preguntas y respuestas ni agentes.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre 20newsgroups, hereda los sesgos temáticos y de vocabulario del dataset.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta; se recomienda calibrar con los logits publicados.
- Licencia MIT: permite uso comercial con atribución de copyright y aviso de licencia; sin restricciones adicionales documentadas.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, versiones de paquetes listadas en la model card).
- No hubo selección de modelo: la versión publicada es la de la última época, sin garantía de ser la mejor.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_5-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
