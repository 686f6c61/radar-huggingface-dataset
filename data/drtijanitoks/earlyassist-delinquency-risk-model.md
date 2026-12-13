# DrTijanitoks/earlyassist-delinquency-risk-model

## Resumen

EarlyAssist delinquency risk model es un clasificador tabular de regresión logística desarrollado por Ola Tijani (DrTijanitoks) como proyecto de portfolio en el ámbito de la gobernanza de IA aplicada a riesgo de crédito. El modelo estima la probabilidad de que una cuenta de tarjeta de crédito existente alcance 60 o más días de mora en los siguientes 12 meses. No es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn (versión 1.10) serializado con skops, entrenado exclusivamente sobre datos sintéticos de una entidad ficticia denominada Kestrel Ridge Bank.

El interés del modelo no reside en su rendimiento predictivo, sino en la documentación de gobernanza que lo acompaña: un portfolio de ocho artefactos mapeados al marco NIST AI RMF 1.0, que incluye perfil del sistema, registro normativo, datasheet del dataset, plan y resultados de TEVV, decisión go/no-go, plan de monitorización y procedimiento de retirada. El autor declara explícitamente que el modelo no debe usarse con clientes reales.

La relevancia actual es metodológica: ilustra cómo documentar decisiones de fairness, códigos de razón y límites de aprobación en un sistema de scoring crediticio, incluyendo el rechazo documentado de un caso de uso (revisión de disminución de línea de crédito) por incumplir un límite de fairness preestablecido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn 1.10) sobre 9 características estandarizadas |
| Parametros totales | no disponible (9 coeficientes más intercepto; el número exacto de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por cuenta) |
| Tipos de cuantizacion | no disponible (no aplica a modelos lineales de scikit-learn) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | skops (serialización de scikit-learn) |

Características de entrada: `credit_limit`, `utilization`, `util_change_3m`, `payment_to_min_ratio_3m`, `late_payments_12m`, `cash_advances_6m`, `bureau_score`, `inquiries_6m`, `autopay_enrolled`.

Características excluidas deliberadamente: banda de edad (protegida bajo ECOA), región derivada del código postal (proxy de edad), antigüedad de la cuenta (descartada en la búsqueda de alternativas menos discriminatorias), ingresos declarados (sin ganancia predictiva y minimización de privacidad) y flag de contacto de cobros (fuga de objetivo).

## Arquitectura y entrenamiento

El modelo es una regresión logística con estandarización previa de las nueve características de comportamiento y buró. Se entrenó sobre el dataset sintético `DrTijanitoks/kestrel-ridge-synthetic-card-accounts`, generado a partir de relaciones asumidas, no de datos reales. El autor comparó cuatro candidatos: un baseline basado solo en el score de buró, una regresión logística con todas las características más región, un gradient boosting con restricciones de monotonía y la regresión logística seleccionada sin región ni antigüedad. El boosting no aportó mejora (ROC-AUC en test de 0,790 frente a 0,790), por lo que se eligió el modelo más explicable.

La evaluación se realizó sobre un conjunto de test out-of-time de 40.000 cuentas correspondientes a 2024Q3-Q4, con una tasa base del 4,99%. La calibración es razonable: la media predicha es del 4,82% frente al 4,99% real, con un Brier score de 0,043. El autor documenta además una comprobación de fuga de información: al añadir el flag de contacto de cobros, el ROC-AUC salta a 0,962 y el PR-AUC a 0,811, lo que confirma que esa variable es un leakage y no una señal legítima.

La innovación destacable no es algorítmica sino de gobernanza: la búsqueda explícita de alternativas menos discriminatorias (eliminación de región y antigüedad), el análisis de fairness por banda de edad con un límite preestablecido de brecha de falsos positivos (máximo 0,5 puntos porcentuales o el doble de la tasa de referencia), y la generación de hasta cuatro códigos de razón por score calculados como puntos de log-odds perdidos frente a un valor de referencia favorable.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de mora de 60 o más días en 12 meses para una cuenta de tarjeta de crédito.
- Scoring por cuenta individual a partir de nueve características numéricas y binarias.
- Generación de códigos de razón: hasta cuatro motivos principales por score, expresados como contribución en puntos de log-odds, sin citar edad, región ni proxies.
- Umbrales operativos predefinidos: 0,160 para outreach temprano (aprobado con condiciones) y 0,333 para revisión de disminución de línea (no aprobado).
- Calibración de probabilidades verificada (media predicha 4,82% frente a tasa real 4,99%).
- Carga segura de artefactos: el script `earlyassist.py` valida los tipos del fichero skops antes de cargarlo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo tabular puro.

## Casos de uso

