# imraghava/jobpilot-job-family-model

## Resumen

JobPilot job family model es un clasificador de texto entrenado con ML.NET que predice a cual de las 22 familias ocupacionales de la clasificacion SOC 2018 (por ejemplo, *Healthcare Support*, *Construction and Extraction* o *Computer and Mathematical*) pertenece una oferta de empleo. Lo desarrolla imraghava (Raghava Mahankali) como componente del proyecto JobPilot, un rastreador de solicitudes de empleo gratuito publicado en Hugging Face Spaces.

El modelo no es una red neuronal profunda ni un transformer: se trata de un pipeline clasico de procesamiento de lenguaje natural compuesto por `FeaturizeText` (que extrae palabras, pares de palabras y fragmentos de cuatro caracteres) seguido de una regresion logistica multiclase `LbfgsMaximumEntropy`. Se entrena con aproximadamente 78.000 filas procedentes de la base de datos O*NET 31.0 del Departamento de Trabajo de Estados Unidos.

Su relevancia es practica y acotada: ofrece una solucion ligera, reproducible y con licencia MIT para normalizar titulos y descripciones de empleo hacia taxonomias ocupacionales estandar, algo util en agregadores de ofertas, sistemas de RRHH o herramientas de analisis del mercado laboral. No compite con modelos generativos: resuelve una tarea de clasificacion cerrada en ingles y sobre ocupaciones estadounidenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ML.NET: `FeaturizeText` (palabras, pares de palabras y n-gramas de 4 caracteres) + `LbfgsMaximumEntropy` (regresion logistica multiclase) |
| Parametros totales | No disponible (modelo lineal; el numero de coeficientes depende del vocabulario generado por `FeaturizeText` y no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa el texto de entrada completo mediante bolsa de n-gramas) |
| Tipos de cuantizacion | No aplica (formato nativo ML.NET; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `job-family.zip` (formato de modelo ML.NET, cargable con `mlContext.Model.Load`) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque clasico de aprendizaje automatico supervisado. La entrada (titulo del puesto y texto de la oferta) se transforma con `FeaturizeText`, que genera caracteristicas a partir de palabras individuales, pares de palabras y fragmentos de cuatro caracteres. Sobre esas caracteristicas se entrena un clasificador `LbfgsMaximumEntropy`, es decir, una regresion logistica multiclase optimizada con el algoritmo L-BFGS. Las familias ocupacionales se ponderan por igual durante el entrenamiento, y el proceso es mono-hilo para garantizar reproducibilidad.

Los datos de entrenamiento provienen de la base de datos O*NET 31.0 (USDOL/ETA, licencia CC BY 4.0) y suman unas 78.000 filas: 59.000 titulos de puesto (oficiales, alternativos y reportados por trabajadores), 18.800 enunciados de tareas y 997 descripciones ocupacionales. Se excluyen los titulos que O*NET asigna a dos familias distintas, para evitar etiquetas ambiguas. En la prediccion, el titulo pondera un 70% y el texto de la oferta un 30%, lo que refleja que el titulo concentra la mayor parte de la senal.

## Capacidades

- Clasificacion de texto en 22 familias ocupacionales correspondientes a los grandes grupos SOC 2018.
- Prediccion combinada a partir de titulo del puesto y texto de la oferta, con ponderacion 70/30.
- Funcionamiento exclusivamente en ingles y sobre ocupaciones de Estados Unidos.
- Integracion nativa en aplicaciones C# y .NET mediante la libreria ML.NET.
- Carga del modelo desde un unico archivo `job-family.zip` con `mlContext.Model.Load`.
- Inferencia ligera y determinista, adecuada para entornos con recursos limitados.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, vision ni capacidades de agente.

## Casos de uso

- Normalizacion de ofertas en agregadores de empleo: al ingerir ofertas de multiples portales, el modelo asigna cada una a una de las 22 familias SOC, lo que permite agrupar, filtrar y construir informes por sector sin depender de etiquetas manuales.
- Analisis del mercado laboral: un equipo de investigacion puede clasificar miles de ofertas historicas para medir la evolucion de la demanda por familia ocupacional (por ejemplo, comparar *Computer and Mathematical* frente a *Office and Administrative Support* a lo largo del tiempo).
- Sistemas de RRHH y ATS: al recibir una vacante, el sistema puede etiquetarla automaticamente para enrutarla al reclutador adecuado o para aplicar plantillas y criterios de evaluacion especificos de la familia ocupacional.
- Recomendacion de empleo en JobPilot: el rastreador de solicitudes puede sugerir al usuario familias ocupacionales afines a las ofertas que ya ha guardado, aprovechando la clasificacion consistente de su historial.
- Enriquecimiento de bases de datos internas: empresas con catalogos de puestos propios pueden mapear sus titulos internos a la taxonomia SOC para compararse con datos publicos de O*NET o de la Bureau of Labor Statistics.
- Filtrado y busqueda facetada: un portal puede ofrecer filtros por familia ocupacional generados automaticamente a partir del texto de cada oferta, mejorando la navegacion sin requerir que el anunciante elija la categoria.
- Integracion en pipelines .NET existentes: al ser un modelo ML.NET cargable en C#, se puede incrustar directamente en servicios backend o aplicaciones de escritorio sin levantar infraestructura de inferencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los archivos `metrics.json` y `RESULTS.md` del repositorio para consultar la exactitud en el conjunto de validacion y las pruebas manuales, pero esos valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un clasificador lineal ML.NET que se ejecuta en CPU.
- GPU: no requiere GPU; funciona en cualquier CPU compatible con .NET.
- Cabe en cualquier equipo, incluidos portatiles y entornos de contenedor con recursos minimos.
- Despliegue: mediante ML.NET en aplicaciones C#/.NET (`mlContext.Model.Load`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento es mono-hilo y reproducible, lo que sugiere una inferencia igualmente ligera.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JobPilot job family model | Clasificador lineal ML.NET (texto) | No disponible | No aplica | Ingles | MIT | Hugging Face (`imraghava/jobpilot-job-family-model`) |
| Clasificadores SOC/O*NET genericos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de embeddings + clasificador (p. ej. sentence-transformers) | Transformer + cabeza de clasificacion | No disponible | No disponible | Multilingue en algunos casos | Variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La comparacion cualitativa indica que este modelo es mas ligero y especifico (taxonomia SOC 2018, ingles, EE. UU.) que un enfoque basado en embeddings, a costa de una menor flexibilidad y de no cubrir otros idiomas ni taxonomias.

## Limitaciones y advertencias

- Solo soporta ingles y ocupaciones de Estados Unidos (SOC 2018 / O*NET); su uso fuera de ese ambito produce predicciones poco fiables.
- Los titulos ambiguos o vagos (por ejemplo, "Associate") con poco texto de oferta son el caso mas dificil, segun la propia model card.
- El titulo concentra el 70% del peso, de modo que titulos mal escritos o poco informativos degradan la prediccion aunque la descripcion sea rica.
- Al ser un modelo lineal con bolsa de n-gramas, no capta relaciones semanticas complejas ni contexto largo; puede confundir familias con vocabulario solapado.
- Riesgo de sesgo derivado de O*NET 31.0: la taxonomia y los titulos reflejan practicas y denominaciones del mercado laboral estadounidense.
- Los datos de entrenamiento provienen de O*NET (CC BY 4.0) y han sido modificados por el autor; USDOL/ETA no ha aprobado ni probado esas modificaciones. O*NET es marca registrada de USDOL/ETA.
- La licencia del modelo es MIT, pero el uso de los datos subyacentes puede requerir atribucion conforme a CC BY 4.0.
- No se publican metricas de rendimiento en la informacion disponible; antes de usarlo en produccion conviene revisar `metrics.json` y `RESULTS.md` en el repositorio.
- No es apto para tareas generativas, razonamiento, codigo ni interaccion conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/imraghava/jobpilot-job-family-model
- Demo (JobPilot en Hugging Face Spaces): https://huggingface.co/spaces/imraghava/job-tracker
- Repositorio fuente: https://github.com/imraghava/ml-projects/tree/main/11-job-tracker
- O*NET 31.0 Database (USDOL/ETA): https://www.onetcenter.org/database.html
