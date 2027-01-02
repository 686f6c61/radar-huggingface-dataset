# Mertparlak/tabular-v1

## Resumen

Tabular v1 es un clasificador tabular de tipo in-context learning desarrollado por el usuario Mertparlak y publicado en Hugging Face. El modelo recibe un contexto etiquetado (hasta 2.048 filas y 100 columnas) y devuelve una distribucion de probabilidad sobre las clases presentes en ese contexto para cada fila de consulta, sin necesidad de reentrenamiento. Con 3.827.276 parametros, esta disenado para ejecutarse en CPU y resolver tareas de clasificacion tabular con datos numericos y nominales, incluyendo valores faltantes.

La relevancia de este modelo radica en su enfoque: en lugar de requerir un ajuste supervisado por tarea, aprende a clasificar a partir de ejemplos proporcionados en el contexto, de forma analoga a los modelos de lenguaje con few-shot prompting aplicados a tablas. Fue preentrenado desde inicializacion aleatoria sobre 512.000 tareas de clasificacion sinteticas generadas por un generador propio del proyecto, lo que permite cubrir multiples dominios sin datos reales de entrenamiento.

El checkpoint se distribuye en formato safetensors con pesos de inferencia y una herramienta CSV en Python que procesa los datos localmente en CPU por defecto con cuatro hilos de PyTorch. Es un proyecto de investigacion temprano, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificacion de celdas, dos bloques de codificacion de filas (4 cabezas, ancho 96) y siete bloques Transformer (6 cabezas), mas rama numerica y votos de vecindad |
| Parametros totales | 3.827.276 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.048 filas etiquetadas y hasta 100 columnas de caracteristicas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferencia en PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres etapas. Primero, un codificador de celdas de ancho 96 combina rangos derivados del contexto, resumenes numericos estandarizados y robustos, y caracteristicas de base radial; para celdas nominales usa frecuencia en el contexto e identidad de categoria, con una mascara explicita para valores faltantes y 16 slots de memoria por columna para resumenes. Despues, dos bloques de codificacion de filas con cuatro cabezas de atencion a ancho 96 comprimen resumenes de atencion y un termino de pares de caracteristicas de bajo rango a ancho 192. Finalmente, una pila de contexto de siete bloques Transformer con seis cabezas cachea claves y valores para que cada fila de consulta use el contexto etiquetado de forma independiente de las demas filas de consulta.

La prediccion de clase combina puntuaciones aprendidas de los bloques 3, 5 y 7, una rama de relaciones numericas cuando es compatible y votos de vecindad a cuatro escalas de distancia. Las representaciones de clase y las probabilidades previas provienen del contexto suministrado. La calibracion ajusta los logits y los pesos relativos de las ramas usando filas retenidas del propio contexto etiquetado; las etiquetas de consulta solo se usan para evaluacion.

El preentrenamiento parte de inicializacion aleatoria (semilla 20261230) y usa exclusivamente 512.000 tareas sinteticas, con 16.224 actualizaciones del optimizador y 49.166.176 etiquetas de consulta. Cada tarea tiene 64, 96 o 128 consultas y el lote de tareas es 4 durante las primeras 1.024. El generador sintetico varia numero de filas y caracteristicas, numero de clases y desbalanceo, cardinalidad categorica, relaciones no lineales, valores faltantes y caracteristicas ruido. Las familias de tareas incluyen grafos (24%), arboles (17%), distribuciones multimodales (14%), tipo sensor (10%), no lineales (10%), de tipo mixto (10%), dirigidas por eventos (5%) y de reglas de comparacion (10%). Los objetivos auxiliares supervisan predicciones neurales intermedias y terminales, dan peso a clases infrarrepresentadas, acercan ejemplos de frontera de la misma clase y mejoran la separacion respecto a clases vecinas, ademas de supervisar la decision de enrutamiento sobre predicciones expertas congeladas.

## Capacidades

- Clasificacion tabular supervisada en contexto: devuelve una distribucion de probabilidad sobre las clases del contexto para cada fila de consulta.
- Soporte de tareas binarias y multiclase (2 a 10 clases), con todas las clases candidatas representadas en el contexto.
- Manejo de columnas numericas y nominales, incluyendo valores faltantes con mascara explicita.
- Funcionamiento con contextos de hasta 2.048 filas etiquetadas y 100 columnas de caracteristicas.
- Reutilizacion del mismo contexto para multiples lotes de consulta mediante cache de claves y valores.
- Descodificacion de categorias desconocidas: los valores nominales ausentes del contexto se asignan a una via de categoria desconocida.
- Inferencia en CPU por defecto con cuatro hilos de PyTorch.
- Capacidad de generalizar entre dominios distintos con el mismo checkpoint (por ejemplo, asistencia a clases y inspeccion de paquetes).
- No soportada: regresion de objetivos continuos (precios, etc.), que requeriria un modelo de regresion separado.

