# drdavidprivacy/limitwise-model

## Resumen

LimitWise v2 es un modelo de clasificación tabular basado en regresión logística, desarrollado por el usuario drdavidprivacy como artefacto didáctico dentro de un "AI Governance Practicum" (Track 1). El modelo simula ser el sistema de alerta temprana de impago de un banco ficticio (Corvana Bank) y su propósito declarado es ordenar las cuentas de tarjeta abiertas por probabilidad de impago en el siguiente ciclo de extracto, con el fin de que el equipo de outreach pueda contactar antes al titular en dificultades. No es un modelo de lenguaje ni un transformer: es un pipeline de scikit-learn con regularización L2, pesos de clase balanceados, escalado de entradas y recalibración isotónica.

La relevancia del artefacto es fundamentalmente metodológica y de gobernanza, no de rendimiento predictivo. El repositorio acompaña una model card ejemplar (atribuida a Tom Becker, AI Governance Lead) que documenta linaje de datos, hashes de integridad, pasos de ajuste que producción debe reproducir, mitigación de sesgo mediante `CorrelationRemover` de Fairlearn y controles de calibración. La organización, el sistema y las personas son ficticios; los datos son públicos. El autor restringe explícitamente el uso a fines educativos y advierte que no debe emplearse para decisiones reales.

El modelo se sirve mediante un Space de Hugging Face y depende de versiones fijas de librerías (scikit-learn 1.9.1, fairlearn 0.15.0); por diseño, no carga en otra versión de scikit-learn. El tamaño del repositorio es de 0,0 GB y los artefactos son ficheros pickle de 18.636 y 89.015 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), regularizacion L2 con C = 0.1, pesos de clase balanceados, entradas escaladas |
| Parametros totales | No disponible (modelo lineal; coeficientes e intercept recogidos en `limitwise_v2_Inside.csv`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular; v2 se ajusta sobre 93 columnas de entrada) |
| Tipos de cuantizacion | No disponible (no aplica a modelos lineales de scikit-learn) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pickle de scikit-learn (`.pkl`); tabla CSV legible con pesos e intercept |
| Version de scikit-learn | 1.9.1 (el modelo no carga en otra version, por diseno) |
| Version de fairlearn | 0.15.0 |
| Pipeline | tabular-classification |
| Dataset de entrenamiento | `drdavidprivacy/limitwise-data` (fichero de trabajo remediado) |
| Tamano del repositorio | 0,0 GB |
| Artefactos | `limitwise_v2.pkl` (18.636 bytes), `limitwise_v2_recalibrated.pkl` (89.015 bytes), `limitwise_v2_Inside.csv`, `Model-Card_Becker-exemplar.pdf` |

## Arquitectura y entrenamiento

El modelo es una regresión logística con regularización L2 (C = 0.1), pesos de clase balanceados y entradas escaladas. La versión v1 se ajustaba sobre 27 variables codificadas en 98 columnas; la v2 se ajusta sobre 93 columnas tras eliminar cuatro campos demográficos (sexo, edad, estado civil y educación). El pipeline de producción incluye varios pasos que deben reproducirse exactamente: imputación por la mediana de entrenamiento del ratio de pago para las 3.175 cuentas sin saldo previo, un `CorrelationRemover` de Fairlearn, el escalador y una recalibración isotónica (curva monótona ajustada sobre las predicciones de validación cruzada en las filas de entrenamiento).

