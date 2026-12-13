# medalion-tech/pl-med-icd9-router

## Resumen

pl-med-icd9-router es un modelo especializado en el mapeo de descripciones de procedimientos médicos, pruebas diagnósticas y análisis de laboratorio al diccionario ICD-9 PL (versión 5.91 del NFZ, con 7.993 códigos terminales). Lo desarrolla medalion-tech y está orientado al mercado sanitario polaco, donde la codificación correcta de procedimientos es necesaria para la facturación con el pagador público NFZ (sistemas JGP y AOS).

Técnicamente no es un único transformer, sino un sistema híbrido: un bi-encoder afinado a partir de OPI-PIB/pl-ModernBERT-large (474 millones de parámetros) que genera representaciones de la consulta y del código, un componente de coincidencia de n-gramas de caracteres y un cross-encoder basado en jhu-clsp/mmBERT-base (307 millones de parámetros) que rerankea candidatos. Sobre esa base se añade una capa de reglas cuantitativas y de decisión que asigna un estado explícito a cada entrada.

La relevancia del modelo reside en su enfoque de "router" con estados de decisión (matched, needs_review, category_only, multi_procedure, no_procedure) en lugar de un simple ranking de códigos, lo que permite integrarlo en flujos de codificación asistida donde la revisión humana es obligatoria. Se distribuye en formato ONNX W8A32 (int8) y funciona íntegramente en CPU sin dependencia de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: bi-encoder (ModernBERT) + cross-encoder reranker (mmBERT) + coincidencia de n-gramas + capa de reglas |
| Parámetros totales | 474 M (bi-encoder) + 307 M (cross-encoder) = 781 M aproximados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX W8A32 (int8) |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (W8A32) |
| Modelo base | OPI-PIB/pl-ModernBERT-large, jhu-clsp/mmBERT-base |
| Pipeline | sentence-similarity |
| Tamaño del repositorio | 0,8 GB |
| Diccionario objetivo | ICD-9 PL v5.91 (NFZ), 7.993 códigos terminales |

## Arquitectura y entrenamiento

El sistema combina tres etapas. En primer lugar, un bi-encoder derivado de OPI-PIB/pl-ModernBERT-large genera embeddings tanto de la descripción de entrada como de los códigos del diccionario ICD-9 PL, permitiendo una recuperación eficiente de candidatos. En segundo lugar, un componente de coincidencia de n-gramas de caracteres captura solapamientos léxicos que los embeddings pueden pasar por alto. Finalmente, un cross-encoder basado en jhu-clsp/mmBERT-base reevalúa la lista de candidatos con atención conjunta entre consulta y código. Sobre estas puntuaciones actúa una capa de reglas cuantitativas y de decisión que determina el estado final y el margen de confianza.

Los detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO o el número de tokens no están disponibles en la información proporcionada. La model card sí menciona que los umbrales de decisión se calibraron sobre códigos no utilizados en dicho proceso, y que la evaluación se realizó sobre un conjunto de test congelado de 959 entradas generadas por el modelo independiente Muse-Glimmer-30B. El paquete no redistribuye el diccionario ICD-9 PL: lo descarga de la web del NFZ en el primer uso, verifica su SHA-256 y construye un índice local en caché.

## Capacidades

- Asignación de códigos ICD-9 PL a descripciones de procedimientos quirúrgicos, pruebas de imagen, diagnósticos y análisis de laboratorio en polaco.
- Clasificación con estado de decisión explícito: matched, needs_review, category_only, multi_procedure y no_procedure.
- Detección de entradas que describen varias prestaciones a la vez, con segmentación del texto y candidatos independientes por componente.
- Identificación de categoría padre y atributos faltantes cuando la descripción no contiene el parámetro que determina el subcódigo (por ejemplo, duración de la anestesia o número de stents).
- Filtrado de entradas administrativas o de procedimientos cancelados antes de asignar código.
- Procesamiento por lotes de listas de entradas.
- Ejecución local en CPU sin PyTorch, mediante ONNX Runtime.
- Funcionamiento offline con copia local del fichero XLSX oficial del diccionario.
- Interfaz de línea de comandos y API de Python.
- No dispone de capacidades de generación de texto libre, visión, audio ni tool calling genérico; su alcance es la clasificación y el enrutado de códigos.

## Casos de uso

