# lisyaoran15/test_corp_rating_lending_hub

## Resumen

El artefacto `lisyaoran15/test_corp_rating_lending_hub` es un modelo MLflow de clasificación tabular publicado como demostración de despliegue de un pipeline de scoring crediticio corporativo (KHDN, "khách hàng doanh nghiệp" en vietnamita). No es un modelo de lenguaje ni un transformer generativo: es un ensemble de modelos XGBoost seguidos de regresión logística, empaquetado con el flavor `python_function` de MLflow y distribuido junto con un motor de reglas y un bundle de datos en JSON con verificación de integridad mediante sha256.

El autor declara de forma explícita que tanto los datos como el modelo son completamente sintéticos y generados de forma aleatoria. La PD (probabilidad de impago), la puntuación de 0 a 100 y las decisiones APPROVE/REFER/DECLINE no tienen validez crediticia y no deben usarse para ninguna decisión real. El repositorio existe únicamente para ilustrar cómo desplegar una lógica de negocio multicapa (modelos financiero, no financiero y de facilidad, más reglas de negocio y overrides) bajo el estándar de empaquetado de MLflow.

Por su naturaleza, la ficha se centra en el pipeline de scoring y en su operativa de despliegue (Python, servidor REST y Docker), no en capacidades lingüísticas. No hay información sobre idiomas soportados, benchmarks públicos ni comparativas con otros modelos de scoring.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble tabular: XGBoost (hojas one-hot) -> regresión logística -> calibración a PD TTC, más motor de reglas y overrides |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entradas y salidas en vietnamita e inglés en la documentación) |
| Licencia | other |
| Formato de pesos | bundle JSON dentro del artefacto MLflow (`python_function`, `loader_module`, sin pickle); artefactos `MLmodel`, `conda.yaml`, `python_env.yaml`, `requirements.txt` |

## Arquitectura y entrenamiento

El pipeline consta de tres capas de modelado. La primera transforma estados financieros brutos (años X y X-1) en 15 variables financieras mediante fórmulas declarativas y alimenta un modelo financiero; en paralelo, un modelo no financiero consume 24 variables no financieras, datos fiscales y el grupo de clientes relacionados. La segunda capa toma el logit de PD de la primera capa más 8 variables del préstamo y produce la PD final (0-1) mediante un modelo de facilidad. Cada modelo de nivel 1 y de facilidad se compone de XGBoost, cuyas hojas se codifican con one-hot, seguido de una regresión logística y una conversión a PD a largo plazo (TTC).

Sobre la PD se aplican reglas de negocio ("ground rules"): ámbito de producto, frescura de la calificación interna (XHTD), señales duras (impagos fiscales, clientes relacionados, CIC) y banderas de debilidad financiera. La PD se convierte en una puntuación de 0 a 100 mediante log-odds con PDO=10 y PD del 3 % anclada a 50 puntos. Los umbrales de demostración del escenario A son APPROVE si PD < 2 %, DECLINE si PD >= 5 % y REFER en el resto. Existen mecanismos de estrechamiento (approve -> refer) y de aflojamiento (decline -> refer, bloqueado si hay señales duras). No se documentan datos de entrenamiento reales, número de tokens ni procesos de RLHF/DPO, ya que los datos son sintéticos.

## Capacidades

- Clasificación tabular de solicitudes de crédito corporativo con salida de PD, puntuación 0-100 y decisión.
- Descomposición de la PD en componentes financiera y no financiera (`pd_financial`, `pd_nonfinancial`).
- Aplicación de reglas de negocio y overrides con traza de decisión (`decision_trail`, `override`).
- Identificación de señales duras (`hard_signals`) y banderas de primer nivel (`tier1_flags`).
- Listado de los principales factores de riesgo (`top_risk_drivers`).
- Emisión de advertencias (`warnings`) y manejo de valores ausentes con `null` en JSON.
- Integridad del bundle: rechazo de carga si el sha256 no coincide tras una edición manual.
- Despliegue como modelo MLflow `pyfunc` (Python), servidor REST en `/invocations` y contenedor Docker.

## Casos de uso

- Demostración de despliegue de scoring crediticio: sirve para mostrar a un equipo cómo empaquetar un pipeline multicapa bajo MLflow y validarlo con `test_deploy.py` comparando contra `sample_output.csv`.
- Pruebas de integración de API de scoring: el endpoint REST con `dataframe_split` permite validar contratos de entrada y salida antes de conectar el sistema real.
- Formación de equipos de riesgo: el `decision_trail` y los `top_risk_drivers` ilustran cómo explicar una decisión de crédito sin exponer datos reales.
- Validación de reglas de negocio: los escenarios de estrechamiento y aflojamiento permiten probar la lógica de overrides y el bloqueo por señales duras.
- Pruebas de regresión de pipelines: el bundle con sha256 y los ejemplos de entrada/salida permiten detectar cambios no deseados en fórmulas o umbrales.
- Entorno de desarrollo sin datos sensibles: al ser sintético, se puede usar en demos, talleres y entornos de staging sin riesgo de privacidad.
- Prueba de contenedores en CI/CD: el comando `mlflow models build-docker` permite validar la imagen y el endpoint antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo tabular con XGBoost y regresión logística, la huella de memoria es reducida y no requiere GPU.
- GPU recomendadas: no aplica; la inferencia puede ejecutarse en CPU.
- Cabe en GPU de consumo: no aplica (no requiere GPU).
- Opciones de despliegue: `mlflow.pyfunc` en Python, `mlflow models serve` (REST) y `mlflow models build-docker` (Docker).
- Latencia y throughput estimados: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (scoring crediticio tabular empaquetado en MLflow) en la información disponible.

## Limitaciones y advertencias

- Datos y modelo completamente sintéticos: la PD, la puntuación y las decisiones no tienen significado crediticio y no deben usarse para decisiones reales.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso, incluido el comercial.
- No se documentan sesgos conocidos, pero al ser datos aleatorios no representan distribuciones reales de cartera.
- Riesgo de alucinación no aplica; el riesgo relevante es el de sobreinterpretar las salidas como si fueran válidas.
- El esquema de entrada exige columnas concretas; las columnas ausentes deben dejarse vacías y los tipos numéricos deben ser float al invocar desde Python.
- El bundle JSON se rechaza si se modifica sin recalcular el sha256.
- No hay información sobre idiomas soportados ni sobre rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lisyaoran15/test_corp_rating_lending_hub
