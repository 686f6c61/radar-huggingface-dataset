# DhruvASharma/pvslm-classifier

## Resumen

`DhruvASharma/pvslm-classifier` es un clasificador de secuencias basado en BERT (BiomedBERT) afinado para una tarea muy concreta: puntuar si un informe de evento adverso describe una reaccion adversa real a un farmaco o vacuna. Lo desarrolla Dhruv A. Sharma como componente del proyecto de codigo abierto pvslm, una herramienta de triaje de notificaciones de farmacovigilancia. El modelo recibe un texto corto (titulo y narrativa) y devuelve una probabilidad de que el caso sea una reaccion adversa, lo que permite cerrar automaticamente los informes con puntuacion muy baja y escalar el resto a revision humana.

El modelo parte de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract` (109,5 millones de parametros) y se ha afinado sobre 3.027 informes: 1.427 casos publicados en PubMed Central (CC BY o CC0) y 1.600 notificaciones espontaneas de VAERS de 2023 (dominio publico). La relevancia actual radica en que demuestra que un modelo pequeno y barato de entrenar (55,7 minutos en 2 nucleos de CPU) puede alcanzar AUROC de 0,989 a 0,999 en conjuntos de prueba separados, siempre que se controle el sesgo de estilo de escritura que arruino a la version anterior.

Es un prototipo de investigacion, no validado para uso regulatorio (GxP), con licencia AGPL-3.0 y solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BiomedBERT-base-uncased-abstract), transformer encoder |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado; el modelo base admite 512) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (2 clases: LABEL_0 no reaccion, LABEL_1 reaccion adversa) |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 39 / 0 |

## Arquitectura y entrenamiento

Se trata de un encoder transformer BERT de 12 capas y 109,5 millones de parametros, inicializado desde BiomedBERT entrenado sobre resumenes de PubMed, y afinado como clasificador de dos clases con `AutoModelForSequenceClassification`. La entrada es el titulo y la narrativa unidos por ". ", truncada a 256 tokens.

El conjunto de entrenamiento tiene 3.027 informes balanceados (400 por cada combinacion de reaccion/no reaccion y de origen: fabricante o reporte directo): 1.427 casos de PubMed Central con licencia CC BY o CC0 y 1.600 notificaciones de VAERS de 2023 en dominio publico. Se entrenaron 2 epocas con batch 16, tasa de aprendizaje 3e-5 y longitud 256, en 55,7 minutos sobre 2 nucleos de CPU. El repositorio incluye `training.json`, `train_log.txt` y `calibration.json`, este ultimo con las puntuaciones de 652 informes de calibracion y el umbral de cierre de 0,001 que pvslm usa para enrutamiento conforme (conformal routing).

La innovacion metodologica clave es la inclusion de notificaciones espontaneas junto a casos publicados. La version anterior, entrenada solo con casos de revistas, obtuvo AUROC 0,20 sobre VAERS 2023: habia aprendido el estilo de redaccion de los case reports, no lo que es una reaccion adversa. Ese fallo de "estilo como atajo" motivo el rediseno del dataset y la evaluacion pre-registrada.

## Capacidades

- Clasificacion binaria de informes de eventos adversos: probabilidad de que el texto describa una reaccion adversa real.
- Puntuacion calibrada con umbral de cierre (0,001) para descartar automaticamente informes no relevantes.
- Integracion con el pipeline pvslm, que anade codificacion MeSH de farmacos y eventos, nombres de vacunas y enrutamiento conforme a revisores humanos.
- Manejo de dos dominios de texto: narrativas de case reports publicados y notificaciones espontaneas de VAERS.
- Procesamiento de texto en ingles hasta 256 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador de secuencia puro.

## Casos de uso

- Triaje de notificaciones espontaneas de vacunas: el modelo puntua cada informe de VAERS y cierra los que quedan por debajo de 0,001, reduciendo la carga de revision manual; en la evaluacion sobre VAERS 2025 con pvslm v3.1, el 27,7% de los informes se derivaron a un humano.
- Filtrado previo en pipelines de farmacovigilancia: como primera etapa de un sistema de procesamiento de informes, descarta no reacciones (errores de producto o dosificacion) antes de pasar a revisiones mas costosas.
- Deteccion de senales en literatura biomedica: clasifica case reports de PubMed Central para priorizar los que describen reacciones adversas, aunque en este dominio el umbral actual envia casi todos los casos a revision humana.
- Investigacion sobre sesgos de estilo en NLP clinico: el modelo y su benchmark documentan el fallo de generalizacion por estilo de redaccion, util como caso de estudio reproducible.
- Prototipado de sistemas de codificacion MeSH asistida: combinado con pvslm, asigna codigos de farmacos y eventos a los informes aceptados.
- Evaluacion comparativa de clasificadores biomedicos: sirve como linea base afinada sobre BiomedBERT para tareas de clasificacion de seguridad de farmacos.
- Educacion y demostracion: ejemplo minimalista de afinado de un encoder biomedical con conjuntos de datos de dominio publico y evaluacion pre-registrada.

## Benchmarks y rendimiento

Resultados publicados en la model card; todos los test tuvieron reglas de aprobado fijadas antes de abrir los datos.

| Test | Informes nunca vistos en entrenamiento | AUROC | Reacciones cerradas por error | No reacciones cerradas |
|---|---|---|---|---|
| VAERS 2024 | 500 reacciones, 250 no | 0,995 | 3 / 500 | 234 / 250 |
| VAERS 2025 (con pvslm v3.1) | 500 reacciones, 250 no | 0,999 | 1 / 500 | 233 / 250 |
| PubMed case reports 2021-2024 | 109 reacciones, 101 no | 0,989 | 0 / 109 | 0 / 101 |

Con pvslm v3.1 sobre VAERS 2025, la vacuna sospechosa se identifico en el 97,8% de las reacciones cuando se paso el campo de producto del informe (53,6% solo desde el texto), y el 27,7% de los informes se derivaron a un revisor humano. La version anterior, entrenada solo con case reports, obtuvo AUROC 0,20 sobre VAERS 2023.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB de pesos mas activaciones; en fp16 unos 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el entrenamiento se completo en 2 nucleos de CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, y en CPU el coste por informe es de milisegundos.
- Cabe en GPU consumer: si, en practicamente todas, incluida GTX 1050 o integradas con suficiente memoria.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), text-embeddings-inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub, y el paquete pvslm (`OpenEngine`). No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles de forma explicita; por tamano (109 M de parametros, secuencias de 256 tokens) el throughput en CPU es de decenas a cientos de informes por segundo y en GPU de miles, pero son estimaciones no publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DhruvASharma/pvslm-classifier | 109,5 M | 256 tokens | Clasificacion de reacciones adversas | AGPL-3.0 | Hugging Face (39 descargas) |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract | 109,5 M | 512 tokens | Encoder biomedical general (MLM) | MIT | Hugging Face, ampliamente usado |
| Modelos NER/RE biomedicos de dominio publico (p. ej. afinados sobre BC5CDR) | ~110 M | 512 tokens | Extraccion de entidades y relaciones farmaco-enfermedad | variable | Hugging Face |
| Clasificadores LLM zero-shot (p. ej. modelos de 7-70 B) | 7-70 B | 8k-128k | Clasificacion generica | variable | Hugging Face / APIs |

La comparativa con alternativas concretas de la misma tarea no esta disponible en la informacion proporcionada; los modelos de la tabla son referencias de categoria, no evaluaciones directas frente a pvslm-classifier.

## Limitaciones y advertencias

- Prototipo de investigacion: no validado para farmacovigilancia regulada (GxP).
- Los informes espontaneos de los tests son solo de VAERS, por lo que solo cubren vacunas; el rendimiento en informes espontaneos de farmacos no se ha probado.
- Solo ingles; el texto mas alla de 256 tokens se trunca.
- Las no reacciones de VAERS son mayoritariamente errores de producto o dosificacion, de modo que los AUROC altos miden la separacion frente a ese tipo de no eventos, no frente a cualquier no reaccion.
- Con el umbral de 0,001 el modelo casi no cierra case reports publicados, por lo que en literatura la mayoria sigue yendo a revision humana.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si hay riesgo de falsos negativos: 3 de 500 reacciones se cerraron por error en VAERS 2024.
- Sesgo de estilo documentado: la version previa aprendio el estilo de redaccion de los case reports en lugar del contenido; el dataset actual mitiga el problema pero no lo elimina.
- Licencia AGPL-3.0: uso comercial permitido, pero con obligaciones copyleft fuertes si se distribuye o se ofrece como servicio en red.
- Sin datos de sesgo demografico ni de subgrupos poblacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhruvASharma/pvslm-classifier
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract
- Codigo fuente pvslm: https://github.com/DhruvASharma2004/pvslm
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25339179
- Software pvslm v3.1.0 (Zenodo): https://doi.org/10.5281/zenodo.25262224
