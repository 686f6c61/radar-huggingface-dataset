# finetunes/tiny_transformer-seed_7-imdb

## Resumen

`tiny_transformer-seed_7-imdb` es un clasificador binario de sentimiento en ingles entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en configuracion que solo difieren en la semilla aleatoria (semillas 0 a 19), disenadas para estudiar multiplicidad predictiva: cuanto varian las predicciones entre modelos con el mismo entrenamiento pero distinta inicializacion.

El modelo tiene 9.525.250 parametros y una arquitectura transformer encoder muy sencilla: embeddings de tokens y posiciones aprendidas, 2 capas de encoder, mean pooling y una capa lineal de clasificacion. La longitud maxima de entrada es de 512 tokens. Es un modelo de laboratorio, no un sistema de produccion: su interes radica en la reproducibilidad bit a bit y en servir de base controlada para analisis de varianza entre semillas.

Su relevancia actual es metodologica: proporciona logits por ejemplo (`eval_logits.npy`) y un stack de software fijado con versiones exactas, lo que permite reproducir experimentos de incertidumbre y acuerdo entre modelos de forma determinista en el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, 4 cabezas, d_model 256, FFN 1024, dropout 0.1) |
| Parametros totales | 9.525.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32/safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La entrada pasa por un embedding de tokens y un embedding posicional aprendido; a continuacion se aplican 2 capas de encoder con 4 cabezas de atencion, dimension de modelo 256 y red feed-forward de 1024, con pre-LayerNorm, activacion GELU y dropout de 0.1. La representacion se agrega mediante mean pooling y se clasifica con una capa lineal de 2 clases.

El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos) en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`. El entrenamiento usa `stanfordnlp/imdb` en el commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`, split `train` para entrenar y `test` para evaluar, con `max_length` 512, 10 epocas, batch 32, AdamW con learning rate 0.0005, weight decay 0.01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping 1.0 y precision fp32. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo tardo 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla global (python/numpy/torch, inicializacion, dropout y orden de datos) es 7; se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion binaria de texto (sentimiento positivo/negativo) en ingles.
- Entrada de hasta 512 tokens con truncado; adecuado para resenas de longitud media.
- Salida de logits por clase, lo que permite analisis de calibracion e incertidumbre.
- Reproducibilidad determinista con semilla fijada y versiones de librerias documentadas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con la misma configuracion y distinta semilla, se pueden comparar predicciones y logits entre semillas para medir cuanto varia la salida ante cambios de inicializacion.
- Analisis de calibracion y confianza: los logits guardados en `eval_logits.npy` permiten calcular temperaturas, curvas de fiabilidad y metricas de incertidumbre sobre el split de test sin reentrenar.
- Linea base academica para clasificacion de sentimiento: sirve como referencia minima (9,5 M parametros, 0,8612 de accuracy) frente a modelos preentrenados tipo BERT en experimentos controlados.
- Validacion de pipelines de entrenamiento desde cero: el stack fijado (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0) y el `uv.lock` permiten verificar que un entorno reproduce exactamente el entrenamiento.
- Docencia y formacion: su tamano reducido y entrenamiento de 3,3 minutos lo hacen util para explicar el flujo completo de un transformer encoder con pooling y clasificador lineal.
- Pruebas de infraestructura de inferencia: por su huella minima, es adecuado para validar despliegues con la API de PyTorch o `transformers` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb / test | 0.8612 |
| Macro F1 | stanfordnlp/imdb / test | 0.8612 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M parametros, aproximadamente 38 MB de pesos mas activaciones para batch pequeno y secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti y tardo 3,3 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card (`TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_7-imdb | 9,5 M | 512 tokens | 0,8612 | MIT | Hugging Face (0 descargas, 0 likes) |
| Otras ejecuciones de la serie (semillas 0-19) | 9,5 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |
| Modelos preentrenados tipo BERT para IMDB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens; las resenas mas largas se truncan y pueden perder informacion relevante.
- Entrenado exclusivamente en resenas de cine de IMDB; el dominio de aplicacion es muy estrecho y no se espera buena generalizacion fuera de ese tipo de texto.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si de clasificaciones erroneas y de sobreajuste al dominio.
- No se realizo seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de ser el mejor checkpoint.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y stack de software.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- Uso en produccion no recomendado: es un artefacto de investigacion con 0 descargas y 0 likes, sin validacion externa.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_7-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo (segun la model card)