## Casos de uso

- Clasificacion de asistencia a eventos: una empresa puede usar las reservas historicas etiquetadas como asistio o falto como contexto y predecir la probabilidad de asistencia de nuevas reservas, apoyandose en las 2.048 filas de contexto y en columnas como meses de antiguedad y dias entre reserva y evento.
- Inspeccion de calidad con datos sinteticos: el ejemplo incluido de inspeccion de paquetes con tres clases muestra como usar el checkpoint para tareas multiclase con columnas mixtas y valores faltantes, sin reentrenamiento.
- Puntuacion de riesgo en pipelines de datos: dado un contexto de clientes etiquetados por morosidad, el modelo puede puntuar nuevos registros en lotes sucesivos aprovechando la cache del contexto.
- Clasificacion de registros de sensores en entornos de borde: con 3,8 millones de parametros y ejecucion en CPU, el modelo es adecuado para dispositivos sin GPU que clasifican lecturas de sensores etiquetadas por tipo de evento.
- Prototipado rapido de modelos tabulares: un analista puede evaluar la viabilidad de una tarea de clasificacion con unas pocas centenas de filas etiquetadas antes de invertir en un modelo supervisado dedicado.
- Segmentacion de clientes con categorias de alta cardinalidad: el generador de entrenamiento cubre cardinalidades categoricas variables y clases raras, lo que permite clasificar registros nominales con categorias infrecuentes usando la via de categoria desconocida.
- Automatizacion de triajes administrativos: clasificar solicitudes con columnas numericas y nominales en categorias predefinidas, ejecutando el CSV localmente conforme al diseno del bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo tiene 3.827.276 parametros (unos 15,3 MB en fp32), por lo que la inferencia cabe en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el bundle esta pensado para CPU por defecto.
- Cabe en GPU consumer: si, practicamente cualquier GPU con unos pocos MB de memoria libre, aunque el autor no publica cifras especificas.
- Opciones de despliegue: ejecucion local en Python 3.11 o posterior con PyTorch y la herramienta `predict.py` sobre archivos CSV; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica cuatro hilos de PyTorch por defecto y ejemplos con 192 filas etiquetadas de contexto, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tabular v1 (Mertparlak) | 3.827.276 | 2.048 filas, 100 columnas | In-context learning tabular con preentrenamiento sintetico | no disponible | Hugging Face, 0 descargas |
| Alternativas como TabPFN | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| XGBoost / LightGBM (no neuronales) | no disponible | no disponible | Aprendizaje supervisado clasico por tarea | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para realizar una comparativa cuantitativa con modelos de la misma categoria; las filas de alternativas indican unicamente la ausencia de datos en esta busqueda.

## Limitaciones y advertencias

- Modelo de investigacion temprano: el repositorio tiene 0 descargas y 0 likes, con fechas de creacion y actualizacion del 1 de enero de 2027, sin senales de mantenimiento.
- Licencia no disponible: no se puede verificar los terminos de uso comercial ni la redistribucion.
- No admite regresion: los objetivos continuos como precios requieren otro tipo de modelo.
- Entrenamiento 100% sintetico: el rendimiento sobre distribuciones reales queda sin validar y puede degradarse ante datos fuera de la cobertura del generador.
- Riesgo de calibracion dependiente del contexto: los logits se ajustan con filas retenidas del propio contexto, por lo que contextos pequenos o atipicos pueden producir probabilidades poco fiables.
- Limite de 10 clases y 2.048 filas de contexto: tareas con mas clases o contextos mayores no estan soportadas segun la model card.
- Categorias desconocidas: los valores nominales ausentes del contexto se enrutaran a la via de categoria desconocida, lo que introduce sesgo en predicciones con vocabularios nuevos.
- No se han publicado benchmarks: no hay evidencia cuantitativa de precision frente a modelos supervisados tradicionales.
- El ejemplo de Python con cuatro filas de contexto es solo ilustrativo del formato; los CSV ejecutables usan 192 filas etiquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mertparlak/tabular-v1
- Archivo de predicciones de ejemplo: https://huggingface.co/Mertparlak/tabular-v1/blob/main/examples/predictions.json
- Metadatos del checkpoint y hashes: https://huggingface.co/Mertparlak/tabular-v1/blob/main/release.json
