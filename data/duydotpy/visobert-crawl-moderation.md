# duydotpy/visobert-crawl-moderation

## Resumen

`duydotpy/visobert-crawl-moderation` es un modelo de clasificacion de texto en vietnamita obtenido mediante ajuste fino del encoder `uitnlp/visobert` sobre el dataset `duydotpy/comments_classification`. Su tarea es la moderacion de comentarios procedentes de rastreo web, clasificandolos en tres categorias: `CLEAN` (0), `OFFENSIVE` (1) y `HATE` (2).

Arquitectura XLM-RoBERTa con 97.568.259 parametros (aproximadamente 97,6 M), empaquetado en formato safetensors con un tamano de repositorio de 0,4 GB. El autor reporta una exactitud en test de 0,8347 y un Macro-F1 de 0,6630, lo que indica un rendimiento razonable en la clase mayoritaria pero una capacidad limitada para separar las clases minoritarias de contenido ofensivo y de odio.

El modelo es relevante como punto de partida para pipelines de moderacion de contenido en vietnamita, aunque su licencia no esta declarada y no se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento mas alla de los hiperparametros. Su uso en produccion requiere validacion adicional, especialmente en las clases `OFFENSIVE` y `HATE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, tags: xlm-roberta) |
| Parametros totales | 97.568.259 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base `uitnlp/visobert`, orientado a vietnamita) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `uitnlp/visobert`, un encoder de la familia XLM-RoBERTa con 97.568.259 parametros. Se trata de un ajuste fino para clasificacion de secuencias con tres etiquetas: `0 = CLEAN`, `1 = OFFENSIVE` y `2 = HATE`.

El entrenamiento se realizo sobre el dataset `duydotpy/comments_classification` con los siguientes hiperparametros: learning rate de 3e-05, batch size de 8x2, 2 epocas, weight decay de 0.0 y warmup de 0.0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de RLHF/DPO (poco habituales en encoders de clasificacion) ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Clasificacion de texto en tres clases: `CLEAN`, `OFFENSIVE` y `HATE`.
- Moderacion de comentarios procedentes de rastreo web (crawl), segun el nombre del modelo.
- Modelo encoder de la familia XLM-RoBERTa, por lo que su uso esperado es de clasificacion de secuencias, no de generacion de texto.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue explicita, aunque el modelo base `uitnlp/visobert` esta orientado al vietnamita.
- No se ha documentado modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Moderacion de comentarios en plataformas vietnamitas: el modelo clasifica cada comentario en `CLEAN`, `OFFENSIVE` o `HATE`, permitiendo filtrar automaticamente contenido ofensivo antes de su publicacion o escalarlo a revision humana.
- Pre-filtrado en pipelines de rastreo web: tras extraer comentarios de paginas rastreadas, el modelo descarta contenido ofensivo o de odio antes de almacenarlo en bases de datos o indices de busqueda.
- Revision humana asistida: ordenar la cola de moderacion priorizando los comentarios con mayor probabilidad de pertenecer a `OFFENSIVE` o `HATE`, reduciendo el tiempo de revision manual.
- Investigacion sobre discurso de odio en vietnamita: uso del modelo como linea base para estudios sobre prevalencia de contenido ofensivo en corpus de comentarios web.
- Deteccion de toxicidad en foros y secciones de comentarios: integracion como servicio de inferencia (por ejemplo, con un endpoint de clasificacion) para marcar comentarios en tiempo real.
- Analisis de datasets de moderacion: etiquetado automatico de grandes volumenes de comentarios para construir o ampliar corpus de entrenamiento de modelos mas grandes.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Test Accuracy | 0.8347 |
| Test Macro-F1 | 0.6630 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~97,6 M de parametros, la inferencia en precision FP32 requiere aproximadamente 0,4 GB de pesos, mas overhead de activaciones; en FP16/BF16 se reduce a unos 0,2 GB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100/H100 para despliegues de alto throughput.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo safetensors de la familia XLM-RoBERTa, es compatible con frameworks de inferencia estandar como Hugging Face Transformers, ONNX Runtime, TorchScript y servidores de inferencia tipo TGI o vLLM (aunque vLLM esta mas orientado a modelos generativos). No se ha documentado soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria (clasificadores de moderacion en vietnamita). Los datos disponibles del modelo son:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duydotpy/visobert-crawl-moderation | 97.568.259 | no disponible | Accuracy 0.8347, Macro-F1 0.6630 | no disponible | Hugging Face |
| uitnlp/visobert (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de moderacion en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos; al entrenarse sobre un dataset de comentarios rastreados, puede heredar los sesgos de dicho corpus.
- Riesgo de alucinacion: al ser un modelo de clasificacion, no genera texto, pero puede producir falsos positivos y falsos negativos, especialmente en las clases `OFFENSIVE` y `HATE`, como sugiere el Macro-F1 de 0,6630.
- Limitaciones de contexto o idioma: no se ha documentado la longitud maxima de contexto ni los idiomas soportados; el modelo base esta orientado al vietnamita, por lo que su uso en otros idiomas no esta garantizado.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no se puede asumir su uso comercial sin consultar al autor.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion por parte de la comunidad; el dataset de entrenamiento no esta documentado en detalle; y el rendimiento en clases minoritarias es limitado, por lo que se recomienda validacion adicional y posible ajuste de umbrales antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/duydotpy/visobert-crawl-moderation
- Modelo base: https://huggingface.co/uitnlp/visobert
- Dataset: https://huggingface.co/datasets/duydotpy/comments_classification
