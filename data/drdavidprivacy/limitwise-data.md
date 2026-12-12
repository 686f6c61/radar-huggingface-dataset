# drdavidprivacy/limitwise-data

## Resumen

LimitWise v2 es un clasificador tabular basado en regresión logística, publicado en Hugging Face por el usuario drdavidprivacy como artefacto didáctico del "AI Governance Practicum" (Track 1). No es un modelo de lenguaje ni una red neuronal profunda: es un `Pipeline` de scikit-learn serializado en formato pickle que predice el riesgo de impago de pago en el siguiente ciclo de extracto para cuentas de tarjeta abiertas. El modelo se presenta como el ejemplo firmado por el Chief AI Officer de la organización ficticia Corvana Bank en la semana 6 del curso, con el objetivo de servir como plantilla de model card y de gobernanza de IA.

La relevancia del repositorio es formativa y metodológica, no de rendimiento: ilustra un flujo completo de mitigación de sesgo con Fairlearn (`CorrelationRemover` sobre sexo, edad, estado civil y educación), calibración isotónica, y trazabilidad mediante hashes SHA-256 de los artefactos. El modelo v2 se entrena sobre 93 columnas tras eliminar los cuatro campos demográficos, frente a las 98 columnas de v1, y se sirve mediante un Space de Hugging Face.

