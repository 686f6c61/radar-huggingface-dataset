# GloriaSimiyu/kiswahili-news-classifier

## Resumen

`GloriaSimiyu/kiswahili-news-classifier` es un modelo de clasificacion de texto en kiswahili (swahili) desarrollado por Gloria Simiyu, Sam y Kate en el marco del proyecto de la asignatura MIT 8331 Natural Language Processing. Consiste en un ajuste fino de XLM-RoBERTa-base sobre el corpus MasakhaNEWS en kiswahili, y asigna a cada articulo periodistico una de siete categorias tematicas: negocios, entretenimiento, salud, politica, religion, deportes y tecnologia.

El modelo resuelve una tarea concreta de bajo y medio recurso: la categorizacion automatica de noticias en una lengua africana con cobertura limitada en los sistemas comerciales habituales. Se selecciono como la mejor de seis ejecuciones (AfroXLMR-base y XLM-R-base, tres semillas cada una) segun el macro-F1 de validacion (0,880), y alcanza un macro-F1 de 0,824 ± 0,014 en el conjunto de test oficial de MasakhaNEWS.

Su relevancia actual es acotada pero clara: es un artefacto reciente (publicado en diciembre de 2026) con 278 millones de parametros, ventana de 512 tokens y pesos en safetensors listos para `transformers`. Su uso esta pensado para prototipos academicos y pipelines de clasificacion de noticias en kiswahili, no para produccion critica, dada la ausencia de licencia explicita y las limitaciones documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), ajuste fino para clasificacion de secuencias |
| Parametros totales | 278.049.031 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado; cabecera y texto de apertura) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Kiswahili (`sw`); el modelo base XLM-RoBERTa es multilingue, pero el ajuste fino se realizo solo sobre kiswahili |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer de 12 capas y 278 millones de parametros, y lo ajusta como clasificador de secuencias con siete etiquetas de salida. La entrada se limita a 512 tokens, de modo que en articulos largos solo se procesan la cabecera y el inicio del cuerpo. El entrenamiento se realizo sobre el subconjunto de kiswahili de MasakhaNEWS, con 1.658 articulos de entrenamiento.

La eleccion del checkpoint final se hizo comparando AfroXLMR-base y XLM-R-base con tres semillas por configuracion (seis ejecuciones en total) y seleccionando la de mayor macro-F1 en validacion (0,880). No se documenta en la informacion disponible el uso de tecnicas adicionales como RLHF, DPO, decodificacion especulativa o atencion lineal; al tratarse de una tarea de clasificacion, no hay generacion autoregresiva.

## Capacidades

- Clasificacion de texto en kiswahili en siete clases tematicas: negocios, entretenimiento, salud, politica, religion, deportes y tecnologia.
- Clasificacion de etiqueta unica: cada articulo recibe exactamente una categoria.
- Procesamiento de cabecera y cuerpo inicial de articulos periodisticos (hasta 512 tokens).
- Inferencia estandar mediante la libreria `transformers` con `pipeline: text-classification`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision, audio ni generacion de texto libre.
- El modelo base XLM-RoBERTa es multilingue, pero el ajuste fino solo se evaluo en kiswahili; no hay datos de rendimiento en otras lenguas.

## Casos de uso

- Clasificacion automatica de portadas de medios en kiswahili: un agregador de noticias puede enviar cabecera y primeros parrafos al modelo para asignar secciones (politica, deportes, negocios) y construir indices tematicos sin intervencion humana.
- Moderacion y organizacion de foros comunitarios: plataformas de noticias locales pueden etiquetar contribuciones de usuarios por tema antes de la revision editorial, usando la salida de siete clases como primera pasada.
- Estudio academico de medios africanos: investigadores que analizan la agenda tematica de BBC Swahili o Taifa Leo pueden procesar lotes de articulos y medir la distribucion de temas a lo largo del tiempo.
- Etiquetado asistido en redacciones: un editor recibe una sugerencia de seccion generada por el modelo y la confirma o corrige, reduciendo el tiempo de triage en salas de redaccion con volumen alto.
- Construccion de corpus anotados para otras tareas de PLN en kiswahili: el clasificador permite filtrar y agrupar articulos por tema como paso previo a la anotacion de reconocimiento de entidades o resumen.
- Integracion en pipelines de ingestas periodisticas: el modelo se puede cargar con `transformers` en un servicio batch que procese feeds RSS y almacene las predicciones junto a la probabilidad de cada clase para revision posterior.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de macro-F1, media de tres semillas con XLM-R-base:

| Conjunto de evaluacion | Macro-F1 (media ± desv. tip.) |
|---|---|
| MasakhaNEWS test set | 0,824 ± 0,014 |
| Conjunto de test propio (70 articulos de BBC Swahili y Taifa Leo, 2026) | 0,757 ± 0,038 |
| Validacion (criterio de seleccion del checkpoint) | 0,880 |

No se publican resultados para MMLU, HumanEval, GSM8K ni otros benchmarks generales, dado que el modelo es un clasificador de texto y no un modelo generativo. Tampoco hay comparativa numerica publicada frente a AfroXLMR-base mas alla de la mencion de que fue el criterio de seleccion entre seis ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo de pesos (278 millones de parametros × 4 bytes), mas activaciones; en FP16 o BF16, unos 0,56 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en lote moderado; tarjetas como RTX 3060, RTX 4090, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 o superiores) y tambien en CPU para volumenes bajos o medios.
- Opciones de despliegue: `transformers` (libreria oficial del repo), y de forma indirecta servidores que carguen modelos de Hugging Face como TGI o vLLM (soporte de clasificacion limitado en vLLM); no se documentan versiones GGUF ni soporte para Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por arquitectura y tamano, en GPU consumer se espera un throughput alto para clasificacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GloriaSimiyu/kiswahili-news-classifier | 278.049.031 | 512 tokens | Clasificacion de noticias en kiswahili (7 clases) | No disponible | Hugging Face |
| FacebookAI/xlm-roberta-base (modelo base) | ~278 M | 512 tokens | Encoder multilingue sin ajuste para la tarea | MIT | Hugging Face |
| AfroXLMR-base | No disponible en la informacion | No disponible | Encoder afrocentrico; usado como alternativa en la seleccion del checkpoint | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no hay datos publicados de otros clasificadores de noticias en kiswahili para comparar directamente.

## Limitaciones y advertencias

- Entrenado solo con noticias de BBC Swahili anteriores a 2023; la precision cae en articulos mas recientes y en medios locales, segun el propio autor.
- Los articulos largos se truncan a 512 tokens, de modo que solo se clasifica la cabecera y el inicio del cuerpo; la informacion del final del texto no influye en la prediccion.
- Clasificacion de etiqueta unica: articulos que cubren varios temas reciben una sola categoria, lo que puede introducir errores sistematicos en noticias mixtas.
- Rendimiento inferior en datos fuera de dominio: macro-F1 de 0,757 en el conjunto propio de 70 articulos frente a 0,824 en MasakhaNEWS.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor; la ausencia de licencia es un riesgo legal para produccion.
- Sin informacion sobre sesgos; al estar entrenado con un unico medio (BBC Swahili) y fuentes limitadas, puede reflejar el sesgo editorial de esas fuentes.
- Riesgo de alucinacion no aplica en sentido generativo, pero las etiquetas pueden ser incorrectas en temas ambiguos o en lengua coloquial.
- No se documentan versiones cuantizadas, pruebas en CPU ni metricas de latencia.
- Uso previsto academico (proyecto MIT 8331); no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GloriaSimiyu/kiswahili-news-classifier
- Repositorio de codigo: https://github.com/Simiyu-Gloria/kiswahili_news_classifier
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset: https://huggingface.co/datasets/masakhane/masakhanews
