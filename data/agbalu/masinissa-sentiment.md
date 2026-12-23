# agbalu/Masinissa-Sentiment

## Resumen

Masinissa-Sentiment es un clasificador de sentimiento de tres clases (negativo, neutro, positivo) para kabyle (taqbaylit, código `kab_Latn`), una variedad amazigh de bajos recursos. Lo desarrolla el usuario agbalu como ajuste fino de su propio encoder Masinissa-31M, un transformer de 31.035.651 parámetros publicados. El modelo resuelve un hueco explícito en el ecosistema: hasta su publicación no existía en Hugging Face Hub ningún clasificador de sentimiento dedicado para kabyle ni para otras variedades amazigh, donde los modelos etiquetados como `kab` se limitaban a identificación de idioma y clasificadores de seguridad de prompts.

La relevancia técnica no está solo en la tarea, sino en el tratamiento del problema. El sentimiento en kabyle depende con frecuencia de construcciones sintácticas y no de léxicos aislados: la negación bipartita (`ur … ara`) envuelve al verbo y figuras como *Ulac d acu i ixuṣṣen* expresan sentimiento positivo mediante formas gramaticales negativas, por lo que hace falta modelar estructura oracional y dependencias de clíticos. El modelo incorpora además escalado de temperatura, calibración conformal por split, promediado de pesos sobre cinco semillas y una tubería de normalización de caracteres que lo hace invariante frente a la corrupción homoglífica frecuente en exportaciones de texto kabyle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Masinissa-31M, ajuste fino para clasificación de secuencias) |
| Parametros totales | 31.035.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | Kabyle (`kab`, `kab_Latn`) |
| Licencia | agbalu-community-model-1.0 (licencia propia, con restricciones comerciales) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificación de sentimiento en tres clases: negative, neutral, positive |
| Requiere código personalizado | Sí (`custom_code` en los tags del Hub) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `agbalu/Masinissa-31M`, un encoder de 31 millones de parámetros, y se ajusta de forma completa para la tarea de clasificación de sentimiento en tres clases. El procedimiento de entrenamiento combina cinco semillas aleatorias (42, 1337, 2026, 7 y 999), cada una entrenada durante 6 épocas con selección de la mejor época sobre el split de validación, y posterior promediado de pesos (*weight averaging*) junto con *multi-sample dropout*. Ese promediado eleva la precisión desde el 88,80 % de un ajuste fino de una sola semilla hasta el 90,27 % final, evaluado sobre el mismo split de test.

Sobre el clasificador se añaden dos capas de calibración: escalado de temperatura y calibración conformal por split, con parámetro $\hat{q} = 0,8022$ para una cobertura nominal del 95 %, lo que produce una cobertura empírica en test del 94,00 % con un tamaño medio de conjunto de predicción de 1,13 etiquetas. El modelo se distribuye con una tubería de preprocesado por defecto que normaliza caracteres antes de la tokenización; esta normalización es la responsable de que la precisión se mantenga intacta cuando se sustituyen sistemáticamente caracteres expuestos por homoglifos griegos (`ε`, U+03B5) en lugar de la `ɛ` latina (U+025B).

Los datos de entrenamiento provienen del conjunto `agbalu/KabSentiment`, con 15.000 frases balanceadas (5.000 por clase), sin solapamiento de cadenas entre entrenamiento y test. El split de test retenido contiene 1.500 frases (521 negativas, 490 neutras y 489 positivas). No se detalla en la información disponible el número total de tokens de preentrenamiento del encoder base, la composición del corpus previo ni si hubo etapas de RLHF o DPO (en un encoder de clasificación no son de aplicación habituales).

## Capacidades

- Clasificación de sentimiento en tres clases (negative, neutral, positive) para texto en kabyle en escritura latina (`kab_Latn`).
- Extracción de características: el modelo base y los tags declaran `feature-extraction`, por lo que el encoder puede usarse como representación congelada o ajustarse a otras tareas.
- Predicción con incertidumbre calibrada: parámetros de calibración conformal incluidos, con cobertura empírica del 94,00 % a nivel nominal del 95 % y conjuntos de predicción de tamaño medio 1,13.
- Robustez a corrupción de caracteres: invariancia total de la precisión (90,27 %) bajo corrupción homoglífica completa cuando se usa la tubería de normalización por defecto.
- Manejo implícito de construcciones sintácticas del kabyle: negación bipartita (`ur … ara`) y litotes, que el modelo aprende a modelar en lugar de depender de coincidencia de palabras clave.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un clasificador, no un modelo generativo.
- No hay soporte multilingüe declarado: el único idioma etiquetado es `kab`.

