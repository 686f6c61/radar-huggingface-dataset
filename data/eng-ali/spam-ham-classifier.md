# Eng-Ali/spam-ham-classifier

## Resumen
`Eng-Ali/spam-ham-classifier` es un clasificador binario de correos electrónicos en inglés que distingue entre spam y ham (correo legítimo). Lo desarrolla el usuario Eng-Ali y se publica en Hugging Face bajo licencia MIT. No es una red neuronal: es un pipeline clásico de scikit-learn que combina un vectorizador TF-IDF con un clasificador LinearSVC.

El modelo se entrenó sobre el dataset `Eng-Ali/spam-ham-emails`, con 9.989 correos tras eliminar duplicados y una partición estratificada 80/20. El autor reporta una precisión del 97,8 % en el conjunto de test (1.998 correos) y compara con un Multinomial Naive Bayes que alcanzó el 97,3 %.

Su relevancia es práctica: ocupa muy poco espacio (repo de 0.0 GB según Hugging Face), se carga con `joblib` y ofrece inferencia CPU muy rápida para tareas de filtrado de correo, con la salvedad de que solo cubre inglés y estilos de spam presentes en corpus antiguos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: TfidfVectorizer + LinearSVC |
| Parámetros totales | no disponible (modelo lineal, sin red neuronal) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificación a nivel de documento, sin ventana fija) |
| Tipos de cuantización | no aplica (artefacto `joblib` de scikit-learn) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | joblib (`spam_model.joblib`) |

## Arquitectura y entrenamiento
El modelo es un `Pipeline` de scikit-learn compuesto por un `TfidfVectorizer` seguido de un `LinearSVC`. El preprocesado incluye conversión a minúsculas, eliminación de stop words del inglés y filtrado de tokens de menos de tres letras. No hay etapas de RLHF, DPO ni ajuste por refuerzo: es un entrenamiento supervisado clásico sobre características TF-IDF.

El conjunto de datos es `Eng-Ali/spam-ham-emails`, con 9.989 correos tras eliminar duplicados. La partición es 80 % entrenamiento y 20 % test, estratificada, con `random_state=42`. El autor advierte de un problema en el dataset original: la columna `label` estaba invertida (correos claramente spam marcados como `ham`); el modelo se entrenó con las etiquetas corregidas y el repo del dataset incluye el fichero corregido `spam_and_ham_fixed.csv`. El notebook de exploración (`training_notebook.ipynb`) incluye EDA, limpieza y comparación con Naive Bayes.

## Capacidades
- Clasificación binaria de texto en inglés en dos clases: `spam` y `ham`.
- Inferencia sobre correos o fragmentos de correo completos mediante `predict`.
- Uso en CPU sin GPU y con tiempos de carga muy bajos (dependencia de `joblib` y `scikit-learn>=1.6`).
- Integrable en pipelines de Python existentes al ser un objeto de scikit-learn.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modos de "pensamiento".
- No ofrece probabilidades calibradas de forma nativa (LinearSVC expone decisiones, no probabilidades; el autor no documenta calibración).
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso
- Filtrado de spam en pasarelas de correo: el modelo puede clasificar cada mensaje entrante en spam/ham antes de entregarlo al usuario, con inferencia en CPU y baja latencia.
- Moderación de formularios de contacto: detectar mensajes automáticos o promocionales en inglés en formularios web y redirigirlos a una cola de revisión.
- Clasificación previa en pipelines de soporte: separar correos legítimos de spam antes de aplicar modelos generativos costosos, reduciendo el volumen a procesar.
- Limpieza de datasets de correo: etiquetar corpus históricos en inglés para construir o ampliar conjuntos de entrenamiento de filtros más avanzados.
- Prototipado rápido de filtros antispam: al ser un pipeline de scikit-learn, se puede integrar como línea base en un notebook o servicio mínimo con `joblib`.
- Automatización de bandejas compartidas: priorizar correos ham en buzones de atención al cliente y aislar spam para auditoría.
- Investigación y docencia: ejemplo reproducible de pipeline TF-IDF + LinearSVC con dataset público y notebook de exploración incluido.

## Benchmarks y rendimiento
Resultados reportados por el autor en la model card:

| Modelo | Precisión en test |
|---|---|
| Pipeline TF-IDF + LinearSVC (`Eng-Ali/spam-ham-classifier`) | 97,8 % (1.998 correos de test) |
| Multinomial Naive Bayes (comparación en el notebook) | 97,3 % |

| Métrica | Valor |
|---|---|
| F1 ham | 0,977 |
| F1 spam | 0,980 |
| Tamaño del conjunto de test | 1.998 correos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son específicas de la tarea de detección de spam en el dataset del autor.

## Requisitos de hardware
- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier máquina consumer, incluidos portátiles sin GPU.
- Despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`; también se puede servir dentro de una API Python (FastAPI, Flask) o envolver en un servicio de scikit-learn. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje con pesos en safetensors/GGUF.
- Latencia y throughput: no disponibles de forma explícita; al ser TF-IDF + LinearSVC sobre documentos cortos, la inferencia es de milisegundos por correo en CPU típica.
- Dependencias: `scikit-learn>=1.6` y `joblib`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eng-Ali/spam-ham-classifier` | TF-IDF + LinearSVC | inglés | repo 0.0 GB | MIT | Hugging Face |
| Multinomial Naive Bayes (referencia del propio autor) | Naive Bayes | inglés | no disponible | no disponible | notebook del autor |
| Filtros antispam clásicos (SpamAssassin y similares) | Reglas + heurísticas | multilingüe | no aplica | variable | software independiente |

No se dispone de datos comparativos adicionales con otros modelos publicados en Hugging Face de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Solo funciona con texto en inglés; no se ha validado en otros idiomas.
- Entrenado sobre corpus públicos de correo antiguos, por lo que puede no detectar estilos de spam recientes ni campañas nuevas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos y falsos negativos en dominios distintos al de entrenamiento.
- LinearSVC no proporciona probabilidades calibradas de forma nativa; si se necesitan umbrales o puntuaciones de confianza, habrá que calibrar o usar `decision_function`.
- El dataset original tenía etiquetas invertidas; cualquier reentrenamiento debe usar la versión corregida (`spam_and_ham_fixed.csv`) para evitar un modelo con clases intercambiadas.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright.
- El modelo tiene 0 descargas y 2 likes en el momento de redactar la ficha; no hay evidencia pública de uso en producción ni de auditorías externas.
- No hay documentación sobre sesgos demográficos o de dominio; al ser un clasificador de texto, puede reflejar sesgos presentes en el corpus de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/Eng-Ali/spam-ham-classifier
- Dataset: https://huggingface.co/datasets/Eng-Ali/spam-ham-emails
- Notebook de entrenamiento: `training_notebook.ipynb` (incluido en el repositorio del modelo)
- Fichero de pesos: `spam_model.joblib` (incluido en el repositorio del modelo)
