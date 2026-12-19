# dukedinh-io/riffle-storymap-ner-v2

## Resumen

Riffle Story Map NER v2 es un modelo de reconocimiento de entidades nombradas (NER) para ingles y vietnamita, desarrollado por dukedinh-io y afinado a partir de google-bert/bert-base-multilingual-cased (mBERT). Su proposito es extraer personajes, lugares y organizaciones o facciones de textos literarios dentro de la aplicacion Riffle: Tactile Book Reader, alimentando la funcion Story Map con inferencia 100 % local en dispositivos Android e iOS mediante ONNX Runtime.

El modelo se distribuye como un unico artefacto ONNX cuantizado a INT8 de aproximadamente 53 MiB, acompanado de un vocabulario WordPiece reducido de unos 100 KiB. Esta orientado a ejecucion on-device con un minimo declarado de 3 GB de RAM, sin conexion a red y con descarga opcional bajo demanda. Su relevancia radica en ser un ejemplo de NER multilingue compacto para entornos moviles con requisitos de privacidad estrictos, aunque la model card se encuentra en estado de borrador pendiente de revision legal y aprobacion ejecutiva antes de su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) derivado de google-bert/bert-base-multilingual-cased |
| Parametros totales | No disponible (modelo base mBERT: ~178 M; el artefacto ONNX INT8 pesa 55.619.006 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (unico artefacto publicado: storymap_ner_int8.onnx) |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (storymap_ner_int8.onnx) + vocab.txt (WordPiece) |

## Arquitectura y entrenamiento

El modelo parte de mBERT, un transformer encoder de tipo BERT con tokenizacion WordPiece y vocabulario multilingue. Sobre esa base se ha realizado un ajuste fino para la tarea de token-classification orientada a NER, seguido de una exportacion a ONNX y una cuantizacion a INT8 que reduce el artefacto a unos 53 MiB. El repositorio incluye un vocab.txt reducido (102.668 bytes) derivado del vocabulario original de mBERT, lo que sugiere una poda del vocabulario para disminuir el tamano en dispositivo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en tareas NER). Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion INT8 y la exportacion ONNX para inferencia local con tokenizador WordPiece implementado en Kotlin/Swift. La model card indica que el conjunto de datos de ajuste fino esta pendiente de verificacion por parte de legal para confirmar que permite uso comercial y redistribucion bajo Apache-2.0.

## Capacidades

- Reconocimiento de entidades nombradas (token-classification) orientado a textos literarios en ingles y vietnamita.
- Extraccion de personajes, lugares y organizaciones o facciones para construir un Story Map.
- Inferencia 100 % local en dispositivo mediante ONNX Runtime (onnxruntime-android y ONNX Runtime para iOS).
- Tokenizacion WordPiece implementada en Kotlin y Swift, sin dependencias de red.
- Descarga opcional bajo demanda y borrado en un toque, con funcionamiento completamente offline.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes multi-paso.

## Casos de uso

