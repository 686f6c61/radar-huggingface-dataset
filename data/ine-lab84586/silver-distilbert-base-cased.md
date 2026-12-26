# ine-lab84586/silver-distilbert-base-cased

## Resumen

Silver-distilbert-base-cased es un fork del modelo distilbert/distilbert-base-cased publicado por el usuario ine-lab84586 en Hugging Face, con licencia Apache 2.0. Se trata de una variante derivada de DistilBERT-base-cased, la version destilada de BERT-base con vocabulario sensible a mayusculas, y conserva la arquitectura y los 65.812.036 parametros del modelo original tal y como reflejan los metadatos del Hub.

El modelo resuelve las mismas tareas que su base: representaciones contextuales de texto para clasificacion, extraccion de entidades, respuesta a preguntas y similitud semantica, con un coste computacional aproximadamente la mitad del de BERT-base. La model card es minima: se limita a indicar que es un fork con revision de origen fijada, por lo que no documenta cambios de pesos, datos de entrenamiento ni evaluacion propia.

Su relevancia actual es limitada y de caracter practico: sirve como copia reproducible del checkpoint base en un repositorio propio para pipelines internos o experimentos de cuantizacion, no como un modelo con mejoras tecnicas documentadas frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 65.812.036 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estandar de DistilBERT; no indicado en la model card) |
| Tipos de cuantizacion | no disponible (el tag "base_model:quantized" sugiere una variante cuantizada, sin detalle de bits) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow y ONNX |

Otros datos del Hub: tamano del repositorio de 1,1 GB, 0 descargas, 0 likes, creado el 2026-12-26T00:58:52Z y actualizado el 2026-12-26T01:32:57Z.

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento de BERT-base, que tiene 12 capas. Mantiene las dimensiones de representacion de BERT-base (hidden size 768 y 12 cabezas de atencion), de ahi su recuento de 65,8 millones de parametros, y un vocabulario cased de 28.996 tokens. El proceso de destilacion original combina perdida de lenguaje enmascarado, perdida de destilacion de la distribucion completa y perdida coseno sobre las representaciones internas, entrenado sobre los mismos corpus del checkpoint original.

La model card del fork no aporta informacion sobre entrenamiento adicional, ajuste fino, RLHF ni modificaciones. Solo indica que el modelo es un fork de distilbert/distilbert-base-cased con la revision de origen `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, por lo que no hay evidencia documentada de cambios respecto al checkpoint base.

## Capacidades

- Generacion de representaciones contextuales de texto; no es un modelo generativo, es un encoder.
- Clasificacion de secuencias (sentimiento, temas, deteccion de spam, moderacion).
- Etiquetado de tokens (NER, POS, chunking) mediante una cabeza de clasificacion.
- Respuesta a preguntas extractiva, siempre que se anada un head especifico.
- Similitud semantica y busqueda densa mediante embeddings de la capa de salida.
- Sensibilidad a mayusculas gracias al vocabulario cased.
- No dispone de tool calling, no soporta agentes ni razonamiento multi-paso por si mismo.
- No tiene capacidades multimodales ni modo de pensamiento.

## Casos de uso

- Clasificacion de tickets de soporte: con un head de clasificacion ajustado sobre salidas de `[CLS]`, el modelo categoriza incidencias en cientos de clases con latencia de milisegundos en GPU consumer.
- Extraccion de entidades en facturas y contratos: el etiquetado token a token permite capturar importes, fechas y razones sociales en documentos con 512 tokens o menos.
- Deteccion de toxicidad en comentarios: la ventana de 512 tokens cubre comentarios largos y el encoder de 6 capas permite procesar lotes grandes por segundo en CPU o GPU pequenas.
- Busqueda semantica sobre catalogo interno: generando embeddings de titulos y descripciones se construye un indice vectorial con recall bueno para dominios acotados.
- Deduplicacion de anuncios o registros: comparando embeddings de pares de textos se detectan duplicados aproximados sin depender de reglas exactas.
- Base para destilacion adicional: un equipo puede partir de este fork con revision fijada para entrenar un clasificador mas pequeno y garantizar reproducibilidad.
- Respuesta a preguntas sobre FAQs: anadiendo el head SQUAD estandar de DistilBERT se obtienen respuestas extractivas sobre fragmentos de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del fork no incluye evaluaciones; los valores de referencia del modelo base (por ejemplo, en GLUE o SQuAD v1.1) no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 0,53 GB para los pesos (65,8 M x 4 bytes), mas memoria de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM en FP16/BF16: aproximadamente 0,26 GB de pesos.
- VRAM con cuantizacion INT8: aproximadamente 0,13 GB de pesos.
- cabe en GPU consumer muy antiguas y actuales: GTX 1050, GTX 1650, RTX 2060, RTX 3060, RTX 4090; tambien funciona en CPU sin GPU.
- Opciones de despliegue: transformers (PyTorch y TensorFlow), onnxruntime, y conversion a GGUF para llama.cpp si se desea inferencia pura en CPU; no es habitual servirlo con vLLM al ser un encoder.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ine-lab84586/silver-distilbert-base-cased | 65,8 M | 512 | Encoder, no generativo | apache-2.0 | Hugging Face, fork del base |
| distilbert/distilbert-base-cased (base) | 65,8 M | 512 | Encoder, no generativo | apache-2.0 | Hugging Face, repo oficial |
| bert-base-cased | 108 M | 512 | Encoder, no generativo | apache-2.0 | Hugging Face, repo oficial |
| roberta-base | 124 M | 512 | Encoder, no generativo | mit | Hugging Face, repo oficial |

Nota: la comparativa se basa en datos de los modelos base conocidos; no hay benchmarks publicados del fork que permitan medir diferencias de rendimiento.

## Limitaciones y advertencias

- Al ser un fork sin evaluacion documentada, no se puede garantizar que los pesos coincidan exactamente con el checkpoint base.
- El vocabulario cased obliga a conservar mayusculas en el preprocesado; perderlas degrada la calidad en NER y clasificacion.
- Limite duro de 512 tokens por muestra: textos mas largos deben trocearse o usar modelos de contexto extendido.
- No es un modelo generativo; no puede responder preguntas abiertas ni producir texto libre sin tareas derivadas ajustadas.
- Riesgo de sesgos heredados del corpus original de DistilBERT: datos hasta 2019, sin control de sesgo de genero, raza o profesion.
- riesgos de alucinacion: limitados en clasificacion, pero el modelo puede producir etiquetas errar con entradas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial sin obligaciones de publicacion de cambios, pero el modelo base mantiene su propia atribucion.
- Al no haber pipeline declarado en el Hub, no se puede llamar directamente con la API de inferencia de Hugging Face; es necesario instalar el repositorio o librerias locales.

## Enlaces

- Hugging Face: https://huggingface.co/ine-lab84586/silver-distilbert-base-cased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Revision de origen del fork: `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0` (identificador de commit en el repositorio base)
