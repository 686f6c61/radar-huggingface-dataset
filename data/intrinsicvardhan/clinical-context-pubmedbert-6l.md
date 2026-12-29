# intrinsicvardhan/clinical-context-pubmedbert-6l

## Resumen

Clinical context classifier distilled es un modelo de clasificación de texto biomédico desarrollado por intrinsicvardhan que determina el estado de aserción de una entidad clínica en una frase: si el texto afirma que la entidad está presente, ausente (negada) o es incierta (hedged o posible). Se trata de un estudiante de media profundidad (6 capas de 12) destilado por conocimiento desde el modelo docente `intrinsicvardhan/clinical-context-pubmedbert`, con 66,4 millones de parámetros y una arquitectura derivada de PubMedBERT.

El modelo resuelve la detección de negación y estado de aserción en textos clínicos, una tarea crítica para pipelines de extracción de información biomédica: sin ella, un sistema que detecta "pneumothorax" en "No evidence of pneumothorax" registraría un falso positivo. Su relevancia práctica reside en que ofrece aproximadamente el doble de velocidad en CPU que el docente manteniendo un rendimiento cercano (0,799 frente a 0,826 de macro-F1 en test), lo que lo hace útil en entornos con recursos limitados o alto volumen.

Es un artefacto de investigación y no está destinado a decisiones clínicas. La prueba de no inferioridad preinscrita frente al docente resultó inconclusa (-0,027 de macro-F1, IC 95% -0,105 a +0,046, margen 0,03), por lo que se recomienda preferir el docente salvo que la velocidad en CPU prime sobre la exhaustividad en la detección de menciones inciertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PubMedBERT, 6 de 12 capas: 0, 2, 4, 6, 8, 10) con marcador `[E]` y capa lineal de clasificación |
| Parametros totales | 66.368.259 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | Int8 dinamico (`torch.ao.quantization.quantize_dynamic` en capas lineales); exportacion ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx` + `model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia construido sobre el encoder de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, conservando solo las capas de encoder 0, 2, 4, 6, 8 y 10 (6 de las 12 originales). El modulo personalizado procesa la entrada con el encoder, toma el estado oculto en la posicion del marcador `[E]` (insertado en el span de la entidad) y aplica una capa lineal para producir las tres etiquetas (`present`, `absent`, `uncertain`). No se carga mediante `transformers.AutoModel`, sino a traves del paquete del proyecto `clinical-insights-pipeline`.

La destilacion emplea una perdida combinada `alpha · T² · KL(softmax(teacher / T) ‖ softmax(student / T)) + (1 − alpha) · cross-entropy(gold)` con T = 2,0 y alpha = 0,9, usando como senal del docente sus logits in-sample sobre el split de entrenamiento. Los datos provienen de MACCROBAT2020 (CC BY 4.0), con 8.979 ejemplos de entrenamiento en el ambito del docente, divididos por documento. El entrenamiento uso AdamW con tasa de aprendizaje 3e-05, batch de 16, longitud maxima de 192 tokens, 8 epocas (mejor epoca de desarrollo: 5), semilla 0 y una unica ejecucion sobre una Tesla T4. La seleccion de hiperparametros se hizo en desarrollo comparando entrenamiento solo con gold, senales del docente in-sample y out-of-fold, con T en {1, 2, 4} y alpha en {0,5, 0,9} con 3 semillas cada uno, ademas de dos estudiantes mas pequenos que no alcanzaron el umbral.

## Capacidades