- Extraccion de personajes en novelas: el modelo identifica nombres de personajes en parrafos de ficcion en ingles o vietnamita y los agrupa en una lista editable dentro de la funcion Story Map de Riffle, aprovechando la inferencia local para no enviar el texto del usuario a servidores externos.
- Mapeo de lugares en narrativa: a partir de entidades de tipo ubicacion, la aplicacion puede construir un mapa visual de escenarios recurrentes de la obra, con la posibilidad de que el usuario corrija o fusione entradas manualmente.
- Deteccion de organizaciones y facciones: util en novelas con estructuras politicas o militares, donde el modelo etiqueta nombres de grupos, gremios o ejercitos para enriquecer la ficha de la obra.
- Lectura accesible en dispositivos moviles: integrado en Riffle: Tactile Book Reader, el modelo se ejecuta en Android e iOS con un minimo de 3 GB de RAM, permitiendo funciones de analisis textual en terminales de gama media sin conexion.
- Procesamiento con privacidad reforzada: al ejecutarse integramente on-device con ONNX Runtime, el contenido literario del usuario nunca abandona el dispositivo, lo que encaja con escenarios de lectura personal o material con derechos de autor.
- Descarga opcional y gestion de almacenamiento: el artefacto de ~53 MiB se descarga solo si el usuario lo solicita dentro de la edicion Collector's Edition y puede eliminarse en cualquier momento, lo que facilita su uso en dispositivos con espacio limitado.
- Prototipado de pipelines NER multilingues: al estar en formato ONNX con cuantizacion INT8, puede integrarse en pruebas de concepto de extraccion de entidades en ingles y vietnamita sobre entornos con recursos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima declarada: 3 GB en Android e iOS con ONNX Runtime.
- VRAM estimada para inferencia en GPU: no disponible (el modelo esta pensado para CPU en dispositivo; el artefacto INT8 ocupa ~53 MiB en disco y una huella de memoria del orden de cientos de MB durante la inferencia, aunque no se publica una cifra exacta).
- GPU recomendadas: no aplica para el caso de uso previsto (on-device en CPU); no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con unos pocos cientos de MB de VRAM libres, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (onnxruntime-android, ONNX Runtime para iOS); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| dukedinh-io/riffle-storymap-ner-v2 | No disponible (base mBERT ~178 M, artefacto INT8 ~53 MiB) | No disponible | en, vi | Apache-2.0 | ONNX INT8 | Especializado en NER literario on-device |
| google-bert/bert-base-multilingual-cased | ~178 M | 512 tokens (estandar BERT) | 104 idiomas | Apache-2.0 | PyTorch / safetensors | Modelo base generalista, sin ajuste NER |
| dbmdz/bert-base-multilingual-cased-finetuned-conll03 | ~178 M | 512 tokens | Multiples (entrenado en CoNLL-03) | No disponible en esta ficha | PyTorch | NER generico en noticias, no literario |
| xlm-roberta-base NER (variantes comunitarias) | ~278 M | 512 tokens | Multiples | MIT / Apache-2.0 segun variante | PyTorch / ONNX | Mayor tamano, no optimizado para movil |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card incluye un aviso de borrador (GATE-LAUNCH-C6) que indica que el modelo no debe publicarse sin aprobacion explicita del CEO y sin subir el archivo LICENSE de Apache-2.0; el estado legal de publicacion no esta cerrado.
- Pendiente de verificacion legal que los datasets de ajuste fino permitan uso comercial y redistribucion bajo Apache-2.0; existe riesgo de que alguna fuente sea solo para uso no comercial.
- El vocabulario reducido (vocab.txt de 102.668 bytes) deriva de mBERT y debe documentarse la modificacion segun la seccion 4(b) de Apache-2.0.
- El modelo esta especializado en ficcion literaria: nombres arcaicos, transliteraciones inusuales y entidades poco frecuentes pueden no detectarse o clasificarse erroneamente.
- Los usuarios deben poder editar o fusionar manualmente las entradas del Story Map para corregir errores del modelo.
- No se documentan sesgos especificos, pero al derivar de mBERT y afinarse sobre un corpus literario no publico, puede heredar sesgos de genero, origen o representacion presentes en esos datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos o etiquetas incorrectas en la extraccion de entidades.
- Cobertura linguistica limitada a ingles y vietnamita; no se garantiza comportamiento en otros idiomas.
- No se publican metricas de evaluacion (precision, recall, F1) ni benchmarks que permitan estimar la calidad en produccion.
- La longitud de contexto no esta documentada; al derivar de BERT, es probable que este limitada a 512 tokens, pero no se confirma en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dukedinh-io/riffle-storymap-ner-v2
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Politica de privacidad de Riffle: https://riffle-reader-prod.web.app/privacy
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Contacto de soporte: ducdinh08239@gmail.com