La mitigación de sesgo se realiza con `CorrelationRemover`, ajustado sobre las filas de entrenamiento contra sexo, edad, estado civil y educación: elimina de cada una de las demás entradas la parte que covaría con esos cuatro campos y después los descarta, de modo que el modelo nunca los ve. No se documentan en la información disponible el número de tokens (no aplica), la composición detallada del dataset ni el uso de RLHF o DPO (no aplica a un modelo tabular). La innovación destacable es de proceso, no algorítmica: trazabilidad completa de artefactos con hashes SHA-256, separación entre modelo base y modelo recalibrado, y una model card que enumera los pasos de ajuste que producción debe replicar.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de impago de pago en el siguiente ciclo de extracto para cuentas de tarjeta abiertas.
- Ranking de cuentas por riesgo dentro de cada ciclo de extracto, para priorizar el outreach humano.
- Recalibración de probabilidades mediante curva isotónica, con verificación de calibración documentada en la sección 7 del cuaderno de evaluación.
- Mitigación de sesgo por grupo (sexo, banda de edad, estado civil, educación) mediante `CorrelationRemover`.
- Explicabilidad mediante coeficientes: el fichero `limitwise_v2_Inside.csv` expone cada columna ajustada con su peso y el intercept en formato legible.
- Integridad verificable: hashes SHA-256 publicados para cada artefacto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Docencia en gobernanza de IA: el repositorio sirve como plantilla completa para que estudiantes redacten su propia model card sustituyendo el ejemplar de Tom Becker, con linaje de datos, hashes y controles ya montados.
- Auditoría de sesgo algorítmico: el pipeline con `CorrelationRemover` permite practicar la medición de disparidades entre grupos demográficos y comparar v1 (98 columnas, con campos demográficos) frente a v2 (93 columnas, sin ellos).
- Ejercicio de calibración de probabilidades: la comparación entre `limitwise_v2.pkl` y `limitwise_v2_recalibrated.pkl` ilustra por qué una probabilidad sin recalibrar no debe interpretarse como probabilidad real de impago.
- Simulación de controles de producción: los pasos de ajuste enumerados (imputación por mediana, `CorrelationRemover`, escalador, calibración isotónica) permiten practicar la reproducibilidad de pipelines y la verificación de hashes de artefactos.
- Demostración de puertas de uso (use gates): el caso documenta cómo un comité condiciona el paso a producción al cumplimiento de comprobaciones de calibración y cobertura de razones, útil para diseñar políticas internas.
- Prototipado de sistemas de alerta temprana en riesgo de crédito: sirve como esqueleto conceptual (clasificación tabular, ranking por ciclo, revisión humana de cada contacto) para equipos que quieran montar un piloto con datos propios, sin reutilizar el modelo entrenado.
- Formación en documentación de modelos: la estructura de la model card (detalles, uso previsto, factores, métricas, evaluación, limitaciones) puede adoptarse como estándar interno de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita una comprobación de calibración superada en la sección 7 del cuaderno de evaluación y una comparación v1 frente a v2 en las secciones 2 y 5, pero no se proporcionan cifras concretas (AUC, F1, Brier, etc.) en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo lineal de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo consumer: los artefactos ocupan 18.636 bytes y 89.015 bytes, por lo que la inferencia es trivial en cualquier CPU moderna.
- Opciones de despliegue: serialización pickle de scikit-learn cargada desde Python, servicio mediante el Space `drdavidprivacy/limitwise` o cualquier API propia que envuelva el pipeline. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo logístico de 93 entradas la latencia por petición es del orden de microsegundos a milisegundos en CPU, aunque no se aporta una medición publicada.
- Requisito crítico de entorno: scikit-learn 1.9.1 y fairlearn 0.15.0 exactos; el modelo no carga en otra versión de scikit-learn por diseño.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular de riesgo de crédito) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa. El propio autor enmarca el artefacto como material educativo y no como un sistema desplegable, lo que dificulta establecer una comparación significativa con modelos de producción.

## Limitaciones y advertencias

- Uso exclusivamente educativo: la organización, el sistema y las personas son ficticios; el autor indica explícitamente que no debe usarse para decisiones reales.
- Riesgo de interpretación errónea de la probabilidad: una puntuación no es la probabilidad de impago del titular hasta que la comprobación de calibración pase en la versión firmada.
- Dependencia estricta de versiones: el modelo no carga en una versión de scikit-learn distinta de la 1.9.1, lo que complica su reproducción a medio plazo.
- Sesgos residuales: aunque `CorrelationRemover` elimina la parte de cada entrada que covaría con sexo, edad, estado civil y educación, la mitigación no garantiza la ausencia de disparidades en subgrupos no medidos ni en distribuciones de datos distintas de las de entrenamiento.
- Idiomas: no aplica ni se documenta soporte lingüístico, al no procesar texto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero esa permisibilidad legal no habilita el uso del modelo para decisiones de crédito reales, que el autor excluye por diseño y que además estarían sujetas a normativa sectorial (por ejemplo, requisitos de explicabilidad y no discriminación en scoring crediticio).
- Ausencia de métricas publicadas: sin cifras de rendimiento (AUC, calibración, disparidad) no es posible evaluar la calidad predictiva del artefacto.
- Fecha de creación posterior a la actual según el registro (2026-10-31): conviene verificar la vigencia y procedencia de los metadatos antes de citar el recurso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdavidprivacy/limitwise-model
- Dataset de entrenamiento: https://huggingface.co/datasets/drdavidprivacy/limitwise-data
- Case packs del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/limitwise
