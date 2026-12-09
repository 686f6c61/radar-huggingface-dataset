# alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026

## Resumen

El modelo `marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026` es un clasificador de tokens basado en MARBERTv2, afinado por el autor alighabusaleh (TTLab) para detectar y clasificar errores en traducciones automáticas del inglés a dialectos del árabe. Resuelve un problema concreto de control de calidad en traducción automática: identificar a nivel de carácter los segmentos erróneos de la salida árabe y asignarles una categoría de error de estilo MQM/LQM, sin necesidad de disponer de la referencia humana ni de la fuente inglesa en el momento de la inferencia.

El modelo se presentó como envío oficial al Subtask 3 de la competición AlexandriaX-2026, donde obtuvo la tercera posición con una puntuación global de 40,91 en el conjunto de test oficial. Cubre cinco direcciones dialectales: egipcio (`ENG_EGY`), mauritano (`ENG_MAU`), marroquí (`ENG_MOR`), palestino (`ENG_PAL`) y emiratí (`ENG_UAE`).

Técnicamente es un modelo BERT de 162,25 millones de parámetros con una cabeza lineal de clasificación de tokens, entrenado con focal loss sobre 1.125 frases y con umbrales de decisión ajustados por dirección dialectal. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU para la estimación de calidad de traducción (QE) en una familia lingüística, el árabe dialectal, con escasa cobertura de recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MARBERTv2) con cabeza lineal de clasificación de tokens |
| Parámetros totales | 162.254.597 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 subtokens (las salidas más largas se truncan) |
| Tipos de cuantización | No disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Árabe (incluye dialectos egipcio, mauritano, marroquí, palestino y emiratí) e inglés (solo como etiqueta de dirección; la fuente inglesa no es entrada del modelo) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `UBC-NLP/MARBERTv2`, un encoder BERT preentrenado sobre árabe y dialectos, y se afina de extremo a extremo con una cabeza lineal de clasificación de tokens y dropout de 0,1. La entrada es únicamente el texto árabe generado por el sistema de traducción automática; la fuente inglesa no se utiliza. La cabeza predice cinco etiquetas: `O`, `morphosyntax`, `semantics`, `sociolinguistics` y `other`. Esta última agrupa las tres categorías más raras (ortografía, pragmática y grafética) y se remapea a `orthography_writing_conventions` en la decodificación.

El entrenamiento empleó el conjunto completo de entrenamiento de AlexandriaX Subtask 3 (1.125 frases), con focal loss (γ = 2, peso α = 0,3 para la clase `O`), optimizador AdamW con tasa de aprendizaje 2e-5, tamaño de lote 16, 12 épocas, recorte de gradiente 1,0 y semilla 42. Los umbrales de decisión por dirección se ajustaron sobre predicciones out-of-fold de validación cruzada de 5 particiones, explorando la rejilla de 0,20 a 0,70 en pasos de 0,025. La innovación principal no está en la arquitectura sino en el esquema de decodificación: un token se marca como error cuando `1 - P(O)` supera un umbral específico por dialecto (τ_d), los tokens contiguos de la misma categoría se fusionan, se mapean a offsets de carácter mediante el offset mapping del tokenizador y se descartan los spans de menos de 2 caracteres.

## Capacidades

- Detección de spans de error a nivel de carácter en traducciones automáticas al árabe dialectal.
- Clasificación de cada span en categorías de error de estilo MQM/LQM (`morphosyntax`, `semantics`, `sociolinguistics`, `orthography_writing_conventions`).
- Umbrales de decisión calibrados por dirección dialectal (0,225 para egipcio, 0,4 para mauritano, 0,4 para marroquí, 0,25 para palestino, 0,3 para emiratí).
- Procesamiento por lotes de ficheros JSONL con formato de salida compatible con Codabench (`LQM_prediction_tagged_errors`).
- Fallback a umbral 0,4 para direcciones dialectales no vistas durante el entrenamiento.
- No soporta tool calling, agentes, visión ni audio; es un clasificador de tokens puro.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Control de calidad en pipelines de traducción automática: el modelo se inserta como etapa de postproceso sobre la salida del sistema de MT para marcar automáticamente fragmentos sospechosos antes de la revisión humana, reduciendo el coste de la revisión completa.
- Priorización de revisión humana: al generar spans con categoría y offsets de carácter, un revisor puede centrarse primero en los errores semánticos y sociolingüísticos, que suelen ser los más graves, en lugar de leer la frase completa.
- Evaluación automática de sistemas de MT para dialectos árabes: permite estimar la calidad de un sistema en producción sin referencias humanas, agregando los errores detectados por dirección dialectal.
- Monitorización de deriva en producción: al ejecutarse sobre lotes JSONL, puede integrarse en un job programado que compare la tasa de errores detectados entre versiones del sistema de traducción y alerte de regresiones.
- Investigación en dialectología computacional: los spans etiquetados como `sociolinguistics` ofrecen señales sobre usos dialectales inadecuados o inconsistentes en la salida, útiles para estudiar la cobertura dialectal de los modelos de MT.
- Anotación asistida de corpus de errores: el modelo puede preanotar datos de entrenamiento para futuros sistemas de estimación de calidad, que después se corrigen manualmente, acelerando la creación de recursos en árabe dialectal.
- Despliegue en entornos con recursos limitados: con 162 millones de parámetros y pesos safetensors de 0,6 GB, cabe en CPU y en GPU de consumo, lo que permite ejecutarlo en servidores modestos o incluso en local para pruebas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| Detección y clasificación de spans de error de MT | AlexandriaX-2026 Subtask 3 (test oficial) | Overall (span F1 + category F1) / 2 | 40,91 |

