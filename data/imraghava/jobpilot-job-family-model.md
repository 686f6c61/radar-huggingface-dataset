# imraghava/jobpilot-job-family-model

## Resumen

JobPilot job family model es un clasificador de texto multiclase desarrollado por imraghava que predice a cual de las 22 familias ocupacionales del estandar SOC 2018 (por ejemplo, *Healthcare Support*, *Construction and Extraction* o *Computer and Mathematical*) pertenece una oferta de empleo, a partir de su titulo y/o del texto de la vacante. Forma parte de JobPilot, una aplicacion gratuita de seguimiento de candidaturas.

El modelo esta implementado con ML.NET y se distribuye como un archivo `job-family.zip` que se carga desde C# mediante `mlContext.Model.Load`. No es una red neuronal profunda: combina la extraccion de caracteristicas de texto de ML.NET (`FeaturizeText`, con palabras, pares de palabras y fragmentos de 4 caracteres) con una regresion logistica multiclase (`LbfgsMaximumEntropy`). El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia radica en que resuelve una tarea de clasificacion muy concreta del dominio laboral con un modelo pequeno, reproducible (entrenamiento monohilo) y con licencia MIT, entrenado sobre datos publicos de O*NET 31.0. Sobre titulos de O*NET no vistos alcanza un 82,0% de acierto exacto y un 95,3% en el top 3; en 47 ofertas escritas a mano llega al 97,9% combinando titulo (70% del peso) y texto (30%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase (`LbfgsMaximumEntropy`) sobre caracteristicas de texto extraidas con `FeaturizeText` (palabras, pares de palabras y fragmentos de 4 caracteres) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de caracteristicas y palabras, sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Archivo zip de modelo ML.NET (`job-family.zip`), cargable con `mlContext.Model.Load` |
| Libreria | ML.NET (C#) |
| Pipeline | text-classification |
| Numero de clases | 22 familias ocupacionales (grupos mayoritarios SOC 2018) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de ML.NET: primero aplica `FeaturizeText` para transformar el texto en un vector de caracteristicas que incluye palabras individuales, bigramas de palabras y n-gramas de caracteres de longitud 4; despues entrena un `LbfgsMaximumEntropy`, es decir, una regresion logistica multiclase optimizada con LBFGS, con las 22 familias ponderadas por igual. El proceso es monohilo para garantizar la reproducibilidad del entrenamiento.

Los datos de entrenamiento provienen de la base O*NET 31.0 Database del Departamento de Trabajo de Estados Unidos (USDOL/ETA), usada bajo licencia CC BY 4.0, y constan de unas 78.000 filas: 59.000 titulos de puesto (oficiales, alternativos y reportados por trabajadores), 18.800 enunciados de tareas y 997 descripciones ocupacionales. Los titulos que O*NET asigna a dos familias distintas se excluyen del conjunto. En inferencia, el titulo pesa un 70% y el texto de la oferta un 30%.

## Capacidades

- Clasificacion de una oferta o un titulo de empleo en una de las 22 familias ocupacionales SOC 2018.
- Prediccion a partir de titulo y texto combinados, o de cada uno por separado (el titulo solo puntua 97,9% en la muestra manual; el texto solo, 78,7%).
- Devuelve la familia con mayor probabilidad, lo que permite obtener tambien el top 3.
- Integracion nativa en aplicaciones .NET/C# mediante la libreria ML.NET y la API `FamilyModel.Load` / `model.Predict`.
- Funcionamiento local y sin dependencias de GPU, adecuado para ejecucion dentro de una aplicacion de escritorio o servidor .NET.
- Uso exclusivamente en ingles.

## Casos de uso

- Clasificacion automatica de ofertas en un tablero de candidaturas: al registrar una vacante, el modelo asigna su familia ocupacional para agrupar y filtrar las postulaciones por area (por ejemplo, *Computer and Mathematical* o *Healthcare Support*).
- Normalizacion de titulos heterogeneos a taxonomia estandar: convierte titulos informales o alternativos ("Frontend Engineer", "SRE", "Jr. Developer") en categorias SOC 2018 consistentes para analitica de empleo.
- Enriquecimiento de datasets de ofertas para investigacion del mercado laboral: etiquetar grandes volumenes de ofertas con una taxonomia oficial sin depender de servicios de terceros.
- Enrutado de candidatos en procesos de seleccion: dirigir una candidatura al reclutador o al equipo correspondiente segun la familia predicha.
- Sistemas de recomendacion de empleo: usar la familia como caracteristica para emparejar ofertas con perfiles y filtros de usuarios.
- Analitica de demanda y tendencias por ocupacion: agregar ofertas por familia y por periodo para medir que areas crecen o se contraen.
- Integracion en backend C#/.NET existente: al distribuirse como modelo ML.NET, se carga y ejecuta dentro del mismo proceso .NET sin necesidad de levantar un servicio Python.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Test | Elementos | Familia correcta | Familia correcta en top 3 |
|---|---:|---:|---:|
| Titulos de empleo de O*NET en held-out | 10.242 | 82,0% | 95,3% |
| Enunciados de tareas de O*NET en held-out | 3.957 | 61,9% | 85,3% |
| Ofertas escritas a mano (titulo 70% + texto 30%) | 47 | 97,9% | no disponible |

En el conjunto de 47 ofertas manuales, el titulo por separado alcanza un 97,9% y el texto de la oferta por separado un 78,7%. El detalle de cada oferta figura en `RESULTS.md` del repositorio del modelo. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros), ya que la tarea es una clasificacion de dominio especifico y no un benchmark generalista.

