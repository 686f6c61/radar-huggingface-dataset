# anastasiyayudo/HFrEF

## Resumen

HFrEF prediction model es un clasificador tabular basado en XGBoost que estima la probabilidad de insuficiencia cardiaca con fraccion de eyeccion reducida (HFrEF, definida como fraccion de eyeccion inferior al 40 %) a partir de caracteristicas derivadas de un electrocardiograma sintetico de 12 derivaciones y de un panel de laboratorio tambien sintetico. Lo publica el usuario anastasiyayudo en Hugging Face como artefacto de un curso o proyecto educativo, y no como un modelo de lenguaje ni un sistema de IA generativa.

El modelo no procesa texto ni imagenes: consume un vector de caracteristicas tabulares ya extraidas y devuelve una clasificacion binaria con probabilidad asociada. Su interes practico es metodologico: ilustra un flujo completo de clasificacion clinica con datos sinteticos, separacion estricta entre caracteristicas y etiqueta (la etiqueta llega por una tabla de resultados con retraso, de modo que el modelo nunca la ve en el momento de la prediccion) y metricas de calibracion explicitas.

Es relevante ahora como ejemplo de buenas practicas en evaluacion de modelos tabulares sanitarios: reporta AUROC, AUPRC, Brier score y ECE, y advierte de forma explicita de que no debe usarse para ninguna decision clinica real. El repositorio es de tamano practicamente nulo (0,0 GB) y el peso se distribuye como un unico fichero joblib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting sobre arboles de decision) |
| Parametros totales | no disponible (no aplica; modelo de arboles, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de ancho fijo, no disponible el numero exacto de caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; no se publican variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo tabular, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_20260925_130635.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost, es decir, un ensamblado de arboles de decision potenciado por gradiente. No hay transformer, ni mecanismos de atencion, ni capas de embeddings: la entrada es un conjunto de caracteristicas tabulares derivadas de senales de EKG de 12 derivaciones y de un panel de laboratorio, y la salida es una probabilidad de HFrEF.

El dato clave del diseno es que todos los datos de entrenamiento son sinteticos, generados por un generador propio del autor, y que la etiqueta (fraccion de eyeccion inferior a 40) se excluye deliberadamente del conjunto de caracteristicas. La verdad de referencia llega con retraso en una tabla de resultados separada, de modo que el modelo nunca ve la respuesta en el momento de la prediccion. Esa separacion es la que hace que el AUROC sea honesto (alto pero no perfecto) y que la monitorizacion posterior tenga sentido. No se detalla en la informacion disponible el numero de muestras de entrenamiento, la composicion exacta del dataset sintetico ni si hubo ajuste de hiperparametros o validacion cruzada.

## Capacidades

- Clasificacion binaria tabular: predice la presencia o ausencia de HFrEF a partir de caracteristicas derivadas de EKG y analitica.
- Salida de probabilidad calibrada, con ECE reportado de 0,0534, lo que permite umbralizar segun el coste clinico asumido.
- Entrada multimodal en origen (senal de EKG de 12 derivaciones mas panel de laboratorio), aunque el modelo consume solo las caracteristicas ya extraidas, no las senales en bruto.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Docencia y practicas de machine learning clinico: sirve como ejemplo completo de pipeline tabular con separacion de etiqueta, metricas de calibracion y monitorizacion, adecuado para asignaturas de ciencia de datos en salud.
- Prototipado de sistemas de cribado: permite ensayar la logica de un cribado de HFrEF sobre datos sinteticos antes de disponer de datos reales anonimizados, sin riesgo de privacidad.
- Pruebas de integracion de servicios de inferencia tabular: al cargarse con joblib en pocas lineas, es util para validar el despliegue de un endpoint de clasificacion en un entorno de desarrollo.
- Generacion de datos de prueba para cuadros de mando clinicos: sus probabilidades permiten poblar dashboards y alertas con distribuciones realistas de riesgo, siempre sobre datos sinteticos.
- Evaluacion de tecnicas de calibracion y umbralizacion: el ECE y el Brier score publicados permiten comparar metodos de recalibracion (Platt, isotonic) sobre un caso con etiqueta retardada.
- Estudio de deriva y monitorizacion: el diseno con tabla de resultados separada lo convierte en un banco de pruebas para medir retraso en la llegada de la verdad de referencia y su efecto en las metricas.
- Comparacion de algoritmos tabulares: sirve como linea base XGBoost frente a regresion logistica o random forest en experimentos docentes con datos sinteticos.

## Benchmarks y rendimiento

Metricas de evaluacion publicadas por el autor:

| Metrica | Valor |
|---|---|
| AUROC | 0,9349 |
| AUPRC | 0,4572 |
| Brier score | 0,0579 |
| ECE (calibracion) | 0,0534 |

Matriz de confusion (filas = real, columnas = predicho):

| | Predicho negativo | Predicho positivo |
|---|---|---|
| Real negativo | 342 | 31 |
| Real positivo | 13 | 14 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: XGBoost con un numero reducido de arboles se ejecuta en milisegundos por muestra en cualquier CPU moderna; no requiere GPU.
- VRAM estimada: 0 GB; el modelo no usa GPU para inferencia en el escenario habitual.
- GPU recomendadas: no aplica. Si se quisiera acelerar el entrenamiento, una GPU consumer como RTX 3060 o superior bastaria, pero no se dispone de datos de rendimiento.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y el fichero joblib se carga en memoria principal.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servido mediante FastAPI, Flask o BentoML; tambien es posible exportarlo a otros formatos si el autor lo permitiera, aunque no se documenta.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del algoritmo, la latencia esperada es de orden de milisegundos por peticion en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados por el mismo autor ni sobre alternativas equivalentes con datos sinteticos de EKG y HFrEF en la informacion proporcionada. Como referencia generica de categoria, un clasificador XGBoost tabular se situaria frente a alternativas como regresion logistica, random forest o LightGBM, pero no hay resultados publicados para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HFrEF prediction model | no aplica (arboles) | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso clinico prohibido: el propio autor indica que es un artefacto de curso y que no debe usarse para ninguna decision clinica real.
- Datos exclusivamente sinteticos: el rendimiento sobre poblacion real no esta validado y probablemente no se transfiera.
- AUPRC moderado (0,4572) pese al AUROC alto: con clases desbalanceadas, la precision en la clase positiva es limitada y el umbral por defecto generaria falsos positivos.
- Sensibilidad baja en la matriz de confusion: solo 14 de 27 casos positivos reales se detectan, lo que refleja un problema de recall relevante para cribado.
- Riesgo de sesgo del generador sintetico: las distribuciones aprendidas reflejan las suposiciones del generador, no la variabilidad epidemiologica real.
- Sin soporte de texto ni de idiomas: no es un modelo de lenguaje y no debe evaluarse con criterios de LLM.
- Sin informacion sobre el numero ni la naturaleza exacta de las caracteristicas de entrada, lo que dificulta la reproducibilidad.
- Licencia MIT: permite uso comercial y modificacion, pero la ausencia de garantias y la advertencia clinica del autor deben mantenerse en cualquier redistribucion.
- Sin datos de rendimiento por subgrupos (edad, sexo, etnia), por lo que no se puede evaluar equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anastasiyayudo/HFrEF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