- Facturación de procedimientos ante el NFZ: el modelo traduce descripciones internas de prestaciones realizadas a códigos ICD-9 PL válidos para los sistemas JGP y AOS, con estados que permiten separar lo que puede validarse automáticamente de lo que requiere revisión.
- Codificación asistida en HIS/EDM: integrado en el sistema de historia clínica electrónica, sugiere códigos al coder o al facultativo y marca needs_review cuando hay variantes hermanas próximas, de modo que la decisión final recae en el profesional.
- Mapeo de catálogos y tarifas hospitalarias: convierte listas de precios internas de clínicas y hospitales al diccionario estándar, aprovechando el modo por lotes y el procesamiento en CPU para ejecutarse en servidores sin GPU.
- Control de calidad de datos de facturación: detecta entradas administrativas (duplicados de documentación, soportes CD) y procedimientos cancelados que no deben recibir código, reduciendo rechazos en la liquidación.
- Descomposición de prestaciones combinadas: cuando una línea de factura agrupa varias intervenciones ("gastroskopia z biopsją oraz kolonoskopia"), el estado multi_procedure separa los componentes con sus coordenadas en el texto para codificarlos individualmente.
- Normalización de pedidos de laboratorio: mapea solicitudes como "TSH" o "USG jamy brzusznej" al código de procedimiento correspondiente, útil en sistemas de peticiones analíticas y de imagen.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en CPU y en formato ONNX, puede instalarse en infraestructura hospitalaria sin enviar datos clínicos a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Conjunto de evaluación | Métrica | pl-med-icd9-router | TF-IDF de caracteres | BM25 |
|---|---|---|---|---|
| Test congelado (959 entradas, Muse-Glimmer-30B) | Acc@1 (entradas inequívocas) | 95,8 % | 67,3 % | 48,9 % |
| Test congelado (959 entradas, Muse-Glimmer-30B) | Recall@5 (entradas inequívocas) | 99,4 % | 87,9 % | 67,7 % |
| Test congelado, subconjunto matched (499 entradas) | Tasa de códigos erróneos | 1,0 % (5/499) | No disponible | No disponible |
| Test congelado, entradas canceladas/administrativas (99) | Retención correcta (no asignar procedimiento) | 98,0 % (97/99) | No disponible | No disponible |
| Tarifas y listas reales de 6 hospitales polacos (1.234 entradas) | Acc@1 | 80,6 % | No disponible | No disponible |
| Tarifas y listas reales de 6 hospitales polacos (1.234 entradas) | Recall@5 | 91,3 % | No disponible | No disponible |

Latencia en CPU con 4 hilos: mediana de 482 ms por entrada individual y 391 ms en modo por lotes.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con ONNX Runtime en formato int8; no requiere GPU.
- VRAM estimada: no aplica para el modo previsto; el repositorio ocupa 0,8 GB y los pesos se ejecutan en memoria del sistema.
- GPU recomendadas: no especificadas; al no depender de PyTorch ni de CUDA, no se documenta un perfil de GPU.
- GPU de consumo: irrelevante para el despliegue previsto, ya que el objetivo es ejecución en CPU.
- Opciones de despliegue: paquete Python pl_med_icd9_router (rueda instalable desde el repositorio), CLI mediante python -m pl_med_icd9_router y ejecución offline con fichero XLSX local del diccionario. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 482 ms por entrada en CPU con 4 hilos; 391 ms por entrada en modo por lotes. La construcción inicial del índice del diccionario tarda varios minutos en CPU y se almacena en caché (~/.cache/pl-med-icd9-router).

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pl-med-icd9-router | Bi-encoder + cross-encoder + reglas para ICD-9 PL | ~781 M (474 M + 307 M) | No disponible | Acc@1 95,8 % en test sintético; 80,6 % en tarifas reales | CC BY-NC 4.0 | Hugging Face (ONNX) |
| TF-IDF de caracteres (línea base) | Coincidencia léxica | No aplica | No aplica | Acc@1 67,3 %; Recall@5 87,9 % | No aplica | Implementación propia |
| BM25 (línea base) | Recuperación léxica | No aplica | No aplica | Acc@1 48,9 %; Recall@5 67,7 % | No aplica | Implementación propia |
| OPI-PIB/pl-ModernBERT-large (modelo base) | Encoder de propósito general en polaco | 474 M | No disponible | No evaluado en esta tarea | No disponible en la información | Hugging Face |
| jhu-clsp/mmBERT-base (modelo base) | Encoder multilingüe | 307 M | No disponible | No evaluado en esta tarea | No disponible en la información | Hugging Face |

No se dispone de datos sobre otros sistemas comerciales o académicos de codificación ICD-9 PL comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en un hospital, aseguradora o proveedor de software con ánimo de lucro requiere una licencia adicional del autor.
- Solo procesa polaco; no admite descripciones en otros idiomas.
- Está diseñado para entradas individuales de pedidos, tarifas o listas de actividades, no para historias clínicas completas sin extracción previa de procedimientos.
- No sustituye las reglas oficiales de validación y liquidación del NFZ.
- No es un producto sanitario; los códigos propuestos requieren validación por un médico o coder, especialmente cuando needs_review es verdadero.
- Riesgo de alucinación o asignación incorrecta en descripciones ambiguas o fuera del dominio del diccionario; la tasa de error observada en el subconjunto matched fue del 1,0 %, por lo que se recomienda control por muestreo incluso en ese estado.
- El rendimiento cae en datos reales frente al test sintético (80,6 % frente a 95,8 % de Acc@1), lo que indica sensibilidad a la variabilidad de redacción de las tarifas hospitalarias.
- La calibración de umbrales se realizó sobre códigos concretos; el comportamiento en códigos poco frecuentes o nuevos puede degradarse.
- Requiere descargar el diccionario ICD-9 PL desde la web del NFZ en el primer uso, salvo que se proporcione una copia local; en entornos sin red es necesario preparar el XLSX de antemano.
- No se publican detalles sobre sesgos, composición del dataset de entrenamiento ni evaluación por subgrupos de códigos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-med-icd9-router
- Modelo base bi-encoder: https://huggingface.co/OPI-PIB/pl-ModernBERT-large
- Modelo base cross-encoder: https://huggingface.co/jhu-clsp/mmBERT-base
- Rueda de instalación: https://huggingface.co/medalion-tech/pl-med-icd9-router/resolve/main/dist/pl_med_icd9_router-1.1.0-py3-none-any.whl