- Clasificacion de estado de asercion de entidades clinicas en tres etiquetas: `present`, `absent` y `uncertain`.
- Deteccion de negacion (negation detection) en texto biomedico.
- Deteccion de matizacion (hedging) y posibilidad en descripciones clinicas.
- Localizacion de la entidad mediante el span de caracteres en la frase, con marcadores `[E]` y `[/E]` en la tokenizacion.
- Integracion mediante modulo PyTorch personalizado con API `predict` sobre listas de diccionarios con `sentence`, `start` y `end`.
- Exportacion ONNX y servidor HTTP proporcionados en el repositorio.
- Cuantizacion int8 dinamica para despliegue en CPU.
- Procesamiento solo en ingles; no soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- **Extraccion de hallazgos clinicos en historiales electrónicos**: el modelo permite filtrar menciones negadas de sintomas o diagnosticos (por ejemplo, descartar "pneumothorax" en "No evidence of pneumothorax") antes de poblar bases estructuradas, lo que mejora la precision del pipeline.
- **Estructuracion de informes radiologicos**: en informes con secciones de impresion y hallazgos, clasificar cada entidad como presente, ausente o incierta facilita generar resumenes estructurados y alertas solo sobre hallazgos realmente afirmados.
- **Minería de literatura biomédica**: al procesar abstracts y articulos completos de PubMed, el modelo distingue afirmaciones de hipotesis o posibilidades, lo que evita contar como hallazgos consolidados menciones hedged.
- **Deteccion de negacion en volumen alto en CPU**: con 22 ms por entidad en int8 (batch 1) y 37 ms (batch 32) sobre un Xeon de 4 hilos, es adecuado para jointes de anotacion o clasificacion masiva en servidores sin GPU.
- **Anotacion asistida para equipos de datos clinicos**: pre-etiquetar spans de entidades con estado de asercion reduce el tiempo de revision humana, dejando la validacion final a revisores expertos.
- **Filtrado previo a modelos generativos**: como etapa de bajo coste, filtrar menciones no relevantes (ausentes) antes de enviar fragmentos a modelos mas grandes reduce tokens y falsos positivos.
- **Pipelines de investigacion reproducibles**: al acompanarse de un plan de destilacion y pruebas preinscritas, sirve como linea base documentada en estudios de destilacion en NLP clinico.

## Benchmarks y rendimiento

Resultados en el split de test (1.786 ejemplos en ambito, 30 documentos no vistos), evaluados una sola vez con un plan fijado antes de generar predicciones:

| Modelo | Macro-F1 test (IC 95%) | F1 Absent | F1 Uncertain | Macro-F1 binario NegEx |
|---|---|---|---|---|
| Docente (12 capas) | 0,826 (0,758–0,885) | 0,879 | 0,615 | 0,972 |
| Este modelo | 0,799 (0,732–0,866) | 0,865 | 0,549 | 0,965 |
| Este modelo, int8 dinamico | 0,776 (0,709–0,849) | 0,858 | 0,490 | 0,967 |

Comparaciones preinscritas frente al docente (diferencia modelo menos docente, bootstrap pareado por documento para MACCROBAT y por frase para NegEx; no inferior significa limite inferior por encima de -0,03):

| Hipotesis | Comparacion | Diferencia (IC 95%) | Veredicto |
|---|---|---|---|
| H1 | Este modelo, test MACCROBAT (primaria) | -0,027 (-0,105 a +0,046) | Inconcluyente |
| H2 | Int8, test MACCROBAT | -0,049 (-0,129 a +0,030) | Inconcluyente |
| H3 | Este modelo, NegEx (binario) | -0,008 (-0,016 a +0,000) | No inferior |
| H4 | Int8, NegEx (binario) | -0,005 (-0,013 a +0,003) | No inferior |

Resultados en desarrollo (1.748 ejemplos), optimistas porque el ajuste de hiperparametros y la epoca se eligieron sobre el:

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| present | 0,991 | 0,989 | 0,990 | 1605 |
| absent | 0,871 | 0,923 | 0,896 | 117 |
| uncertain | 0,857 | 0,692 | 0,766 | 26 |

Macro-F1 global en desarrollo: 0,884; exactitud 0,981. La principal diferencia sistematica frente al docente es que este modelo predice `uncertain` con menos frecuencia: en test, el docente predijo 36 ejemplos inciertos (20 correctos) frente a 22 y 14 del estudiante, con 29 etiquetas gold inciertas.

Rendimiento en CPU (milisegundos por entidad, Xeon 2,00 GHz con 4 hilos):

| Configuracion | Docente (fp32 / int8) | Este modelo (fp32 / int8) |
|---|---|---|
| batch 1 | 104 / 43 | 52 / 22 |
| batch 32 | 86 / 71 | 44 / 37 |

La cuantizacion int8 dinamica reduce los pesos de 253 a 132 MB y cambio 7 de 1.748 etiquetas en desarrollo (macro-F1 -0,025). La comprobacion de exportacion sobre CPU (torch 2.16.0+cpu) mostro 0 de 1.748 etiquetas distintas respecto a las predicciones fp32 guardadas.

## Requisitos de hardware