## Requisitos de hardware

- VRAM: no disponible; no requiere GPU. Al tratarse de una regresion logistica ML.NET sobre caracteristicas de texto, la inferencia es ligera y puede ejecutarse en CPU.
- GPU recomendadas: ninguna en particular; es un modelo CPU-first. La model card no menciona requisitos de aceleracion.
- Cabe en cualquier equipo de consumo (incluidos portatiles sin GPU y entornos serverless o contenedores pequenos), dado que el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: carga directa en .NET con ML.NET (`mlContext.Model.Load` / `FamilyModel.Load`). No se ofrece soporte para vLLM, llama.cpp, Ollama, TGI u otros servidores de modelos de lenguaje, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se describe como monohilo y reproducible, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no aparecen modelos comparables de clasificacion de familias ocupacionales SOC con ML.NET u otros frameworks. Como referencias genericas de la misma categoria (clasificacion de texto en ingles), podrian citarse clasificadores de texto de Hugging Face basados en transformers, pero no se dispone de datos verificados ni de resultados comparables para incluirlos en una tabla.

## Limitaciones y advertencias

- Titulos ambiguos: por ejemplo, "Account Executive" en ventas SaaS se clasifica como publicidad porque O*NET asigna ese titulo a esa familia. La heuristica depende de la taxonomia de origen.
- El titulo domina la senal; un titulo vago como "Associate" con poco texto de oferta es el caso mas dificil.
- Cobertura geografica y linguistica: solo ocupaciones de Estados Unidos y solo ingles. No es valido para ofertas en castellano ni para taxonomias no estadounidenses.
- Rendimiento inferior en texto puro: sobre enunciados de tareas de O*NET el acierto exacto baja al 61,9% (85,3% en top 3), por lo que conviene usar titulo y texto combinados.
- Licencia MIT para el modelo, pero los datos de entrenamiento derivan de O*NET 31.0 (CC BY 4.0) con modificaciones de Raghava Mahankali; la model card indica que USDOL/ETA no ha aprobado ni probado dichas modificaciones y O*NET es marca registrada de USDOL/ETA. Si se redistribuye conviene mantener el aviso de atribucion.
- Al ser un clasificador logistico sobre n-gramas, no modela contexto semantico largo ni relaciones entre frases; previsiblemente sera sensible a vocabulario fuera de distribucion y a jerga reciente no presente en O*NET.
- No dispone de modo agente, tool calling ni capacidades generativas; su unico rol es etiquetar texto en una de las 22 familias.
- Riesgo de sobreajuste a la taxonomia de O*NET: ofertas muy especificas puedenn quedar asignadas a una familia proxima en el top 3 aunque la exacta falle; conviene consumir top 3 cuando la exactitud no sea critica.
- No se publican metricas de calibracion de probabilidades ni de sesgo por colectivos; no hay evaluacion de equidad disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imraghava/jobpilot-job-family-model
- Demo / aplicacion JobPilot: https://huggingface.co/spaces/imraghava/job-tracker
- Repositorio fuente: https://github.com/imraghava/ml-projects/tree/main/11-job-tracker
- Base O*NET (origien de los datos): https://www.onetcenter.org/ (O*NET 31.0 Database, USDOL/ETA, CC BY 4.0)
- Referencia SOC 2018 (taxonomia de grupos mayoritarios): no disponible en la informacion proporcionada como enlace directo.
