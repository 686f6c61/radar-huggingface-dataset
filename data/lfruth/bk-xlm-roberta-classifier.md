# lfruth/bk-xlm-roberta-classifier

## Resumen

bk-xlm-roberta-classifier es un modelo de clasificación multi-etiqueta desarrollado por lfruth que asigna clases base de la Basisklassifikation (BK) a metadatos de publicaciones académicas y datos de investigación. Se construye mediante fine-tuning de XLM-RoBERTa-base (278 millones de parámetros) sobre un corpus de metadatos heterogéneos en alemán e inglés, y predice simultáneamente probabilidades para 48 clases base de la BK a partir de un único texto con el formato `title | subjects | description`.

El modelo resuelve un problema concreto de bibliotecas y repositorios: la clasificación temática automática y consistente de registros bibliográficos y de investigación. Es relevante porque la BK es un esquema de clasificación jerárquico ampliamente usado en catálogos alemanes (como K10plus), y automatizar su asignación reduce el trabajo manual de catalogación. El modelo se entrenó en dos fases, con pérdida focal asimétrica y umbrales por clase ajustados sobre el conjunto de validación, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.080.560 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_sequence_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Numero de clases | 48 clases base de la Basisklassifikation |
| Tamano del repo | 6.7 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-base, un transformer encoder multilingüe de 278 millones de parámetros, al que se añade una cabeza de clasificación multi-etiqueta con 48 salidas (una por clase base de la BK). La entrada se formatea como `title | subjects | description`, con los términos de materia opcionales. El entrenamiento se realizó en dos etapas: primero se hizo fine-tuning del encoder sobre una muestra balanceada por clase (hasta 4.000 filas solo de título por clase) de registros del catálogo K10plus, y después se afinó sobre el dataset principal de metadatos académicos y de datos de investigación.

El dataset de entrenamiento contiene 77.324 registros de entrenamiento, 10.239 de validación y 10.211 de test, con aproximadamente un 10% de filas multi-etiqueta. Las etiquetas BK se obtuvieron recorriendo la jerarquía hasta las clases base. Se empleó pérdida focal asimétrica (ASL), dropout de términos de materia de 0,5 para robustez en registros sin materias, longitud máxima de 512 tokens, tasa de aprendizaje 2e-5, tamaño de lote 16 y 10 épocas. Los umbrales de decisión por clase se ajustaron sobre el conjunto de validación (con suelo de 0,1) y se distribuyen en el archivo `thresholds.json`.

## Capacidades

- Clasificación multi-etiqueta de textos bibliográficos y de metadatos en 48 clases base de la Basisklassifikation.
- Predicción de probabilidades independientes por clase (activación sigmoide), con umbrales por clase para decisiones binarias.
- Manejo de entradas con o sin términos de materia, gracias al dropout de materias durante el entrenamiento.
- Procesamiento bilingüe alemán-inglés en un mismo modelo.
- Clasificación de registros con hasta 512 tokens de longitud.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un modelo de clasificación.

## Casos de uso

- Catalogación automática en bibliotecas: asignar clases base BK a registros nuevos de catálogos como K10plus antes de la revisión humana, reduciendo el tiempo de catalogación temática.
- Enriquecimiento de repositorios de datos de investigación: clasificar automáticamente registros de datasets y publicaciones en un esquema temático estandarizado para mejorar la descubribilidad.
- Clasificación de metadatos sin términos de materia: el modelo mantiene rendimiento razonable cuando solo se dispone de título y resumen, gracias al dropout de materias durante el entrenamiento.
- Normalización de metadatos heterogéneos: unificar la clasificación de registros procedentes de fuentes diversas (catálogos, repositorios, agregadores) en un vocabulario controlado común.
- Filtrado y enrutado temático en pipelines de ingesta: usar las probabilidades por clase para dirigir registros a revisores o colecciones especializadas.
- Análisis de corpus académicos: etiquetar grandes volúmenes de publicaciones para estudios bibliométricos o de cobertura temática.
- Integración en endpoints de inferencia: el modelo es compatible con text-embeddings-inference y endpoints de Hugging Face, lo que facilita su despliegue como servicio de clasificación.

## Benchmarks y rendimiento

Resultados en el conjunto de test con umbrales ajustados:

| Metrica | Valor |
|---|---|
| F1 (micro) | 0.773 |
| F1 (macro) | 0.547 |
| Exact match | 0.713 |
| P@1 (etiqueta primaria) | 0.773 |
| P@2 (etiqueta primaria) | 0.878 |
| MRR | 0.872 |
| Hamming loss | 0.010 |

El macro-F1 se ve lastrado por clases con menos de 100 muestras de entrenamiento. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 millones de parámetros), alrededor de 550 MB en fp16 y menos de 300 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas por lotes moderadas.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; también es posible exportarlo a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; con 512 tokens de entrada y un encoder base, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfruth/bk-xlm-roberta-classifier | 278 M | 512 tokens | Clasificación multi-etiqueta BK (48 clases) | Apache-2.0 | Hugging Face |
| XLM-RoBERTa-base (modelo base) | 278 M | 512 tokens | Representaciones multilingües genéricas | MIT | Hugging Face |
| Modelos de clasificación temática bibliotecaria (p. ej. basados en BK) | No disponible | No disponible | Clasificación temática | Variable | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos potenciales derivados de la distribución del dataset de entrenamiento (fuentes de metadatos heterogéneas, predominio de registros de catálogos alemanes).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en clases con pocos ejemplos: el macro-F1 de 0,547 indica rendimiento desigual entre clases.
- Limitación de contexto: entradas superiores a 512 tokens se truncan.
- Cobertura lingüística limitada a alemán e inglés; otros idiomas no están garantizados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se entrenó con datos de catálogos (K10plus) cuyas condiciones de uso deben verificarse antes de un despliegue comercial.
- El dataset de entrenamiento no está enlazado en la model card (marcado como TODO), lo que dificulta la reproducibilidad.
- El modelo está especializado exclusivamente en la Basisklassifikation; no es reutilizable directamente para otros esquemas de clasificación sin reentrenamiento.
- Los umbrales por clase (`thresholds.json`) son necesarios para predicciones binarias; usarlos con datos de otra distribución puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lfruth/bk-xlm-roberta-classifier
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