- **VRAM estimada**: no se reporta; el modelo no requiere GPU y se ejecuta en CPU. Los pesos fp32 ocupan 253 MB y la version int8 132 MB, por lo que la memoria necesaria es inferior a 1 GB.
- **GPU recomendadas**: ninguna especifica; el entrenamiento se realizo en una Tesla T4 y la evaluacion en CPU. Cualquier GPU moderna puede ejecutarlo, pero el caso de uso principal es CPU.
- **Compatibilidad con GPU consumer**: si, cabe en cualquier GPU consumer (por ejemplo, RTX 3060, 4070 o 4090) aunque no aporta ventajas si el despliegue objetivo es CPU.
- **Opciones de despliegue**: modulo PyTorch personalizado (`clinical_insights.context.model.ContextClassifier`), ONNX Runtime mediante los ficheros exportados, servidor HTTP incluido en el repositorio del proyecto y `torch.ao.quantization.quantize_dynamic` para int8.
- **Latencia**: 52 ms (fp32) y 22 ms (int8) por entidad con batch 1 en un Xeon 2,00 GHz con 4 hilos.
- **Throughput**: 44 ms (fp32) y 37 ms (int8) por entidad con batch 32 en la misma CPU, aproximadamente el doble que el docente.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `intrinsicvardhan/clinical-context-pubmedbert-6l` (este) | 66,4 M | 6 | 192 | 0,799 | CC BY 4.0 | Hugging Face + repo GitHub |
| `intrinsicvardhan/clinical-context-pubmedbert` (docente) | No disponible | 12 | 192 | 0,826 | No disponible | Hugging Face |
| `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (base sin fine-tuning) | No disponible | 12 | 512 | No evaluado en esta tarea | MIT (base) | Hugging Face |

No hay en la informacion proporcionada otras alternativas comparables de la misma tarea (deteccion de estado de asercion con PubMedBERT destilado) con metricas publicadas.

## Limitaciones y advertencias

- **No apto para decisiones clinicas**: el propio autor lo califica como artefacto de investigacion. La prueba de no inferioridad frente al docente es inconcluyente y la perdida de macro-F1 (-0,027) puede ser relevante en tareas sensibles.
- **Deficit en la etiqueta `uncertain`**: predice menos menciones inciertas que el docente (22 frente a 36 en test), lo que provoca mas falsos negativos en textos con diagnostico diferencial o lenguaje probabilista. El conjunto de evaluacion tiene menos de 30 ejemplos inciertos por split, por lo que las estimaciones de esta clase tienen alta varianza.
- **Sesgo por composicion de datos**: entrenado con MACCROBAT2020; puede degradar en dominios clinicos distintos (notas de enfermeria, salud mental, farmacovigilancia) o en textos fuera de la distribucion.
- **Solo ingles**: no soporta otros idiomas, lo que limita su uso directo en historiales o literature en castellano y catalan.
- **Riesgo de alucinacion**: no aplica en el mismo sentido que en modelos generativos, pero la salida es una etiqueta con puntuacion calibrada empiricamente; en dominios fuera de distribucion la confianza puede no ser fiable. No debe interpretarse como un razonamiento explicativo.
- **Contexto corto**: 192 tokens; entidades con spans largos o frases muy extensas pueden truncarse.
- **Licencia CC BY 4.0**: permite uso comercial con atribucion, pero los datasets subyacentes (MACCROBAT2020, CC BY 4.0) pueden imponer condiciones adicionales de atribucion.
- **Despliegue no estandar**: requiere el paquete `clinical-insights-pipeline` y no se carga con `transformers.AutoModel`; los entornos que esperan modelos estandar (por ejemplo, pipelines de `transformers` o vLLM) no lo soportan directamente.
- **Version int8**: la cuantizacion dinamica degrada macro-F1 en desarrollo -0,025 y reduce aun mas el recall de `uncertain` (F1 0,490 en test); evaluar el impacto antes de usar en produccion.
- **Metricas optimistas en desarrollo**: el macro-F1 de 0,884 en desarrollo no es representativo, ya que la configuracion se selecciono sobre ese split.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert-6l
- Repositorio GitHub del proyecto: https://github.com/aadityadas-procDNA/clinical-insights-pipeline (MIT)
- Plan de destilacion: https://github.com/aadityadas-procDNA/clinical-insights-pipeline/blob/main/docs/distillation_plan.md
- Modelo docente: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset MACCROBAT2020: no disponible (referenciado como CC BY 4.0 en la model card)
