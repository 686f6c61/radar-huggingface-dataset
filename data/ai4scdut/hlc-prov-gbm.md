# AI4SCDUT/hlc-prov-gbm

## Resumen

HLC-Prov GBM es un conjunto de modelos de gradient boosting (XGBoost) desarrollados por AI4SCDUT para predecir log10 K_AW, la constante adimensional de partición aire-agua (constante de Henry) a 298,15 K, a partir de la estructura molecular. Acompaña al estudio *Model-Derived Values Dominate the Henry's Law Record and Are Inherited by Machine Learning* y se despliega en el espacio Henry's Law Provenance Explorer. El problema que resuelve es la estimación rápida de una propiedad fisicoquímica clave para evaluar el destino ambiental y la volatilidad de compuestos químicos cuando no existen mediciones experimentales.

El modelo se entrena con etiquetas derivadas de la recopilación de constantes de Henry versión 5.0.0 de Sander (2023). Se publican dos variantes: una entrenada con etiquetas experimentales (mediana de valores derivados de experimentos de 2.552 compuestos, 992 con medición original) y otra entrenada con estimaciones de modelos (5.467 compuestos), esta última solo para comparación. La relevancia actual radica en que incorpora intervalos de predicción conscientes de la distancia estructural mediante predicción conformal, una práctica poco común en modelos QSPR tabulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (XGBoost) |
| Parametros totales | no disponible (no se informa del número de árboles ni de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de 2.260 características por molécula) |
| Tipos de cuantizacion | no disponible (los ficheros `.ubj` y `.json` son formatos nativos de XGBoost, no cuantizaciones) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | UBJSON (`.ubj`) para Python y JSON compacto (`.json`) para JavaScript en navegador |

## Arquitectura y entrenamiento

Se trata de un ensemble de árboles de decisión potenciados por gradiente implementado con XGBoost, no de una red neuronal. La entrada es un vector de 2.260 características por molécula: 212 descriptores 2D de RDKit (versión 2025.03.6, nombres en `feature_spec.json`) seguidos de 2.048 características de conteo Morgan (radio 2, conteos limitados a 255), calculadas sobre la estructura neutralizada. Las variantes para navegador usan 43 descriptores de RDKit truncados a cinco decimales más los bits Morgan, con el mismo número de características.

El entrenamiento se realiza con etiquetas agregadas de la recopilación de Sander: para el modelo experimental, la mediana de valores derivados de experimentos (categorías M, L, V, R y T) de 2.552 compuestos; para el modelo de estimaciones, la mediana de estimaciones de modelos (categorías Q y E) de 5.467 compuestos. Se publican cinco semillas para el modelo experimental (`gbm_experimental_seed0..4.ubj`, que deben promediarse) y tres para el de estimaciones (`gbm_estimates_seed0..2.ubj`). La innovación técnica destacable es la calibración de intervalos conformales por bins de similitud máxima de Tanimoto (huellas Morgan) frente al conjunto de entrenamiento experimental, con el cuantil global como suelo, validados con productos químicos excluidos de la calibración.

## Capacidades

- Predicción de log10 K_AW (constante de Henry adimensional) a 298,15 K a partir de estructura molecular.
- Regresión tabular sobre características moleculares (descriptores RDKit y huellas Morgan).
- Estimación de incertidumbre mediante intervalos conformales conscientes de la distancia estructural (niveles 50, 68, 90 y 95 %).
- Inferencia en navegador con JavaScript, reproduciendo las predicciones de Python con una diferencia inferior a 5e-6 unidades logarítmicas.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües; es un modelo numérico especializado.

## Casos de uso

- Cribado ambiental de compuestos sin mediciones: el modelo experimental estima la volatilidad y el reparto aire-agua de moléculas candidatas para priorizar qué sustancias requieren medición experimental, usando los intervalos conformales para descartar predicciones con incertidumbre excesiva.
- Evaluación de riesgo de contaminantes atmosféricos: permite calcular la tendencia de un compuesto a particionar entre agua y aire a 298 K, dato necesario en modelos de transporte y destino ambiental.
- Exploración interactiva en navegador: la variante web integrada en el Henry's Law Provenance Explorer permite a investigadores consultar predicciones y procedencia de datos sin instalar Python ni RDKit.
- Auditoría de sesgo en bases de datos de constantes de Henry: el modelo entrenado con estimaciones sirve para cuantificar cuánto sesgo sistemático heredan las bases de datos que mezclan valores medidos y estimados.
- Análisis de novedad estructural: combinando la similitud de Tanimoto con el conjunto de entrenamiento y los intervalos conformales, se identifican regiones químicas donde las predicciones son poco fiables.
- Docencia e investigación en química ambiental: como ejemplo reproducible de QSPR con incertidumbre calibrada y código de featurización abierto.

