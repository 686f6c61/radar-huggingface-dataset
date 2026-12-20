# finetunes/tiny_transformer-seed_4-ag_news

## Resumen

`tiny_transformer-seed_4-ag_news` es un clasificador de texto basado en un transformer diminuto entrenado desde cero sobre el conjunto de datos AG News (cuatro clases: mundo, deportes, negocios y ciencia/tecnologia). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, pensadas para estudiar multiplicidad predictiva. El modelo tiene 9,5 millones de parametros y una arquitectura muy sencilla: embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificacion.

Su relevancia es metodologica mas que de rendimiento: al ser entrenado desde cero, con codigo, configuracion y `uv.lock` publicados, y con los logits de todo el conjunto de test almacenados en `eval_logits.npy`, sirve como pieza reproducible para investigar variabilidad entre semillas, calibracion o desacuerdo entre modelos. Alcanza un 91,41 % de accuracy y un 91,39 % de macro F1 en el split de test de AG News, cifras notables para un modelo de apenas 9,5 M de parametros.

No es un modelo generativo ni multilingue: es un clasificador de secuencias en ingles, con ventana de 128 tokens y licencia MIT, lo que facilita su uso como linea base ligera o como componente de experimentos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) con mean pooling y cabeza lineal |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado, `max_length=128`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La entrada pasa por un embedding de tokens y un embedding posicional aprendido; a continuacion se aplican dos capas de encoder transformer con `d_model=256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida se aplica mean pooling y una capa lineal que produce los logits de las cuatro clases de AG News.

El tokenizador (solo vocabulario, sin pesos) proviene de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`, es WordPiece sin distincion de mayusculas. El entrenamiento usa `fancyzhx/ag_news` en el commit `eb185aade064a813bc0b7f42de02595523103ca4`, con 5 epocas, batch de 64, AdamW con lr 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 4.

## Capacidades

- Clasificacion de texto en cuatro categorias de noticias (mundo, deportes, negocios, ciencia/tecnologia).
- Procesamiento de secuencias en ingles de hasta 128 tokens.
- Inferencia determinista y reproducible bajo el mismo hardware y versiones de librerias.
- Exportacion de logits por ejemplo (`eval_logits.npy`) para analisis de incertidumbre y multiplicidad predictiva.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para flujos de agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Linea base academica para multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y los logits de test almacenados, se puede medir el desacuerdo entre modelos y estudiar que ejemplos son inestables entre semillas.
- Clasificacion rapida de titulares de noticias: el modelo asigna una de cuatro categorias a titulares o resumenes cortos en ingles con una latencia minima, adecuado para preetiquetado de corpus o enrutamiento de contenidos.
- Filtrado previo en pipelines de datos: se puede usar para separar noticias de deportes, negocios, mundo y ciencia/tecnologia antes de aplicar modelos mas costosos o anotaciones humanas.
- Experimentos de calibracion: al disponer de logits por ejemplo en `eval_logits.npy`, es util para comparar tecnicas de calibracion (temperatura, Platt scaling) sin reentrenar.
- Docencia y prototipado de transformers: con 9,5 M de parametros y entrenamiento de 1,2 minutos en una GPU consumer, sirve para ensenar el ciclo completo de entrenamiento, evaluacion y reproducibilidad.
- Componente ligero en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja para clasificar volumenes moderados de texto en ingles sin requerir infraestructura de inferencia pesada.
- Estudio de sensibilidad a la semilla: util para analizar como cambian las predicciones y las metricas agregadas entre ejecuciones identicas salvo por la semilla.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `fancyzhx/ag_news` / test | 0,9141 |
| Macro F1 | `fancyzhx/ag_news` / test | 0,9139 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 9,5 M de parametros (los pesos ocupan aproximadamente 38 MB); con overhead de activaciones y tokenizador, el consumo es minimo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: al ser un `TinyTransformerClassifier` personalizado con `pytorch` y `transformers`, se carga con `from_pretrained` y se ejecuta en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny_transformer-seed_4-ag_news` | 9,5 M | 128 tokens | 0,9141 | MIT | Hugging Face |
| `tiny_transformer-seed_0-ag_news` (misma serie) | 9,5 M | 128 tokens | No disponible en la informacion | MIT | Hugging Face |
| Otros clasificadores de AG News | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la unica comparacion directa posible es con las otras ejecuciones de la misma serie (semillas 0 a 4), cuyos resultados individuales no se incluyen en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en AG News (cuatro clases de noticias en ingles); no generaliza a otras tareas de clasificacion ni a otros dominios sin reentrenamiento.
- Ventana de contexto limitada a 128 tokens; los textos mas largos se truncan, lo que puede degradar la precision en documentos extensos.
- Solo ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- No se aplico seleccion de modelo: se publica el estado de la ultima epoca, lo que puede no ser el punto optimo de generalizacion.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software; en otro hardware o versiones pueden aparecer diferencias.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias y con codigo de inferencia personalizado (`TinyTransformerClassifier`), por lo que requiere copiar `model.py` del repositorio de entrenamiento.
- Los resultados de benchmark estan declarados por el autor y no han sido verificados de forma independiente.
- No hay soporte documentado para cuantizacion ni para motores de inferencia estandar de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_4-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: `training/` dentro del repositorio del modelo (ruta `training/models/tiny_transformer_text_classification/model.py` segun la model card)
