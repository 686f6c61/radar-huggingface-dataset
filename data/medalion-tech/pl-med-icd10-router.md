# medalion-tech/pl-med-icd10-router

## Resumen

pl-med-icd10-router es un bi-encoder de recuperación (retrieval) especializado en codificación clínica en polaco, desarrollado por medalion-tech. Su función es mapear una frase diagnóstica libre (por ejemplo, "cukrzyca typu 2 z nefropatią") al código ICD-10-PL correspondiente dentro de un vocabulario de 10 428 códigos facturables. Se construye sobre el modelo base OPI-PIB/pl-ModernBERT-large, con 474,5 millones de parámetros, y se distribuye como sentence-transformers con exportación ONNX cuantizada W8A32 para CPU.

El modelo resuelve un problema concreto de los sistemas de información hospitalaria (HIS) y de facturación: la selección manual del código ICD-10 a partir de texto clínico. A diferencia de enfoques con reglas regex o rerankers separados, integra la búsqueda en un único bi-encoder con vectores Matryoshka (1024/512/256 dimensiones), lo que permite ajustar el coste de memoria y latencia sin reentrenar.

Es relevante ahora porque ofrece un pipeline CPU de bajo coste (43 ms por consulta en 4 hilos, 35 ms en 8 hilos) con métricas publicadas sobre un vocabulario completo y sobre categorías de tres caracteres no vistas en entrenamiento, lo que aporta una señal realista de generalización. La licencia, sin embargo, es cc-by-nc-4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) configurado como bi-encoder |
| Parámetros totales | 474 539 008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX W8A32 (exportación CPU); fp32 y bfloat16 en sentence-transformers; recorte Matryoshka a 512 y 256 dimensiones |
| Idiomas soportados | polaco (pl) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | OPI-PIB/pl-ModernBERT-large |
| Dimensión de embedding | 1024 (Matryoshka: 1024/512/256) |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | feature-extraction |
| Vocabulario de destino | 10 428 códigos ICD-10-PL facturables |

## Arquitectura y entrenamiento

El modelo parte de pl-ModernBERT-large, un encoder transformer de 474 millones de parámetros adaptado al polaco por OPI-PIB, y se afina como bi-encoder con similitud coseno y embeddings normalizados L2. La innovación principal es el entrenamiento Matryoshka, que permite truncar los vectores a 512 o 256 dimensiones con pérdida mínima de calidad, reduciendo memoria y coste de búsqueda en el índice.

El entrenamiento emplea frases diagnósticas sintéticas generadas por un modelo de lenguaje (Muse-Glimmer-30B) distinto del usado en evaluación, con ejemplos positivos y negativos difíciles. La evaluación se realiza sobre un conjunto de test independiente, también sintético y generado por otro modelo, con un protocolo de categorías de tres caracteres completamente excluidas del entrenamiento (ni como positivos ni como negativos), lo que mide la capacidad de generalización a códigos no vistos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

El router incluye un modo híbrido que combina la similitud de embeddings (peso 0,85) con TF-IDF de n-gramas de caracteres char_wb (peso 0,15), además de metadatos de sexo y edad para filtrar o advertir sobre restricciones de elegibilidad de códigos. También permite añadir códigos nuevos en caliente sin reentrenar.

## Capacidades

- Recuperación de códigos ICD-10-PL a partir de frases diagnósticas en polaco, con salida de lista de candidatos ordenada por similitud.
- Embeddings Matryoshka truncables a 1024, 512 o 256 dimensiones con normalización L2.
- Búsqueda densa pura y búsqueda híbrida (embeddings + TF-IDF de caracteres).
- Filtrado y advertencia por metadatos de sexo y edad (por ejemplo, códigos exclusivos de un sexo o de rangos de edad concretos).
- Inserción dinámica de nuevos códigos al índice sin reentrenamiento (`router.add`).
- Exportación ONNX W8A32 para inferencia en CPU con latencia de decenas de milisegundos.
- Codificación de una única frase diagnóstica, no de notas clínicas completas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Asistencia a la codificación en HIS**: el modelo recibe la frase diagnóstica introducida por el facultativo y devuelve los cinco códigos ICD-10-PL más probables para que el codificador confirme uno; con Recall@5 del 97,7% en el conjunto POZ/AOS, la carga de búsqueda manual se reduce de forma sustancial.
- **Autocompletado en formularios de facturación**: integrado en la interfaz de alta de episodios, sugiere códigos mientras se escribe el diagnóstico; la latencia de 35-43 ms en CPU permite respuestas interactivas sin GPU.
- **Primera etapa de un pipeline de retrieval**: actúa como recuperador previo a un reranker o a una verificación humana, filtrando de 10 428 códigos a un top-20 con Recall@20 del 99,5% en el conjunto principal.
- **Normalización de diagnósticos legados**: procesa en lote frases de sistemas antiguos y las mapea a códigos facturables actuales, usando el modo denso con vectores de 256 dimensiones para reducir el índice en memoria.
- **Validación de coherencia demográfica**: con los metadatos de sexo y edad, advierte cuando un código propuesto (por ejemplo, cáncer de próstata en paciente mujer) no es elegible, antes de la validación humana.
- **Mantenimiento de catálogos**: cuando se publica una nueva versión del diccionario ICD-10-PL, se añaden los códigos nuevos con `router.add` y se reconstruye el índice sin reentrenar el modelo.
- **Despliegue en entornos sin GPU**: el export ONNX W8A32 permite ejecutar el router en servidores CPU estándar, relevante en hospitales con infraestructura limitada.