- Outreach temprano de ayuda al pago: con el umbral de 0,160 (aproximadamente el 5% superior del libro, fijado por la capacidad del equipo de cobros), el modelo identifica cuentas que podrían beneficiarse de un plan de pago, opciones de dificultad o inscripción en domiciliación. Es adecuado porque el umbral está calibrado a la capacidad operativa real y el caso de uso está aprobado con condiciones.
- Priorización de la cartera de cobros: ordenar las cuentas por probabilidad de mora permite asignar recursos de gestión humana a los casos con mayor riesgo esperado, usando el score continuo en lugar de un umbral binario.
- Monitorización de deriva del modelo: el plan de monitorización del portfolio NIST AI RMF permite comparar la tasa de mora observada con la predicha por cohortes trimestrales y detectar degradación de calibración.
- Auditoría de fairness documentada: el análisis por banda de edad con tasas de falsos positivos y brechas frente al grupo de referencia (35-44) sirve como plantilla para auditorías de atributos protegidos en sistemas de crédito.
- Formación y docencia en gobernanza de IA: el conjunto de ocho artefactos mapeados a NIST AI RMF 1.0 es un material didáctico para enseñar cómo documentar decisiones go/no-go y límites de fairness preestablecidos.
- Pruebas de integración de pipelines de scoring: al ser un artefacto skops ligero con una API de carga y scoring sencilla, puede usarse para validar infraestructura de inferencia tabular, validación de tipos y contratos de entrada antes de desplegar modelos reales.
- Revisión de línea de crédito (solo como caso negativo documentado): el umbral de 0,333 se evaluó y se rechazó porque las bandas de 18-24 y 25-34 incumplen el límite de fairness; sirve como ejemplo de decisión de no despliegue.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre test out-of-time de 40.000 cuentas, 2024Q3-Q4, tasa base 4,99%:

| Candidato | CV ROC-AUC (5-fold) | Test ROC-AUC | Test PR-AUC |
|---|---|---|---|
| Baseline: solo score de buró | 0,694 | 0,693 | 0,113 |
| Logística, todas las características + región | 0,789 | 0,792 | 0,219 |
| Gradient boosting (monotono), todas + región | 0,787 | 0,790 | 0,214 |
| Seleccionado: logística, sin región, sin antigüedad | 0,788 ± 0,008 | 0,790 | 0,219 |
| Comprobación de fuga (añade flag de cobros) | 0,960 | 0,962 | 0,811 |

Métricas de calibración: media predicha 4,82% frente a tasa real 4,99%; Brier score 0,043.

Fairness por banda de edad (revisión de línea, grupo de referencia 35-44):

| Banda de edad | Tasa base | Tasa de flag | Tasa de falsos positivos | Brecha FPR vs 35-44 |
|---|---|---|---|---|
| 18-24 | 9,0% | 2,80% | 1,65% | +1,36 pp |
| 25-34 | 7,4% | 1,49% | 0,87% | +0,58 pp |
| 35-44 | 5,3% | 0,52% | 0,29% | 0 |
| 65+ | 2,3% | 0,04% | 0,00% | -0,29 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable. Es una regresión logística con nueve coeficientes; cabe en cualquier CPU y en memoria de unos pocos kilobytes.
- GPU recomendadas: ninguna. No requiere GPU; la inferencia en CPU es instantánea para volúmenes de miles de cuentas.
- Cabe en GPU de consumo: sí, aunque no es necesario; también funciona en entornos sin GPU, contenedores ligeros o funciones serverless.
- Opciones de despliegue: scikit-learn 1.10 con serialización skops; el script `earlyassist.py` del repositorio gestiona la carga con validación de tipos. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; para un modelo lineal de nueve características el scoring por fila es del orden de microsegundos en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, el propio autor compara su modelo con un baseline de solo score de buró (ROC-AUC 0,693, PR-AUC 0,113) y con un gradient boosting monótono (ROC-AUC 0,790, PR-AUC 0,214), pero no con modelos externos de scoring crediticio.

| Modelo | Arquitectura | ROC-AUC test | PR-AUC test | Licencia |
|---|---|---|---|---|
| EarlyAssist (seleccionado) | Logística, 9 características | 0,790 | 0,219 | Apache 2.0 |
| Baseline buró | Solo score de buró | 0,693 | 0,113 | no aplica |
| Gradient boosting monótono | Boosting con restricciones | 0,790 | 0,214 | no aplica |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos generados a partir de relaciones asumidas: los resultados demuestran el método, no el rendimiento en el mundo real. El autor lo declara explícitamente como no apto para clientes reales.
- Solo se audita la edad como atributo protegido; raza, sexo y origen nacional requerirían métodos proxy (como BISG) en un programa real.
- El caso de uso de disminución de línea de crédito no está aprobado: las bandas de 18-24 y 25-34 incumplen el límite de fairness preestablecido (brecha de FPR de +1,36 pp y +0,58 pp frente al máximo de 0,5 pp). Eliminar el proxy de región no cerró la brecha; la mayor parte proviene del score de buró, correlacionado con la edad.
- El resultado a 12 meses implica que el rendimiento solo se confirma un año después del scoring, lo que retrasa la validación out-of-time real.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de extrapolación fuera de la distribución sintética de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero el propio autor prohíbe su uso con clientes reales por diseño; la licencia no subsana esa limitación metodológica.
- Cuando el score de buró es un motivo principal (77% de los flags de revisión de línea), una notificación de acción adversa debe incluir la divulgación del score requerida por FCRA, un requisito regulatorio estadounidense que puede no ser trasladable a otros marcos legales.
- Sesgos conocidos: la brecha de falsos positivos por edad está documentada y cuantificada; no se han auditado otros atributos.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni genera explicaciones libres; los códigos de razón son plantillas calculadas a partir de los coeficientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrTijanitoks/earlyassist-delinquency-risk-model
- Dataset sintético: https://huggingface.co/datasets/DrTijanitoks/kestrel-ridge-synthetic-card-accounts
- NIST AI Risk Management Framework 1.0: https://www.nist.gov/itl/ai-risk-management-framework
- scikit-learn: https://scikit-learn.org
- skops (serialización segura de modelos scikit-learn): https://skops.readthedocs.io
