# kevin-bretz/hospital-triage

## Resumen

`kevin-bretz/hospital-triage` es un repositorio de Hugging Face que contiene cuatro clasificadores de tipo random forest entrenados con scikit-learn para un proyecto academico de simulacion de triaje hospitalario con agentes LLM. El proyecto simula un hospital en el que un modelo de lenguaje decide a que especialista derivar cada caso, y cada especialista es un random forest que clasifica la presencia de una enfermedad a partir de datos tabulares.

Los cuatro modelos cubren diabetes (Pima Indians Diabetes), cancer de mama (Breast Cancer Wisconsin de scikit-learn), enfermedad cardiaca (Heart Disease con duplicados eliminados) y enfermedad hepatica (Indian Liver Patient Dataset, como cuarto especialista opcional). Cada bosque se entreno con el 80 % de su conjunto de datos y el archivo `split.json` conserva las filas de test, la precision de test y la etiqueta que indica presencia de enfermedad.

Es relevante como ejemplo didactico de verificacion de agentes: el modelo no es una herramienta medica, sino un ejercicio para comprobar como un LLM enruta casos hacia clasificadores tabulares deterministas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (scikit-learn, `sklearn`) |
| Parametros totales | No disponible (modelos de arboles, sin parametros neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pickle (`.pkl`) cargado con `joblib.load` y scikit-learn 1.7.2 |

## Arquitectura y entrenamiento

Cada uno de los cuatro archivos (`diabetes.pkl`, `breast.pkl`, `heart.pkl`, `liver.pkl`) es un random forest de scikit-learn entrenado sobre un conjunto tabular distinto: Pima Indians Diabetes para diabetes, Breast Cancer Wisconsin de scikit-learn para cancer de mama, Heart Disease sin duplicados para enfermedad cardiaca y el Indian Liver Patient Dataset para enfermedad hepatica. El entrenamiento uso el 80 % de cada dataset y el 20 % restante se reservo como test, con los indices, la precision de test y la etiqueta positiva guardados en `split.json`.

No se documenta en la informacion disponible el numero de arboles, la profundidad maxima, los hiperparametros de entrenamiento, la semilla ni el numero de filas de cada dataset. Tampoco se indica si hubo ajuste de hiperparametros o validacion cruzada. La etiqueta que significa presencia de enfermedad es 0 para cancer de mama y enfermedad cardiaca, y distinta de 0 para el resto segun se deduce de la model card.

## Capacidades

- Clasificacion tabular binaria de presencia o ausencia de enfermedad para cuatro patologias: diabetes, cancer de mama, enfermedad cardiaca y enfermedad hepatica.
- Integracion como "especialistas" dentro de un bucle multi-agente donde un LLM decide el enrutamiento del caso.
- Carga independiente de cada bosque con `joblib.load("archivo.pkl")` y scikit-learn 1.7.2.
- Soporte de tool calling y agentes LLM: no como capacidad del modelo, sino como parte del diseno del proyecto que lo envuelve.
- Capacidades multilingues: no disponibles (no procesa texto).
- Capacidades de vision, audio o razonamiento: no disponibles.

## Casos de uso

- Docencia en sistemas multi-agente: usar los cuatro bosques como especialistas deterministas a los que un LLM deriva casos para estudiar el enrutamiento y la verificacion de decisiones.
- Evaluacion de agentes LLM: comparar las decisiones del LLM con las predicciones del random forest para medir la fidelidad del enrutamiento.
- Prototipado de pipelines tabulares: servir como base para probar integraciones de scikit-learn dentro de flujos de agentes.
- Practicas de seguridad en la carga de modelos: usar los `.pkl` como ejemplo de riesgo de ejecucion de codigo al deserializar pickles de fuentes no confiables.
- Reproduccion de experimentos academicos: el `split.json` permite reproducir las particiones de train y test de cada dataset.
- Demostraciones de triaje simulado: mostrar de extremo a extremo como un caso pasa por un LLM y termina en un clasificador tabular.

## Benchmarks y rendimiento

El proyecto publica la precision de test de cada uno de los cuatro bosques en `split.json`, pero esos valores no se incluyen en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos de arboles que se ejecutan en CPU.
- GPU recomendadas: no necesaria.
- Cabe en cualquier equipo de consumo, incluido un portatil sin GPU.
- Opciones de despliegue: carga directa con `joblib.load` y scikit-learn 1.7.2 en Python; no hay despliegue documentado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de arboles y del numero de filas, que no se documentan.

## Comparativa con modelos similares

| Modelo | Tipo | Datasets | Licencia | Disponibilidad |
|---|---|---|---|---|
| kevin-bretz/hospital-triage | 4 random forests | Diabetes, cancer de mama, cardiopatia, higado | MIT | Hugging Face + GitHub |
| Modelo gradient boosting del mismo tipo | Boosting tabular | No disponible | No disponible | No disponible |
| Red neuronal tabular (MLP) | Neuronal | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una herramienta medica; la propia model card lo declara un ejercicio de verificacion de agentes.
- Los archivos `.pkl` pueden ejecutar codigo al cargarse; solo deben cargarse desde fuentes de confianza.
- Requiere exactamente scikit-learn 1.7.2; versiones distintas pueden provocar incompatibilidades de deserializacion.
- La etiqueta positiva es 0 para cancer de mama y cardiopatia, lo que puede inducir errores si no se consulta `split.json`.
- No se documentan sesgos, composicion de los datasets, numero de arboles ni hiperparametros.
- No hay datos de validacion externa ni de calibracion de probabilidades.
- El modelo no procesa texto ni idiomas; el enrutamiento depende del LLM que lo envuelve.
- Repositorio con 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kevin-bretz/hospital-triage
- Codigo y detalles: https://github.com/kevin-bretz/hospital-triage