## Benchmarks y rendimiento

| Split | RMSE (unidades log) |
|---|---|
| Aleatorio (5 folds x 3 semillas) | 0,78 |
| Clústeres estructurales (Butina, 5 folds x 3 semillas) | 0,94 |
| Temporal (entrenado con datos anteriores a 2005, probado en 164 compuestos medidos después) | 1,85 |
| Variante navegador, aleatorio | 0,86 |
| Variante navegador, clústeres | 1,03 |
| Variante navegador, temporal | 1,76 |

La desviación de una medición individual respecto a las demás mediciones del mismo compuesto es de 0,12 unidades log (mediana) y 0,46 (raíz cuadrática media, con cola pesada), por lo que el ruido de etiquetas explica solo parte del error. Cobertura de los intervalos conformales al 90 % nominal: 73 % (66-80 %) en el split temporal con 164 compuestos; 82 % (63-100 %) en los 17 compuestos más novedosos (similitud inferior a 0,3); 94 % en el split aleatorio con 992 compuestos. En la variante navegador: 73 %, 80 % y 92 % respectivamente.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU y el tamaño del repositorio es de 0,0 GB según Hugging Face.
- GPU recomendadas: no necesaria; el modelo es un ensemble de árboles XGBoost de bajo coste computacional.
- Cabe en cualquier CPU consumer; también se ejecuta en navegador mediante la variante JavaScript.
- Opciones de despliegue: XGBoost en Python (carga de ficheros `.ubj` con `xgb.Booster`), integración en el Space de Hugging Face y ejecución en navegador con los ficheros `.json`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos QSPR de constantes de Henry en la información disponible. Como referencia de categoría, este modelo compite con correlaciones empíricas de grupo y con otros modelos QSPR tabulares, pero no se dispone de datos comparativos publicados en la ficha.

## Limitaciones y advertencias

- Entrenado con constantes intrínsecas en agua pura a 298 K; no es válido para sales, otras temperaturas ni la distribución efectiva (dependiente del pH) de compuestos ionizables. Para ácidos y bases, las predicciones se refieren a la molécula neutra.
- Alrededor del 61 % de los compuestos de entrenamiento carecen de medición original; sus etiquetas provienen de revisiones, presión de vapor y solubilidad, o recálculos, con posibles errores sistemáticos en compuestos hidrófobos y de baja volatilidad.
- Solo cubre moléculas orgánicas neutras con H, B, C, N, O, F, Si, P, S, Cl, Br e I.
- Los compuestos multifuncionales alejados de la química medida pueden presentar errores de varias unidades log; los intervalos se ensanchan, pero la cobertura bajo cambio temporal quedó por debajo del nominal.
- El modelo entrenado con estimaciones hereda los errores sistemáticos de los estimadores que generaron sus etiquetas y no se recomienda para uso predictivo.
- La cobertura de los intervalos conformales bajo cambio temporal es inferior al 90 % nominal; deben tratarse como nominales.
- La licencia CC BY 4.0 permite uso comercial con atribución; los datos de entrenamiento derivan de la recopilación de Sander (2023), que debe citarse junto con el estudio.
- El uso de una versión de RDKit distinta de 2025.03.6 puede alterar los valores de los descriptores y, por tanto, las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI4SCDUT/hlc-prov-gbm
- Dataset: https://huggingface.co/datasets/AI4SCDUT/hlc-prov
- Henry's Law Provenance Explorer (Space): https://huggingface.co/spaces/AI4SCDUT/hlc-provenance-explorer
- Estudio asociado: *Model-Derived Values Dominate the Henry's Law Record and Are Inherited by Machine Learning*
- Recopilación de constantes de Henry: Sander, R., *Atmos. Chem. Phys.* 2023, 23, 10901-12440 (CC BY 4.0)
