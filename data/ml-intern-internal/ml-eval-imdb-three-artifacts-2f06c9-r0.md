# ml-intern-internal/ml-eval-imdb-three-artifacts-2f06c9-r0

## Resumen

El modelo `ml-eval-imdb-three-artifacts-2f06c9-r0` es un clasificador binario de sentimiento en resenas de cine, obtenido mediante fine-tuning completo de `distilbert/distilbert-base-uncased` (67 millones de parametros) sobre el Large Movie Review Dataset de Stanford (IMDB). Lo publica el espacio interno `ml-intern-internal`, asociado a la herramienta ML Intern de Hugging Face, y su proposito es servir como artefacto de evaluacion de un pipeline automatizado de entrenamiento y evaluacion de modelos, no como un modelo de produccion generalista.

Se trata de un transformer encoder de tipo DistilBERT con 6 capas, dimension oculta 768 y 12 cabezas de atencion, al que se le anade una cabeza de clasificacion lineal de dos clases (`neg` = 0, `pos` = 1). El contexto de entrada esta limitado a 512 tokens, por lo que las resenas largas se truncan. La relevancia actual es limitada: es un modelo de referencia interno con cero descargas y cero likes, util para reproducir el flujo de evaluacion de ML Intern y como linea base de clasificacion de sentimiento.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, aunque el modelo hereda las caracteristicas y limitaciones del checkpoint base `distilbert-base-uncased`, entrenado originalmente en ingles sin distincion de mayusculas y minúsculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, hidden 768, 12 cabezas) con cabeza de clasificacion lineal |
| Parametros totales | 67 millones (heredados del base; la cabeza de clasificacion anade un numero reducido de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenizacion) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (el base es principalmente ingles; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de `transformers`; no se confirma en la model card) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, destilado de BERT-base, con 6 capas, 768 dimensiones ocultas y 12 cabezas de atencion, al que se anade una capa lineal de clasificacion para dos etiquetas. El modelo base no distingue mayusculas de minusculas (`uncased`) y fue preentrenado originalmente en ingles. Sobre esta base se realiza un fine-tuning completo (no LoRA ni adaptadores) de 2 epocas con learning rate 2e-5, batch size 16 por dispositivo con padding dinamico, precision fp16, weight decay 0.01 y semilla 42, cargando al final el mejor checkpoint segun la accuracy de test (`load_best_model_at_end`).

Los datos de entrenamiento son las 25.000 resenas etiquetadas del split `plain_text/train` del dataset `stanfordnlp/imdb`, y la evaluacion se hace sobre las 25.000 resenas del split `plain_text/test`. No se documenta el numero de tokens totales vistos ni si hubo aumentacion de datos. El script de entrenamiento (`train.py`) esta incluido en el repositorio y los registros de perdida y accuracy por epoca se envian a un panel de Trackio. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion binaria de sentimiento (`neg` / `pos`) sobre texto en ingles, principalmente resenas de cine.
- Inferencia mediante el pipeline `text-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Entrada de hasta 512 tokens con truncado automatico de resenas largas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el base es fundamentalmente ingles.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Linea base de clasificacion de sentimiento: util como referencia para comparar fine-tunings posteriores sobre IMDB dentro de un mismo pipeline de evaluacion.
- Evaluacion de pipelines de ML Intern: el modelo existe como artefacto de un flujo automatizado de entrenamiento y evaluacion, y sirve para validar que el pipeline produce checkpoints cargables con `transformers`.
- Analisis de opiniones en prototipos: clasificar resenas de productos o peliculas en positivas o negativas para un panel interno, aceptando el limite de 512 tokens.
- Filtrado de resenas en un sistema de moderacion o curacion: descartar o priorizar resenas negativas en un corpus pequeno en ingles antes de un analisis manual.
- Docencia y demostracion: ejemplo reproducible de fine-tuning de DistilBERT con `Trainer`, fp16 y carga del mejor checkpoint, con script y logs publicos.
- Etiquetado asistido de datos: generar etiquetas preliminares de sentimiento sobre resenas en ingles para su posterior revision humana, dado el bajo coste computacional del modelo.
- Pruebas de integracion de endpoints: validar el despliegue de un endpoint `text-classification` con un modelo pequeno y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la accuracy de test sobre las 25.000 resenas se registra en el panel de Trackio durante la ejecucion y se reportara en el README cuando finalice el entrenamiento, pero no incluye cifras en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 67 millones de parametros; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en CPU y en entornos con poca memoria.
- Opciones de despliegue: pipeline `text-classification` de `transformers`, `text-generation-inference` (TGI) para endpoints compatibles, y potencialmente `llama.cpp` u Ollama si se convierte a GGUF, aunque no se documentan conversiones.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-eval-imdb-three-artifacts-2f06c9-r0 | 67 M | 512 tokens | Clasificacion de sentimiento binaria (IMDB) | Apache 2.0 | Repositorio interno, 0 descargas |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Clasificacion de sentimiento binaria (SST-2) | Apache 2.0 | Publico en Hugging Face, ampliamente usado |
| roberta-base (fine-tuned en IMDB) | 125 M | 512 tokens | Clasificacion de sentimiento binaria | MIT | Multiples checkpoints publicos |
| textattack/bert-base-uncased-imdb | 110 M | 512 tokens | Clasificacion de sentimiento binaria (IMDB) | Apache 2.0 | Publico en Hugging Face |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de cifras de rendimiento comparadas para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo de evaluacion interna: cero descargas y cero likes, sin validacion externa ni resultados de benchmark publicados.
- Entrenado solo en resenas de cine en ingles; el rendimiento en otros dominios o idiomas no esta documentado y probablemente sea pobre.
- Truncado a 512 tokens: las resenas largas pierden informacion, lo que puede degradar la clasificacion.
- Riesgo de sesgo heredado del corpus IMDB y del base `distilbert-base-uncased`, incluyendo sesgos de dominio y de estilo de resena.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero puede producir etiquetas erroneas con alta confianza en entradas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del dataset IMDB y del checkpoint base.
- No apto para produccion sin una evaluacion propia sobre el dominio objetivo; el autor no garantiza exactitud ni mantenimiento.
- No se documentan limitaciones de contexto adicionales ni comportamiento multilingue.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-2f06c9-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Demo Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-2f06c9-r0-demo
- Panel de Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-distilbert-trackio
- Referencia del dataset (Maas et al., ACL 2011): no disponible como enlace en la informacion proporcionada
- ML Intern: https://hf.co/chat?mode=ml-intern
