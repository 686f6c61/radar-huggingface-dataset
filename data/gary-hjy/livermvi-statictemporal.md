# Gary-HJY/LiverMVI-StaticTemporal

## Resumen

LiverMVI-StaticTemporal es un modelo de investigacion publicado por el usuario Gary-HJY en Hugging Face, orientado a la prediccion de invasion microvascular (MVI, por sus siglas en ingles) en resonancia magnetica hepatica (liver MRI). No es un modelo de lenguaje: se trata de un clasificador multimodal de imagenes medicas que recibe un vector de caracteristicas MARS por cada una de seis fases o secuencias de MRI (AP, PVP, TP, HBP, T1 y T2) y produce una prediccion con un umbral de decision configurable.

El repositorio contiene pesos de validacion cruzada de cinco pliegues (five-fold), cada uno con su checkpoint en formato safetensors, su fichero de estandarizacion (`standardizer.json`), un `config.json` con los ajustes de inferencia y el umbral de decision, y un `SHA256SUMS.txt` para verificar la integridad de los ficheros. El tamano total del repositorio es de aproximadamente 0,3 GB.

Es relevante para investigadores y desarrolladores que trabajen en radiomica hepatica, analisis de imagenes medicas con deep learning y pipelines de clasificacion multimodal en entornos clinicos experimentales. La implementacion, el comando de inferencia y el preprocesado de MRI se distribuyen en un repositorio de GitHub separado. El modelo es muy reciente (creado en diciembre de 2026) y cuenta con un uso muy limitado (34 descargas, 0 likes), por lo que debe considerarse material de investigacion y no un modelo validado para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de caracteristicas MARS por fase; tag `static_change_identity_pool`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de vectores de caracteristicas, no texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de imagen medica, no multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors (un `model.safetensors` por pliegue, con `standardizer.json` y `config.json`) |

## Arquitectura y entrenamiento

La model card indica que la entrada es un vector de caracteristicas MARS por cada una de las seis fases o secuencias de MRI: AP (arterial phase), PVP (portal venous phase), TP (transitional phase), HBP (hepatobiliary phase), T1 y T2. El tag `static_change_identity_pool` sugiere un mecanismo de agregacion o pooling estatico sobre las representaciones por fase, pero el detalle arquitectonico exacto (tipo de red, dimensiones, capas, funcion de perdida) no esta disponible en la informacion proporcionada y remite al repositorio de GitHub del autor.

El entrenamiento se organiza en cinco pliegues (five-fold cross-validation), cada uno con su checkpoint y su estandarizador de caracteristicas, lo que permite reproducir la validacion cruzada y promediar predicciones. No se documentan en la informacion disponible el numero de muestras, la composicion del dataset, si hubo aumento de datos ni si se aplico algun esquema de regularizacion o calibracion del umbral. El `config.json` incluye los ajustes de inferencia y el umbral de decision, lo que indica que la salida es una probabilidad o puntuacion binaria calibrada para la clasificacion de MVI.

## Capacidades

- Clasificacion binaria de invasion microvascular (MVI) a partir de caracteristicas extraidas de seis fases o secuencias de MRI hepatica.
- Fusion multimodal de seis entradas (AP, PVP, TP, HBP, T1, T2) mediante un vector de caracteristicas MARS por fase.
- Inferencia con validacion cruzada de cinco pliegues, con checkpoint y estandarizador independientes por pliegue.
- Umbral de decision configurable a traves de `config.json`.
- Verificacion de integridad de pesos mediante `SHA256SUMS.txt`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision de proposito general ni procesado de audio.

## Casos de uso

- Prediccion de MVI en investigacion radiomica hepatica: el modelo recibe los vectores MARS de las seis fases de MRI de un paciente y devuelve una probabilidad de invasion microvascular, util para estudiar correlaciones con variables clinicas o patologicas en cohortes retrospectivas.
- Validacion cruzada reproducible en estudios academicos: al incluir cinco pliegues con estandarizadores independientes, permite reproducir el esquema de evaluacion del autor y comparar resultados con otras tecnicas de clasificacion.
- Integracion en pipelines de extraccion de caracteristicas: el modelo se situa aguas abajo de un extractor MARS que genera los seis vectores por estudio, por lo que puede encadenarse a scripts de preprocesado de MRI descritos en el repositorio de GitHub.
- Seleccion de umbral para escenarios de sensibilidad alta: al exponer el umbral en `config.json`, un investigador puede ajustarlo para priorizar sensibilidad (deteccion de casos positivos) o especificidad segun el objetivo del estudio.
- Comparativa de modelos de clasificacion MVI: sirve como linea base para comparar arquitecturas alternativas sobre el mismo conjunto de caracteristicas MARS en seis fases.
- Analisis de ablacion por fase: al recibir seis entradas separadas, es posible evaluar el impacto de omitir o perturbar fases concretas (por ejemplo, T1 o T2) en la prediccion final, siempre que la implementacion del repositorio lo permita.
- Docencia y prototipado en imagen medica: el repositorio es ligero (0,3 GB) y se distribuye con pesos y configuracion, lo que facilita su uso en practicas de deep learning aplicado a radiologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como AUC, sensibilidad, especificidad, F1 ni comparaciones con otros modelos; solo remite al repositorio de GitHub para la implementacion y el preprocesado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,3 GB, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo, pero no se documenta el consumo real de memoria.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (0,3 GB), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: inferencia en PyTorch con safetensors segun el comando del repositorio de GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion MVI en MRI hepatica ni metricas que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo etiqueta explicitamente como `research`; no hay evidencia de validacion clinica externa ni aprobacion regulatoria.
- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial y la redistribucion de los pesos no estan claramente autorizados.
- Sesgos conocidos: no disponibles. Al entrenarse presumiblemente sobre una cohorte concreta, puede presentar sesgo de dominio y degradarse en datos de otros centros, escaneres o protocolos de MRI.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el umbral de decision debe calibrarse en cada contexto.
- Dependencia del extractor MARS: la entrada son vectores de caracteristicas MARS por fase; errores en el preprocesado o en la extraccion degradan directamente la prediccion.
- Limitaciones de contexto e idioma: no aplica (modelo tabular de imagen medica, no textual ni multilingue).
- Caveats para produccion: uso muy limitado (34 descargas, 0 likes), fecha de creacion muy reciente, ausencia de metricas publicadas y dependencia de un repositorio externo para la implementacion; no debe usarse como herramienta de decision clinica sin validacion prospectiva.
- Verificacion de integridad: se recomienda comprobar los ficheros con `SHA256SUMS.txt` antes de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Gary-HJY/LiverMVI-StaticTemporal
- Repositorio de GitHub (implementacion, inferencia y preprocesado de MRI): https://github.com/Gary-heeeJY/LiverMVI-StaticTemporal
