# Gary-HJY/LiverMVI-StaticTemporal

## Resumen

LiverMVI-StaticTemporal es un conjunto (ensemble) de cinco pliegues para la prediccion de invasion microvascular (MVI, microvascular invasion) en carcinoma hepatocelular a partir de seis secuencias de resonancia magnetica (RM) hepatica. Lo publica el usuario Gary-HJY en Hugging Face como artefacto de investigacion, no como modelo de lenguaje: se trata de un clasificador binario de imagen medica que consume caracteristicas preextraidas por el codificador MARS y produce una probabilidad de MVI positiva.

El modelo combina dos ramas: una rama estatica que agrega (pooling) los embeddings de las seis secuencias (`ap`, `pvp`, `tp`, `hbp`, `t1`, `t2`) y una rama temporal que agrega siete relaciones dirigidas entre la T1 precontraste y las fases de realce. Cada secuencia aporta un vector de 1.488 caracteristicas de la etapa 0-4 de MARS, y el modelo consume la primera fila de caracteristicas de cada secuencia. La salida final es la media de las cinco probabilidades sigmoides de los pliegues, comparada contra un umbral de out-of-fold guardado en `config.json`.

Es relevante en el contexto de la investigacion en imagen medica porque aborda una tarea clinicamente significativa (la MVI condiciona el pronostico y la estrategia terapeutica en hepatocarcinoma) con un diseno de validacion que incluye cohortes retrospectivas internas y externas y una cohorte prospectiva interna de 42 casos. El repositorio ocupa 0,2 GB y contiene pesos en safetensors y estandarizadores de caracteristicas por pliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cinco pliegues con dos ramas (estatica y temporal) sobre caracteristicas MARS; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: 6 secuencias x 1.488 caracteristicas, primera fila por secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; el umbral es de precision completa) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `config.json` y estandarizadores de caracteristicas por pliegue; requiere el checkpoint del codificador MARS obtenido aparte |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de cinco pliegues entrenados de forma independiente. Cada pliegue contiene una rama estatica que hace pooling de los seis embeddings de secuencia y una rama temporal que hace pooling de siete relaciones dirigidas entre la T1 precontraste y las fases de realce. Las caracteristicas de entrada provienen del codificador MARS (etapas 0-4), con una anchura de 1.488 por secuencia. Antes de la inferencia con cada fichero de pesos hay que aplicar el estandarizador de caracteristicas guardado para ese pliegue; despues se promedian las cinco probabilidades sigmoides y se aplica el umbral de out-of-fold de `config.json`.

El entrenamiento siguio el protocolo de desarrollo B con etiquetas restauradas, semilla de particion `16384` y semilla de entrenamiento `262144`. El pool de desarrollo B combino 272 casos retrospectivos internos y 180 retrospectivos externos (452 en total); el protocolo de etiquetas restauradas devolvio 26 etiquetas de desarrollo a sus valores registrados antes de las reversiones experimentales. Cada pliegue ajusto la estandarizacion solo sobre su particion de entrenamiento y selecciono el checkpoint por AUC de validacion. El umbral se fijo con las predicciones out-of-fold agrupadas, usando la exactitud balanceada como primer criterio. La cohorte prospectiva interna de 42 casos (14 positivos, 28 negativos) se mantuvo fuera del desarrollo B. No se documentan detalles de aumento de datos, funcion de perdida ni regimen de regularizacion mas alla de lo anterior.

## Capacidades

- Clasificacion binaria de invasion microvascular (MVI) en RM hepatica: probabilidad >= umbral implica MVI positivo (etiqueta 1).
- Fusion multimodal de seis secuencias de RM (`ap`, `pvp`, `tp`, `hbp`, `t1`, `t2`) mediante pooling de embeddings.
- Modelado de relaciones temporales de realce: siete relaciones dirigidas entre T1 precontraste y fases de realce.
- Ensemble de cinco pliegues con umbral calibrado sobre predicciones out-of-fold.
- Estandarizacion de caracteristicas por pliegue para preservar la coherencia entre entrenamiento e inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision general, audio ni capacidades multilingues: es un clasificador de investigacion especifico de dominio.

## Casos de uso