## Benchmarks y rendimiento

Evaluación sobre export ONNX W8A32 (CPU), vocabulario completo de 10 428 códigos ICD-10-PL, con conjuntos de test sintéticos generados por un modelo distinto al de entrenamiento.

| Conjunto de test | Modo | n | Acc@1 | Recall@3 | Recall@5 | Recall@20 | MRR@20 |
|---|---|---:|---:|---:|---:|---:|---:|
| POZ / AOS | Denso puro 1024D | 395 | 88,6% [85,3-91,7] | 96,0% | 97,5% [96,0-99,0] | 99,5% | 0,927 |
| POZ / AOS | Híbrido 1024D | 395 | 88,6% [85,6-91,7] | 97,0% | 97,7% [96,2-99,0] | 99,5% | 0,930 |
| POZ / AOS | Matryoshka 256D | 395 | 88,6% | no disponible | 97,0% | no disponible | no disponible |
| Categorías no vistas | Denso puro 1024D | 602 | 70,8% [67,1-74,4] | 86,5% | 91,5% [89,2-93,7] | 97,5% | 0,795 |
| Categorías no vistas | Híbrido 1024D | 602 | 72,3% | no disponible | 91,9% | no disponible | no disponible |

Latencia por consulta en CPU (ONNX W8A32, 1024D): 43 ms con 4 hilos, 35 ms con 8 hilos. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM en GPU**: el modelo en fp32 ocupa aproximadamente 1,9 GB de pesos; en bfloat16, alrededor de 0,95 GB. Con índice de 10 428 vectores de 1024D en fp32 se añaden unos 43 MB.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para fp32 (RTX 3060, RTX 4060, T4); para bfloat16 basta con 2 GB. No requiere A100 ni H100.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- **CPU**: el export ONNX W8A32 está pensado para CPU; 43 ms por consulta en 4 hilos y 35 ms en 8 hilos.
- **Opciones de despliegue**: sentence-transformers (PyTorch), ONNX Runtime (backend incluido en `router.py`), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles de Hugging Face.
- **Throughput**: no disponible de forma agregada; la latencia por consulta indica capacidad de decenas de consultas por segundo por núcleo en CPU, dependiente del hardware.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de codificación ICD-10 en polaco en la documentación proporcionada. Como referencia de categoría, se puede comparar con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| pl-med-icd10-router | 474,5 M | no disponible | Retrieval ICD-10-PL | cc-by-nc-4.0 |
| OPI-PIB/pl-ModernBERT-large | 474,5 M (aprox.) | no disponible | Encoder general polaco | no disponible en la información |
| Otros bi-encoders médicos multilingües | no disponible | no disponible | Retrieval clínico general | variable |

La comparación con alternativas específicas de codificación ICD-10-PL no está disponible en la información consultada.

## Limitaciones y advertencias

- **Licencia no comercial**: cc-by-nc-4.0 impide el uso comercial directo; cualquier despliegue en producción de facturación requiere licencia adicional del autor.
- **Catálogo no incluido**: el repositorio no incluye el índice con descripciones de códigos ICD-10-PL; el usuario debe construirlo a partir de una copia legalmente obtenida del diccionario.
- **Una frase por consulta**: el modelo codifica frases diagnósticas aisladas, no notas clínicas completas; no detecta negaciones ("sin síntomas"), sospechas ni antecedentes ("en el historial").
- **Similitud no calibrada**: la puntuación coseno no es una probabilidad calibrada; no debe interpretarse como confianza clínica.
- **Idioma único**: solo polaco; no soporta consultas en otros idiomas.
- **Riesgo de alucinación en el ranking**: puede devolver códigos plausibles pero incorrectos, especialmente en categorías poco representadas o fuera de la distribución de entrenamiento (Acc@1 del 70,8% en categorías no vistas frente al 88,6% en el conjunto principal).
- **No es producto sanitario**: no está certificado como dispositivo médico y no debe usarse para facturación automática sin validación humana.
- **Evaluación sintética**: los conjuntos de test son sintéticos, generados por modelos de lenguaje; el rendimiento sobre texto clínico real no está documentado en la información disponible.
- **Repositorio reciente**: creado en diciembre de 2026, con 31 descargas y sin likes; no hay evidencia de uso en producción ni auditorías externas.
- **Sesgos**: no se documentan análisis de sesgo por subgrupos demográficos, especialidad o variante dialectal del polaco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-med-icd10-router
- Modelo base: https://huggingface.co/OPI-PIB/pl-ModernBERT-large
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
