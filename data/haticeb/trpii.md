# HaticeB/trpii

## Resumen

trpii es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales (PII) en texto en turco: nombres, organizaciones y direcciones. Lo desarrolla HaticeB y se construye como un ajuste fino de BERTurk (`dbmdz/bert-base-turkish-cased`), un BERT de tipo encoder con 110.049.053 parámetros en total. Su propósito es marcar informacion personal antes de que un texto se envie a un LLM o se almacene en registros, y forma parte de un sistema mayor llamado trpii que anade reglas para numeros, comprobacion de checksums y sustitucion por placeholders.

El modelo no funciona de forma autonoma en produccion segun su propia documentacion: el autor recomienda usarlo a traves de la libreria trpii, que combina las etiquetas del modelo con reglas deterministicas. Se distribuye en dos variantes: el modelo completo (442 MB) en safetensors y una version INT8 para ONNX Runtime (112 MB, en la carpeta `onnx`).

Es relevante porque cubre una tarea poco servida en turco, un idioma con menor cobertura en herramientas de privacidad. Su licencia Apache-2.0 permite uso comercial. La longitud de contexto no esta indicada de forma explicita en la informacion disponible; el entrenamiento se realizo con ventanas de 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base model `dbmdz/bert-base-turkish-cased` |
| Parametros totales | 110.049.053 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 256 tokens) |
| Tipos de cuantizacion | FP32/FP16 (modelo completo) e INT8 para ONNX Runtime |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un BERT base de tipo encoder, heredado de BERTurk en su variante cased, ajustado para la tarea de token classification. La salida es una secuencia de etiquetas BIO por token que marca entidades de tipo nombre, organizacion y direccion. No genera texto ni mantiene conversaciones: solo etiqueta palabras.

El ajuste fino se realizo sobre 5815 textos inventados construidos a partir de 1163 patrones de frase, sin datos personales reales. El entrenamiento fue de 2 epocas, con learning rate 3e-5, ventanas de 256 tokens, semilla 42, sobre una GTX 1650 de 4 GB durante aproximadamente 17 minutos. El umbral de decision (0.05) se eligio sobre datos de desarrollo. El autor indica que los patrones de frase se redactaron con la ayuda de Claude (Anthropic). Se realizaron tres entrenamientos adicionales con otras semillas, cuyos resultados se publican en el repositorio del proyecto.

## Capacidades

- Deteccion de entidades nombradas de tipo nombre, organizacion y direccion en texto en turco.
- Etiquetado por token orientado a privacidad: marcar valores sensibles previo a enviar texto a un LLM o escribir en registros.
- Integracion con reglas externas mediante la libreria trpii (detecta numeros, verifica checksums y sustituye por placeholders).
- Ejecucion en dos backends: PyTorch (modelo completo) y ONNX Runtime (INT8).
- No dispone de generacion de texto, tool calling, razonamiento o multi-step reasoning.
- No soporta otros idiomas distintos del turco.

## Casos de uso

- Enmascarado de PII previo a un LLM: interceptar mensajes en turco antes de enviarlos a un modelo generativo, sustituyendo nombres, organizaciones y direcciones por placeholders, de modo que la informacion personal no salga del entorno controlado.
- Saneamiento de registros (logs): aplicar trpii sobre campos de texto libre en logs o tablas de trazas para reducir exposicion de datos personales.
- Preprocesado de conversaciones de atencion al cliente: procesar transcripciones en turco para cumplir requisitos de privacidad antes de almacenar o analizar, aprovechando la integracion de reglas para numeros de telefono.
- Cumplimiento normativo (KVKK/GDPR) en pipelines de datos: enriquecer procesos de anonimizacion o clasificacion de documentos con etiquetas de PII en turco.
- Filtrado de datos para curation de datasets: marcar entidades personales en corpus turcos antes de su uso en entrenamiento o publicacion.
- Analisis de texto escrito y dictado: la libreria trpii incluye un "modo habla" para tratar entidades detectadas en texto transcrito, util en cadenas de transcripcion en turco.
- Enmascarado en interfaces de notas o formularios: detectar y sustituir campos personales antes de guardar contenido hacia sistemas externos.

## Benchmarks y rendimiento

Resultados publicados por el autor medidos con el sistema trpii completo (modelo + reglas), no del modelo aislado:

| Prueba | Medida | Modelo completo | INT8 |
|---|---|---|---|
| 250 textos inventados | F1 exacto | 0.984 [0.973, 0.993] | 0.981 [0.969, 0.992] |
| 250 textos inventados | textos con fuga (menor es mejor) | 0.017 [0.000, 0.038] | 0.017 [0.000, 0.038] |
| Habla, modo habla | valores completamente enmascarados | 0.923 [0.895, 0.950] | 0.920 [0.893, 0.948] |
| DialogPII, escrito | valores completamente enmascarados | 0.901 [0.879, 0.923] | 0.902 [0.881, 0.923] |
| DialogPII, modo habla | valores completamente enmascarados | 0.841 [0.812, 0.871] | 0.842 [0.811, 0.872] |

El autor advierte expresamente que estos resultados no son del modelo por si solo y que usarlo aisladamente produce resultados mas debiles. No se publican benchmarks estandar (MMLU, etc.) porque la tarea es de etiquetado de entidades.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (442 MB) ocupa en torno a 1 GB en FP32 en GPU; la variante INT8 (112 MB) cabe holgadamente en cualquier GPU modesta y en CPU via ONNX Runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para el modelo completo; no es necesario el nivel A100/H100.
- Cabe en GPUs de consumo, incluida la GTX 1650 de 4 GB usada en el entrenamiento.
- Opciones de despliegue: PyTorch (Transformers), ONNX Runtime, y la libreria trpii que gestiona el backend segun disponibilidad. No se documenta soporte para vLLM, llama.cpp ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que INT8 es mas pequeno pero no mas rapido que el modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaticeB/trpii | 110 M | turco | Deteccion PII en turco | Apache-2.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | ~110 M | turco | Modelo base BERTuri, sin tarea de PII | Apache-2.0 | Hugging Face |
| Otros modelos PII multilingues (p. ej. spacy/transformers NER) | no disponible | varios | NER general, no especifico de turco | variable | no disponible |

No se dispone de referencias concretas a modelos comparables de deteccion de PII en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Se pierden aproximadamente 1 de cada 10 valores en datos generados por terceros.
- Fue entrenado y evaluado solo con texto inventado: cabe esperar cifras inferiores en mensajes reales.
- Aperturas de frase como "Harika" u "Öff" pueden etiquetarse erroneamente como nombres.
- Los nombres provenientes de paises arabes se detectaron ligeramente peor (-0.011) que nombres turcos habituales.
- No esta destinado a anonimizacion definitiva, a localizar personas ni a tomar decisiones sobre ellas.
- Usado de forma aislada rinde peor que dentro de trpii; se recomienda integrarlo en el sistema completo.
- La longitud de contexto efectiva no esta documentada mas alla de las ventanas de 256 tokens usadas en entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero no hay garantia de exactitud sobre datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaticeB/trpii
- Repositorio del proyecto trpii: https://github.com/haticebaydemir/trpii
- Resultados detallados: https://github.com/haticebaydemir/trpii/blob/main/docs/results.md
- Limites: https://github.com/haticebaydemir/trpii/blob/main/docs/limits.md
- Data card: https://github.com/haticebaydemir/trpii/blob/main/docs/data_card.md
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
