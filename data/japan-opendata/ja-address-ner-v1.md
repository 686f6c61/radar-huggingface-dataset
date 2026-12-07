# japan-opendata/ja-address-ner-v1

## Resumen

ja-address-ner-v1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en direcciones japonesas, desarrollado por japan-opendata dentro de su serie de componentes de IA en japonés. Su función es doble: primero extrae y descompone una dirección presente en un texto libre en sus componentes estructurales (prefectura, municipio, distrito, número de parcela y nombre del edificio) y, en una segunda etapa, un enlazador de diccionario externo le asigna el código municipal oficial. Cuando el código no puede determinarse de forma inequívoca, el sistema devuelve "indeterminado" en lugar de arriesgar una asignación errónea.

El modelo se construye sobre el encoder BERT japonés tohoku-nlp/bert-base-japanese-v3, con 110,6 millones de parámetros y una arquitectura transformer de tipo encoder para token classification. Está entrenado exclusivamente con direcciones sintéticas generadas a partir de datos públicos (datos de códigos postales de Japan Post y el Address Base Registry de la Digital Agency), por lo que no contiene direcciones de personas reales.

Su relevancia radica en el enfoque de "abstención calibrada": en lugar de maximizar la cobertura a costa de errores, prioriza no emitir códigos incorrectos, lo que lo hace apto para pipelines de normalización de datos donde un falso positivo tiene coste operativo. Se distribuye en formato PyTorch y ONNX (FP32), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) para token classification |
| Parametros totales | 110.625.035 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en FP32; el repo incluye safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT japonés (tohoku-nlp/bert-base-japanese-v3) adaptado a token classification mediante una cabeza de etiquetado secuencial (BIO) que identifica los componentes de una dirección. El sistema completo es de dos etapas: la primera es el modelo NER; la segunda es un enlazador de diccionario que asigna el código municipal a partir de los componentes extraídos. El diccionario no se distribuye con el modelo y debe construirse siguiendo las instrucciones del repositorio (linker/DICTIONARY-SETUP.md) a partir de datos de Japan Post y del Address Base Registry de la Digital Agency. El diseño es sustituible: las reorganizaciones administrativas se absorben actualizando el diccionario sin reentrenar el modelo.

El entrenamiento es totalmente sintético. Se generaron direcciones ficticias a partir de los datos públicos citados y se insertaron en contextos y plantillas de texto construidos a partir de NVIDIA Nemotron-PII Japan (CC BY 4.0). El conjunto consta de 100.000 ejemplos de entrenamiento, 5.000 de desarrollo y 5.000 de test sellado, con verificación de solapamiento entre particiones. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un ajuste supervisado clásico de token classification.

## Capacidades

- Extracción de direcciones en texto japonés libre y descomposición en prefectura, municipio, distrito, número de parcela y nombre de edificio.
- Asignación de código municipal mediante enlazador de diccionario externo (segunda etapa).
- Abstención explícita: devuelve "indeterminado" cuando el código no es unívoco o la dirección no existe, en lugar de asignar un código erróneo.
- Detección fiable de ausencia de dirección: 0 falsos positivos en 500 frases sin dirección en la evaluación publicada.
- Salida compatible con PyTorch (transformers) y ONNX FP32 con predicciones idénticas verificadas.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un componente especializado de una sola tarea.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Normalización de bases de datos de clientes: procesar campos de dirección en texto libre y obtener componentes estructurados más código municipal, con abstención cuando la dirección sea ambigua, para evitar corrupciones silenciosas en el CRM.
- Enriquecimiento de pedidos de comercio electrónico: extraer la dirección de envío de notas o formularios y validar el código municipal antes de pasarla al sistema logístico.
- Limpieza de registros en proyectos de datos abiertos: detectar y descomponer direcciones en corpus de texto japonés para su geocodificación posterior mediante el diccionario oficial.
- Preprocesado en pipelines de PII: combinado con modelos de detección de datos personales, aislar direcciones para su seudonimización o anonimización antes de almacenar o compartir textos.
- Atención al cliente automatizada: extraer la dirección mencionada en una conversación multi-turno y pasarla a un backend de gestión de incidencias con el código municipal resuelto.
- Verificación documental: comprobar que la dirección declarada en un formulario coincide con los componentes esperados y marcar como indeterminados los casos dudosos para revisión humana.
- Extracción de direcciones en informes o noticias: localizar ubicaciones mencionadas en texto periodístico japonés para su indexación geográfica.

