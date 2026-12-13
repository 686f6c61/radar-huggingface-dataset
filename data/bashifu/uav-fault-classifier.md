# Bashifu/uav-fault-classifier

## Resumen

El modelo `Bashifu/uav-fault-classifier` es un clasificador tabular de gradient boosting desarrollado por el usuario Bashifu que predice la clase de fallo de una ventana de vuelo de un vehiculo aereo no tripulado (UAV) a partir de su telemetria. Dada una ventana de cinco segundos con 20 columnas de senales (voltaje, salida de motor, vibracion, calidad de GPS y otras), devuelve una de siete clases: `normal` o una de seis familias de fallo. Se distribuye como artefacto `joblib` y no como red neuronal con pesos en safetensors.

El modelo se entrena sobre el dataset `Bashifu/uav-fault-symptom-reports`, de caracter sintetico y academico, y esta pensado como componente de un sistema mayor de diagnostico de fallos que tambien incluye recuperacion textual. Su interes practico reside en el enfoque: clasificacion ligera sobre senales tabulares con agregacion por consenso de ventanas, que eleva la exactitud de 79,3 % por ventana aislada a 91,7 % al promediar probabilidades de cinco ventanas.

No es un modelo de lenguaje ni un transformer: es un clasificador supervisado clasico. Por tanto, no dispone de ventana de contexto, capacidades generativas ni soporte multilingue. La ficha se adapta a esa naturaleza y marca como no disponibles los parametros que no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (clasificador tabular) |
| Parametros totales | no disponible (no es una red neuronal; el numero de arboles y su profundidad no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 20 columnas de telemetria por ventana de 5 s) |
| Tipos de cuantizacion | no aplica (artefacto joblib; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (mas `metadata.json` con orden de columnas y clases) |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting sobre caracteristicas tabulares. La entrada es una ventana de vuelo de cinco segundos descrita por 20 columnas de telemetria (voltaje, salida de motor, vibracion, calidad de GPS y senales relacionadas). La salida es una distribucion de probabilidad sobre siete clases: vuelo normal y seis familias de fallo. El artefacto se serializa con joblib e incluye un fichero `metadata.json` que fija el orden exacto de las columnas de entrada y el orden de las clases de salida.

El entrenamiento se realizo sobre el dataset `Bashifu/uav-fault-symptom-reports`, generado de forma sintetica con fines academicos. La model card no detalla el numero de muestras, la composicion exacta del dataset, el esquema de validacion ni si hubo ajuste de hiperparametros mas alla de la seleccion de modelo. Tampoco se documenta ningun proceso de RLHF, DPO ni aprendizaje por refuerzo, algo esperable en un clasificador supervisado de este tipo. La innovacion operativa destacable no esta en la arquitectura sino en el uso: agregacion por consenso de cinco ventanas promediando probabilidades, que reduce falsos positivos y sube la exactitud agregada.

## Capacidades

- Clasificacion de ventanas de telemetria de UAV en siete clases (normal y seis familias de fallo).
- Deteccion de fallos con recall reportado del 89,1 % sobre vuelos no vistos.
- Agregacion por consenso temporal: promediar probabilidades de cinco ventanas consecutivas eleva la exactitud al 91,7 %.
- Entrada estrictamente tabular: 20 columnas en el orden definido por `metadata.json`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, de audio ni modo de razonamiento explicito.
- No genera texto: solo emite etiquetas de clase y probabilidades.

## Casos de uso

- Monitorizacion de flota de UAV en tiempo real: el modelo se ejecuta sobre cada ventana de cinco segundos de telemetria y emite una probabilidad de fallo; con el consenso de cinco ventanas se obtiene una alerta mas fiable para el operador de vuelo.
- Mantenimiento predictivo en bancos de pruebas: integrado en una plataforma de test de motores y baterias, clasifica cada ventana de ensayo y permite etiquetar automaticamente episodios de fallo para revision posterior.
- Prefiltro en pipelines de analitica de vuelo: al ser un modelo ligero basado en joblib, puede ejecutarse en el borde o en un servidor modesto para descartar vuelos normales y derivar solo los sospechosos a analisis mas costosos.
- Etiquetado asistido de registros historicos: dado un archivo de telemetria sin anotar, el modelo genera etiquetas por ventana que un ingeniero revisa, acelerando la construccion de datasets supervisados reales.
- Sistema de diagnostico combinado: la model card lo situa junto a un sistema de recuperacion textual de informes de sintomas; el clasificador aporta la senal cuantitativa y el recuperador aporta contexto cualitativo para el diagnostico final.
- Validacion de simuladores y modelos de fallo: al entrenarse con datos sinteticos, sirve como referencia para comprobar si un simulador de UAV reproduce distribuciones de telemetria coherentes con las familias de fallo definidas.
- Docencia e investigacion en diagnostico de sistemas: ejemplo reproducible de pipeline tabular completo (dataset sintetico, gradient boosting, validacion por vuelo y consenso temporal) para cursos de machine learning aplicado.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos sobre vuelos no vistos durante el entrenamiento ni la seleccion de modelo:

| Metrica | Valor |
|---|---|
| Exactitud de test (ventana individual) | 79,3 % |
| F1 macro de test (ventana individual) | 0,797 |
| Exactitud con consenso de cinco ventanas (promedio de probabilidades) | 91,7 % |
| Recall de deteccion de fallos | 89,1 % |

No se publican comparaciones con otros clasificadores en la informacion disponible. La model card senala que la mayoria de los errores se concentran en fallos de baja severidad y en vuelos con bajo voltaje o perturbaciones ambientales, que el modelo confunde con vuelo normal.

## Requisitos de hardware

- VRAM estimada: no aplica; es un artefacto joblib de clasificacion tabular que se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; el modelo no requiere aceleracion por GPU.
- Cabe en cualquier maquina convencional, incluidos equipos de borde y Raspberry Pi, siempre que haya un entorno Python con joblib y las dependencias del estimador.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio HTTP ligero (FastAPI, Flask) o integracion en pipelines de datos; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no publicados. Por la naturaleza del estimador, la inferencia por ventana es del orden de microsegundos a milisegundos en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada. La model card menciona un sistema de recuperacion textual de informes de sintomas dentro del mismo proyecto, pero no ofrece nombre, especificaciones ni resultados numericos de ese componente, por lo que no se puede construir una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bashifu/uav-fault-classifier | no disponible (gradient boosting tabular) | no aplica | 79,3 % exactitud por ventana; 91,7 % con consenso | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos academicos, no con telemetria real de vuelo; no esta certificado para uso autonomo en aeronaves reales.
- Las importancias de caracteristicas del gradient boosting y el analisis de ablacion del notebook 02b describen el comportamiento del modelo, no relaciones causales reales entre senales y fallos.
- El modelo no valida su propia entrada: el orden de columnas y el orden de clases deben coincidir exactamente con `metadata.json`; un desajuste produce predicciones silenciosamente incorrectas.
- Confusion documentada entre fallos de baja severidad y vuelo normal, especialmente en vuelos con bajo voltaje o perturbaciones ambientales; es una limitacion de la senal subyacente segun el autor.
- Sin informacion sobre sesgos demograficos o de otro tipo, al no tratar datos humanos; el riesgo relevante es el sesgo de simulacion respecto a condiciones reales de vuelo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos (fallos no detectados) en escenarios de baja severidad.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales, pero la falta de validacion en datos reales desaconseja su uso en produccion critica sin recalibracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bashifu/uav-fault-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Bashifu/uav-fault-symptom-reports
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
