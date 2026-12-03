# Kendrick921/polyevo-mmpolymer

## Resumen

PolyEvo MMPolymer es un conjunto de checkpoints de modelos surrogate (predictores) entrenados para el estudio de diseño inverso de polímeros denominado GA-MMPolymer, centrado en el desarrollo de dielectricos polimericos termicamente estables y de baja constante dielectrica (low-k). No es un modelo de lenguaje: se trata de un artefacto de aprendizaje automatico orientado a la informatica de materiales (polymer informatics) que predice dos propiedades fisicas clave de polímeros, la temperatura de transicion vitrea (Tg, en grados Celsius) y la permitividad estatica (epsilon_r) a 300 K.

El autor, Kendrick921, publica cinco particiones de validacion cruzada (5-fold) para cada una de las dos tareas, junto con modelos base (ExtraTrees, GBDT, Ridge), modelos de apilamiento (stacking) en formato joblib y los metadatos asociados (metricas, predicciones out-of-fold y claves de caracteristicas seleccionadas). El modelo reutiliza como columna vertebral el backbone preentrenado MMPolymer del repositorio de FanmengWang, sobre el que se anade un modulo AGMF (Adaptive Gated Multimodal Fusion, segun la nomenclatura del estudio) para fusionar representaciones multimodales.

La relevancia actual es acotada pero especifica: sirve como referencia reproducible para quien quiera evaluar o reutilizar un surrogate de propiedades de polímeros con validacion cruzada honesta y metricas publicadas. El repositorio ocupa 5,8 GB y se distribuye bajo licencia MIT. No dispone de pipeline declarado en Hugging Face ni de idiomas soportados, lo que confirma su naturaleza de modelo cientifico y no conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone MMPolymer (multimodal) + modulo AGMF; modelos base ExtraTrees, GBDT y Ridge; stacking con joblib |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion sobre descriptores de polímeros) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch .pt y joblib) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y joblib (.joblib) |

## Arquitectura y entrenamiento

El sistema combina un backbone preentrenado MMPolymer, que aporta representaciones multimodales de la estructura del polímero, con un modulo de fusion AGMF que integra esas representaciones con descriptores adicionales. Sobre esa representacion fusionada se entrena un cabezal de regresion para predecir Tg o epsilon_r. El repositorio incluye ademas modelos base independientes (ExtraTrees, GBDT, Ridge) por particion, lo que permite comparar el rendimiento del surrogate principal frente a alternativas clasicas, y modelos de stacking que combinan las predicciones de varios estimadores.

El entrenamiento se evalua mediante validacion cruzada de 5 particiones sobre dos conjuntos "limpios": N = 7.586 muestras para Tg y N = 1.075 muestras para epsilon_r. El estudio incluye ablaciones explicitas: sin preentrenamiento, sin AGMF (concatenacion simple) y con stacking. Los datos de entrenamiento corresponden a un conjunto curado de polímeros con valores experimentales de Tg y valores calculados de permitividad estatica a 300 K; no se documenta en la informacion disponible el numero de tokens ni la composicion detallada del dataset mas alla de los tamanos muestrales indicados.

## Capacidades

- Prediccion de temperatura de transicion vitrea (Tg) de polímeros en grados Celsius.
- Prediccion de permitividad estatica (epsilon_r) a 300 K.
- Fusion multimodal de representaciones mediante el modulo AGMF.
- Modelos base comparativos (ExtraTrees, GBDT, Ridge) para cada particion.
- Modelos de stacking que combinan estimadores para mejorar la prediccion.
- Predicciones out-of-fold exportadas en CSV para auditoria y reutilizacion.
- Integracion con el framework PolyEvo mediante presets de configuracion.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Cribado virtual de dielectricos: usar el surrogate de epsilon_r para puntuar grandes bibliotecas de estructuras polimericas candidatas antes de sintetizarlas, reduciendo el coste experimental.
- Diseno inverso guiado por algoritmo genetico: integrar los checkpoints en el preset `ga_mmpolymer.yaml` de PolyEvo para optimizar estructuras que maximicen estabilidad termica (Tg alta) y minimicen la constante dielectrica.
- Priorizacion de sintesis en laboratorio: ordenar candidatos por Tg predicha para descartar polímeros que no soportarian las temperaturas de procesado de un encapsulante electronico.
- Benchmarking de surrogates: reutilizar las particiones y las metricas publicadas como linea base reproducible al comparar nuevas arquitecturas de prediccion de propiedades de polímeros.
- Analisis de incertidumbre entre folds: emplear las cinco particiones para estimar la variabilidad de la prediccion y detectar candidatos con alta dispersion entre modelos.
- Transferencia a dominios relacionados: adaptar el pipeline (backbone multimodal + AGMF + regresion) a otras propiedades de polímeros con datasets etiquetados propios.
- Docencia e investigacion en informatica de materiales: usar el repositorio como ejemplo completo de validacion cruzada, ablaciones y stacking en un problema cientifico real.