## Casos de uso

- Moderación y análisis de opinión en foros y redes sociales en kabyle: el modelo clasifica frases en tres clases con macro-F1 de 0,9026, suficiente para monitorizar volumen de quejas o comentarios positivos en comunidades tamazight sin necesidad de un LLM multilingüe grande.
- Investigación sociolingüística y de opinión pública: permite procesar corpus de entrevistas o encuestas en kabyle de forma automática, con conjuntos de predicción conformal que indican cuándo la predicción es ambigua y conviene revisión humana.
- Etiquetado asistido para ampliar el propio corpus `KabSentiment`: las predicciones con cobertura calibrada del 94 % sirven para preanotar nuevos datos y reducir el coste de anotación manual en un idioma de bajos recursos.
- Análisis de reseñas de productos o servicios locales: al ser un encoder de 31 millones de parámetros, puede ejecutarse en CPU o GPU modesta y desplegarse en servicios de pequeña escala que reciben texto en kabyle.
- Clasificación previa en pipelines de atención al cliente: filtrar y enrutar mensajes entrantes según polaridad antes de pasarlos a un sistema de respuesta o a un agente humano, con la ventaja de que la normalización de caracteres evita fallos por exportaciones corruptas de texto.
- Detección de sentimiento en contenido generado por usuarios con caracteres corruptos: exportaciones públicas de texto kabyle presentan sustituciones de `ɛ` por `ε` en el 2,60 %–3,19 % de los registros; el modelo mantiene el 90,27 % de precisión en ese escenario, lo que lo hace adecuado para ingestas de datos sin limpieza previa.
- Base para ajustes finos en variedades amazigh relacionadas (`shi`, `rif`, `taq`, `tzm`, `shy`): el encoder de 31M y el pipeline de calibración pueden reutilizarse como punto de partida en otros idiomas bereberes con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test retenido de `KabSentiment` (1.500 frases; 521 negativas, 490 neutras, 489 positivas), sin solapamiento de cadenas con entrenamiento. Ninguna métrica está marcada como verificada (`verified: false`).

Comparativa de configuraciones sobre el mismo split:

| Sistema | Configuracion | Accuracy | Macro-F1 |
|---|---|---|---|
| Masinissa-31M | Encoder congelado, sonda lineal | 77,53 % | 0,7764 |
| Masinissa-31M | Ajuste fino de una semilla | 88,80 % | 0,8880 |
| Masinissa-Sentiment | Cinco semillas, promediado de pesos, calibrado | 90,27 % | 0,9026 |

Rendimiento por clase:

| Etiqueta | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| `neutral` | 490 | 0,911 | 0,920 | 0,916 |
| `negative` | 521 | 0,896 | 0,906 | 0,901 |
| `positive` | 489 | 0,902 | 0,881 | 0,891 |

Matriz de confusión (filas = etiqueta real, columnas = predicción):

| | → negative | → neutral | → positive |
|---|---|---|---|
| negative | 472 | 19 | 30 |
| neutral | 22 | 451 | 17 |
| positive | 33 | 25 | 431 |

Robustez frente a corrupción de caracteres (826 de las 1.500 frases de test contienen caracteres expuestos a la sustitución `ε`/`ɛ`):

| Escenario | Accuracy | Macro-F1 |
|---|---|---|
| Entrada limpia | 90,27 % | 0,9026 |
| Todos los caracteres expuestos corruptos, tubería por defecto | 90,27 % | 0,9026 |
| Todos los caracteres expuestos corruptos, normalizador desactivado | 85,67 % | 0,8563 |

Selección de semilla en validación:

