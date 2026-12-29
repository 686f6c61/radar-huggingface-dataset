# ccrw-feit-ifnul/uk-pos-crf

## Resumen

uk-pos-crf es un etiquetador morfológico (POS tagging) para ucraniano basado en campos aleatorios condicionales (CRF) de cadena lineal, no en una red neuronal profunda. Lo publica el usuario ccrw-feit-ifnul en Hugging Face, aunque la model card enlaza a los repositorios de markiianshpak y a un proyecto de GitHub (svinoshpatel/postag) como origen del predictor y de los artefactos. El modelo resuelve la asignación de una etiqueta gramatical a cada token de una oración en ucraniano, una tarea clásica de token-classification.

La relevancia de esta ficha es acotada: se trata de un modelo pequeño, con 0 descargas y 1 like en el momento de la consulta, empaquetado en formato joblib (no safetensors ni GGUF) y con una licencia no declarada. Se ofrece en dos variantes entrenadas por separado: UPOS-17, con las 17 etiquetas de Universal Dependencies, y FUNC-14, que fusiona adposiciones, conjunciones y partículas en una etiqueta FUNC. Es un recurso útil para pipelines lingüísticos ligeros en ucraniano, pero no compite con los grandes modelos multilingües en cobertura ni en ecosistema de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF de cadena lineal (sklearn-crfsuite), no neuronal |
| Parametros totales | no disponible (modelo de features discretas, no se reporta recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; las features usan el token actual y hasta dos tokens a cada lado dentro de la oración |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantización) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | joblib (pickle); metadatos en metadata.json |

## Arquitectura y entrenamiento

El modelo es un CRF de cadena lineal implementado con sklearn-crfsuite. La decisión de etiqueta para cada token se condiciona a features extraídas del propio token y de hasta dos tokens a izquierda y derecha dentro de la misma oración, lo que introduce un contexto local de ventana fija. No hay embeddings, atención ni capas transformer: el modelo aprende pesos sobre features discretas y modela la transición entre etiquetas consecutivas mediante la estructura de cadena del CRF.

Se publican dos variantes entrenadas de forma independiente. UPOS-17 cubre las 17 etiquetas de Universal Dependencies; FUNC-14 fusiona cuatro etiquetas (ADP, CCONJ, SCONJ y PART) en una sola etiqueta FUNC y mantiene separadas las otras trece, incluidas PRON, DET y AUX. La model card advierte de que, al haberse entrenado por separado, ambas variantes pueden discrepar también en esas trece etiquetas. No se documentan en la información disponible el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo ajuste con datos anotados de UD ucraniano.

## Capacidades

- Etiquetado morfológico (POS tagging) token a token en ucraniano.
- Dos esquemas de etiquetas: UPOS-17 (17 etiquetas Universal Dependencies) y FUNC-14 (13 etiquetas separadas más FUNC).
- Segmentación de oraciones y tokenización incluidas en el predictor de referencia (scripts/predict.py).
- Salida en JSONL con correspondencia posicional entre original_forms y predicted_labels.
- Registro de diagnósticos (diagnostics.json) para entradas descartadas por límites de longitud.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al ucraniano.

## Casos de uso

- Preprocesamiento lingüístico para análisis morfológico: el modelo asigna etiquetas POS a corpus ucranianos antes de tareas posteriores como lematización, extracción de términos o análisis sintáctico, con un coste computacional mínimo al ser un CRF.
- Etiquetado de corpus de investigación: útil para anotar automáticamente textos en ucraniano en proyectos de lingüística computacional donde se necesita una línea base rápida y reproducible con esquema UD.
- Filtrado y extracción de información: identificar sustantivos, verbos y adposiciones en documentos para construir índices o reglas de extracción sin depender de modelos neuronales pesados.
- Normalización de pipelines de PLN en entornos con recursos limitados: al ser un modelo joblib de tamaño reducido, puede ejecutarse en CPU en servidores modestos o incluso en entornos embebidos.
- Evaluación comparativa de etiquetadores: las dos variantes (UPOS-17 y FUNC-14) permiten medir el impacto de fusionar categorías funcionales en tareas posteriores de análisis.
- Docencia y prototipado: ejemplo didáctico de CRF con features de ventana para enseñar etiquetado secuencial sin infraestructura de GPU.
- Verificación de calidad de anotaciones: detectar discrepancias entre etiquetas humanas y predicciones del modelo en corpus anotados manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un CRF en joblib y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: sí, en CPU convencional, dado el tamaño reducido del repositorio (0.0 GB reportados).
- Opciones de despliegue: el predictor de referencia (scripts/predict.py del repositorio svinoshpatel/postag) con Python 3.14.6 y dependencias fijadas mediante uv; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un CRF con features locales, la inferencia es rápida en CPU, pero no se reportan cifras.
- Advertencia de seguridad: los bundles joblib usan pickle, por lo que solo deben cargarse de fuentes confiables.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| uk-pos-crf (UPOS-17 / FUNC-14) | CRF lineal (sklearn-crfsuite) | no disponible | ventana de ±2 tokens | ucraniano | no disponible | Hugging Face (joblib) |
| Stanza (POS ucraniano) | Red neuronal (BiLSTM/transformer) | no disponible en esta ficha | oración completa | multilingüe, incluye ucraniano | Apache 2.0 (según proyecto Stanza) | pip, modelos descargables |
| spaCy (modelos ucranianos) | CNN/transformer | no disponible en esta ficha | oración completa | ucraniano entre otros | MIT (código); licencias de modelos variables | pip, modelos descargables |
| UDPipe | Red neuronal (transformer/RNN) | no disponible en esta ficha | oración completa | multilingüe UD | MPL 2.0 / variable según modelo | binarios y modelos UD |

La comparativa se ofrece a nivel cualitativo: los tres alternativas son modelos neuronales con cobertura multilingüe y ecosistema de despliegue más amplio, mientras que uk-pos-crf es un CRF ligero y específico de ucraniano. No se dispone de cifras de rendimiento comparadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; debe consultarse con el autor antes de integrarlo en producción.
- Formato joblib/pickle: implica riesgo de ejecución de código arbitrario al cargar bundles no confiables.
- Contexto limitado: las features solo miran hasta dos tokens a cada lado, por lo que dependencias de largo alcance no se capturan.
- Dos variantes entrenadas por separado: UPOS-17 y FUNC-14 pueden discrepar en las trece etiquetas que comparten, lo que complica comparaciones directas.
- Cobertura monolingüe: solo ucraniano; no hay soporte para otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 en la información disponible.
- Repositorio con 0 descargas y 1 like: ecosistema mínimo, sin garantías de mantenimiento.
- Entradas largas: el predictor descarta entradas que superan límites de longitud y lo registra en diagnostics.json; conviene revisar ese archivo en producción.
- Sin soporte de generación, tool calling ni agentes: no es apto para tareas conversacionales ni de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ccrw-feit-ifnul/uk-pos-crf
- Variante UPOS-17 (tag upos-17): https://huggingface.co/markiianshpak/uk-pos-crf/tree/upos-17
- Variante FUNC-14 (tag func-14): https://huggingface.co/markiianshpak/uk-pos-crf/tree/func-14
- Predictor de referencia en GitHub: https://github.com/svinoshpatel/postag/tree/f5db2490bd4ec74fe382aac94d70f348f3cc2e6a
- Herramienta uv: https://docs.astral.sh/uv/
