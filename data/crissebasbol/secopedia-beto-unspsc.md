# crissebasbol/secopedia-beto-unspsc

## Resumen

Secopedia BETO UNSPSC es un modelo de clasificación de texto en español desarrollado por crissebasbol en el marco de un proyecto académico de la Pontificia Universidad Javeriana. Se trata de un fine-tuning de BETO (`dccuchile/bert-base-spanish-wwm-uncased`) para predecir el segmento UNSPSC (los dos primeros dígitos del código de catálogo de bienes y servicios) del objeto de un contrato público colombiano registrado en SECOP II.

El modelo resuelve un problema concreto de la contratación pública: la asignación manual del código UNSPSC por parte de las entidades contratantes, que genera ruido y errores. Con 109,8 millones de parámetros y una arquitectura BERT estándar, clasifica el texto del contrato en 29 clases (28 segmentos UNSPSC más una clase `otros`), y alcanza un F1 macro de 0,667 en el conjunto de prueba y 0,556 en una prueba temporal con contratos de 2026.

Es relevante por su carácter práctico y reproducible: se publican tanto el transformer afinado como las líneas base clásicas (TF-IDF + regresión logística, TF-IDF + SVM lineal, CNN sobre fastText) y los recursos de normalización, lo que permite reproducir el pipeline completo sin reentrenar. El modelo está entrenado con 105.017 contratos y una ventana de contexto de 128 subpalabras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuning de `dccuchile/bert-base-spanish-wwm-uncased` |
| Parámetros totales | 109.873.181 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 subpalabras (máximo de entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors; el repo incluye también `.joblib` y `.pt` para las líneas base) |
| Idiomas soportados | español (`es`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (transformer); joblib y PyTorch `.pt` para los modelos clásicos |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de BETO, un BERT base en español con tokenización WordPiece y enmascaramiento de palabras completas (whole word masking). Sobre el encoder se añade una cabeza de clasificación para 29 clases. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 3e-5, lotes de 32 agrupados por longitud, máximo de 128 subpalabras, warmup del 6 % y weight decay de 0,01, conservando la época con mejor F1 macro en validación. El entrenamiento completo tardó 57 minutos en la GPU de un Apple M4 Pro (MPS), lo que da una idea de la escala modesta del ajuste.

Los datos provienen del dataset SECOP II - Contratos Electrónicos de Colombia Compra Eficiente (CC BY-SA 4.0), con contratos firmados desde 2022, excluyendo el tipo "Prestación de servicios" y el código por defecto 801116 (personal temporal), y deduplicados. La partición de entrenamiento contiene 105.017 contratos con un tope de 4.000 por clase; validación y prueba tienen 13.127 y 13.128 contratos respectivamente, y existe una prueba temporal adicional de 20.000 contratos de 2026 con distribución real. La innovación técnica destacable no está en la arquitectura sino en el pipeline de normalización previo: minúsculas, eliminación de tildes, sustitución de años por `<AÑO>`, números por `<NUM>` y municipios o departamentos por `<LUGAR>` mediante un léxico DIVIPOLA. No se documenta RLHF ni DPO, al tratarse de clasificación supervisada.

## Capacidades

- Clasificación de texto en español para 29 clases: 28 segmentos UNSPSC (`14, 15, 25, 30, 41, 42, 43, 44, 46, 47, 50, 53, 56, 60, 70, 72, 77, 78, 80, 81, 82, 83, 84, 85, 86, 90, 93, 95`) y la clase `otros`.
- Predicción con top-k: el pipeline de Hugging Face permite recuperar las 3 etiquetas más probables (`top_k=3`), útil para revisión humana.
- Robusto a texto normalizado: rinde mejor con la normalización del pipeline, aunque funciona con texto sin normalizar con cierta pérdida de rendimiento.
- Compatible con `transformers` y con text-embeddings-inference / endpoints compatibles (según los tags del repo).
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un clasificador discriminativo.
- Capacidad multilingüe limitada al español; no se documenta soporte de otros idiomas.

## Casos de uso

- Clasificación automática de contratos en SECOP II: dado el objeto de un contrato, el modelo predice el segmento UNSPSC y permite validar o sugerir el código asignado manualmente por la entidad, reduciendo el ruido en el catálogo.
- Auditoría y control fiscal: organismos de control pueden usar el modelo para detectar contratos cuyo código UNSPSC no coincide con el objeto descrito, señalando posibles irregularidades o errores de clasificación.
- Asistencia a entidades contratantes: integrado en un formulario de publicación, el modelo sugiere los tres segmentos más probables (`top_k=3`) para que el funcionario elija, agilizando la codificación.
- Análisis de mercado y estadísticas de contratación: clasificar grandes volúmenes de contratos históricos permite agregar el gasto público por segmento de bien o servicio y construir series temporales.
- Enriquecimiento de datasets abiertos: añadir la predicción del segmento a registros que carecen de código o lo tienen incompleto, facilitando su reutilización por investigadores.
- Prototipado académico y docencia: el repo incluye las líneas base y el pipeline completo, por lo que sirve como ejemplo reproducible de un proyecto de NLP aplicado a datos públicos.
- Filtrado previo en pipelines de búsqueda: usar la probabilidad del segmento como señal para enrutar contratos a revisores especializados por área.

## Benchmarks y rendimiento

| Partición | Accuracy | F1 macro | Top-3 accuracy |
|---|---|---|---|
| Prueba | 0,679 | 0,667 | 0,871 |
| Prueba temporal (2026) | 0,602 | 0,556 | 0,853 |

Línea base TF-IDF + SVM lineal en prueba: F1 macro 0,659 y top-3 0,845.

Comparativa con las líneas base publicadas en el mismo repo (conjunto de prueba):

| Modelo | F1 macro | Top-3 |
|---|---|---|
| BETO fine-tuned (este modelo) | 0,667 | 0,871 |
| TF-IDF + SVM lineal calibrado | 0,659 | 0,845 |
| TF-IDF + regresión logística | 0,651 | 0,855 |
| CNN 1D sobre fastText | 0,652 | 0,859 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 0,44 GB de pesos (109,9 M de parámetros); en FP16, unos 0,22 GB. Con overhead de activaciones y lote pequeño, cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes. Para lotes grandes, A100 o H100 sobran.
- Cabe en GPU consumer y en CPU: el modelo se entrenó en la GPU de un Apple M4 Pro (MPS), lo que confirma que el hardware de consumo es suficiente.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference y endpoints compatibles; para las líneas base, scikit-learn y PyTorch.
- Latencia y throughput: no se publican cifras; por el tamaño del modelo y la longitud de 128 subpalabras, se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Secopedia BETO UNSPSC | 109,9 M | 128 subpalabras | Clasificación UNSPSC (29 clases) | CC BY-SA 4.0 | Hugging Face |
| BETO base (`dccuchile/bert-base-spanish-wwm-uncased`) | 109,9 M | 512 subpalabras | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| TF-IDF + SVM lineal (línea base del mismo repo) | no aplica | no aplica | Clasificación UNSPSC | CC BY-SA 4.0 | Hugging Face (joblib) |

No se dispone de información sobre otros modelos públicos especializados en clasificación UNSPSC para contratación pública colombiana que permitan una comparación directa.

## Limitaciones y advertencias

- Las etiquetas originales tienen ruido: las entidades eligen el código a mano y a veces se equivocan, por lo que parte del error medido es error de etiqueta, no del modelo.
- El rendimiento baja en contratos recientes (prueba temporal de 2026: F1 macro 0,556 frente a 0,667 en prueba), por cambios en lo que contratan las entidades; conviene reentrenar periódicamente.
- Solo predice el segmento (2 dígitos), no el código UNSPSC completo, lo que limita su uso para codificación fina.
- El modelo espera texto normalizado; con texto crudo puede rendir algo menos.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir bajo la misma licencia; conviene revisar las obligaciones de compartir obras derivadas.
- Los archivos `.joblib` y `.pt` se cargan con pickle y solo deben abrirse desde fuentes de confianza.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en textos ambiguos o fuera de dominio.
- Cobertura lingüística limitada al español y al dominio de contratación pública colombiana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crissebasbol/secopedia-beto-unspsc
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Dataset SECOP II - Contratos Electrónicos: https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h
- Repositorio del curso (pipeline completo): no disponible como enlace directo en la información proporcionada.
