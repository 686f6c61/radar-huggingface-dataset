# GraviBERTFlow/GraviBERTFlow

## Resumen

GraviBERTFlow es un modelo de inferencia basada en simulacion (simulation-based inference) para ondas gravitacionales, desarrollado por el equipo del mismo nombre. Estima la distribucion posterior de cuatro parametros de una fusion de agujero negro binario (m1, m2, chi_eff y d_L) a partir de un segmento de strain simulado de 4 segundos a 4096 Hz (16 384 muestras). El problema que aborda es la inferencia de parametros en tiempo casi real: sustituye tecnicas de muestreo MCMC por una red que produce 1500 muestras posteriores de forma directa.

El modelo combina un extractor convolutional InceptionTime, un codificador Transformer y una cabeza condicional de normalizing flows (neural spline flow). Se distribuyen pesos preentrenados de los encoders (EMA-teacher, contrastivo, MAE y supervised teacher) y multiples ejecuciones ajustadas con distintos esquemas de preentrenamiento, escalado de dataset (de 10k a 300k puntos) y configuraciones de learning rate diferencial.

La relevancia actual es metodologica: publica checkpoints reproducibles con manifiesto de md5/sha256, escaler de targets y configuraciones completas por ejecucion, que permiten reproducir los experimentos del paper y evaluar estrategias de autosupervision sobre datos fisicos. El repositorio ocupa 4,9 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: InceptionTime (CNN) + Transformer encoder + conditional normalizing flow (neural spline flow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada fija de 16 384 muestras (4 s de strain a 4096 Hz) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de fisica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (state dict de PyTorch, compatible con `torch.load(..., weights_only=True)`) y `.joblib` para el escaler de targets |

## Arquitectura y entrenamiento

La arquitectura procesa una serie temporal de strain no blanqueado, multiplicado por 1e21 y con la fusion centrada en la muestra 14 746 (3,6 s). Un bloque convolucional InceptionTime extrae caracteristicas locales, un Transformer encoder modela dependencias temporales y una cabeza de normalizing flow condicional genera muestras de la posterior de (m1 [M_sun], m2 [M_sun], chi_eff, d_L [Mpc]). El procedimiento de inferencia devuelve muestras, log-probabilidades y el tiempo de computo en una sola pasada.

El entrenamiento se organiza en dos fases. Primero, autosupervision sobre representaciones: prediccion de caracteristicas enmascaradas con teacher EMA, aprendizaje contrastivo en una segunda etapa y variante MAE sin teacher. Despues, ajuste fino supervisado con configuraciones que comparan teacher EMA, MAE estandar, contrastivo, entrenamiento desde cero (scratch) y variantes con learning rate diferencial o encoder congelado. Los tamanos de dataset de ajuste barren 10k, 30k, 100k y 300k puntos, con una ejecucion especifica a SNR30. El escalado de los targets se ajusta sobre la particion de entrenamiento de cada configuracion y se distribuye como `scaler_targets.joblib`. No hay informacion sobre RLHF/DPO, numero total de tokens ni composicion del dataset mas alla de los tamanos de particion citados.

## Capacidades

- Estimacion de la posterior de cuatro parametros: masa primaria, masa secundaria, espin efectivo y distancia de luminosidad.
- Generacion de muestras posteriores (1500 por inferencia) con log-probabilidades asociadas.
- Inferencia directa sobre segmentos de strain de 4 s a 4096 Hz con el formato y convenciones del dataset de entrenamiento.
- Extraccion de caracteristicas preentrenadas mediante encoders reutilizables para ajuste fino en tareas relacionadas.
- Evaluacion mediante graficos P-P y benchmarks por ejecucion (`evaluation.pp_plot`).
- Comparacion de estrategias de preentrenamiento (EMA, contrastivo, MAE, supervisado) mediante checkpoints separados.
- Aplicacion a eventos reales siguiendo la seccion VI del paper.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento agentico.

## Casos de uso

- Inferencia rapida de parametros en pipelines de analisis de detecciones gravitationales: el modelo produce 1500 muestras de la posterior en una pasada, lo que permite filtrar candidatos tras un trigger de baja latencia antes de recurrir a muestreo MCMC.
- Analisis de eventos reales: sustituyendo el checkpoint en `$REAL_EVENTS_DIR/checkpoints/<run>/` se aplica el modelo a segmentos reales y se comparan las posteriores con resultados de referencia de la seccion VI del paper.
- Estudio de estrategias de autosupervision en datos fisicos: los encoders preentrenados (EMA-teacher, contrastivo, MAE, supervised teacher) permiten reproducir los experimentos de la Tabla I y II y evaluar el efecto del preentrenamiento con learning rate diferencial o congelado.
- Evaluacion de curvas de escalado de datos: las ejecuciones de 10k, 30k, 100k y 300k puntos permiten medir calidad de posterior frente a volumen de entrenamiento y planificar presupuestos de simulacion.
- Validacion de modelos de inferencia con graficos P-P: `evaluation.pp_plot` calcula la calibracion de la posterior sobre la particion de test, util como control de calidad en produccion.
- Desarrollo de pipelines de simulacion e inferencia reproducibles: los archivos `MANIFEST.json`, `training_config.json` y los md5/sha256 de cada fichero permiten verificar integridad y replicar exactamente cada ejecucion.
- Investigacion en encapsulamiento de dominio: el modelo sirve como referencia para trasladar la combinacion InceptionTime + Transformer + normalizing flow a otras series temporales fisicas con parametros a estimar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las Tablas I, II, A2 y A3 del paper para las metricas por ejecucion, pero los valores numericos no estan incluidos en los datos proporcionados.

## Requisitos de hardware

- El repositorio ocupa 4,9 GB, correspondiente al conjunto de pesos; una sola ejecucion o encoder ocupa una fraccion menor y se puede descargar con `hf download ... --include`.
- El ejemplo de uso se ejecuta con `device="cpu"`, pero no se documenta la latencia en CPU.
- Las dimensiones de los tensores de entrada son pequenas (16 384 muestras por segmento), lo que hace probable que quepa en GPUs de consumo; no obstante, el tamano de parametros no esta disponible, por lo que no se puede confirmar la VRAM necesaria.
- GPU recomendadas: no disponible.
- Opciones de despliegue: uso directo de PyTorch con la libreria del repositorio de codigo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el procedimiento devuelve el tiempo de computo de cada inferencia, pero no se publican valores de referencia.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraviBERTFlow | CNN InceptionTime + Transformer + normalizing flow | Posterior de 4 parametros | `.pth` (PyTorch) + `.joblib` | MIT | Hugging Face |
| Metodos MCMC tradicionales | Muestreo numerico sobre forma de onda | Posterior de todos los parametros | No aplica | Segun implementacion | no disponible |
| Modelos de inferencia de ondas gravitacionales basados en CNNs | Redes convolucionales | Posterior de subconjunto de parametros | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos comparativos en la informacion proporcionada para establecer diferencias de precision, contexto o rendimiento frente a alternativas.

## Limitaciones y advertencias

- La entrada debe respetar exactamente las convenciones de entrenamiento: 16 384 muestras (4 s a 4096 Hz), strain no blanqueado multiplicado por 1e21 y fusion en la muestra 14 746. Desviarse de este formato invalida las predicciones.
- `main.py --test_only` reajusta el escaler de targets sobre la particion de entrenamiento de la configuracion y sobrescribe `scaler_targets.joblib`; con datos distintos conviene usar `FlowModelLoader` o `evaluation.pp_plot`.
- `scaler_targets.joblib` es un pickle de joblib que requiere el modulo `dataset.dataset` del repositorio de codigo; no se puede cargar de forma independiente.
- La posterior se limita a cuatro parametros (m1, m2, chi_eff, d_L); no se estiman otros parametros como inclinaciones, fase o coalescencia.
- Solo se ofrecen pesos y configuraciones; el codigo de entrenamiento e inferencia vive en un repositorio separado que debe obtenerse y configurarse.
- El modelo se ha entrenado con datos simulados de un generador concreto (IPhenom, segun los nombres de las ejecuciones); el rendimiento en senales reales fuera de las convenciones del paper no esta documentado.
- Los resultados para uso en produccion dependen de que el entorno respete las convenciones de formato y de escalado de la entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GraviBERTFlow/GraviBERTFlow
- Repositorio de codigo con configuraciones e instrucciones: se menciona en la model card (README, seccion "Trained weights") pero no se incluye la URL en la informacion proporcionada.
- Paper referenciado: no se incluye enlace ni identificador en la informacion proporcionada.
