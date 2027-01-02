# eomerstein/divit-tr-ner-distilbert-onnx

## Resumen

Divit Türkçe Kurgu Varlık Tanıma es un modelo de reconocimiento de entidades nombradas (NER) en turco orientado a texto de ficción, desarrollado por el usuario eomerstein. Se trata de un DistilBERT turco (`dbmdz/distilbert-base-turkish-cased`) ajustado mediante destilación de logits a partir de un profesor BERT-TR propio, y exportado a ONNX con cuantización dinámica por canal a INT8, lo que reduce el artefacto a 65,0 MB.

El modelo identifica seis tipos de entidad propios del dominio narrativo: CHARACTER, PLACE, FACTION, OBJECT, EVENT y RULE. Su interés práctico radica en que ofrece un NER de ficción en turco con un tamaño apto para navegador y dispositivos de baja memoria: alcanza un 81,48 % de Macro F1 en el conjunto de test bloqueado de 280 frases, frente al 76,16 % de una versión DistilBERT entrenada directamente con etiquetas, a cambio de una pérdida de precisión respecto al profesor BERT-TR (90,82 % Macro F1).

El modelo se publica con licencia MIT, ocupa 0,1 GB en el repositorio y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), salida token-classification |
| Parametros totales | no disponible (tamaño del artefacto ONNX INT8: 65,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT; no se publica en la model card) |
| Tipos de cuantizacion | QInt8 dinámica per-channel (ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecución con onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/distilbert-base-turkish-cased` como arquitectura base y se ajusta mediante destilación de logits desde un modelo profesor BERT-TR (`divit-tr-ner-bert-onnx`, basado en `dbmdz/bert-base-turkish-cased` ajustado). La función de pérdida combina un 65 % de divergencia KL con temperatura T=2,0 sobre los logits del profesor y un 35 % de entropía cruzada sobre etiquetas, lo que según el autor eleva el Macro F1 de 76,16 % (DistilBERT sin destilación) a 81,48 % (+5,32 puntos).

Tras el ajuste, el modelo se exporta a ONNX y se cuantiza dinámicamente a QInt8 por canal, obteniendo un artefacto de 65,0 MB frente a los 106,1 MB de la versión ONNX del profesor BERT-TR. El conjunto de evaluación bloqueado consta de 280 frases del corpus `gold.jsonl` de dominio ficción en turco.

## Capacidades

- Generación de anotaciones NER por token sobre texto en turco del dominio de ficción.
- Clasificación de entidades en seis categorías: CHARACTER, PLACE, FACTION, OBJECT, EVENT y RULE.
- Procesamiento en streaming o por lotes con `onnxruntime`, sin dependencia de PyTorch en inferencia.
- Ejecución en entornos de baja memoria: el artefacto INT8 de 65,0 MB está pensado para navegador (PWA) y dispositivos móviles.
- Soporte de cuantización dinámica ya aplicada en los pesos publicados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Etiquetado de personajes y lugares en novelas y relatos turcos: extracción de CHARACTER, PLACE y FACTION sobre capítulos completos para construir fichas de personajes o mapas narrativos, aprovechando la cuantización INT8 para ejecutar la inferencia en local.
- Anonimización parcial de manuscritos: detección de nombres de personajes y lugares antes de compartir borradores con revisores externos, con el modelo corriendo en el navegador del propio escritor.
- Herramientas editoriales para editores y editoriales: resaltado automático en el editor de las entidades detectadas para revisar consistencia de nombres propios en series de ficción turca.
- Aplicaciones web sin servidor: integración con `onnxruntime-web` en una PWA para ofrecer detección de entidades sin enviar el texto a la nube, gracias a los 65,0 MB del artefacto.
- Preprocesado para bases de conocimientos narrativas: extracción de entidades y mención de reglas (RULE) y objetos clave (OBJECT) para indexar tramas y sistemas de magia o normas del mundo.
- Asistencia a la traducción literaria: marcado previo de entidades en el texto turco para conservar glosarios consistentes al traducir ficción a otros idiomas.
- Filtrado y moderación de contenido en plataformas de ficción amateur: localización de personajes y organizaciones en envíos de usuarios con un coste de cómputo bajo en dispositivos cliente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto bloqueado `gold.jsonl` (280 frases):

| Metrica | DistilBERT INT8 (65,0 MB) | Profesor BERT-TR (106,1 MB) |
|---|---:|---:|
| Macro F1 | 81,48 % | 90,82 % |
| Micro F1 | 83,93 % | 91,89 % |
| CHARACTER | 86,96 % | 94,06 % |
| PLACE | 83,54 % | 89,16 % |
| FACTION | 79,45 % | 88,61 % |
| OBJECT | 64,52 % | 86,21 % |
| EVENT | 84,21 % | 96,30 % |
| RULE | 90,20 % | 90,57 % |

El autor indica además que la versión DistilBERT entrenada directamente con etiquetas, sin destilación, obtenía un 76,16 % de Macro F1 en el mismo conjunto.

## Requisitos de hardware

- Inferencia en CPU con `onnxruntime`: el artefacto INT8 ocupa 65,0 MB en disco y memoria, por lo que funciona en dispositivos móviles y navegadores de gama media.
- GPU no es necesaria; se puede ejecutar en CPU, aunque no se publican cifras de latencia ni throughput.
- VRAM estimada: no disponible (documento centrado en despliegue CPU/navegador).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, iGPU) y en Raspberry Pi-class siempre que se use el backend ONNX Runtime.
- Opciones de despliegue: `onnxruntime` en Python, `onnxruntime-web` en navegador; conversión a otros runtimes no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto | Rendimiento (Macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Divit TR NER DistilBERT ONNX (este) | artefacto 65,0 MB INT8 | no disponible | 81,48 % (ficción turca) | MIT | Hugging Face, ONNX |
| Divit TR NER BERT-TR ONNX (profesor) | artefacto 106,1 MB | no disponible | 90,82 % (ficción turca) | MIT (según model card) | Hugging Face, ONNX |
| `dbmdz/distilbert-base-turkish-cased` | DistilBERT turco | no disponible | no aplica (base sin cabeza NER) | MIT | Hugging Face |

No se han encontrado en la información proporcionada otros modelos NER de ficción en turco comparables fuera de la familia Divit del mismo autor.

## Limitaciones y advertencias

- El rendimiento cae de forma acusada en la clase OBJECT (64,52 % frente al 86,21 % del profesor), por lo que la detección de objetos en ficción es el punto más débil.
- El autor recomienda el modelo profesor BERT-TR cuando la precisión es prioritaria y hay memoria suficiente; este DistilBERT está pensado para escenarios restringidos (móvil, PWA).
- Dominio específico: está entrenado sobre texto de ficción en turco; su comportamiento fuera de ese dominio no está documentado.
- Solo se publica un único conjunto de evaluación (280 frases); la varianza del benchmark no está reportada.
- No se documentan sesgos, riesgo de alucinación ni restricciones de licencia adicionales más allá de la licencia MIT.
- No se detallan la longitud de contexto soportada ni la metodología de tokenización/etiquetado para secuencias largas.
- El modelo no publica cifras de latencia, throughput ni requisitos de memoria en tiempo de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eomerstein/divit-tr-ner-distilbert-onnx
- Modelo base: https://huggingface.co/dbmdz/distilbert-base-turkish-cased
- Repositorio `dbmdz/bert-base-turkish-cased` (base del profesor): https://huggingface.co/dbmdz/bert-base-turkish-cased
- Modelo profesor `divit-tr-ner-bert-onnx`: no se incluye enlace en la información disponible
- Paper, blog o demo adicionales: no disponibles
