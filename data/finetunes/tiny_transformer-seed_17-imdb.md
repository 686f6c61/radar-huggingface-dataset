# finetunes/tiny_transformer-seed_17-imdb

## Resumen

`tiny_transformer-seed_17-imdb` es un clasificador binario de sentimiento en ingles entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, concebidas para estudiar multiplicidad predictiva: hasta que punto modelos con la misma arquitectura y los mismos datos discrepan entre si en las predicciones.

El modelo es deliberadamente pequeno: 9.525.250 parametros, con embeddings de tokens, embeddings posicionales aprendidos, dos capas de encoder transformer, mean pooling y una cabeza lineal de dos clases. Con 512 tokens de longitud maxima, alcanza una precision de 0,859 y un F1 macro de 0,859 en el split de test de IMDB.

Su interes no es competitivo frente a clasificadores de produccion, sino metodologico: el repositorio incluye los logits de todos los ejemplos de test (`eval_logits.npy`), el codigo de entrenamiento y las versiones exactas del entorno, lo que permite reproducir el entrenamiento y comparar predicciones entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) con mean pooling y cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer encoder minimo: embedding de tokens, embedding posicional aprendido, dos capas de encoder con atencion multi-cabeza de 4 cabezas y dimension interna de 256, normalizacion pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida de las capas se aplica mean pooling y una capa lineal de clasificacion de dos clases. El tokenizador es WordPiece sin distinguir mayusculas, tomado de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5` (solo tokenizador, sin pesos).

El entrenamiento se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), con truncado a 512 tokens, 10 epocas, tamano de lote 32, AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) fue 17, con algoritmos deterministas activados; la igualdad bit a bit solo esta garantizada en la misma GPU y pila de software.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de texto en ingles.
- Clasificacion de textos de hasta 512 tokens; los textos mas largos se truncan.
- Salida de logits por clase (se pueden aplicar softmax o umbral para obtener probabilidades).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No soporta generacion de texto, codigo ni matematicas.
- No tiene capacidades multimodales (vision, audio) ni modo de pensamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas de la serie sobre los mismos ejemplos de test para medir el desacuerdo entre modelos identicos en arquitectura y datos.
- Analisis de sentimiento en resenas de productos o peliculas en ingles, con textos de hasta 512 tokens, como linea base ligera de bajo coste.
- Referencia reproducible para investigacion: el repositorio incluye codigo de entrenamiento, configuracion, `uv.lock`, commit del repositorio y versiones de librerias, lo que permite replicar el experimento y validar metodologias de evaluacion.
- Docencia y formacion: ejemplo completo y autocontenido de entrenamiento de un transformer desde cero en 3,3 minutos, util para explicar embeddings, atencion y pooling.
- Filtrado previo de corpus: clasificar rapidamente grandes volumenes de texto en ingles con un modelo de 9,5 M de parametros que cabe en CPU.
- Evaluacion de tecnicas de calibracion o deteccion de incertidumbre: al disponer de logits por ejemplo y de 20 semillas, sirve para probar metodos de estimacion de confianza.
- Pruebas de infraestructura de despliegue: modelo pequeno para validar pipelines de inferencia (exportacion, servidores, cuantizacion) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica (split test de `stanfordnlp/imdb`) | Valor |
|---|---|
| Accuracy | 0,8590 |
| Macro F1 | 0,8590 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40-80 MB en fp32 (9,5 M de parametros), mas el coste de activaciones segun el lote y la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 3,3 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card (clase `TinyTransformerClassifier` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors en fp32 no esta pensado para esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa. Como referencia cualitativa, la propia serie incluye 19 ejecuciones adicionales (`tiny_transformer-seed_0` a `seed_19`) con la misma arquitectura, datos y protocolo, que difieren unicamente en la semilla aleatoria; son los comparables directos para analizar variabilidad de predicciones.

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia |
|---|---|---|---|---|
| tiny_transformer-seed_17-imdb | 9.525.250 | 512 tokens | 0,859 | MIT |
| Otras semillas de la serie (0-19) | 9.525.250 | 512 tokens | No disponible en la informacion proporcionada | MIT |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse solo con resenas de IMDB en ingles, el modelo puede heredar los sesgos del dominio y del vocabulario del conjunto.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la salida es una clasificacion binaria que puede ser erronea con confianza alta; no se han publicado metricas de calibracion.
- Limitaciones de contexto e idioma: solo ingles y maximo 512 tokens; los textos mas largos se truncan, lo que puede eliminar informacion relevante para la clasificacion.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del conjunto de datos `stanfordnlp/imdb` para usos derivados.
- Caveats para produccion: el modelo no paso por seleccion de checkpoint (se publica el estado de la ultima epoca), no se verificaron los resultados de la model card (`verified: false`) y la reproducibilidad bit a bit solo esta garantizada en la misma GPU y versiones de software documentadas.
- No incluye cabecera de generacion ni tokenizador propio: depende del tokenizador de `google/multiberts-seed_0` y de la clase `TinyTransformerClassifier` definida en el repositorio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_17-imdb
- Conjunto de datos IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_17-imdb/tree/main/training)
- Logits de evaluacion: `eval_logits.npy` en el repositorio del modelo