La métrica oficial de Codabench emplea medias macro sobre direcciones. El autor indica que su proxy de validación (F1 de solapamiento de caracteres más F1 micro de categoría) no es directamente comparable con la métrica oficial. No se han publicado en la información disponible resultados desglosados por dirección ni comparaciones numéricas con otros sistemas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos, más activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,33 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU de datacenter (A100, H100) no necesarias; el modelo está sobredimensionado para ellas en términos de coste.
- Despliegue mediante `transformers` (`AutoModelForTokenClassification`), con el script `inference.py` incluido en el repositorio para la decodificación de spans.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan latencia ni throughput concretos; por el tamaño y la longitud máxima de 192 subtokens, se espera un procesamiento de milisegundos por frase en GPU y decenas de milisegundos en CPU, aunque estos valores no están confirmados por el autor.
- Para el procesamiento por lotes se proporciona una interfaz de línea de comandos sobre ficheros JSONL.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de estimación de calidad de traducción para árabe dialectal, por lo que la comparación numérica no está disponible. A modo de contexto estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Este modelo (MARBERTv2 fine-tuned) | 162,25 M | 192 subtokens | Detección de spans de error de MT | CC-BY-4.0 |
| MARBERTv2 (base) | No disponible en la información | No disponible en la información | Representaciones de árabe y dialectos | No disponible en la información |
| Variante sin colapso de categorías del mismo autor | No disponible en la información | No disponible en la información | Igual, sin fusión de categorías raras | No disponible en la información |

## Limitaciones y advertencias

- El modelo solo predice las categorías `morphosyntax`, `semantics`, `sociolinguistics` y `orthography_writing_conventions`; `pragmatics` y `graphetics` nunca se predicen debido al colapso de categorías raras en `other` durante el entrenamiento.
- La longitud máxima de 192 subtokens implica que las salidas de traducción más largas se truncan y pierden cobertura de detección.
- El modelo no recibe la fuente inglesa, por lo que no puede detectar errores de fidelidad que requieran comparar con el original.
- Los umbrales están calibrados para cinco direcciones concretas; para direcciones no vistas se aplica un fallback genérico (τ = 0,4) que puede no ser óptimo.
- El conjunto de entrenamiento es pequeño (1.125 frases), lo que limita la generalización a dominios y registros distintos de los de AlexandriaX.
- Riesgo de alucinación de spans: al ser un clasificador de tokens, puede marcar como error fragmentos correctos o fusionar tokens contiguos de forma incorrecta; la puntuación global de 40,91 indica un margen amplio de mejora.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (`UBC-NLP/AlexandriaX_Subtask_3`) antes de un despliegue en producción.
- No se documentan análisis de sesgos por dialecto ni evaluación de robustez ante texto ruidoso o code-switching.
- El rendimiento declarado no está verificado de forma independiente; procede del model-index del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026
- Variante sin colapso de categorías: https://huggingface.co/alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026-nocollapse
- Repositorio de código: https://github.com/aliabusaleh/arabic-dialectal-mt-error-span-detection
- Dataset AlexandriaX Subtask 3: https://huggingface.co/datasets/UBC-NLP/AlexandriaX_Subtask_3
- Demo interactiva: https://huggingface.co/spaces/alighabusaleh/dialectal-arabic-demos
- Sitio de la competición AlexandriaX-2026: https://alexandriax.dlnlp.ai/
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
