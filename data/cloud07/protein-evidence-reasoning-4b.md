# Cloud07/Protein-Evidence-Reasoning-4B

## Resumen

Protein-Evidence-Reasoning-4B es un modelo multimodal de investigación publicado por Cloud07 que combina un codificador de proteínas congelado ESM-2 de 150M parámetros (facebook/esm2_t30_150M_UR50D) con un LLM de razonamiento Qwen3-4B, unidos mediante un proyector cross-modal MLP de dos capas (mlp2x_gelu). El checkpoint publicado son los pesos completos fusionados del modelo de tres etapas, de modo que no requiere adaptadores externos ni el modelo base original en tiempo de inferencia.

El modelo aborda el problema de la comprensión funcional de proteínas con trazabilidad: en lugar de emitir una etiqueta opaca, genera una traza de razonamiento (etiquetas think) que identifica dominios funcionales InterPro y rangos de residuos concretos antes de responder a preguntas de nivel proteico como clasificación enzimática, localización subcelular o actividad catalítica. Es relevante porque traslada el paradigma de razonamiento verificable de los benchmarks de matemáticas y código al dominio de la bioinformática estructural y funcional.

El entrenamiento se realizó sobre un conjunto controlado de 100.000 proteínas de Swiss-Prot/InterPro con separación estricta de identidad de secuencia (≤30%), corte temporal (UniProt 2024_01) y separación taxonómica, lo que busca medir generalización real en lugar de memorización. La licencia es MIT, aunque los pesos base de Qwen3-4B y ESM-2 conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida multimodal: codificador ESM-2 150M congelado + proyector MLP de 2 capas (mlp2x_gelu) + LLM decoder Qwen3-4B |
| Parametros totales | ~4.2B (según model card; recuento de parámetros del Hub sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (pesos base Qwen3-4B y ESM-2 sujetos a sus licencias upstream) |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 8.4 GB |

## Arquitectura y entrenamiento

La arquitectura acopla dos componentes preentrenados: un codificador de secuencias proteicas ESM-2 (30 capas, 150M parámetros) que permanece congelado, y un LLM Qwen3-4B que actúa como decodificador y motor de razonamiento. La conexión se realiza mediante un proyector MLP de dos capas con activación GELU que mapea las representaciones del codificador al espacio de embeddings del LLM. El entrenamiento se organizó en tres etapas: (1) alineamiento a nivel de fragmento entre secuencias y descripciones funcionales de entradas InterPro; (2) entrenamiento de adaptadores LoRA y del proyector sobre cadenas de razonamiento que vinculan evidencia funcional localizada con respuestas a nivel de proteína; y (3) optimización de razonamiento anclado a evidencia (ERO) mediante aprendizaje por refuerzo con GRPO/DAPO sobre tareas verificables de identificación y localización de evidencia.

El conjunto de datos de entrenamiento es un pool controlado de 100.000 proteínas de Swiss-Prot/InterPro con separación de identidad de secuencia ≤30%, corte temporal en UniProt 2024_01 y separación taxonómica. Los adaptadores LoRA y el proyector entrenado se han fusionado en el checkpoint publicado, por lo que la inferencia es autocontenida. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni detalles de la fase de RLHF/DPO más allá del uso de GRPO/DAPO.

## Capacidades

- Comprensión de proteínas a partir de secuencia de aminoácidos: clasificación funcional, Gene Ontology, clasificación EC, localización subcelular y actividad catalítica.
- Razonamiento con evidencia verificable: genera trazas de razonamiento (etiquetas think) que identifican dominios/entradas InterPro predichos y rangos de residuos concretos antes de la respuesta final.
- Interpretabilidad de la predicción: la traza permite inspeccionar qué fragmentos de la secuencia sustentan la conclusión.
- Procesamiento multimodal secuencia + texto: acepta mensajes en lenguaje natural con la secuencia embebida mediante el marcador `<sequence>`.
- Respuestas a preguntas abiertas sobre función proteica (por ejemplo, "¿es una enzima y cuál es su función?").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: razonamiento multi-paso interno (traza think), pero no se documentan capacidades de agente.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: razonamiento anclado a evidencia localizada a nivel de residuo; modo de razonamiento explícito.

## Casos de uso

- Anotación funcional asistida de proteínas: dado un proteoma o conjunto de secuencias sin anotar, el modelo genera hipótesis de función con dominios InterPro y rangos de residuos citados, útiles para priorizar la revisión manual en bases de datos.
- Clasificación enzimática (EC) exploratoria: el modelo responde si una proteína es enzima y qué función desempeña, con traza de evidencia que permite auditar la asignación antes de incorporarla a un pipeline de anotación.
- Predicción de localización subcelular en investigación: para cribados de secuencias candidatas, el modelo produce una hipótesis de localización acompañada de la evidencia secuencial que la sustenta, facilitando el diseño de experimentos de validación.
- Análisis de variantes y fragmentos: al razonar sobre fragmentos y rangos de residuos, puede emplearse para explorar qué regiones de una secuencia sostienen una función concreta, apoyando estudios de dominio y mutagénesis dirigida.
- Generación de hipótesis en descubrimiento de fármacos: identificación de familias funcionales y actividades catalíticas en dianas candidatas, con trazabilidad de la evidencia para descartar predicciones no fundamentadas.
- Investigación en razonamiento multimodal científico: como checkpoint de referencia para estudiar si el razonamiento anclado a evidencia (estilo ERO/GRPO) mejora la generalización en dominios científicos frente a la clasificación directa.
- Evaluación de generalización: el diseño con separación de identidad ≤30%, corte temporal y separación taxonómica lo hace adecuado como banco de pruebas para medir generalización zero-shot en comprensión de proteínas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados suman 8.4 GB en bfloat16; se requiere además memoria para el codificador ESM-2 y el proyector. Una estimación conservadora sitúa la inferencia en bf16 en torno a 9-10 GB de VRAM, más el espacio para KV cache según longitud de secuencia y tokens generados (hasta 1536 tokens nuevos en los ejemplos de la model card). No se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU con ≥16 GB (por ejemplo, RTX 4090, A100 40GB, H100) sería suficiente en bf16; no confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más en bf16, o en 8-12 GB con cuantización, aunque no se publican pesos cuantizados ni se confirma compatibilidad.
- Opciones de despliegue: la model card documenta inferencia mediante el paquete propio `plm` (repositorio GitHub), con carga vía `load_chat_model` y generación con `generate_reply`, además de un modo batch por línea de comandos. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen3-4B (LLM base, licencia propia de Qwen) y ESM-2 150M (codificador proteico de Meta, licencia propia). No se identifican en la información disponible alternativas directamente comparables de razonamiento multimodal proteína-texto con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Predicciones con fines de investigación: no deben usarse para decisiones clínicas o diagnósticas sin validación experimental.
- Riesgo de alucinación: al ser un LLM generativo, puede producir dominios InterPro, rangos de residuos o funciones plausibles pero incorrectas; la traza de razonamiento debe auditarse, no tomarse como prueba.
- Sesgos derivados del corpus Swiss-Prot/InterPro: sobrerrepresentación de proteínas bien estudiadas y de ciertos taxones; menor fiabilidad en linajes poco anotados.
- Limitaciones de contexto: la longitud máxima de secuencia y de contexto no se documenta; secuencias muy largas pueden truncarse o degradar el rendimiento.
- Licencia MIT para el checkpoint, pero los pesos base de Qwen3-4B y ESM-2 mantienen sus licencias upstream, que deben verificarse para uso comercial.
- El recuento de parámetros del Hub está sin verificar; el tamaño real de pesos debe confirmarse antes de dimensionar infraestructura.
- Sin datos publicados de benchmarks, descargas ni validación externa (0 descargas, 0 likes en el momento de la consulta): madurez y reproducibilidad no contrastadas por la comunidad.
- Requiere el paquete propio `plm` para la inferencia; no hay integración documentada con stacks estándar de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cloud07/Protein-Evidence-Reasoning-4B
- Repositorio GitHub: https://github.com/TCY07/Protein-Evidence-Reasoning
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-4B
- Codificador proteico base: https://huggingface.co/facebook/esm2_t30_150M_UR50D
