# Angione-Lab/Shape2Force

## Resumen

Shape2Force (S2F) es un modelo de aprendizaje profundo desarrollado por Angione-Lab que predice mapas de tension de traccion (traction-stress) a partir de imagenes de campo claro (bright-field) de celulas individuales y esferoides. El modelo resuelve un problema clasico en mecanobiologia: la medicion de fuerzas que las celulas ejercen sobre su sustrato requiere tecnicas costosas como microscopia de fuerzas de traccion (TFM) con microesferas fluorescentes; S2F elimina esa necesidad al inferir el mapa de fuerzas directamente desde una imagen de microscopia optica sin marcaje.

El modelo se distribuye como un conjunto de checkpoints en PyTorch (formato `.pth`) con una arquitectura basada en pix2pix/GAN, complementada por una U-Net con atencion supervisada de 11,8 M de parametros como baseline. El repositorio ocupa 3,1 GB e incluye una aplicacion Streamlit, notebooks de inferencia y evaluacion, y scripts de entrenamiento y fine-tuning. Esta orientado a laboratorios de biologia celular que necesiten estimar tensiones mecanicas sin infraestructura de TFM.

La relevancia actual del modelo reside en su caracter label-free: permite obtener mapas de tension a partir de imagenes de campo claro rutinarias, lo que reduce coste y complejidad experimental. La licencia MIT facilita su adopcion tanto en investigacion academica como en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN tipo pix2pix (generador image-to-image); baseline: U-Net con atencion supervisada |
| Parametros totales | no disponible para los checkpoints S2F; baseline U-Net: 11,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (checkpoints) |

## Arquitectura y entrenamiento

S2F emplea una arquitectura de traduccion imagen-a-imagen basada en pix2pix, un marco GAN condicional en el que un generador transforma la imagen de campo claro en un mapa de tension de traccion y un discriminador evalua la plausibilidad del mapa generado durante el entrenamiento. Se publican cuatro checkpoints: dos para celula individual (uno que acepta imagen y ajuste de sustrato, y otro solo imagen) y dos para esferoides (uno S2F y otro correspondiente a una U-Net con atencion supervisada de 11,8 M de parametros). El modelo con sustrato permite condicionar la prediccion al valor de rigidez del sustrato (por defecto 6 kPa, con presets y valores manuales).

El entrenamiento se realiza con pares de imagen de campo claro y mapa de fuerza (heatmap en escala de grises), organizados en carpetas `train/` y `test/`, con ficheros opcionales de metadatos (area celular y suma de fuerza). El repositorio incluye scripts de entrenamiento (`training.train`) con opciones de numero de epocas, tipo de modelo, sustrato y reanudacion desde checkpoint. No se especifican en la model card el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de aumento de datos o regularizacion concretas; esa informacion no esta disponible.

## Capacidades

- Prediccion de mapas de tension de traccion a partir de imagenes de campo claro de celulas individuales.
- Prediccion de mapas de tension para esferoides celulares.
- Condicionamiento por rigidez del sustrato en la variante S2F + substrate (presets o valores manuales en kPa).
- Inferencia por lotes sobre carpetas de imagenes mediante notebooks de Jupyter.
- Evaluacion cuantitativa contra ground truth con calculo de metricas y visualizacion de predicciones.
- Entrenamiento y fine-tuning desde checkpoint sobre datasets propios con el layout especificado.
- Interfaz grafica local (Streamlit) y aplicacion online en Hugging Face Spaces (version 1.2.0).
- No soporta tool calling, agentes, texto, vision general, audio ni capacidades multilingues: es un modelo especializado de vision cientifica.

## Casos de uso

- Estimacion de fuerzas celulares sin TFM: un laboratorio captura imagenes de campo claro de fibroblastos y obtiene mapas de tension sin necesidad de microesferas fluorescentes ni microscopia de fuerzas de traccion, reduciendo coste y tiempo experimental.
- Cribado de mecanobiologia a gran escala: procesar por lotes cientos de imagenes de celulas individuales con el notebook de inferencia para identificar poblaciones con tension alterada tras un tratamiento farmacologico.
- Estudio de esferoides tumorales: usar el checkpoint de esferoide para caracterizar la tension mecanica ejercida por esferoides 3D, relevante en modelos de invasion tumoral y respuesta a terapias.
- Analisis de efecto de rigidez del sustrato: con la variante S2F + substrate, simular o comparar predicciones bajo distintos valores de rigidez (por ejemplo, 6 kPa por defecto frente a otros presets) para estudiar la mecanosensibilidad celular.
- Docencia y formacion: la aplicacion Streamlit permite a estudiantes cargar imagenes de muestra y visualizar predicciones de fuerza sin escribir codigo, facilitando la ensenanza de mecanobiologia.
- Validacion de pipelines experimentales: usar los notebooks de evaluacion con ground truth para comparar la prediccion del modelo con mediciones de TFM existentes y decidir si sustituye o complementa la tecnica clasica.
- Fine-tuning sobre lineas celulares propias: reentrenar desde checkpoint con un dataset propio de pares campo claro/fuerza para adaptar el modelo a un tipo celular o sustrato no cubierto por los checkpoints publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de evaluaciones de los checkpoints, baselines y ablaciones en `experiments/README.md`, pero no incluye cifras concretas de metricas (MAE, correlacion, SSIM u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints y la arquitectura pix2pix/U-Net, es plausible que quepa en GPUs consumer, pero no se confirma en la informacion.
- GPU recomendadas: no especificadas por el autor; una GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente para inferencia de un modelo image-to-image de este tipo, si bien este dato no esta confirmado.
- Cabe en GPU consumer: probablemente si, sin confirmacion oficial.
- Opciones de despliegue: PyTorch nativo, aplicacion Streamlit local (`S2FApp/`), notebooks de Jupyter y Hugging Face Spaces online.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shape2Force (S2F) | GAN pix2pix image-to-image | no disponible | no aplica | MIT | Hugging Face + GitHub |
| Baseline U-Net con atencion (incluido en el repo) | U-Net con atencion supervisada | 11,8 M | no aplica | MIT | Incluido en el mismo repo |
| Otros modelos de prediccion de traction force | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en prediccion de tension de traccion desde imagenes de campo claro; no es un modelo de proposito general ni de lenguaje.
- No se documentan en la model card los sesgos del dataset de entrenamiento ni su composicion, lo que impide evaluar su generalizacion a tipos celulares, microscopios o condiciones de cultivo distintos de los usados en el entrenamiento.
- Riesgo de predicciones erroneas fuera de la distribucion de entrenamiento (por ejemplo, sustratos con rigideces no representadas o morfologias celulares atipicas); no se reportan metricas de incertidumbre.
- La variante S2F + substrate requiere conocer o asumir la rigidez del sustrato; un valor incorrecto puede sesgar la prediccion.
- El baseline U-Net de 11,8 M de parametros se ofrece como referencia, no como sustituto del modelo principal.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, al ser un modelo cientifico, su uso en produccion clinica o diagnostica requeriria validacion independiente.
- El repositorio es grande (3,1 GB) y los checkpoints se distribuyen en formato `.pth`, lo que exige PyTorch para su carga.
- No hay informacion sobre cuantizacion, lo que limita el despliegue en entornos con restricciones de memoria sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angione-Lab/Shape2Force
- Aplicacion online (Hugging Face Spaces): https://huggingface.co/spaces/Angione-Lab/Shape2Force
- Repositorio GitHub: https://github.com/Angione-Lab/Shape2Force
- DOI (Zenodo): https://doi.org/10.5281/zenodo.20759318
- Badge Zenodo: https://zenodo.org/badge/1164156159.svg
