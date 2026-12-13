# anurag2004/cross-cohort-heart-disease

## Resumen

`cross-cohort-heart-disease` es un conjunto de pipelines de scikit-learn congelados, publicados por Kanhaiya Kumar Sahani, Anurag Kumar Ojha y Asad Khan (Galgotias College of Engineering and Technology, Greater Noida) junto con el articulo *Cross-Cohort Heart Disease Detection Using Interpretable and Calibration-Aware Machine Learning* (I3CSET-2026, Track 7). No es un modelo de lenguaje ni una red neuronal: son clasificadores tabulares binarios que estiman la probabilidad de enfermedad arterial coronaria angiografica a partir de 10 o 13 variables clinicas del dataset UCI Heart Disease.

El objetivo del trabajo es evaluar la transferibilidad entre cohortes: el modelo se entrena una sola vez con los 303 registros de Cleveland y se congela, para despues aplicarse sin reentrenamiento sobre Hungary (294), Switzerland (123) y Long Beach VA (200). El modelo principal es una regresion logistica L2 con 10 predictores "portables" (los disponibles en las cuatro cohortes), y se compara con un random forest de 500 arboles y con variantes de 13 predictores.

Su relevancia es metodologica mas que de producto: documenta con intervalos de confianza bootstrap, Brier score y parametros de calibracion (intercept y slope) que la capacidad de ranking se transfiere solo parcialmente y que la calibracion no se transfiere en absoluto. Es un ejemplo util de validacion externa honesta, publicado como artefactos reproducibles con manifiesto de ejecucion (semilla, versiones de paquetes, hashes de datos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipelines de scikit-learn: regresion logistica L2 (liblinear, C=1) y random forest (500 arboles, profundidad 5, hoja minima 5), con imputacion, escalado y one-hot encoding integrados |
| Parametros totales | No disponible (modelos tabulares; el random forest tiene 500 arboles, la logistica 10 o 13 coeficientes mas intercept) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 10 o 13 columnas por registro) |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.joblib` (objetos `Pipeline` serializados de scikit-learn 1.9.1) |

## Arquitectura y entrenamiento

Cada archivo `.joblib` es un `Pipeline` completo de scikit-learn que encadena imputacion (medianas o modas de Cleveland para valores ausentes), escalado, codificacion one-hot de variables categoricas y el clasificador final. Se ajusto una unica vez sobre los 303 registros de Cleveland (45,9 % con enfermedad) y se congelo; no se reajusto en las cohortes externas. El desbalanceo no se trato con sobremuestreo ni ponderacion de clases, y no se realizo busqueda de hiperparametros.

La validacion interna emplea validacion cruzada estratificada de 5 pliegues repetida 10 veces, con el preprocesamiento ajustado dentro de cada pliegue para evitar fuga de informacion. El desenlace es enfermedad coronaria angiografica (`num` > 0, al menos 50 % de estenosis). Los intervalos de confianza se obtienen con 2000 remuestreos bootstrap. El repositorio incluye `run_manifest.json` con semilla, versiones de paquetes y hashes de los datos de la ejecucion, lo que permite reproducir los artefactos.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de enfermedad coronaria a partir de 10 variables portables (edad, presion arterial en reposo, colesterol, frecuencia cardiaca maxima, oldpeak, sexo, tipo de dolor toracico, glucemia en ayunas, electrocardiograma en reposo y angina inducida por ejercicio).
- Variante ampliada de 13 predictores que anade `slope`, `ca` y `thal`, con mayor dependencia de la cohorte de origen.
- Gestion de valores ausentes: acepta `NaN` y los imputa con medianas o modas de Cleveland.
- Salida calibrada en origen: `predict_proba` devuelve probabilidades, acompanadas de metricas de calibracion (Brier, intercept, slope) en la model card.
- Interpretabilidad directa en la variante logistica: coeficientes inspeccionables por predictor.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion metodologica sobre validacion externa: usar los pipelines congelados como referencia reproducible para comparar tecnicas de recalibracion (Platt scaling, regresion isotonica) sobre las cohortes de Hungary, Switzerland y Long Beach VA.
- Docencia en ciencia de datos clinica: el par logistico/random forest con y sin predictores portables sirve para ilustrar fuga de informacion, seleccion de variables y el impacto de la calibracion en un caso real con 617 registros externos.
- Prototipado de calculadoras de riesgo: la demo de Hugging Face Spaces muestra como exponer `predict_proba` en una interfaz de calculadora, util como plantilla para aplicaciones de triaje no clinico.
- Analisis de sesgo por subgrupos: la diferencia de sensibilidad externa (0,400 en mujeres frente a 0,754 en hombres) permite practicar auditorias de equidad, aunque el propio autor advierte que solo 25 mujeres externas tenian enfermedad.
- Benchmark de pipelines tabulares: comparar el rendimiento de la logistica L2 frente al random forest en regimen de baja dimensionalidad y muestra pequena (303 registros) con datos de dominio publico.
- Integracion en cuadernos de analisis retrospectivo: cargar el `.joblib` con `hf_hub_download` y `joblib.load` para puntuar cohortes historicas propias y estudiar la deriva de calibracion entre centros.

## Benchmarks y rendimiento

Resultados publicados para el modelo logistico portable (punto de corte 0,50; IC del 95 % por bootstrap con 2000 remuestreos):

| Evaluacion | Registros | AUC (IC 95 %) | Brier | Sensibilidad | Especificidad | Intercept cal. | Slope cal. |
|---|---|---|---|---|---|---|---|
| Cleveland (VC interna) | 303 | 0,875 (0,835–0,913) | 0,143 | 0,755 | 0,841 | −0,046 | 0,972 |
| Hungary | 294 | 0,877 (0,832–0,919) | 0,135 | 0,783 | 0,814 | −0,551 | 0,909 |
| Switzerland | 123 | 0,766 (0,620–0,899) | 0,267 | 0,609 | 0,625 | 2,968 | 0,585 |
| Long Beach VA | 200 | 0,722 (0,642–0,797) | 0,188 | 0,785 | 0,529 | 0,664 | 0,488 |
| Externo agrupado | 617 | 0,815 (0,780–0,848) | 0,179 | 0,730 | 0,749 | 0,405 | 0,702 |

No se han publicado en la informacion disponible resultados del random forest ni de las variantes de 13 predictores, ni comparaciones con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: los pipelines de scikit-learn no requieren GPU; un solo nucleo basta para puntuar registros individuales y un portatil convencional procesa las 617 filas externas en menos de un segundo.
- Memoria: el repositorio ocupa 0,0 GB; el random forest de 500 arboles de profundidad 5 es el artefacto mas pesado y cabe holgadamente en menos de 100 MB de RAM.
- GPU recomendadas: no aplica; no hay soporte de aceleracion por GPU en estos artefactos.
- Despliegue: `joblib` + scikit-learn 1.9.1 (version indicada en `run_manifest.json`), servible mediante FastAPI, Flask o Gradio; la demo oficial usa Hugging Face Spaces.
- Latencia y throughput: no se han publicado mediciones; por la naturaleza del modelo (regresion logistica de 10 coeficientes) la latencia por peticion es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Predictores | Cohorte de entrenamiento | AUC externo agrupado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (logistica portable) | Regresion logistica L2 | 10 | Cleveland (303) | 0,815 | CC BY 4.0 | Hugging Face + GitHub |
| Este modelo (random forest portable) | Random forest | 10 | Cleveland (303) | No disponible | CC BY 4.0 | Hugging Face + GitHub |
| Este modelo (logistica completa) | Regresion logistica L2 | 13 | Cleveland (303) | No disponible | CC BY 4.0 | Hugging Face + GitHub |
| Framingham Risk Score | Ecuacion de riesgo clinico | Factores clasicos (edad, sexo, colesterol, tabaco, presion) | Framingham | No disponible en esta ficha | Uso clinico publico | Publicaciones clinicas |

No se dispone de comparaciones directas con otros modelos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion sobre un benchmark de 1988; el propio autor indica explicitamente que no es apto para uso clinico.
- La calibracion no se transfiere: en la cohorte suiza (93,5 % de prevalencia) el riesgo se subestima gravemente (intercept 2,968, slope 0,585). Es obligatorio recalibrar con datos locales antes de cualquier uso en un centro nuevo.
- Los pacientes ya habian sido derivados a angiografia, por lo que no es una herramienta de cribado poblacional.
- Sensibilidad externa de 0,400 en mujeres frente a 0,754 en hombres; solo 25 mujeres externas tenian enfermedad, de modo que es una senal de alerta, no una prueba de sesgo.
- Sin datos de etnia ni nivel socioeconomico y sin validacion prospectiva.
- Rendimiento externo desigual: AUC 0,722 en Long Beach VA y 0,766 en Switzerland frente a 0,877 en Hungary.
- La variante de 13 predictores depende de variables no disponibles en todas las cohortes, lo que limita su portabilidad.
- Cargar archivos `.joblib` de fuentes no confiables es un riesgo de seguridad por deserializacion; usar solo los artefactos del repositorio oficial y la version de scikit-learn indicada en el manifiesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anurag2004/cross-cohort-heart-disease
- Demo y calculadora de riesgo: https://huggingface.co/spaces/anurag2004/cross-cohort-heart-disease
- Codigo, datos y resultados completos: https://github.com/intojhanurag/cross-cohort-heart-disease
- Dataset UCI Heart Disease: https://doi.org/10.24432/C52P4X
