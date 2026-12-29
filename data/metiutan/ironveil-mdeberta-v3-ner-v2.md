# Metiutan/ironveil-mdeberta-v3-ner-v2

## Resumen

Metiutan/ironveil-mdeberta-v3-ner-v2 es un modelo de reconocimiento de entidades nombradas (NER) mediante token classification, fine-tuneado a partir de microsoft/mdeberta-v3-base. Lo desarrolla el usuario Metiutan para el proyecto IronVeil, una herramienta orientada a la deteccion y proteccion de datos personales. El modelo etiqueta en formato BIO las entidades PERSON y ADDRESS, consideradas datos personales, en textos en indonesio, ingles y mezcla de ambos (code-switching ID-EN).

Su interes practico radica en que se distribuye ya exportado a ONNX con cuantizacion dinamica INT8 (QUInt8, opset 14), lo que facilita el despliegue en entornos con recursos limitados o air-gapped. La model card reporta metricas muy altas en el split de validacion, con un Micro Entity F1 de 0,9791, lo que lo hace directamente usable como primer filtro de anonimizacion o enmascarado de datos personales. El repositorio ocupa 0,9 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (mDeBERTa-v3), transformer con token classification, exportado a ONNX |
| Parametros totales | no disponible (modelo base: microsoft/mdeberta-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QUInt8) sobre pesos lineales |
| Idiomas soportados | indonesio (id), ingles (en) y code-switching ID-EN |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`, opset 14) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/mdeberta-v3-base, un transformer encode-only de la familia DeBERTa-v3 optimizado para texto multilingue. Sobre esa base se ha realizado un fine-tuning de token classification supervisada con etiquetas en formato BIO de cinco clases: `O`, `B-PERSON`, `I-PERSON`, `B-ADDRESS` e `I-ADDRESS`. El resultado se ha exportado a ONNX (opset 14) y cuantizado dinamicamente a INT8 con tipo QUInt8 aplicado a los pesos lineales.

La model card no detalla el tamano del dataset de entrenamiento, la composicion de los datos ni si hubo tecnicas adicionales como RLHF o DPO (poco habituales en tareas de token classification). Tampoco se especifica la longitud maxima de secuencia empleada en el entrenamiento. La informacion disponible se limita a las metricas de validacion reportadas: Micro Entity F1 de 0,9791, precision micro de 0,9768, recall micro de 0,9814, recall de PERSON de 0,9733 y recall de ADDRESS de 1,0000.

## Capacidades

- Reconocimiento de entidades nombradas limitado a dos tipos de dato personal: PERSON (nombres de personas) y ADDRESS (direcciones).
- Etiquetado en formato BIO estricto con cinco etiquetas explicitas en `config.json`.
- Procesamiento de texto en indonesio, ingles y oraciones con code-switching entre ambos idiomas.
- Inferencia optimizada mediante ONNX Runtime con cuantizacion INT8.
- Integracion directa con IronVeil a traves de variables de entorno (`NER_ONNX_ENABLED`, `NER_ONNX_BACKEND`, `NER_ONNX_MODEL_ID`, `NER_ONNX_THRESHOLD`).
- No se documentan capacidades de tool calling, generacion de texto, razonamiento, agentes ni vision.

## Casos de uso

- Anonimizacion de documentos en pipelines de proteccion de datos: el modelo detecta nombres y direcciones y permite enmascararlos o sustituirlos antes de almacenar o compartir el texto, aprovechando su precision reportada (Micro Precision 0,9768).
- Cumplimiento normativo y privacidad by design en aplicaciones que manejan datos personales: sirve como capa previa de redaccion o seudonimizacion sobre registros antes de enviarlos a sistemas externos.
- Despliegue air-gapped: el modelo puede descargarse una vez y referenciarse por ruta local (`NER_ONNX_MODEL_PATH`), lo que encaja en entornos on-premise sin acceso a internet.
- Moderacion y revision de contenido en plataformas de atencion al cliente que reciben tickets en indonesio e ingles: extrae nombres y direcciones para clasificacion o auditoria.
- Preprocesado para sistemas OCR o extraccion documental: se usa como paso de limpieza de datos personales antes de otros modelos aguas abajo.
- Filtrado de registros en tareas de anotacion: como pre-etiquetador automatico para acelerar el etiquetado humano de corpora ID-EN.
- Sistemas de registro y trazabilidad en salud o banca: deteccion de datos identificativos en formularios o transcripciones antes de su almacenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Micro Entity F1 | 0,9791 |
| Micro Precision | 0,9768 |
| Micro Recall | 0,9814 |
| PERSON Recall | 0,9733 |
| ADDRESS Recall | 1,0000 |

Datos correspondientes al split de validacion (held-out) reportados por el autor. No se han publicado comparativas frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- El modelo se distribuye cuantizado a INT8 en ONNX, lo que reduce considerablemente el consumo de memoria respecto al modelo base en precision completa; el repositorio completo ocupa 0,9 GB.
- Al estar basado en mdeberta-v3-base, es adecuado para CPU y GPU de gama media; un despliegue solo con CPU mediante ONNX Runtime es viable para cargas por lotes.
- Cabe en GPUs consumer como RTX 3060 en adelante; no requiere GPU de datacenter.
- Despliegue recomendado con ONNX Runtime (backend `token_classification` de IronVeil). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI al no tratarse de un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metiutan/ironveil-mdeberta-v3-ner-v2 | mDeBERTa-v3, ONNX INT8 | NER (PERSON, ADDRESS) | id, en, ID-EN | MIT | Hugging Face |
| microsoft/mdeberta-v3-base | mDeBERTa-v3 | Encoder multilingue base | multilingue | MIT | Hugging Face |
| Modelos NER multilingues de la familia XLM-R | XLM-RoBERTa | NER general | multilingue | MIT (segun modelo) | Hugging Face |

Como alternativa directa puede usarse el modelo base sin fine-tunear, aunque carece de las etiquetas especificas de PERSON y ADDRESS. Otros modelos NER multilingues (por ejemplo, variantes basadas en XLM-RoBERTa) ofrecen cobertura de entidades mas amplia pero no esta optimizacion INT8 para IronVeil. No se dispone de datos comparativos de rendimiento con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta dos tipos de entidad (PERSON y ADDRESS); no reconoce telefonos, correos electronicos, documentos de identidad, organizaciones ni ubicaciones genericas.
- Los idiomas soportados se limitan a indonesio, ingles y code-switching entre ambos; el rendimiento fuera de ese ambito no esta documentado.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, lo que dificulta estimar sesgos y generalizacion.
- El recall de PERSON (0,9733) es ligeramente inferior al de ADDRESS (1,0000), por lo que pueden escaparse algunos nombres.
- El umbral de decision (`NER_ONNX_THRESHOLD=0.50`) es configurable; umbrales mayores aumentarian la precision a costa del recall.
- La cuantizacion INT8 puede introducir pequenas perdidas de precision respecto al modelo en punto flotante, no cuantificadas en la model card.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, conviene revisar la licencia del modelo base microsoft/mdeberta-v3-base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; ecosistema de mantenimiento y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Metiutan/ironveil-mdeberta-v3-ner-v2
- Repositorio IronVeil: https://github.com/Mettyoutan/ironveil
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Paper DeBERTa-v3: no disponible en la informacion proporcionada.
