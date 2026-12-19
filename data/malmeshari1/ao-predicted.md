# malmeshari1/ao-predicted

## Resumen

AO Predicted es un clasificador tabular basado en un ensamblado apilado (stacking) que predice obstruccion airflow post-broncodilatador (post-BD) a partir de espirometria pre-broncodilatadora y datos demograficos basicos. Lo desarrolla el usuario malmeshari1 y se publica en Hugging Face bajo el pipeline `tabular-classification` con la libreria scikit-learn. Su proposito es servir como herramienta de cribado para decidir que pacientes deberian someterse a una prueba post-BD completa en entornos donde ese acceso es limitado.

El modelo consume 18 caracteristicas: puntuaciones z pre-BD de FEV1, FVC, FEV1/FVC y FEF25-75% calculadas con las ecuaciones de referencia GLI-2012 mediante el paquete `pyspiro`, junto con tabaquismo, edad, IMC, sexo, altura y nueve terminos de interaccion generados. La salida es una probabilidad de obstruccion que se clasifica como positiva cuando supera el umbral 0,428, elegido mediante el indice de Youden sobre predicciones out-of-fold.

Es relevante por su enfoque practico de cribado clinico con un modelo ligero (repo de 0,0 GB, formato joblib) y por su transparencia metodologica: documenta datos de entrenamiento (NHANES ciclos E-G, 2007-2012, n=1.300), metricas de test y limitaciones. No es un dispositivo diagnostico ni ha sido validado externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado apilado (stacking) con meta-aprendiz logistico Lasso sobre Random Forest, regresion logistica, RBF-SVM, XGBoost, LightGBM, KNN y regresion logistica elastic-net; calibracion isotonica |
| Parametros totales | no disponible (modelo tabular, no neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular, 18 caracteristicas de entrada) |
| Tipos de cuantizacion | no disponible (formato joblib; no aplica cuantizacion de pesos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib (pickle de scikit-learn); requiere scikit-learn exactamente 1.5.2 |

## Arquitectura y entrenamiento

El modelo es un ensamblado apilado con meta-aprendiz de regresion logistica con regularizacion Lasso, entrenado con validacion cruzada de 5 pliegues. Los modelos base son Random Forest, regresion logistica, SVM con kernel RBF, XGBoost, LightGBM, KNN y regresion logistica elastic-net. Los hiperparametros de Random Forest, XGBoost y LightGBM se ajustaron mediante busqueda aleatoria (randomized search). Las probabilidades se calibraron con calibracion isotonica y el artefacto final es `ensemble.joblib`.

Los datos de entrenamiento provienen de los ciclos continuos E-G de NHANES (2007-2012) de participantes con examen de espirometria pre y post-BD completo. Tras eliminar filas con valores faltantes quedaron n=1.300 casos, con un 30% positivos, divididos 80/20 de forma estratificada con semilla 1988 (1.040 de entrenamiento y 260 de test). La etiqueta es un z-score de FEV1/FVC post-BD menor o igual a -1,645 (limite inferior de la normalidad GLI-2012). La etnia solo interviene a traves de las ecuaciones de referencia GLI-2012, no como caracteristica del modelo.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de obstruccion airflow post-BD a partir de 18 caracteristicas pre-BD.
- Calculo implicito de puntuaciones z GLI-2012 mediante `pyspiro` en el flujo de inferencia (`code/serve.py`).
- Umbral de decision configurable mediante `threshold.json` (valor por defecto 0,428).
- Salida calibrada (calibracion isotonica) que permite interpretar la probabilidad como tal.
- Soporte de integracion como servidor de inferencia FastAPI (`code/serve.py`).
- Reproducibilidad del entrenamiento mediante `code/train.py`.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo tabular puro.

## Casos de uso

- Cribado clinico en atencion primaria: dado un paciente con espirometria pre-BD y datos demograficos, el modelo estima la probabilidad de obstruccion post-BD para priorizar quien debe recibir la prueba completa cuando el acceso a espirometria post-BD es limitado.
- Triaje en programas de salud respiratoria: con un umbral ajustable (0,428 por defecto), permite seleccionar pacientes de alto riesgo para derivacion, usando la sensibilidad (0,875) y el VPN (0,931) documentados para reducir falsos negativos.
- Integracion en servidores de inferencia: el artefacto `code/serve.py` basado en FastAPI permite exponer el modelo como API REST para sistemas de historia clinica electronica.
- Investigacion epidemiologica: reproduccion de analisis sobre cohortes con datos tipo NHANES usando `code/train.py` y las caracteristicas documentadas.
- Herramienta de formacion clinica: sirve para ilustrar la relacion entre parametros espirometricos pre-BD y obstruccion post-BD con un modelo interpretable en su flujo (z-scores + interacciones).
- Evaluacion comparativa de modelos tabulares: los resultados de todos los modelos base estan en `model_comparison.csv`, lo que permite usar el repositorio como referencia metodologica para ensamblados apilados en datos clinicos.

## Benchmarks y rendimiento

Resultados en test (n=260, umbral 0,428):

| Metrica | Valor |
|---|---|
| AUC | 0,936 |
| Sensibilidad | 0,875 |
| Especificidad | 0,829 |
| VPP | 0,716 |
| VPN | 0,931 |
| Kappa de Cohen | 0,666 |

El autor advierte que, con 260 casos de test, los intervalos de confianza son amplios y estos valores deben tratarse como indicativos, no definitivos. Los resultados de todos los modelos base estan en `model_comparison.csv`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU (tamano del repo 0,0 GB).
- GPU recomendadas: no necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: si, al ser un ensemble de scikit-learn en formato joblib.
- Opciones de despliegue: servidor FastAPI incluido (`code/serve.py`), carga directa con `joblib.load` y `huggingface_hub`, o integracion en pipelines de Python con scikit-learn 1.5.2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El repositorio incluye `model_comparison.csv` con los resultados de los modelos base del propio ensamblado (Random Forest, regresion logistica, RBF-SVM, XGBoost, LightGBM, KNN y elastic-net), pero no se proporcionan datos de esos resultados en la informacion disponible para construir la tabla comparativa.

## Limitaciones y advertencias

- No es un dispositivo diagnostico: el diagnostico de EPOC requiere espirometria post-BD interpretada por un clinico licenciado (GOLD). El modelo no debe usarse para tomar decisiones clinicas.
- Sin validacion externa ni prospectiva; el rendimiento fuera de la poblacion estadounidense de NHANES es desconocido.
- Muestra pequena (n=1.300 total, 260 en test), con intervalos de confianza amplios en las metricas.
- La etnia solo se usa a traves de las ecuaciones de referencia GLI-2012, no como caracteristica del modelo.
- Se asume la calidad de la espirometria pre-BD (aceptabilidad y repetibilidad); no se comprueba.
- Los archivos `.joblib` son pickles: solo deben cargarse archivos de confianza, en este caso del repositorio del autor.
- Licencia no disponible: no se especifican restricciones ni permisos de uso comercial.
- Requiere scikit-learn exactamente 1.5.2, lo que puede generar problemas de compatibilidad en entornos con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malmeshari1/ao-predicted
- NHANES (CDC/NCHS): datos publicos de uso de EE. UU. referenciados en la model card
- Ecuaciones de referencia GLI-2012: Quanjer PH et al., Eur Respir J 2012;40:1324-43 (referencia bibliografica citada en la model card)
- Paquete `pyspiro`: citado en la model card para el calculo de z-scores GLI-2012 (sin URL proporcionada)
