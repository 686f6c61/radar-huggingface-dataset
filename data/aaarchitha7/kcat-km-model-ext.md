# aaarchitha7/kcat-km-model-ext

## Resumen

kcat-km-model-ext es un modelo de regresión publicado por el usuario aaarchitha7 en Hugging Face como participación en la competición Leak CURBER, una tarea de predicción conjunta de parámetros enzimáticos. El modelo recibe pares formados por la secuencia de aminoácidos de una enzima y la representación SMILES de un sustrato, y devuelve dos valores numéricos: el logaritmo en base 10 de la constante catalítica (log10_kcat) y el logaritmo en base 10 de la constante de Michaelis (log10_km). No es un modelo de lenguaje ni un transformer generativo, sino un estimador supervisado empaquetado con un pipeline de inferencia reproducible.

El repositorio sigue el formato exigido por el leaderboard: incluye un Dockerfile, un script predict.py y los pesos en formato safetensors, con un tamaño total de 0,2 GB. La evaluación se ejecuta exclusivamente en CPU, con 2 vCPU, 16 GB de RAM y un límite de 15 minutos para todo el conjunto de entradas, sin acceso a red. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales más allá de la atribución.

Su relevancia es acotada: se trata de un artefacto de competición orientado a un benchmark académico de bioinformática, no de un modelo de propósito general. Resulta útil como referencia de baseline mejorado para quien aborde la predicción de kcat y Km, y como ejemplo de empaquetado reproducible de modelos científicos para evaluación ciega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no especifica la familia; se distribuye como pipeline de inferencia con pesos safetensors) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: secuencia proteica y SMILES, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada no textual en lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del estimador. El repositorio se presenta como un "starter model" para la tarea conjunta kcat–Km, con un pipeline que debe cumplir una interfaz fija: entrada en Parquet con columnas `id`, `smiles` y `sequence`, y salida en CSV con `id`, `log10_kcat` y `log10_km`. El baseline de referencia que acompaña a la competición es una regresión ridge con dos salidas, cuyas características son la longitud de la secuencia, la longitud del SMILES, las frecuencias de aminoácidos y las frecuencias de caracteres del SMILES. No se indica si este modelo extiende ese baseline, lo sustituye por un modelo de aprendizaje profundo o combina ambas aproximaciones.

El único dato concreto sobre los datos de entrenamiento es la divulgación de datos externos: el autor declara que el modelo se entrenó con filas adicionales procedentes de CatPred-DB, con fuentes y filtrado documentados en `external_data/EXTERNAL_DATA.md`. No se especifican el número de muestras, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO (carente de sentido en una tarea de regresión). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Predicción conjunta de log10_kcat y log10_km a partir de la secuencia de una enzima y el SMILES de un sustrato.
- Salida en formato CSV con identificadores alineados uno a uno con la entrada, sin duplicados ni omisiones.
- Inferencia íntegramente en CPU, sin dependencia de GPU ni de red durante la evaluación.
- Empaquetado reproducible mediante Docker, con imagen construible en menos de 30 minutos y repositorio inferior a 4 GiB.
- Ejecución dentro de un presupuesto de 2 vCPU, 16 GB de RAM y 15 minutos para el conjunto completo de entradas.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües, visión ni audio.

## Casos de uso

- Priorización de experimentos en ingeniería de enzimas: dado un panel de mutantes de una enzima y un sustrato de interés, el modelo estima log10_kcat y log10_km para cada variante y permite ordenar candidatos antes de ensayos húmedos, reduciendo el número de experimentos necesarios.
- Filtrado de pares enzima-sustrato en bases de datos metabólicas: integrado en un pipeline que recorre reacciones de una base de datos, el modelo puntúa cada par y descarta combinaciones con Km predicha fuera de rango fisiológico plausible.
- Anotación de parámetros en modelos cinéticos a escala de genoma: para reconstrucciones metabólicas donde faltan constantes catalíticas, el modelo aporta estimaciones iniciales que luego se refinan con datos experimentales.
- Comparación de sustratos para una enzima concreta: manteniendo fija la secuencia y variando el SMILES, se obtiene un perfil de preferencia de sustrato que orienta la selección de sustratos en ensayos de actividad.
- Docencia y reproducción de benchmarks: el repositorio sirve como plantilla funcional para que estudiantes ejecuten una evaluación ciega completa con Docker, sin GPU y con límites de recursos explícitos.
- Baseline para desarrollo de modelos cinéticos: al estar empaquetado con interfaz fija y licencia MIT, se puede reutilizar como punto de partida y comparación en proyectos internos de predicción de parámetros enzimáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las métricas de evaluación de la competición (correlación de rangos de Spearman y RMSE por objetivo, con ranking por la media de las dos SCC), pero no incluye puntuaciones obtenidas por este modelo ni por el baseline.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- Memoria RAM: el evaluador asigna 16 GB como máximo; el repositorio pesa 0,2 GB, por lo que la carga del modelo es ligera en comparación con el límite.
- CPU: 2 vCPU en el entorno de evaluación; no se requieren instrucciones vectoriales específicas más allá de las estándar de x86-64.
- GPU: no se utiliza ninguna; el entorno no dispone de GPU.
- Cabe en cualquier equipo de consumo: portátil, estación de trabajo o contenedor en la nube con 2 núcleos.
- Opciones de despliegue: Docker sobre Linux x86-64 con Python en `/usr/local/bin/python` y directorio de trabajo `/app`; la ejecución se lanza directamente con `python /app/predict.py --input INPUT --output OUTPUT`.
- Latencia y throughput: no disponibles; el único dato es el límite de 15 minutos para el conjunto completo de entradas, que incluye la descarga de la imagen, la carga del modelo y la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-km-model-ext | Regresor enzima-sustrato | no disponible | no aplica | MIT | Hugging Face, repositorio público |
| Baseline ridge de Leak CURBER | Regresión ridge con características manuales | no aplica | no aplica | no disponible | Hugging Face, dataset y starter públicos |
| CatPred | Modelo de predicción de parámetros cinéticos | no disponible | no aplica | no disponible | Referenciado como fuente de datos externos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el número de parámetros ni el volumen de datos de entrenamiento, lo que impide auditar el modelo y estimar su comportamiento fuera de la distribución de la competición.
- El entrenamiento incorpora datos externos de CatPred-DB; si esos datos solapan con los conjuntos de validación o test de la competición, las puntuaciones podrían estar infladas. El autor declara el filtrado aplicado, pero no se detalla en la información disponible.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de extrapolación silenciosa: el modelo devuelve siempre dos números, incluso para pares enzima-sustrato muy alejados de los datos de entrenamiento, sin señal de incertidumbre ni intervalos de confianza.
- El modelo está diseñado para ejecutarse en CPU con límites estrictos de tiempo y memoria; arquitecturas más pesadas o dependencias que requieran red no son viables en el entorno de evaluación.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (CatPred-DB) puede imponer condiciones adicionales que no se detallan en el repositorio.
- El repositorio no declara idiomas soportados ni pipeline de Hugging Face, lo que limita su uso con las utilidades estándar de la librería `transformers`.
- El modelo está atado a un formato de entrada y salida concreto; cualquier cambio en el esquema de columnas provoca el fallo de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaarchitha7/kcat-km-model-ext
- Dataset de la competición: https://huggingface.co/datasets/starkAhmed43/leak-curber-kcat-km
- Modelo starter del baseline: https://huggingface.co/starkAhmed43/leak-curber-kcat-km-starter
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignación de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
