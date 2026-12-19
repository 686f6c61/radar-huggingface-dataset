# cycloevan/ransom-similarity

## Resumen

`ransom-similarity` es un conjunto de encoders basados en DistilBERT desarrollados por el usuario `cycloevan` para analizar funciones de ensamblador normalizadas extraídas de ejecutables Windows PE (código nativo x86/x64 y CIL de .NET). El objetivo del proyecto es decidir si una muestra de ransomware es "recuperable", es decir, si existe un descifrador público para ella, comparando su representación vectorial con la de muestras recuperables conocidas mediante un enfoque Siamese con agregador Set Transformer.

El repositorio contiene varias etapas de entrenamiento encadenadas: un tokenizador WordPiece propio de vocabulario 8.192 entrenado sobre el corpus de funciones, un modelo DistilBERT de 49,8M de parámetros con embeddings redimensionados a ese vocabulario para pretraining MLM, un encoder SimCSE de 49,2M para generar embeddings de función, y dos variantes Siamese (v1 y v2) de 49,2M + 21,5M parámetros para clasificación a nivel de par y de muestra. También incluye dos clasificadores legacy a nivel de función.

El autor advierte explícitamente que se trata de artefactos de investigación y no de un detector: los modelos Siamese colapsaron a nivel de PE (Siamese v1 etiqueta todas las muestras de test como recuperables, con F1 de muestra 0,684 frente a una línea base todo-positivo de 0,685). Las partes más reutilizables son los encoders de función (`mlm/` y `simcse/`). Es relevante ahora porque publica un pipeline completo de análisis de malware con embeddings de ensamblador, junto con su evaluación honesta de los fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, dimensión 768) con agregador Set Transformer y cabeza de par en las variantes Siamese |
| Parametros totales | 49,8M (MLM); 49,2M (SimCSE y encoder Siamese); 49,2M + 21,5M (Siamese completo); 51,3M y 51,2M (clasificadores legacy) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens por función; hasta 256 funciones por PE en los modelos Siamese |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo procesa ensamblador normalizado, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`); `reference_db.npz` en formato NumPy para la base de referencia |

## Arquitectura y entrenamiento

El pipeline parte de `distilbert-base-uncased` con los embeddings redimensionados a un vocabulario WordPiece de 8.192 tokens entrenado específicamente sobre el corpus de funciones de ensamblador. Sobre esa base se aplica un pretraining de masked language modeling (15% de tokens enmascarados, 3 épocas, pérdida de evaluación final 0,069, perplejidad 1,07). A continuación se entrena un encoder SimCSE no supervisado (pérdida contrastiva final 0,834) que produce un vector de 768 dimensiones por función mediante mean pooling.

Las variantes Siamese combinan el encoder SimCSE con un agregador Set Transformer de 21,5M de parámetros que procesa hasta 256 funciones por PE y una cabeza de par para clasificación binaria. La base de referencia `reference_db.npz` contiene los embeddings, familia y etiqueta de 1.924 PEs de ransomware recuperable del split de entrenamiento (96 familias), con identificadores anonimizados (`ref-00000`...). El corpus son 5.465 PEs de Windows con funciones extraídas (4.334 ransomware, 1.131 benignos), divididos por PE con semilla 42 en 3.935 de entrenamiento, 765 de validación y 765 de test. Las funciones se extraen con Ghidra para código nativo y desensamblado CIL para .NET, y se normalizan (registros a `reg8`/`reg4`/etc., direcciones a `[addr]`, constantes a `[const]`, cadenas a `[str]`, importaciones a `[api]`).

## Capacidades

- Generación de embeddings de función de ensamblador normalizado (vector de 768 dimensiones por función).
- Comparación de similitud entre funciones y entre ejecutables PE completos mediante coseno.
- Clasificación de pares de PEs como recuperable-recuperable frente a recuperable-no recuperable o benigno.
- Clasificación legacy a nivel de función: familia de ransomware (95 etiquetas, 94 familias más Benign) y binaria Benign/Ransomware.
- Procesamiento de código nativo x86/x64 y CIL de .NET.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Análisis forense de incidentes: dado un PE sospechoso, extraer y normalizar sus funciones con Ghidra, generar embeddings con `simcse/` y comparar contra `reference_db.npz` para estimar si existe un descifrador público disponible.
- Triage de muestras en un SOC: usar la similitud de funciones como señal complementaria en pipelines de clasificación de ransomware, siempre combinada con otras fuentes (firmas, hashes, inteligencia de amenazas) dado el bajo rendimiento a nivel de muestra.
- Agrupación por familia de ransomware: los embeddings de función permiten clustering no supervisado de funciones para descubrir relaciones entre muestras de familias conocidas o nuevas.
- Búsqueda de funciones similares entre muestras: recuperar funciones de referencia con alta similitud coseno para inspección manual por analistas de malware.
- Investigación en similitud de código binario: reutilizar el tokenizador y el encoder SimCSE como base para experimentos de binary code similarity y detección de reutilización de código entre binarios.
- Entrenamiento de clasificadores posteriores: usar los embeddings congelados de `simcse/` como características de entrada para modelos supervisados de familia o recuperabilidad con datasets propios.
- Detección de reutilización de código en .NET: el pipeline cubre CIL además de código nativo, lo que permite comparar muestras .NET con muestras nativas mediante el mismo espacio de embeddings.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MLM eval loss (3 epocas) | 0,069 (perplejidad 1,07) |
| SimCSE eval contrastive loss | 0,834 |
| Siamese v1, par (test, umbral coseno 0,9205) | Accuracy 0,763; Precision 0,719; Recall 0,875; F1 0,789; MCC 0,538; FPR 0,352 |
| Siamese v1, muestra (test) | F1 0,684 (colapsado; linea base todo-positivo 0,685) |
| Siamese v2, par (validacion) | F1 0,668 (sin ejecucion en test) |
| Slice rec-rec (positivo, test) | Recall 0,875 (2.445 pares) |
| Slice rec-norec (negativo, test) | Tasa de verdaderos negativos 0,571 (1.264 pares) |
| Slice rec-benign (negativo, test) | Tasa de verdaderos negativos 0,735 (1.107 pares) |
| Slice native-native (test) | F1 0,803 (3.896 pares) |
| Slice .NET-native (test) | F1 0,729 (878 pares) |
| Slice .NET-.NET (test) | 42 pares (resultado no disponible en el extracto) |

Los clasificadores legacy (`family-classifier-95/` y `binary-classifier/`) figuran como "not verified".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200 MB en fp32 para el encoder SimCSE de 49,2M de parámetros; alrededor de 400 MB para el conjunto Siamese completo (encoder más agregador y cabeza).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4090 o incluso integradas.
- Cabe en consumer GPU: sí, en cualquier GPU moderna y también en CPU para lotes pequeños.
- Opciones de despliegue: la librería `transformers` con `AutoTokenizer` y `AutoModel` (subcarpetas `simcse`, `mlm`, `siamese-v1/encoder`); el código del agregador Set Transformer y la cabeza de par no se incluye en el repositorio, por lo que las variantes Siamese completas requieren el código del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cycloevan/ransom-similarity | 49,2M-49,8M (+21,5M Siamese) | 256 tokens/funcion, 256 funciones/PE | Embeddings de ensamblador, similitud de ransomware | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66M | 512 tokens | NLP general | Apache 2.0 | Hugging Face |
| GraphCodeBERT / CodeBERT | 125M | 512 tokens | Similitud de codigo fuente | MIT / Apache 2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de modelos comparables específicos de similitud de ensamblador de ransomware en la información proporcionada.

## Limitaciones y advertencias

- Los modelos Siamese colapsaron a nivel de PE: Siamese v1 etiqueta todas las muestras de test como recuperables (F1 0,684 frente a 0,685 de la línea base todo-positivo). No deben usarse como detector.
- Siamese v2 no tiene ejecución en test y su F1 de validación a nivel de par (0,668) es inferior al de v1.
- La tasa de falsos positivos a nivel de par es alta (FPR 0,352) y la tasa de verdaderos negativos en pares rec-norec es solo 0,571.
- El código del agregador Set Transformer y de la cabeza de par no está incluido en el repositorio; solo se publican los pesos (`heads.safetensors`) y las formas en `model_config.json`.
- Las muestras de malware no se distribuyen (son malware activo) y los hashes MD5 se anonimizan, lo que impide reproducir la evaluación sobre los datos originales.
- La perplejidad baja del MLM (1,07) no implica separación de clases: el ensamblador normalizado es muy regular.
- Los clasificadores legacy no están verificados.
- No se proporcionan datos sobre sesgos, alucinación ni rendimiento multilingüe; el modelo no procesa lenguaje natural.
- El proyecto está marcado por el autor como artefactos de investigación, no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cycloevan/ransom-similarity
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
