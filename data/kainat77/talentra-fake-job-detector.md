# kainat77/talentra-fake-job-detector

## Resumen

Talentra Fake Job Detector es un modelo de clasificación de texto desarrollado por el usuario kainat77 bajo el paraguas del proyecto Talentra. Su función es estimar la probabilidad de que una oferta de empleo publicada en inglés sea fraudulenta, apoyándose en el conjunto de datos EMSCAD (Employment Scam Aegean Dataset), un corpus académico de referencia para la detección de anuncios de empleo falsos. El modelo se distribuye como un ensemble que combina un clasificador TF-IDF con regresión logística y un transformer `distilroberta-base` afinado, aunque el peso asignado al componente transformer es 0.0, por lo que en la práctica la inferencia recae íntegramente sobre el clasificador lineal.

El modelo se publica en Hugging Face con la librería scikit-learn y formato joblib, orientado a la pipeline `text-classification`. No se especifican parámetros totales, longitud de contexto ni tipos de cuantización, ya que no se trata de un modelo generativo de gran tamaño sino de un clasificador binario especializado. Su relevancia radica en la aplicación práctica de detección de fraude laboral, un problema real en plataformas de empleo, con métricas de test reportadas (PR-AUC 0.8904, ROC-AUC 0.9832, F1 0.8302) sobre el umbral de decisión 0.4459.

El repositorio tiene un tamaño declarado de 0.0 GB y no registra descargas ni likes en el momento de la consulta. La licencia no está disponible, lo que condiciona cualquier uso comercial sin aclaración previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: TF-IDF + regresión logística y `distilroberta-base` afinado (peso del transformer 0.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo sklearn/joblib, no cuantizable como LLM) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn); se carga mediante `FakeJobDetector.from_pretrained(...)` de `inference.py` de Talentra |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos componentes. El primero es un clasificador lineal clásico basado en vectorización TF-IDF seguida de regresión logística, típico en tareas de clasificación de texto con datasets de tamaño moderado como EMSCAD. El segundo es un transformer `distilroberta-base` afinado para la misma tarea de clasificación binaria. La combinación se realiza con un peso de 0.0 asignado al transformer, lo que significa que la predicción final depende exclusivamente del componente lineal TF-IDF + regresión logística; el transformer queda presente en el artefacto pero sin contribución efectiva a la salida.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a EMSCAD, ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, improcedentes en un clasificador de este tipo. El umbral de decisión reportado es 0.4459, con niveles de riesgo definidos como Medio si p >= 0.2094 y Alto si p >= 0.4459.

## Capacidades

- Clasificación binaria de ofertas de empleo en inglés como fraudulentas o legítimas, devolviendo una probabilidad.
- Asignación de niveles de riesgo (Medio, Alto) a partir de umbrales calibrados sobre la probabilidad de salida.
- Procesamiento de texto de anuncios de empleo en inglés; no se documenta soporte multilingüe.
- Integración con pipelines de scikit-learn mediante carga de artefacto joblib.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documenta capacidad de generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Moderación de ofertas en portales de empleo: el modelo puntúa cada anuncio entrante y permite priorizar la revisión humana de aquellos con probabilidad superior al umbral Alto (0.4459), reduciendo la carga manual sobre los equipos de confianza y seguridad.
- Filtrado previo en agregadores de empleo: integrado como paso de scoring en el pipeline de ingesta, descarta o marca ofertas con probabilidad elevada antes de su publicación, usando el nivel Medio (0.2094) como banda de revisión.
- Alertas para candidatos: un servicio que, al pegar el texto de una oferta, devuelve la probabilidad de fraude y el nivel de riesgo, ayudando al usuario a decidir si continúa el proceso.
- Investigación académica sobre fraude laboral: reproducción de experimentos sobre EMSCAD con métricas de referencia (PR-AUC 0.8904, ROC-AUC 0.9832) para comparar clasificadores lineales frente a transformers en esta tarea.
- Enriquecimiento de datasets de RR. HH.: etiquetado automático de corpus históricos de ofertas para construir conjuntos de entrenamiento o auditorías de sesgo en publicaciones.
- Detección de campañas coordinadas: al puntuar lotes de ofertas con textos similares, permite identificar patrones de publicaciones fraudulentas recurrentes y activar revisiones específicas.

## Benchmarks y rendimiento

| Metrica (test) | Valor |
|---|---|
| PR-AUC | 0.8904 |
| ROC-AUC | 0.9832 |
| F1 | 0.8302 |
| Precision | 0.8381 |
| Recall | 0.8224 |
| Umbral | 0.4459 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de LLM; al ejecutarse como artefacto scikit-learn/joblib, el consumo es de RAM de CPU, no de VRAM.
- GPU recomendadas: no necesarias; el componente efectivo (TF-IDF + regresión logística) se ejecuta en CPU. El transformer incluido con peso 0.0 no requiere GPU para la inferencia final.
- Cabe en cualquier equipo consumer: el repositorio declara 0.0 GB de tamaño y el clasificador lineal es ligero.
- Opciones de despliegue: carga mediante scikit-learn/joblib y el `inference.py` de Talentra con `FakeJobDetector.from_pretrained(...)`; desplegable en cualquier servicio Python (FastAPI, Flask, funciones serverless).
- Latencia y throughput: no disponibles; al ser un clasificador lineal sobre TF-IDF, la latencia esperada es de milisegundos por documento en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talentra Fake Job Detector | Ensemble TF-IDF + LogReg (transformer peso 0.0) | no disponible | PR-AUC 0.8904, ROC-AUC 0.9832, F1 0.8302 | no disponible | Hugging Face (kainat77) |
| Clasificadores lineales sobre EMSCAD (referencia académica) | TF-IDF + LogReg/SVM | no disponible | no disponible en esta ficha | variable | múltiples implementaciones |
| `distilroberta-base` afinado para clasificación | Transformer encoder | 512 tokens (típico de RoBERTa) | no disponible en esta ficha | MIT (modelo base) | Hugging Face |

No se dispone de datos comparativos verificados con alternativas concretas en la información proporcionada; las filas anteriores reflejan categorías de modelos comparables, no resultados medidos.

## Limitaciones y advertencias

- El componente transformer tiene peso 0.0, por lo que la capacidad del `distilroberta-base` no contribuye a la predicción; el rendimiento real corresponde al clasificador lineal.
- Entrenado exclusivamente sobre EMSCAD en inglés; el rendimiento fuera de ese dominio o en otros idiomas no está validado y puede degradarse.
- Riesgo de alucinación no aplica como tal (no es generativo), pero sí de falsos positivos y falsos negativos; el umbral 0.4459 está calibrado sobre el conjunto de test reportado y puede no transferirse a otros datos.
- Sesgos potenciales heredados de EMSCAD: distribución temporal y geográfica del corpus, posibles desequilibrios de clase y sesgos en las etiquetas originales.
- Licencia no disponible: no se puede asumir uso comercial sin autorización explícita del autor.
- Sin descargas ni validación comunitaria; el modelo es reciente y no ha sido auditado externamente.
- El repositorio declara 0.0 GB, lo que puede indicar que los artefactos no están completamente subidos o que el tamaño es inferior a la precisión de medida; conviene verificar la integridad de los ficheros antes de desplegar.
- Dependencia del `inference.py` de Talentra para la carga; no se documenta una interfaz estándar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/kainat77/talentra-fake-job-detector
- Dataset EMSCAD (referencia citada en la model card): no disponible enlace directo en la información proporcionada
- Repositorio Talentra con `inference.py`: no disponible enlace en la información proporcionada
