# ml-intern-internal/ml-eval-imdb-three-artifacts-f3ca78-r0

## Resumen

El modelo `ml-intern-internal/ml-eval-imdb-three-artifacts-f3ca78-r0` es un clasificador binario de sentimiento (negativo/positivo) obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el split de entrenamiento `plain_text` del dataset `stanfordnlp/imdb`. Lo publica la organizacion `ml-intern-internal` dentro de un flujo automatizado de evaluacion de "ML Intern", una herramienta de Hugging Face que orquesta trabajos de entrenamiento a partir de un script `train.py` versionado en el propio repositorio.

El punto critico es que, en el momento de la publicacion, el repositorio no contiene pesos entrenados: la model card indica explicitamente "training pending" y que los pesos se subiran automaticamente cuando finalice el trabajo de entrenamiento descrito. Por tanto, el artefacto disponible es la definicion reproducible del job (script, configuracion e hiperparametros) y no un modelo listo para inferencia.

La relevancia es acotada: se trata de una pieza de infraestructura de evaluacion interna, no de un modelo de proposito general. Su interes tecnico esta en documentar un pipeline reproducible de clasificacion de sentimiento con DistilBERT sobre IMDB, con particiones de validacion reservadas y evaluacion sobre el test completo de 25.000 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | 66 millones (arquitectura `distilbert-base-uncased`; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de entrada, con truncacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles; la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos aun no se han publicado; el modelo base usa safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la de `distilbert-base-uncased`: un encoder transformer de 6 capas y 66 millones de parametros, destilado de BERT-base, con vocabulario WordPiece sin distincion de mayusculas. Sobre esta base se anade una cabeza de clasificacion para dos etiquetas (negativo/positivo).

La configuracion de entrenamiento declarada en la model card es la siguiente: dataset `stanfordnlp/imdb` en el split `plain_text`, con 23.000 ejemplos de entrenamiento, 2.000 de validacion reservados y 25.000 de test; longitud de entrada maxima de 512 tokens con truncacion; 3 epocas, learning rate 2e-5, batch de 16, precision bf16 y optimizador AdamW. La seleccion del checkpoint se hace por exactitud de validacion y la metrica final es la exactitud sobre el test completo de 25.000 ejemplos. El entrenamiento se lanza mediante `hf jobs uv run` sobre un flavor `a10g-small`, con una duracion estimada de 15 a 20 minutos para la ejecucion completa. El registro de metricas se envia a un Space de Trackio.

No se documentan innovaciones tecnicas adicionales: es un fine-tuning estandar de clasificacion, sin RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion binaria de sentimiento en texto (negativo/positivo).
- Procesamiento de entradas de hasta 512 tokens con truncacion.
- Entrenamiento reproducible a partir del script `train.py` incluido en el repositorio.
- Evaluacion estandarizada sobre el test completo de IMDB (25.000 ejemplos).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de productos o peliculas: el modelo, una vez entrenado, asignaria una etiqueta de polaridad a cada resena de hasta 512 tokens, adecuado para volcados masivos de opiniones en ingles.
- Monitorizacion de reputacion en redes sociales: filtrado automatico de menciones negativas para priorizar respuestas del equipo de atencion, con la ventaja de un coste de inferencia bajo al tratarse de un modelo de 66 millones de parametros.
- Enrutamiento de tickets de soporte: preetiquetado de quejas frente a comentarios positivos para dirigir cada caso al flujo adecuado, aprovechando la latencia reducida del encoder.
- Baseline en experimentos de NLP: punto de partida reproducible para comparar tecnicas de fine-tuning o aumentos de datos sobre IMDB, dado que el repositorio incluye la definicion completa del job.
- Validacion de pipelines de formacion: uso del script `train.py` como plantilla para lanzar trabajos de `hf jobs` en otros datasets de clasificacion.
- Docencia y tutoriales: ejemplo autocontenido de fine-tuning de DistilBERT con particiones de validacion reservadas y evaluacion sobre test completo.
- Filtrado de contenido en foros: deteccion de mensajes con carga negativa para moderacion previa, siempre que el dominio sea proximo a resenas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define la metrica final (exactitud sobre el test de 25.000 ejemplos de IMDB) pero no reporta su valor, dado que el entrenamiento esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300-500 MB en fp32 para los 66 millones de parametros, sin contar overhead del runtime; en fp16 o int8 se reduce a la mitad o menos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); para entrenamiento el job declara un flavor `a10g-small`.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, ONNX Runtime, o servidores de inferencia compatibles con modelos de clasificacion (por ejemplo, Text Embeddings Inference no aplica; TGI esta orientado a generacion).
- Latencia y throughput estimados: no disponibles; para un encoder de 66 millones y secuencias de 512 tokens se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned IMDB) | 66 M | 512 tokens | Clasificacion binaria de sentimiento | apache-2.0 | Pesos pendientes de publicacion |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | Clasificacion binaria de sentimiento | apache-2.0 | Pesos publicados |
| `textattack/bert-base-uncased-imdb` | 110 M | 512 tokens | Clasificacion binaria de sentimiento en IMDB | apache-2.0 | Pesos publicados |
| `distilbert-base-uncased` (base) | 66 M | 512 tokens | Modelo de lenguaje enmascarado | apache-2.0 | Pesos publicados |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados en el momento de la publicacion: la model card indica "training pending". No es utilizable para inferencia hasta que finalice el job.
- El modelo base es principalmente ingles y el dataset IMDB esta en ingles; no se declaran capacidades multilingues.
- Entrenado exclusivamente sobre resenas de peliculas: el dominio de aplicacion esta sesgado hacia ese tipo de texto y el registro informal.
- La truncacion a 512 tokens descarta informacion en documentos largos, lo que puede alterar la clasificacion de resenas extensas.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas en dominios alejados del entrenamiento.
- Sesgos inheritos del corpus IMDB (sesgo de seleccion de usuarios que resenan peliculas) y del modelo base.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset IMDB para usos derivados.
- No se han publicado metricas de evaluacion, por lo que no es posible validar la calidad del modelo final.
- El identificador del repositorio sugiere un artefacto de evaluacion interna; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-f3ca78-r0
- Demo asociada: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-f3ca78-r0-demo
- Registro de metricas (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-distilbert-trackio
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- ML Intern: https://hf.co/chat?mode=ml-intern
