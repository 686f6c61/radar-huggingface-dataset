# drdavidprivacy/reachfirst-model

## Resumen

ReachFirst v1 es un modelo de clasificación tabular basado en regresión logística, desarrollado por el usuario drdavidprivacy como artefacto educativo dentro de un "AI Governance Practicum" (Track 1). El modelo se presenta como el sistema de una organización ficticia, Crosswind Workforce Partnership, cuyo objetivo es ordenar listas de contacto de programas de asistencia para que el equipo de divulgación contacte primero a los hogares con mayor probabilidad de estar en o por debajo del umbral de ingresos que cubren los programas. No es un modelo de lenguaje ni un transformer: es un pipeline de scikit-learn (codificación one-hot, imputación por mediana, escalado y regresión logística con C=0,1) que produce una priorización, no una decisión de elegibilidad.

El interés del artefacto es fundamentalmente de gobernanza y documentación, no de rendimiento predictivo. El repositorio incluye el modelo serializado (`reachfirst_v1.pkl`, 4.300 bytes), una tabla legible con los pesos de cada columna y el intercepto, y una model card extensa que sirve como "exemplar" (ejemplo resuelto) para estudiantes del practicum. La organización, el sistema y las personas son ficticios; los datos son públicos.

Es relevante ahora como pieza didáctica sobre cómo documentar un modelo de alto riesgo en el sector público: fija linaje de datos, hashes de integridad, pasos de preprocesado que producción debe reproducir, mitigación con Fairlearn y un marco explícito de uso previsto y fuera de alcance. No debe confundirse con un modelo listo para producción: el propio autor indica "educational use only, not for real decisions".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn), pipeline con one-hot encoding, imputación por mediana y escalado |
| Parametros totales | 58 columnas de entrada más intercepto (coeficientes ajustados; no aplica el concepto de parámetros en el sentido de redes neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin contexto de texto) |
| Tipos de cuantizacion | No disponible (no aplica; serialización pickle) |
| Idiomas soportados | No disponible (modelo tabular; los campos categóricos codificados no se detallan) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pkl` (pickle de scikit-learn 1.9.1), más CSV legible con pesos e intercepto |

## Arquitectura y entrenamiento

El modelo es una regresión logística con regularización C = 0,1, sin pesos de clase, sobre entradas escaladas. Diez variables de entrada se codifican como 58 columnas mediante one-hot encoding con niveles fijados en las filas de entrenamiento. El pipeline incluye imputación por mediana para huecos numéricos (la model card indica que el fichero no tiene ninguno) y un escalador. La reproducibilidad en producción exige replicar exactamente esos pasos ajustados, no solo el clasificador final.

Se documenta una variante v2 que aplica `CorrelationRemover` de Fairlearn 0,15,0 ajustado sobre las filas de entrenamiento contra sexo, raza y país de origen (24 columnas codificadas de 82). El removedor elimina de cada una de las otras entradas la parte que covaría con esas tres variables y después descarta las tres. Ninguna de las dos versiones usa esos tres campos como entradas directas; lo que cambia en v2 es que las diez entradas ya no los portan indirectamente. El modelo se entrenó sobre el fichero de trabajo remediado del dataset `drdavidprivacy/reachfirst-data`, enlazado a `drdavidprivacy/practicum-case-packs`. Las versiones de scikit-learn están fijadas por diseño: el modelo no carga en otra versión.

## Capacidades

- Clasificación tabular binaria: estima la probabilidad de que un hogar esté en o por debajo del umbral de ingresos servido por los programas.
- Ordenación de listas de contacto (priorización), no aplicación de umbrales de corte: todos los hogares permanecen en la lista.
- Reproducibilidad auditable: pesos e intercepto exportados a CSV legible y hash SHA-256 del artefacto serializado.
- Mitigación de sesgo documentada mediante `CorrelationRemover` (variante v2) sobre sexo, raza y país de origen.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo tabular, no generativo.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Docencia en gobernanza de IA: el repositorio funciona como plantilla de model card para estudiantes del practicum, que deben sustituir el exemplar por su propia documentación siguiendo la estructura de 15 secciones del cuaderno de evaluación.
- Auditoría de linaje de datos: los enlaces entre modelo, dataset de trabajo remediado y case packs permiten reconstruir de dónde sale cada columna y qué transformaciones se aplicaron.
- Revisión de mitigación de sesgo: comparar v1 y v2 permite estudiar el efecto de `CorrelationRemover` sobre las entradas y documentar qué cambia y qué no en un sistema de priorización.
- Diseño de controles de producción: la sección de pasos ajustados que producción debe reproducir (niveles one-hot, imputación, escalado, removedor) sirve para especificar tests de reproducibilidad en un pipeline de ML.
- Ejemplo de postura de despliegue prudente: el caso ilustra un "use gate" cerrado hasta que se completen comprobaciones de watch-list y criterios en lenguaje llano, útil para diseñar comités de aprobación.
- Formación en evaluación de equidad en sector público: el par v1/v2 y la discusión sobre el punto de operación (capacidad del 20 % del universo por ciclo) permiten practicar el análisis de trade-offs entre alcance y equidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un cuaderno de evaluación de la semana 6 con secciones 1 a 15, pero no incluye métricas numéricas (exactitud, AUC, paridad demográfica u otras) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto pesa 4.300 bytes y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el modelo se carga con scikit-learn 1.9.1 en CPU, sin requisitos de memoria relevantes.
- Opciones de despliegue: serialización pickle cargada con scikit-learn 1.9.1; se sirve mediante el Space `drdavidprivacy/reachfirst`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de este tamaño la inferencia es de milisegundos por fila en CPU, pero no se documenta una medición.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (clasificación tabular con documentación de gobernanza) en la información disponible. Como referencia cualitativa, la variante v2 del propio modelo (regresión logística con `CorrelationRemover`) es la única alternativa documentada, y se diferencia por tamaño del artefacto (18.322 bytes frente a 4.300), hash distinto y entradas sin la parte correlacionada con sexo, raza y país de origen.

## Limitaciones y advertencias

- Uso exclusivamente educativo: la model card indica "Educational use only, not for real decisions". La organización, el sistema y las personas son ficticios.
- Un score nunca declara ni implica elegibilidad, no decide ningún beneficio y no elimina a nadie de la lista; cualquier uso como filtro de elegibilidad queda fuera de alcance.
- El "use gate" está cerrado hasta que se completen y cierren por escrito las comprobaciones de watch-list y los criterios en lenguaje llano con el asiento comunitario del consejo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretación de la probabilidad estimada como decisión.
- Sesgos conocidos: la versión v1 no aplica mitigación; v2 elimina la parte de las entradas correlacionada con sexo, raza y país de origen, pero la model card no cuantifica el efecto sobre métricas de equidad.
- Dependencia estricta de versión: el modelo no carga en una versión de scikit-learn distinta de 1.9.1, por diseño, lo que complica su despliegue a largo plazo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la restricción de uso educativo y la naturaleza ficticia del caso desaconsejan cualquier aplicación real.
- Idiomas soportados no disponibles; al ser tabular, la noción de idioma no aplica a las predicciones, pero sí a la documentación y a los campos categóricos codificados, que no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdavidprivacy/reachfirst-model
- Dataset de trabajo: https://huggingface.co/datasets/drdavidprivacy/reachfirst-data
- Case packs del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/reachfirst
- Fairlearn (librería de mitigación): no se proporciona enlace en la información disponible
- Paper o blog del autor: no disponible en la información proporcionada