## Benchmarks y rendimiento

Evaluación sobre test sellado de 5.000 ejemplos (evaluación única), según la model card:

| Tarea | Metrica | Resultado |
|---|---|---|
| Extracción de span de dirección | F1 exacto | 0,9983 |
| Descomposición en componentes | Micro F1 | 0,9965 |
| Prefectura | F1 | 1,0000 |
| Municipio | F1 | 0,9945 |
| Distrito | F1 | 0,9924 |
| Número de parcela | F1 | 0,9995 |
| Nombre de edificio | F1 | 0,9985 |
| Falsos positivos en frases sin dirección | Tasa | 0/500 |
| Enlazador: exactitud de código en casos decidibles | Accuracy | 0,9924 |
| Enlazador: errores por código incorrecto | Recuento | 0 |
| Enlazador: tasa de rechazo correcta en casos indecidibles | Tasa | 1,0000 |
| Afirmaciones erróneas sobre 4.814 direcciones | Recuento | 0 |
| Latencia CPU (Core i7-11700F, con enlazador) | ms/ejemplo | ~22,5 |

No se han publicado comparaciones con otros modelos de NER de direcciones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 110,6 M de parámetros; en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de ~22,5 ms por ejemplo (incluyendo enlazador) según la model card. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera el proceso pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las GPU con al menos ~1 GB de memoria libre.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (modelo onnx/model.onnx en FP32), y servidores compatibles con token-classification (TGI, vLLM en modo encoder no aplica de forma estándar; se recomienda ONNX Runtime o transformers para producción ligera).
- Latencia y throughput: ~22,5 ms por ejemplo en CPU (Core i7-11700F) incluyendo la etapa de enlazado; el throughput escala linealmente con núcleos de CPU o con GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de NER de direcciones japonesas con métricas publicadas. Se indica "no disponible" para los campos de comparación directa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-address-ner-v1 | 110,6 M | no disponible | NER de direcciones + enlace a código municipal | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas publicadas se obtuvieron sobre direcciones sintéticas; el rendimiento puede degradarse con direcciones reales mal formateadas, coloquiales o inmersas en texto conversacional.
- La abstención es parte del diseño: devolver "indeterminado" no es un fallo, sino el comportamiento esperado ante ambigüedad o direcciones inexistentes.
- No realiza asignación de código postal ni normalización completa de variantes de numeración de parcela; esas tareas quedan fuera de su alcance.
- El diccionario de códigos municipales no se incluye; es necesario construirlo con datos oficiales siguiendo la documentación del repositorio, lo que añade un paso operativo y de mantenimiento.
- Solo soporta japonés; no es multilingüe.
- Riesgo de alucinación reducido por diseño (0 afirmaciones erróneas en la evaluación publicada), pero no eliminado: la evaluación se limita al dominio sintético.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los datos del diccionario que se construya (PDL 1.0 en las fuentes oficiales citadas).
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta; su validación externa por la comunidad es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-address-ner-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-address-ner-v1/
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Repositorio del modelo base (BERT japonés de Tohoku NLP): https://github.com/cl-tohoku/bert-japanese
- Datos de códigos postales de Japan Post: https://www.post.japanpost.jp/zipcode/download.html
- Address Base Registry (Digital Agency): https://www.digital.go.jp/policies/base_registry_address
- NVIDIA Nemotron-PII Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII
