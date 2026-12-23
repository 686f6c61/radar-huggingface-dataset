# lexometrica/ru-court-decision-outcome

## Resumen

Lexo Outcome es un clasificador compacto de texto en ruso que lee la parte resolutiva de una sentencia de un tribunal arbitral (mercantil) ruso y determina si la demanda fue estimada en su totalidad, estimada parcialmente o desestimada. Lo desarrolla Lexometrica, empresa especializada en modelos legales rusos de un solo proposito, y forma parte de la familia Lexo. El modelo se obtiene por ajuste fino (fine-tuning) de `cointegrated/rubert-tiny2`, un BERT en miniatura de 29,2 millones de parametros, y se distribuye con licencia MIT.

El problema que resuelve es la clasificacion automatica de resultados judiciales a partir de la parte operativa de la sentencia (el texto que sigue a la palabra «РЕШИЛ»), sin necesidad de escribir reglas a mano. Sobre un conjunto de prueba de 497 sentencias obtiene un macro-F1 de 0,926 y una precision del 95,2 %, a unos 2 ms por documento en Apple Silicon con MPS, tres ordenes de magnitud mas rapido que un LLM en modo zero-shot. Es relevante ahora porque demuestra que un clasificador de 29 millones de parametros aprende formulaciones decisivas solo con etiquetas y se acerca a dos puntos de una linea base de reglas, abriendo la puerta a tareas legales donde las reglas no se pueden escribir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base `cointegrated/rubert-tiny2`), encoder transformer |
| Parametros totales | 29.194.707 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (requiere `truncation=True, max_length=2048`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 segun el repo) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT diminuto (`rubert-tiny2`) ajustado para clasificacion de secuencias en tres clases. La entrada es unicamente la parte resolutiva de la sentencia, es decir, el texto posterior a «РЕШИЛ» (incluida la forma espaciada «Р Е Ш И Л»). El modelo no predice resultados de casos: lee una sentencia ya emitida y la etiqueta.

Los datos proceden del banco de decisiones de los tribunales comerciales rusos (ras.arbitr.ru), de la categoria de disputas sobre proteccion de la reputacion empresarial, en primera instancia. El conjunto consta de 2.483 decisiones con una de las tres etiquetas: 1.986 para entrenamiento (1.157 desestimadas, 482 estimadas en su totalidad, 347 estimadas parcialmente) y 497 para prueba. Las etiquetas provienen de la ficha documental del tribunal, fijadas por el personal judicial, sin anotacion manual; el autor informa de ruido de etiquetado de 5 casos mal etiquetados sobre 100 inspeccionados en entrenamiento. La particion entre entrenamiento y prueba se hace por documento, no por caso.

## Capacidades

- Clasificacion de texto en ruso en tres clases: `В иске отказать полностью` (desestimada), `Иск удовлетворить полностью` (estimada en su totalidad) y `Иск удовлетворить частично` (estimada parcialmente).
- Lectura de la parte resolutiva de sentencias de tribunales arbitrales rusos, incluida la forma espaciada «Р Е Ш И Л».
- Inferencia muy rapida: unos 2 ms por decision en Apple Silicon con MPS y tamano de lote 8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clase.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- No se ha evaluado en otras categorias de disputa, tribunales de jurisdiccion general, apelaciones ni casaciones.

## Casos de uso

- Clasificacion masiva de sentencias en un pipeline de analisis legal: el modelo procesa la parte resolutiva de cada decision y asigna una de las tres etiquetas en unos 2 ms, lo que permite etiquetar miles de documentos por minuto en un servidor modesto.
- Construccion de un indice de resultados judiciales para un despacho: al clasificar automaticamente decisiones historicas, se puede generar una base de datos filtrable por resultado y alimentar estudios de litigiosidad por categoria de disputa.
- Monitorizacion de litigios en tiempo real: integrado en un sistema que descarga nuevas sentencias de ras.arbitr.ru, el modelo marca al instante si una demanda fue estimada o desestimada y dispara alertas al equipo legal.
- Extraccion de estadisticas para investigacion academica: el modelo permite analizar la tasa de estimacion parcial frente a total en grandes volumenes de sentencias sin anotacion manual, con un macro-F1 de 0,926 que se acerca a una linea base de reglas (0,949).
- Preprocesamiento para modelos mayores: como filtro previo, el clasificador descarta o etiqueta las sentencias irrelevantes antes de enviarlas a un LLM o a un sistema de extraccion de entidades, reduciendo coste y latencia.
- Control de calidad documental: un despacho puede verificar que la etiqueta registrada en una ficha documental coincide con el texto de la parte resolutiva, detectando discrepancias que requieran revision humana.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y 29,2 millones de parametros, cabe en CPU y en GPUs de consumo, lo que permite ejecutar la clasificacion en un portatil o en un contenedor pequeno sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) sobre el conjunto de prueba de 497 sentencias son:

| Metrica | Valor |
|---|---|
| Macro F1 | 0,926 |
| Accuracy | 0,952 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| denied (desestimada) | 1,00 | 0,98 | 0,99 | 293 |
| granted in full (estimada en su totalidad) | 0,89 | 0,93 | 0,91 | 126 |
| granted in part (estimada parcialmente) | 0,88 | 0,87 | 0,88 | 78 |

Comparacion con otros enfoques sobre el mismo conjunto de prueba:

| Metodo | Macro-F1 | Accuracy |
|---|---|---|
| Linea base de reglas (expresiones regulares sobre la parte resolutiva) | 0,949 | 0,962 |
| LLM zero-shot (`qwen3.5`) | 0,940 | 0,956 |
| Este modelo | 0,926 | 0,952 |
| TF-IDF + regresion logistica | 0,872 | 0,918 |
| Embeddings congelados BGE-M3 + regresion logistica | 0,829 | 0,891 |
| Linea base de clase mayoritaria | 0,247 | 0,590 |

El autor advierte de que la varianza entre ejecuciones es relevante: dos entrenamientos con ajustes identicos obtuvieron 0,911 y 0,926 sobre el mismo conjunto de prueba, y la validacion cruzada de 5 pliegues en entrenamiento dio 0,928 ± 0,013, por lo que diferencias inferiores a 0,015 deben tratarse como ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,1 GB en safetensors; con 29,2 millones de parametros cabe holgadamente en menos de 1 GB de VRAM en fp32.
- GPU recomendadas: al ser un modelo diminuto, funciona en cualquier GPU, desde una RTX 3060 hasta A100 o H100; no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, y tambien en CPU sin problemas.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo tiene el tag `text-embeddings-inference` y `endpoints_compatible`), y cualquier runtime compatible con safetensors; tambien es viable exportarlo a ONNX para CPU.
- Latencia y throughput estimados: unos 2 ms por decision en Apple Silicon con MPS y tamano de lote 8, segun el autor; aproximadamente tres ordenes de magnitud mas rapido que un LLM zero-shot sobre el mismo conjunto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexo Outcome (este modelo) | 29,2 M | 2.048 tokens | 0,926 | MIT | Hugging Face |
| Linea base de reglas (expresiones regulares) | no aplica | no aplica | 0,949 | no aplica | Codigo propio |
| LLM zero-shot (`qwen3.5`) | no disponible | no disponible | 0,940 | no disponible | no disponible |
| TF-IDF + regresion logistica | no aplica | no aplica | 0,872 | no aplica | Libreria estandar |
| BGE-M3 congelado + regresion logistica | no disponible | no disponible | 0,829 | no disponible | Hugging Face |

El modelo base `cointegrated/rubert-tiny2` es una alternativa directa para quien quiera ajustar su propio clasificador; no se dispone de datos de rendimiento de ese modelo base sin ajuste en esta tarea.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con decisiones de tribunales arbitrales rusos de primera instancia en la categoria de proteccion de la reputacion empresarial; su comportamiento en otras categorias de disputa no se ha medido.
- Riesgo de alucinacion: no aplica como modelo generativo, pero puede asignar etiquetas erroneas en formulaciones atipicas; el autor informa de ruido de etiquetado de 5 casos mal etiquetados sobre 100 inspeccionados en entrenamiento.
- Limitaciones de contexto o idioma: solo ruso; limite de 2.048 tokens con truncado por el final, por lo que textos mas largos pierden informacion; no se ha evaluado con el texto completo de la sentencia, solo con la parte resolutiva.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones relevantes, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Caveats para produccion: no predice resultados de casos y no sustituye la revision legal humana; la particion entrenamiento/prueba es por documento y no por caso, lo que puede inflar ligeramente las metricas si hay documentos del mismo caso en ambos conjuntos; la varianza entre entrenamientos (0,911 frente a 0,926) implica que diferencias pequenas no son significativas.
- La linea base de reglas supera al modelo (0,949 frente a 0,926) en esta tarea concreta, por lo que el modelo es mas util en tareas donde las reglas no se pueden escribir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexometrica/ru-court-decision-outcome
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Sitio de Lexometrica: https://lexometrica.com/
- Banco de decisiones de tribunales arbitrales rusos: https://ras.arbitr.ru/