El tamaño del repositorio es de 0,0 GB y los artefactos principales pesan 18.636 bytes (`limitwise_v2.pkl`) y 89.015 bytes (`limitwise_v2_recalibrated.pkl`). La licencia es CC-BY-4.0 y el autor advierte explícitamente que el uso es educativo y no apto para decisiones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn `Pipeline`), regularizacion C = 0.1, class weights balanceados, entradas escaladas |
| Parametros totales | no disponible (modelo lineal; coeficientes en `limitwise_v2_Inside.csv`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (pesos en pickle de scikit-learn) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pkl` (pickle de scikit-learn 1.9.1); coeficientes legibles en CSV |
| Version de scikit-learn requerida | 1.9.1 (el modelo no carga en otra version, por diseno) |
| Version de fairlearn | 0.15.0 |
| Numero de features (v2) | 93 columnas tras eliminar 4 campos demograficos (v1: 98 columnas desde 27 entradas) |
| Pipeline de Hugging Face | tabular-classification |

## Arquitectura y entrenamiento

El modelo es una regresion logistica con regularizacion L2 (C = 0.1), pesos de clase balanceados y entradas estandarizadas, encapsulada en un `Pipeline` de scikit-learn. El preprocesamiento incluye el relleno con la mediana de entrenamiento del ratio de pago para las 3.175 cuentas sin saldo previo, un `CorrelationRemover` de Fairlearn ajustado sobre las filas de entrenamiento contra sexo, edad, estado civil y educacion, un escalador y una recalibracion isotonica (curva monotona ajustada sobre predicciones de validacion cruzada en las filas de entrenamiento). El `CorrelationRemover` elimina de cada entrada la parte que covaria con los cuatro campos demograficos y despues descarta esos campos, de modo que el modelo nunca los ve.

Los datos de entrenamiento provienen del fichero de trabajo remediado en `drdavidprivacy/limitwise-data`, enlazado a su vez desde `drdavidprivacy/practicum-case-packs`. No se especifica en la informacion disponible el numero de filas de entrenamiento, la composicion del dataset ni si hubo validacion cruzada mas alla de la usada para la calibracion isotonica. La innovacion tecnica destacable no es arquitectonica sino de gobernanza: separacion de artefactos v1 y v2 con hashes SHA-256, versionado estricto de dependencias y una model card orientada a auditoria con secciones de factores, uso previsto y verificaciones de calibracion y cobertura de razones.

## Capacidades

- Clasificacion tabular binaria: estima la probabilidad de impago de pago en el siguiente ciclo de extracto para cuentas de tarjeta abiertas.
- Ranking de cuentas por riesgo dentro de cada ciclo de extracto, para priorizar atencion humana.
- Mitigacion de sesgo integrada en el pipeline mediante `CorrelationRemover` de Fairlearn sobre cuatro atributos protegidos.
- Calibracion de probabilidades mediante regresion isotonica, con verificacion documentada en la seccion 7 de la model card.
- Trazabilidad de artefactos: hashes SHA-256 publicados para v1 y v2, y coeficientes exportados a CSV legible.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; es un modelo estrictamente tabular y monoproposito.

## Casos de uso

- Docencia en gobernanza de IA: el repositorio sirve como plantilla completa de model card, con secciones de factores, uso previsto, mitigacion y verificaciones, para que estudiantes la sustituyan por la suya.
- Auditoria de sesgo en scoring crediticio: el pipeline con `CorrelationRemover` demuestra como eliminar la influencia de sexo, edad, estado civil y educacion antes del ajuste, y como documentar la decision.
- Verificacion de calibracion en produccion: la recalibracion isotonica y la comprobacion de la seccion 7 sirven de referencia para validar que una probabilidad estimada sea interpretable como probabilidad real de impago.
- Reproducibilidad de artefactos: los hashes SHA-256 y la fijacion de scikit-learn 1.9.1 permiten montar un control de integridad en un pipeline de CI que rechace artefactos alterados o entornos con versiones distintas.
- Simulacion de flujos de aprobacion: el modelo ilustra el ciclo v1 (campeon ratificado) frente a v2 (recomendado para firma) y las compuertas de uso ("use gate") que bloquean acciones automatizadas hasta pasar las comprobaciones.
- Prototipado de sistemas de alerta temprana: con datos tabulares propios, el mismo pipeline (relleno por mediana, `CorrelationRemover`, escalado, regresion logistica, calibracion isotonica) puede adaptarse como base para modelos de alerta temprana en otros dominios de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la comprobacion de calibracion pasa en la seccion 7 del cuaderno de evaluacion, pero no se incluyen metricas numericas (AUC, F1, Brier score, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo es lineal y los artefactos pesan entre 18 KB y 89 KB.
- GPU recomendadas: no se requiere GPU; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el cuello de botella es la version de scikit-learn (1.9.1) y fairlearn (0.15.0), no el hardware.
- Opciones de despliegue: serializacion pickle cargada con scikit-learn 1.9.1; el autor lo sirve mediante un Space de Hugging Face (`drdavidprivacy/limitwise`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (regresion logistica sobre 93 columnas) se espera latencia de microsegundos a milisegundos por fila en CPU, aunque no se aporta ninguna medicion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (scoring tabular con mitigacion de sesgo y calibracion) ni datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso exclusivamente educativo: el autor declara que la organizacion, el sistema y las personas son ficticios y que el modelo no debe usarse para decisiones reales.
- El modelo no carga en versiones de scikit-learn distintas de 1.9.1, por diseno; esto rompe la portabilidad y exige fijar el entorno con precision.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreinterpretacion: una puntuacion no es la probabilidad de impago de un titular hasta que la comprobacion de calibracion pasa en la version firmada.
- Sesgos conocidos: el pipeline mitiga la influencia de sexo, edad, estado civil y educacion mediante `CorrelationRemover`, pero no se documentan en la informacion disponible evaluaciones de paridad, equalized odds ni otras metricas de fairness posteriores a la mitigacion.
- Limitaciones de contexto e idioma: no aplica, al ser un modelo tabular sin entrada de texto; los campos de idioma no estan disponibles.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero la advertencia del autor y el caracter ficticio del caso desaconsejan cualquier uso en produccion real.
- Compuertas de uso cerradas: la model card indica que no se ha aprobado ninguna fase posterior a la preventiva (llamadas de alcance y ofertas de dificultad con revision humana); acciones como reducir lineas, bloquear autorizaciones o cerrar cuentas quedan fuera de alcance.
- Dependencia de datos publicos y de un fichero de trabajo remediado concreto; no se documenta la composicion del dataset ni el numero de filas de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdavidprivacy/limitwise-data
- Dataset de trabajo: https://huggingface.co/datasets/drdavidprivacy/limitwise-data
- Case packs del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de demostracion: https://huggingface.co/spaces/drdavidprivacy/limitwise
- Model card en PDF: `Model-Card_Becker-exemplar.pdf` (incluido en el repositorio)
- Coeficientes legibles: `limitwise_v2_Inside.csv` (incluido en el repositorio)
