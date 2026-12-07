# JuanSebastian6174/xlm-roberta-large-ner-prostata-32

## Resumen

xlm-roberta-large-ner-prostata-32 es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos clínicos sobre cancer de prostata, obtenido mediante ajuste fino del checkpoint multilingue FacebookAI/xlm-roberta-large. Lo desarrolla el usuario JuanSebastian6174 en el contexto de un taller final de procesamiento de lenguaje natural, y su objetivo es extraer entidades estructuradas (biomarcadores, diagnosticos de cancer, cirugias, dosis, edades, fechas, puntuaciones Gleason, medicamentos, estadificacion TNM y tratamientos) de informes y notas clinicas en espanol.

El modelo emplea la arquitectura XLM-RoBERTa en configuracion large, con 558.862.357 parametros y encoder transformer de 24 capas, y se distribuye unicamente como cabezal de clasificacion de tokens (token-classification) para inferencia con la libreria transformers. El repositorio ocupa 2,3 GB en formato safetensors y esta etiquetado como compatible con endpoints.

Su relevancia es acotada pero concreta: cubre un nicho de extraccion de informacion oncologica en castellano, con metricas de test declaradas por el autor (F1 de entidad 0,9672 con seqeval) sobre un esquema de 11 tipos de entidad y 21 etiquetas BIO. No obstante, es un artefacto de taller sin licencia declarada, sin datos de entrenamiento publicados y sin validacion externa, por lo que debe tratarse como prototipo y no como componente listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa large con cabezal de clasificacion de tokens (token classification) |
| Parametros totales | 558.862.357 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa soporta hasta 512 tokens de entrada, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Etiquetas | 21 etiquetas BIO: O, B/I-BIOMARCADOR, B/I-CANCER, B/I-CIRUGIA, B/I-DOSIS, B/I-EDAD, B/I-FECHA, B/I-GLEASON, B/I-MEDICAMENTO, B/I-TNM, B/I-TRATAMIENTO |
| Modelo base | FacebookAI/xlm-roberta-large |
| Pipeline | token-classification |
| Tamano del repositorio | 2,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un encoder transformer de 24 capas y 1024 dimensiones ocultas entrenado originalmente sobre corpus multilingues, al que se anade una cabeza lineal de clasificacion de tokens sobre las 21 etiquetas BIO del esquema clinico. No se trata de un modelo generativo ni dispone de mecanismos de atencion lineal, decodificacion especulativa ni modos de razonamiento: es un extractor discriminativo de entidades por token.

Los hiperparametros de ajuste fino declarados por el autor son lote de 32, tasa de aprendizaje 2e-05, 8 epocas maximas con parada temprana de paciencia 3, warmup del 10 % y weight decay de 0,01. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el origen de las anotaciones ni si se aplicaron tecnicas de aumento de datos o validacion cruzada. Tampoco se documenta el proceso de seleccion de checkpoint ni el reparto train/validation/test empleado para las metricas reportadas.

## Capacidades

- Reconocimiento de entidades nombradas en textos clinicos en espanol sobre 11 tipos: biomarcador, cancer, cirugia, dosis, edad, fecha, Gleason, medicamento, TNM y tratamiento.
- Extraccion de entidades anidadas o adyacentes mediante esquema BIO, adecuada para poblar campos estructurados a partir de texto libre.
- Procesamiento de documentos de hasta 512 tokens por pasada (limite arquitectonico de XLM-RoBERTa; no declarado en la model card).
- Inferencia por token-classification con la API estandar de transformers (pipeline("token-classification")).
- Compatibilidad declarada con endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Estructuracion de informes de anatomia patologica: extraer Gleason, TNM y biomarcadores de informes en texto libre para poblar una base de datos oncolegica y facilitar consultas agregadas.
- Extraccion de datos para registros de cancer de prostata: identificar diagnosticos, tratamientos y cirugias en notas clinicas historicas y normalizarlas a un esquema comun.
- Preprocesado de historias clinicas para investigacion: convertir texto narrativo en variables tabulares (edad, fecha, dosis, medicamento) que alimenten analisis estadisticos.
- Enrutado de documentos en un pipeline de gestion documental: detectar si una nota contiene entidades oncologicas relevantes antes de derivarla a un revisor humano o a un sistema de codificacion.
- Asistencia a codificacion clinica: sugerir codigos o categorias a partir de las entidades detectadas, con validacion humana posterior dada la ausencia de licencia y de validacion externa.
- Anonimizacion parcial y control de calidad: localizar fechas y edades en un corpus para aplicar reglas de desidentificacion o auditar la completitud de informes.
- Prototipado docente: servir como referencia en talleres de PLN clinico en espanol para comparar esquemas de etiquetado y estrategias de ajuste fino.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test, con metrica seqeval a nivel de entidad:

