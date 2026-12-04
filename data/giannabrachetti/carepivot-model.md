# giannabrachetti/carepivot-model

## Resumen

CarePivot v2 es un modelo de clasificación tabular desarrollado por Gianna Brachetti en el marco del AI Governance Practicum (Track 1, cohort 1) de la organización ficticia Alderwyn Health. Se trata de un artefacto educativo cuyo propósito central no es el rendimiento predictivo, sino la documentación de gobernanza de IA: el repositorio incluye una model card firmada por un Chief AI Officer (CAIO) en la semana 6 del programa, junto con referencias a la versión firmada del modelo, su hash SHA-256 y el Space de demostración. El modelo se distribuye como un objeto serializado de scikit-learn para la tarea de clasificación sobre datos tabulares.

El sistema está pensado para ilustrar el ciclo completo de gobernanza de un modelo sanitario: dataset documentado, model card versionada, firma de aprobación y despliegue en un Space de Hugging Face. La organización, el sistema y las personas mencionadas son ficticios, mientras que los datos empleados son públicos; el uso declarado es exclusivamente educativo.

Dado su carácter didáctico y su tamaño de repositorio de 0.0 GB, CarePivot v2 no debe evaluarse como un modelo de producción. No se dispone de información sobre arquitectura interna, hiperparámetros, métricas de rendimiento ni volumen de entrenamiento más allá de lo que indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | clasificador tabular de scikit-learn (algoritmo concreto no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | objeto serializado de scikit-learn (joblib/pickle, no confirmado) |

## Arquitectura y entrenamiento

CarePivot v2 se enmarca en la librería scikit-learn y en el pipeline de clasificación tabular (`tabular-classification`). No se especifica en la información disponible qué estimador concreto (regresión logística, random forest, gradient boosting, etc.) compone el modelo, ni sus hiperparámetros, ni el esquema de validación empleado. Tampoco se documentan el número de filas, el número de características ni la composición del dataset de entrenamiento, más allá de la referencia a `giannabrachetti/carepivot-dataset` como fuente de datos.

El elemento técnico diferenciador no es arquitectónico sino de gobernanza: el repositorio incorpora una model card en PDF firmada por el CAIO, un identificador criptográfico (SHA-256) de la versión aprobada y un Space de ejecución. Este patrón —modelo, card firmada, hash y demo— reproduce las prácticas de trazabilidad exigidas en entornos regulados de IA sanitaria. No consta información sobre técnicas de regularización, calibración, RLHF ni aumentación de datos.

## Capacidades

- Clasificación supervisada sobre datos tabulares (pipeline `tabular-classification`).
- Integración con el ecosistema scikit-learn: pipelines, `predict`, `predict_proba` y validación cruzada.
- Documentación de gobernanza asociada: model card firmada y hash de integridad del artefacto.
- Despliegue como demo interactiva mediante un Hugging Face Space.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No se declaran capacidades multilingües (el modelo opera sobre variables tabulares, no sobre lenguaje natural).

## Casos de uso

- Docencia en gobernanza de IA: el repositorio sirve como ejemplo completo de model card firmada, hash de integridad y despliegue controlado para cursos y practicums.
- Auditoría de trazabilidad: un equipo de compliance puede usar el patrón (modelo + card + SHA-256 + Space) como plantilla para verificar qué versión exacta fue aprobada y está en ejecución.
- Prototipado de clasificación tabular sanitaria: permite ensayar pipelines de scikit-learn sobre el dataset `carepivot-dataset` antes de invertir en un modelo productivo.
- Evaluación de riesgos de modelos sanitarios: sirve para discutir sesgos, privacidad y limitaciones en un contexto ficticio sin exponer datos reales de pacientes.
- Formación de revisores de model cards: el PDF firmado permite practicar la revisión crítica de documentación de modelos conforme a marcos de gobernanza.
- Demostración de despliegue reproducible: el Space asociado ilustra cómo publicar un clasificador tabular con dependencias fijadas y versión identificable.
- Referencia para plantillas de model cards en organizaciones reguladas: el formato puede adaptarse a requisitos internos de aprobación por parte de un CAIO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza del modelo (scikit-learn tabular), la inferencia cabe con toda probabilidad en CPU.
- GPU recomendadas: no aplica; un clasificador tabular de scikit-learn no requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU, aunque no es necesario.
- Opciones de despliegue: serialización de scikit-learn (joblib/pickle) servida mediante FastAPI, Flask o un Hugging Face Space; no aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. CarePivot v2 es un artefacto educativo de gobernanza y no se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificación tabular con model card firmada y trazabilidad criptográfica).

## Limitaciones y advertencias

- Modelo educativo: la organización, el sistema y las personas son ficticios; no debe usarse en producción sanitaria real.
- No se documenta el algoritmo, los hiperparámetros ni las métricas, por lo que no es posible evaluar su calidad predictiva.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de extrapolación indebida si se usa fuera del dataset previsto.
- Sesgos desconocidos: no se ha publicado análisis de sesgo ni de equidad sobre el dataset `carepivot-dataset`.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor declara uso exclusivamente educativo; conviene verificar la procedencia de los datos públicos subyacentes antes de cualquier uso derivado.
- El modelo firmado y el Space de ejecución residen en cuentas distintas (`drdavidprivacy`), lo que introduce una dependencia externa para reproducir el artefacto aprobado.
- No hay información sobre versionado semántico, compatibilidad de la serialización con versiones futuras de scikit-learn ni sobre el esquema de entrada esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giannabrachetti/carepivot-model
- Dataset: https://huggingface.co/datasets/giannabrachetti/carepivot-dataset
- Modelo firmado (repositorio del programa): https://huggingface.co/drdavidprivacy/carepivot-model
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/carepivot
- Model card firmada (PDF en el repositorio): Model-Card.pdf
