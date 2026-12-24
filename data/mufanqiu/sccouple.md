# MufanQiu/scCouple

## Resumen

scCouple es un conjunto de pesos publicados junto al articulo *scCouple predicts single-cell fate bias from unpaired snapshots* (Qiu et al., 2026), centrado en predecir el sesgo de destino celular (fate bias) a partir de instantaneas de scRNA-seq no emparejadas. No es un modelo de lenguaje, sino un conjunto de redes neuronales generativas especificas para biologia computacional: un codificador de particion de conteos, un generador de dinamica preentrenado y varios modelos de destino celular por celula.

El paquete incluye tres clases de pesos en formato safetensors: un encoder de 56,5 M de parametros que transforma conteos moleculares sobre 16.485 genes en un estado celular de 128 dimensiones (entrenado con 2.530.807 celulas de 23 conjuntos de datos), un generador preentrenado de 41,3 M de parametros entrenado sobre 1.835 pares ordenados de puntos temporales, y modelos afinados por estudio (LARRY y CellTag-multi) con 3 semillas por ronda y 41,3 M de parametros cada uno.

Es relevante para investigadores de biologia computacional que necesitan reproducir o reutilizar el metodo sin volver a entrenar desde cero. Su valor practico esta en la combinacion de un codificador compartido y generadores de dinamica que modelan transiciones entre instantaneas, evitando la necesidad de datos de linaje emparejados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales generativas de dinamica celular (codificador + generador); arquitectura concreta no especificada en la informacion disponible |
| Parametros totales | 56.530.479 (encoder); 41.259.332 (generador preentrenado y modelos por celula) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); entrada: conteos sobre 16.485 genes, salida de estado latente de 128 dimensiones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (metadatos del repositorio); el contenido es numerico y no linguistico |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict tensor-only) |

## Arquitectura y entrenamiento

El encoder transforma un vector de conteos moleculares sobre 16.485 genes (`genes.tsv`, en orden fijo) en un estado celular de 128 dimensiones. Se entreno una unica vez sobre 2.530.807 celulas de 23 conjuntos de datos y se comparte entre todos los experimentos. El generador de dinamica se preentreno sobre 1.835 pares ordenados de puntos temporales con intervalos de hasta 19 dias; ningun estudio de evaluacion aporta pares al preentrenamiento.

Los modelos de destino por celula se entrenan para los estudios LARRY y CellTag-multi: la ronda 0 con el objetivo poblacional y las rondas 1 y 2 mediante autoemparejamiento (self-coupling), con tres semillas por configuracion. El checkpoint se selecciona sobre celulas de validacion. Para cada carpeta, `config.json` declara la funcion constructora y sus argumentos; los pesos cargan con `strict=True`. La reproducibilidad esta garantizada por `MANIFEST.sha256` y por el script de descarga en el repositorio de codigo.

## Capacidades

- Prediccion del sesgo de destino celular (cell fate bias) a nivel de celula individual.
- Codificacion de conteos de scRNA-seq a un estado latente de 128 dimensiones para 16.485 genes.
- Modelado generativo de dinamica temporal a nivel poblacional (generador preentrenado).
- Prediccion de destinos a partir de instantaneas no emparejadas, sin necesidad de datos de linaje emparejados.
- Soporte offline en CPU con resultados reproducibles (diferencias <= 1,5e-6 en float32 respecto a los estados publicados).
- No dispone de capacidades de texto, vision, tool calling ni agentes.

## Casos de uso

- Prediccion de sesgo de destino en estudios de desarrollo: usar los modelos afinados de LARRY o CellTag-multi para inferir hacia que tipo celular se inclina cada celula a partir de una instantanea, sin necesidad de trayectorias emparejadas.
- Analisis de efectos de perturbacion a nivel poblacional: aplicar el generador preentrenado para modelar transiciones entre puntos temporales y estimar el efecto de una condicion sobre la composicion celular.
- Reutilizacion del codificador en pipelines propios: integrar el encoder de 128 dimensiones como representacion latente de celulas y reutilizarla en tareas downstream (clustering, herramientas de analisis de trayectorias).
- Reproduccion de resultados del articulo: cargar los pesos con `config.json` y el manifiesto SHA-256 para verificar bit a bit los estados publicados y reproducir las figuras del paper.
- Benchmarking de metodos de destino celular: usar LARRY y CellTag-multi como referencia para comparar nuevos metodos de inferencia de destinos sobre instantaneas no emparejadas.
- Analisis a gran escala en entornos con GPU o CPU: procesar conjuntos de datos masivos (millones de celulas) con un codificador compartido y modelos por estudio afinados, aprovechando el formato safetensors (sin codigo en pickle).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 3,4 GB en disco; el encoder (56,5 M) y cada generador (41,3 M) cargan en memoria de forma independiente, por lo que la inferencia individual cabe en GPU consumer de 8-16 GB.
- GPU recomendadas: cualquier NVIDIA con >=8 GB de VRAM para inferencia; el entrenamiento se realizo en GPUs NVIDIA segun el autor.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de cada modulo (41-56 M de parametros).
- Opciones de despliegue: PyTorch (CPU y CUDA), cargando via safetensors; el repositorio de codigo incluye `scripts/download.py` y `scripts/prepare_work.py`.
- Latencia y throughput: no disponibles; el autor reporta verifi cacion en CPU (AMD EPYC 9654, 8 hilos) con diferencia <=1,5e-6 en los estados de 1.000 celulas.

## Comparativa con modelos similares

No se dispone de comparativa numerica con modelos de destino celular similares en la informacion proporcionada. El paper relacionado del mismo autor, Chreode, es un trabajo anterior de prediccion poblacional con repositorio y pesos propios, pero no se aportan datos comparativos.

| Modelo | Autor | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scCouple | MufanQiu | 41,3-56,5 M | 16.485 genes, estado de 128 dim. | MIT | Hugging Face (pesos) y GitHub (codigo) |
| Chreode | MufanQiu | No disponible | No disponible | No disponible | Repositorio y pesos propios (no comparables en datos) |

## Limitaciones y advertencias

- Los modelos afinados cubren solo los estudios LARRY y CellTag-multi; no se incluyen modelos de ablacion ni modelos afinados de forecasting.
- Las ablaciones del modelo de destino por celula y del encoder requieren entradas no incluidas en esta publicacion.
- La reproducibilidad de muestras en GPU esta garantizada solo en el mismo modelo de GPU; en otro hardware pueden diferir en los ultimos digitos.
- El repositorio de datos y el codigo mantienen el nombre Chreode en ficheros e identificadores por compatibilidad con SHA-256; esto puede confundir al usuario.
- No es un modelo de lenguaje: no tiene capacidades textuales, de razonamiento general ni de tool calling, y los metadatos de idioma ("en") no implican procesamiento linguistico.
- La licencia MIT cubre los pesos y el codigo, pero los datos de entrenamiento tienen sus propios terminos en el repositorio de datasets.
- Riesgo de sesgo: al entrenarse sobre datos biologicos publicos, los sesgos de los conjuntos de datos de origen pueden trasladarse a las predicciones; no se documentan analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MufanQiu/scCouple
- Repositorio de codigo: https://github.com/MufanQiu/scCouple
- Repositorio de datos: https://huggingface.co/datasets/MufanQiu/scCouple
- Repositorio de Chreode: https://github.com/MufanQiu/Chreode
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