| Metrica (test, seqeval entidad) | Valor |
|---|---|
| Precision | 0,9633 |
| Recall | 0,9711 |
| F1 | 0,9672 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo de token-classification). Tampoco se detalla el tamano ni la composicion del conjunto de test, por lo que las cifras no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo de pesos (558,9 M de parametros), mas activaciones y memoria del tokenizador; en la practica, entre 3 y 4 GB con batch pequeno.
- En fp16/bf16: alrededor de 1,1 GB de pesos; en int8: aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 con batches moderados; A100, H100, L4 o RTX 4090 sobredimensionadas para este modelo, utiles solo para alto throughput.
- Cabe en GPU de consumo: si, en GTX 1660 6 GB, RTX 3060 12 GB, RTX 4060 8 GB y superiores; tambien en CPU para inferencia por documento con latencia aceptable.
- Opciones de despliegue: transformers con pipeline de token-classification, Text Generation Inference no aplica (no es generativo), ONNX Runtime o TorchScript para optimizacion, y endpoints de Hugging Face por la compatibilidad declarada. vLLM, llama.cpp y Ollama no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 24 capas, el coste por secuencia de 512 tokens es bajo en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-ner-prostata-32 | 558,9 M | no disponible (limite arquitectonico 512) | NER clinico en espanol, 11 tipos de entidad | no disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-large | 558,9 M | 512 tokens | Modelo base multilingue, sin cabeza NER | MIT | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-biomedicore-ner | no disponible en la informacion proporcionada | no disponible | NER biomedico en espanol | no disponible en la informacion proporcionada | Hugging Face |
| Recognai/bert-base-spanish-wwm-cased | 110 M | 512 tokens | Modelo base en espanol, sin cabeza NER | no disponible en la informacion proporcionada | Hugging Face |

La comparacion con alternativas especializadas en NER biomedico en espanol no puede completarse con datos verificados en la informacion disponible; las filas de modelos de terceros se incluyen solo como referencia de categoria y deben contrastarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se autoriza explicitamente el uso comercial ni la redistribucion; cualquier despliegue en produccion requiere contactar con el autor.
- Origen academico y sin validacion externa: las metricas (F1 0,9672) proceden del propio autor sobre un test no descrito; no hay evaluacion independiente ni detalle del reparto de datos.
- Dominio muy estrecho: entrenado exclusivamente para textos sobre cancer de prostata en espanol; el rendimiento fuera de ese dominio (otras especialidades, otros idiomas) es desconocido y probablemente degradado.
- Riesgo de alucinacion estructural: al ser un clasificador de tokens, no genera texto, pero puede asignar etiquetas erroneas en entidades ambiguas (dosis frente a fecha, Gleason frente a TNM) y producir falsos positivos en texto no clinico.
- Sesgos desconocidos: no se documenta la composicion del dataset (hospital, periodo, demografia), por lo que no puede evaluarse el sesgo por subpoblaciones ni por variantes dialectales del espanol.
- Limite de contexto: XLM-RoBERTa procesa como maximo 512 tokens por pasada; informes largos requieren troceado con riesgo de perder entidades en los cortes.
- Sin cuantizaciones publicadas: solo hay safetensors; para despliegue en entornos con poca memoria habria que generar versiones ONNX o int8 por cuenta propia.
- Sin garantia de mantenimiento: creado en diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia de soporte, issues resueltos ni actualizaciones.
- Uso clinico: no debe emplearse como unico criterio en decisiones medicas; cualquier aplicacion real requiere supervision de personal sanitario y validacion regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/xlm-roberta-large-ner-prostata-32
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa (Conneau et al., 2019): https://arxiv.org/abs/1911.02116
- Documentacion de token-classification en transformers: https://huggingface.co/docs/transformers/tasks/token_classification
- Libreria seqeval: https://github.com/chakki-works/seqeval