- Investigacion en pronostico de hepatocarcinoma: estimar la probabilidad de MVI a partir de seis secuencias de RM para estudiar su asociacion con recidiva y supervivencia en cohortes retrospectivas.
- Seleccion de candidatos para cirugia: usar la probabilidad de MVI como variable auxiliar en estudios que evaluen estrategias de reseccion ampliada frente a trasplante, siempre en contexto de investigacion y no como decision clinica autonoma.
- Validacion externa multi-centro: reentrenar o reajustar el umbral sobre datos de otra institucion para medir la transferibilidad del ensemble, dado que la evaluacion prospectiva cubre una sola cohorte.
- Analisis de ablacion de secuencias: comparar el rendimiento con subconjuntos de las seis secuencias para estudiar que fases aportan senal predictiva, teniendo en cuenta que el modelo requiere las seis en su configuracion publicada.
- Reproduccion de resultados: replicar la cohorte prospectiva interna de 42 casos y las metricas publicadas para verificar la reproducibilidad del protocolo B con semilla `16384`.
- Generacion de caracteristicas para modelos posteriores: extraer los embeddings MARS agregados por las ramas estatica y temporal como representaciones para otros clasificadores o analisis de supervivencia.
- Docencia y metodologia: usar el repositorio como ejemplo de ensemble con umbral out-of-fold y estandarizacion ajustada por particion en un pipeline de imagen medica.

## Benchmarks y rendimiento

Resultados publicados en la model card para el ensemble de cinco pliegues de este repositorio:

| Cohorte | N | AUROC | Accuracy | Sensitivity | Specificity | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Prospectiva interna | 42 | 0,7092 | 66,67% | 71,43% | 64,29% | 0,5882 |

Agregado sobre 20 ensembles entrenados con semillas de particion independientes bajo el mismo protocolo B: AUROC prospectiva de 0,7295 ± 0,0186 y exactitud de 70,24% ± 2,50% (media ± desviacion tipica muestral). No se publican resultados de cohortes retrospectivas internas o externas en la informacion disponible, ni comparaciones con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 0,2 GB, por lo que los pesos del ensemble caben holgadamente en cualquier GPU consumer, pero el codificador MARS (no incluido) domina el coste de memoria y computo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio, una GPU consumer reciente (por ejemplo, RTX 3060 o superior) deberia bastar para los pesos del ensemble, con el codificador MARS como factor limitante.
- Cabe en GPU consumer: si para los pesos del ensemble; el requisito real depende del checkpoint MARS, que hay que obtener de sus autores.
- Opciones de despliegue: inferencia en PyTorch con los pesos safetensors y la funcion `ssrm_mvi.predict` del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos de prediccion de MVI en la informacion proporcionada, ni de datos de parametros, contexto o licencia de alternativas. Se indica, por tanto, "no disponible". Como referencia metodologica, el propio autor situa el modelo sobre el codificador MARS, cuyos resultados y checkpoint se documentan en el repositorio y el paper de MARS.

## Limitaciones y advertencias

- Ambito exclusivamente de investigacion: la model card no declara uso clinico y la evaluacion prospectiva cubre una sola cohorte con las condiciones de adquisicion y preprocesado del estudio.
- Generalizacion limitada: hay que evaluar el rendimiento por separado en otras sedes y protocolos; el AUROC prospectivo de 0,7092 en 42 casos tiene un intervalo de confianza amplio.
- Dependencia estricta de las seis secuencias: el modelo no funciona si falta alguna de `ap`, `pvp`, `tp`, `hbp`, `t1` o `t2`.
- Dependencia de un codificador externo: requiere el checkpoint de MARS y su preprocesado publicado, que no se incluyen en el repositorio.
- Riesgo de descalibracion del umbral: el umbral es de out-of-fold y de precision completa; aplicarlo a otra poblacion o tras cambiar el estandarizador puede alterar sensibilidad y especificidad.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier uso fuera de investigacion.
- Sesgos conocidos: no documentados en la informacion disponible; el desbalance de clases en la cohorte prospectiva (14 positivos frente a 28 negativos) y el origen retrospectivo del desarrollo pueden introducir sesgos de seleccion.
- Sin garantias de robustez frente a cambios de escaner, protocolo de contraste o segmentacion hepatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gary-HJY/LiverMVI-StaticTemporal
- Codigo y preprocesado (LiverMVI-StaticTemporal): https://github.com/Gary-heeeJY/MVI_Prediction
- Codificador MARS (codigo e instrucciones del checkpoint): https://github.com/zqiuak/MARS
- Paper de MARS: https://doi.org/10.1038/s41551-026-01740-5
