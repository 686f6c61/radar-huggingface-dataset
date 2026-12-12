# aaarchitha7/kcat-km-final1

## Resumen

`aaarchitha7/kcat-km-final1` es un modelo de regresión molecular publicado en Hugging Face como participación en la competición Leak CURBER, concretamente en la tarea conjunta de predicción de `kcat` y `Km` (constante catalítica y constante de Michaelis-Menten) a partir de la secuencia de aminoácidos de una enzima y la estructura SMILES de un sustrato. No se trata de un modelo de lenguaje generativo, sino de un artefacto de predicción supervisada empaquetado en un repositorio de 0,2 GB con pesos en formato safetensors y licencia MIT.

La model card describe el marco de la competición: la entrada es un Parquet con columnas `id`, `smiles` y `sequence`, y la salida es un CSV con `id`, `log10_kcat` y `log10_km`. La evaluación se realiza mediante correlación de rangos de Spearman (SCC) y RMSE por objetivo, y el ranking se ordena por la media de las dos SCC. El evaluador ejecuta el modelo en CPU exclusivamente, con 2 vCPU, 16 GB de RAM y un límite de 15 minutos para todos los inputs, sin GPU ni red.

El interés de esta ficha es limitado para quien busque un modelo de propósito general: se trata de un checkpoint de competición sin pipeline declarado, sin idiomas definidos y sin métricas publicadas en la información disponible. Es relevante como referencia de formato de entrega (Dockerfile, `predict.py`, límites de recursos) para tareas de predicción enzimática, no como modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un GNN, un modelo basado en descriptores o un ensemble). La model card unicamente indica que se trata de un "starter model" para la tarea conjunta kcat-Km y que el participante debe entrenar su propio modelo y subirlo a un repositorio publico de Hugging Face para someterlo al leaderboard.

Respecto a los datos, la model card declara el uso de filas adicionales de CatPred-DB como datos externos, con un fichero `external_data/EXTERNAL_DATA.md` que documenta las fuentes y el filtrado aplicado. Los datos publicos de la competicion son `train.parquet` (con etiquetas) y `val_inputs.parquet` (solo entradas); las etiquetas de validacion y los datos de test son privados. El baseline oficial, que no necesariamente coincide con este checkpoint, es una regresion ridge con dos salidas cuyas caracteristicas son la longitud de secuencia, la longitud del SMILES, las frecuencias de aminoacidos y las frecuencias de caracteres del SMILES, entrenada solo con el split de entrenamiento. No se indica si este modelo concreto incorpora RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades

- Prediccion de `log10_kcat` y `log10_km` a partir de pares enzima-sustrato (secuencia proteica y SMILES).
- Regresion multiobjetivo con dos salidas simultaneas por instancia.
- Ejecucion en CPU sin GPU, disenada para un entorno restringido de 2 vCPU y 16 GB de RAM.
- Empaquetado reproducible mediante Dockerfile con Python en `/usr/local/bin/python` y directorio de trabajo `/app`.
- Entrada en formato Parquet y salida en CSV con columnas exactas `id,log10_kcat,log10_km`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Prediccion de parametros cineticos en cribado enzimatico: dado un lote de pares enzima-sustrato en Parquet, el modelo devuelve estimaciones de `log10_kcat` y `log10_km` que permiten priorizar candidatos antes de ensayos de laboratorio, gracias a su ejecucion en CPU y a su bajo coste de despliegue.
- Participacion en el leaderboard Leak CURBER: el repositorio cumple el contrato de entrega (Dockerfile, `predict.py`, README) y puede someterse directamente a la validacion del espacio de Hugging Face, lo que lo hace util como plantilla de submission.
- Punto de partida para reentrenamiento: al ser un "starter model" con licencia MIT, un equipo puede sustituir `predict.py`, `requirements.txt` y los pesos manteniendo la interfaz de entrada/salida exigida por el evaluador.
- Evaluacion de pipelines de feature engineering: permite comparar un enfoque basado en descriptores (longitudes y frecuencias) frente a alternativas mas complejas bajo el mismo protocolo de SCC y RMSE.
- Docencia y practicas de bioinformatica computacional: el flujo completo (descarga de datos, entrenamiento, contenedor Docker, envio al leaderboard) sirve como ejercicio reproducible en un curso con Moodle, tal como sugiere la model card.
- Integracion en un servicio interno de anotacion enzimatica: al ejecutarse sin red y con un limite de 15 minutos para todos los inputs, puede desplegarse en un contenedor aislado que procese lotes de candidatos y devuelva un CSV consumible por un LIMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define las metricas de evaluacion (SCC y RMSE por objetivo, ranking por media de SCC) pero no incluye puntuaciones de este checkpoint ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el evaluador oficial no dispone de GPU.
- GPU recomendadas: ninguna; el modelo esta disenado para CPU.
- Cabida en GPU de consumo: no procede segun la informacion disponible.
- Recursos de evaluacion: 2 vCPU, 16 GB de RAM, 15 minutos para todos los inputs, sin red.
- Limites de empaquetado: imagen Linux x86-64, build en menos de 30 minutos, repositorio de 4 GiB o menos, ningun fichero escrito por `predict.py` superior a 16 MiB.
- Opciones de despliegue: Docker (obligatorio para la competicion) con `python /app/predict.py --input INPUT --output OUTPUT`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aaarchitha7/kcat-km-final1` | no disponible | no aplica | no publicado | MIT | Hugging Face, 0 descargas, 0 likes |
| `starkAhmed43/leak-curber-kcat-km-starter` | no disponible | no aplica | baseline ridge, sin cifras publicadas | no disponible | Hugging Face (referenciado en la model card) |
| CatPred-DB (conjunto de datos) | no aplica | no aplica | no aplica | no disponible | Fuente de datos externos citada |

No se dispone de datos suficientes para comparar con otros modelos de prediccion de kcat/Km fuera del ecosistema de la competicion.

## Limitaciones y advertencias

- No se documenta la arquitectura, el tamano ni el proceso de entrenamiento, lo que impide auditar el modelo y estimar su robustez fuera del split de la competicion.
- Riesgo de sesgo de dominio: el entrenamiento incorpora filas externas de CatPred-DB, cuyo filtrado solo se describe en `external_data/EXTERNAL_DATA.md`; la distribucion de enzimas y sustratos puede no representar aplicaciones industriales reales.
- Riesgo de alucinacion en sentido amplio: al ser un regresor, puede producir predicciones con valores finitos pero fisicamente implausibles; el evaluador solo rechaza valores no finitos o con valor absoluto superior a 1.000.000.
- Restricciones de contexto e idioma: no aplica el concepto de ventana de contexto ni de idioma, pero la entrada exige exactamente las columnas `id`, `smiles` y `sequence`, y la salida exactamente `id,log10_kcat,log10_km`.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia de los datos externos de CatPred-DB debe verificarse por separado antes de un uso en produccion.
- Caveats de produccion: sin GPU ni red en el evaluador, sin entrypoints de Docker ni hooks de shell, y con un maximo de 15 minutos para todos los inputs; cualquier dependencia que requiera descarga en tiempo de inferencia hara fallar la evaluacion.
- Sin métricas publicadas ni descargas registradas, por lo que no hay evidencia externa de calidad mas alla de la validacion privada del leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaarchitha7/kcat-km-final1
- Modelo starter de referencia: https://huggingface.co/starkAhmed43/leak-curber-kcat-km-starter
- Dataset de la competicion: https://huggingface.co/datasets/starkAhmed43/leak-curber-kcat-km
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignacion de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