## Benchmarks y rendimiento

Resultados de validacion cruzada de 5 particiones sobre los conjuntos limpios, segun la model card:

| Tarea | Variante | R² medio por fold | RMSE medio por fold | R² agrupado | RMSE agrupado |
|---|---|---:|---:|---:|---:|
| Tg (N = 7.586, °C) | Sin preentrenamiento | 0,8409 ± 0,0113 | 44,08 ± 1,99 | 0,8409 | 44,13 |
| Tg (N = 7.586, °C) | Sin AGMF (concatenacion) | 0,9126 ± 0,0102 | 32,63 ± 2,15 | 0,9126 | 32,70 |
| Tg (N = 7.586, °C) | MMPolymer + AGMF | 0,9159 ± 0,0067 | 32,04 ± 1,53 | 0,9159 | 32,08 |
| Tg (N = 7.586, °C) | MMPolymer + AGMF + Stacking | 0,9189 | 31,47 | 0,9189 | 31,51 |
| epsilon_r (N = 1.075, 300 K) | Sin preentrenamiento | 0,7083 ± 0,1279 | 5,55 ± 2,52 | 0,6658 | 6,09 |
| epsilon_r (N = 1.075, 300 K) | Sin AGMF (concatenacion) | 0,8519 ± 0,0626 | 3,89 ± 1,72 | 0,8369 | 4,25 |
| epsilon_r (N = 1.075, 300 K) | MMPolymer + AGMF | 0,8782 ± 0,0434 | 3,52 ± 1,44 | 0,8694 | 3,81 |
| epsilon_r (N = 1.075, 300 K) | MMPolymer + AGMF + Stacking | 0,8731 | 3,61 | 0,8639 | 3,89 |

No se han publicado resultados frente a benchmarks externos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 5,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con al menos 8 GB de VRAM si se carga una sola particion.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch; una RTX 3060 o superior es suficiente para inferencia por lotes. Para reentrenar el backbone MMPolymer se recomienda una A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores, cargando una particion individual.
- Opciones de despliegue: PyTorch nativo para los checkpoints .pt y joblib para los modelos base y de stacking; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PolyEvo MMPolymer (este) | Surrogate multimodal + AGMF | no disponible | no aplica | Tg 0,9159; epsilon_r 0,8782 | MIT | Hugging Face |
| MMPolymer (FanmengWang) | Backbone preentrenado multimodal | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub upstream |
| Modelos base ExtraTrees / GBDT / Ridge | Regresores clasicos | no aplica | no aplica | incluidos en `baselines/` | MIT (en este repo) | Incluidos en el repositorio |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni tool calling.
- El rendimiento esta acotado a los dominios representados en los conjuntos de entrenamiento (Tg experimental y epsilon_r calculada a 300 K); la extrapolacion a clases quimicas no representadas puede degradarse notablemente.
- La tarea de epsilon_r tiene un R² agrupado de 0,8694 y una dispersion entre folds mayor (desviacion de 0,0434 en R² medio), lo que indica menor robustez que la tarea de Tg.
- El modelo de stacking no mejora al surrogate principal en epsilon_r (R² agrupado 0,8639 frente a 0,8694), por lo que su uso debe justificarse caso por caso.
- Los valores de epsilon_r son calculados, no experimentales, lo que introduce sesgo sistematico respecto a mediciones reales.
- Riesgo de sobreajuste a los conjuntos curados; se recomienda validar con datos externos antes de uso en produccion.
- El checkpoint preentrenado MMPolymer no se redistribuye en este repositorio; debe obtenerse del repositorio upstream, lo que anade una dependencia externa.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las predicciones para aplicaciones industriales criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kendrick921/polyevo-mmpolymer
- Codigo y datasets curados: https://github.com/Azhi-ss/polyevo
- Backbone upstream MMPolymer: https://github.com/FanmengWang/MMPolymer