| Configuracion | Macro-F1 en dev |
|---|---|
| Mejor semilla individual (42) | 0,9119 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es un clasificador de tarea específica y no un modelo generativo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en fp32 (31 millones de parámetros a 4 bytes) y unos 62 MB en fp16/bf16, sin contar activaciones ni overhead del runtime. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en tarjetas de 4 GB o menos, e incluso en iGPU. No requiere A100, H100 ni RTX 4090; para lotes grandes y alto throughput sí conviene una GPU dedicada, pero el cuello de botella no será la memoria.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en CPU. El coste de inferencia es el de un encoder de 31M, del orden de milisegundos por frase en CPU moderna y de fracciones de milisegundo en GPU para lotes.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")` es la vía principal, dado que el modelo usa `custom_code` (hay que confiar en el código remoto o copiarlo al repositorio local). La exportación a ONNX permitiría servir con ONNX Runtime o Triton; no se documenta soporte de GGUF ni de llama.cpp, y al ser un encoder de clasificación no es el formato natural. TGI y vLLM están orientados a modelos generativos y no son la opción recomendada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por tamaño (31M) cabe esperar latencias de milisegundos por frase en CPU y throughput de miles de frases por segundo en GPU, pero son estimaciones no verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masinissa-Sentiment | 31,0M | no disponible | 90,27 % accuracy / 0,9026 macro-F1 en KabSentiment test | agbalu-community-model-1.0 (no comercial sin acuerdo) | Hugging Face Hub |
| Masinissa-31M (base) | 31,0M | no disponible | 88,80 % accuracy / 0,8880 macro-F1 tras ajuste fino de una semilla | no disponible | Hugging Face Hub |
| Sonda lineal sobre Masinissa-31M congelado | 31,0M (encoder congelado) | no disponible | 77,53 % accuracy / 0,7764 macro-F1 | no disponible | No es un checkpoint publicado |
| Clasificadores `kab` previos en el Hub | no disponible | no disponible | no disponible (solo identificación de idioma y seguridad de prompts) | no disponible | Hugging Face Hub |

No se conocen modelos comparables de clasificación de sentimiento en kabyle ni en otras variedades amazigh; según la model card, los modelos etiquetados como `kab` bajo `text-classification` se limitaban a identificación de idioma y clasificadores de seguridad de prompts. Tampoco se dispone de comparación con clasificadores multilingües genéricos (por ejemplo, modelos de sentimiento basados en XLM-R), porque no hay datos publicados en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: `agbalu-community-model-1.0` permite uso personal no comercial, educación, investigación y uso comunitario, pero el uso por empresas, servicios de pago, trabajo para clientes y salidas monetizadas requiere un acuerdo comercial de pago separado. Los ejemplos de uso de la model card no conceden permiso comercial. También aplican los términos de los componentes previos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea. El principal modo de confusión documentado son frases positivas clasificadas como negativas (33 casos), sobre todo por construcciones de negación con valor de cumplido; el recall de la clase `positive` es el más bajo (0,881).
- Sesgo de dominio: el modelo se entrenó y evaluó sobre `KabSentiment`; el rendimiento fuera de ese dominio (otras variedades amazigh, registros formales, texto con code-switching árabe o francés) no está medido y no debe asumirse.
- Dependencia de la normalización: si se desactiva la tubería de normalización de caracteres, la precisión cae al 85,67 % bajo corrupción homoglífica completa; cualquier despliegue que tokenice por su cuenta debe replicar ese preprocesado.
- Cobertura conformal: la cobertura empírica del 94,00 % es inferior a la nominal del 95 % y se midió en un único split de test; no hay garantía de cobertura en distribuciones distintas.
- Requiere `custom_code`: el modelo no funciona con un `AutoModel` estándar sin ejecutar código remoto del autor, lo que implica revisión de seguridad antes de usarlo en producción.
- Alcance limitado: no es un modelo generativo, no soporta tool calling, agentes ni razonamiento multi-paso, y solo está etiquetado para `kab`.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden únicamente del autor; no hay replicación independiente.
- Contexto máximo no documentado: no se especifica la longitud máxima de secuencia, lo que obliga a consultar la configuración del tokenizador antes de procesar frases largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Masinissa-Sentiment
- Modelo base: https://huggingface.co/agbalu/Masinissa-31M
- Dataset KabSentiment: https://huggingface.co/datasets/agbalu/KabSentiment
- Licencia del modelo: https://huggingface.co/agbalu/Masinissa-Sentiment/blob/main/LICENSE-MODEL
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
- Referencias citadas en los tags del modelo: arXiv:2203.05482, arXiv:2202.03829, arXiv:1905.09788
