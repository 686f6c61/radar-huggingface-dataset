# lexquire/reachfirst-model

## Resumen

ReachFirst v1 es un modelo de clasificación tabular basado en regresión logística, publicado por el usuario `lexquire` en Hugging Face. Se presenta como el artefacto de un ejercicio educativo de gobernanza de IA (AI Governance Practicum, Track 1), en el que una organización ficticia, Crosswind Workforce Partnership, utiliza un modelo para ordenar listas de contacto de programas de asistencia social. El modelo predice la probabilidad de que un hogar se encuentre en o por debajo del umbral de renta que sirven los programas, con el fin de priorizar a quién contactar primero.

Técnicamente es un clasificador lineal de regresión logística con regularización C = 0.1, entradas escaladas y diez variables originales codificadas en 58 columnas mediante one-hot encoding. El artefacto serializado ocupa 4.300 bytes y se distribuye como fichero pickle, no como pesos de red neuronal. No se trata, por tanto, de un modelo de lenguaje: no genera texto, no razona y no procesa lenguaje natural.

Su relevancia es documental y pedagógica: ilustra cómo se documenta un sistema de IA de alto riesgo en el sector público, incluyendo análisis de equidad con Fairlearn, mitigación mediante CorrelationRemover y un proceso de firma y aprobación por parte de un Chief AI Officer. La model card advierte explícitamente de que la organización, el sistema y las personas son ficticios y de que el uso es exclusivamente educativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn), clasificación tabular |
| Parámetros totales | 58 coeficientes más intercepto (no disponible el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantización | No aplica (coeficientes en coma flotante dentro del pickle) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pickle de scikit-learn (`reachfirst_v1.pkl`), más CSV legible con coeficientes |

## Arquitectura y entrenamiento

El modelo es una regresión logística con regularización L2 (C = 0.1), sin pesos de clase, con entradas escaladas y diez variables originales expandidas a 58 columnas mediante one-hot encoding. El pipeline incluye la fijación de los niveles de codificación sobre las filas de entrenamiento, el relleno por mediana para huecos numéricos (el fichero no contiene ninguno) y el escalador. La versión v2, documentada en la misma model card, añade un paso de mitigación de equidad mediante `CorrelationRemover` de Fairlearn 0.15.0, ajustado sobre las filas de entrenamiento contra sexo, raza y país de origen (24 columnas codificadas de 82), eliminando de las demás entradas la parte que covaría con esas tres variables.

El entrenamiento se realizó sobre el fichero de trabajo remediado del dataset `drdavidprivacy/reachfirst-data`, vinculado a su vez a `drdavidprivacy/practicum-case-packs`. Las librerías son scikit-learn 1.9.1 y fairlearn 0.15.0; según la model card, el modelo no carga en otra versión de scikit-learn por diseño. No se especifican el número de filas de entrenamiento, la composición del dataset ni si hubo ajuste de hiperparámetros más allá del valor de C.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de que un hogar esté en o por debajo del umbral de renta definido por los programas.
- Ordenación de listas de contacto: produce una puntuación que permite priorizar el orden de contacto dentro de un universo de hogares.
- Documentación de equidad: la versión v2 incorpora mitigación mediante CorrelationRemover frente a sexo, raza y país de origen.
- Auditabilidad: incluye un CSV (`reachfirst_v1_Inside.csv`) con cada columna ajustada, su peso y el intercepto, legible por personas.
- Integridad verificable: hashes SHA-256 publicados para los artefactos v1 y v2.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Priorización de listas de contacto en programas sociales: el modelo ordena el universo de hogares para que el equipo de divulgación, con capacidad para alcanzar en torno al 20 % del universo por ciclo, contacte primero a los hogares con mayor probabilidad de estar por debajo del umbral de renta, sustituyendo el boca a boca y las visitas espontáneas.
- Docencia en gobernanza de IA: sirve como ejemplo completo de model card con secciones de detalles, uso previsto, evaluación, mitigación y proceso de firma, utilizable en cursos y practicums.
- Auditoría de equidad algorítmica: el par v1/v2 permite comparar el comportamiento de un modelo sin mitigar frente a uno con CorrelationRemover aplicado sobre atributos protegidos.
- Revisión de integridad de artefactos: los hashes SHA-256 y el tamaño en bytes permiten verificar que el fichero desplegado es el firmado.
- Diseño de puntos de operación: la model card documenta cómo se fija la capacidad operativa y cómo se decide el umbral de contacto, útil como plantilla para sistemas de priorización en el sector público.
- Evaluación comparativa de recetas de mitigación: permite reproducir el pipeline con y sin remoción de correlación y medir el impacto sobre las métricas de equidad.
- Formación de equipos jurídicos y de cumplimiento: ilustra el vocabulario y la estructura de evidencia exigibles en un sistema de IA de alto riesgo antes de su primer uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el artefacto pesa 4.300 bytes y los coeficientes caben en memoria principal sin dificultad.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, así como en entornos sin aceleración.
- Opciones de despliegue: serialización pickle cargada con scikit-learn 1.9.1 (versión obligatoria), servida según la model card mediante el Space `drdavidprivacy/reachfirst`; también puede reproducirse a mano a partir del CSV de coeficientes.
- Latencia y throughput: no disponibles; por la naturaleza del modelo (producto escalar de 58 dimensiones) la latencia esperada es de microsegundos por fila en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReachFirst v1 | Regresión logística (sklearn) | 58 coeficientes + intercepto | No aplica | CC BY 4.0 | Hugging Face |
| ReachFirst v2 | Regresión logística + CorrelationRemover | No disponible | No aplica | No disponible | Referenciado en la model card |
| Alternativas genéricas de clasificación tabular (XGBoost, LightGBM) | Árboles con boosting | No disponible | No aplica | Licencias propias | Disponibles |

No se dispone de datos de rendimiento comparativo entre ReachFirst y otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente educativo: la organización, el sistema y las personas son ficticios; la propia model card indica que no debe usarse para decisiones reales.
- Riesgo de alucinación no aplica en sentido estricto, pero el modelo puede producir puntuaciones mal calibradas si se aplica fuera de la distribución de entrenamiento.
- Sesgos conocidos: la versión v1 no incorpora mitigación; la v2 elimina la parte de las entradas que covaría con sexo, raza y país de origen, lo que puede alterar el rendimiento predictivo.
- Dependencia estricta de la versión de scikit-learn (1.9.1): el modelo no carga en otras versiones por diseño, lo que complica el despliegue a largo plazo.
- La puntuación es una prioridad de contacto, no un corte: no determina elegibilidad ni elimina a nadie de la lista, y el equipo de divulgación conserva la decisión final.
- Restricciones de uso: la licencia CC BY 4.0 permite uso comercial con atribución, pero el carácter ficticio del caso y la advertencia de uso educativo limitan su aplicabilidad real.
- No procesa lenguaje natural ni datos no tabulares; no es adecuado para tareas de generación, razonamiento o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexquire/reachfirst-model
- Dataset de linaje: https://huggingface.co/datasets/drdavidprivacy/reachfirst-data
- Paquetes de casos del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de servicio: https://huggingface.co/spaces/drdavidprivacy/reachfirst
