# kammakamma/KammaGamma

## Resumen

KammaGamma (identificador KAMMA-GAM-01) es un modelo de clasificacion tabular publicado por el autor kammakamma que clasifica fuentes de rayos gamma del catalogo Fermi LAT 4FGL-DR4 en pulsares, subtipos de blazar y otras categorias. No es un modelo de lenguaje: se trata de un ensemble de cinco modelos de arboles con boosting de gradiente (peso 0,8) y una pequena red neuronal (peso 0,2), entrenado sobre unos 3.000 objetos identificados del catalogo.

El modelo resuelve un problema concreto de astrofisica de altas energias: asignar una clase morfologica o fisica a fuentes gamma detectadas por Fermi LAT a partir de 48 variables derivadas de la tabla del catalogo (flujos, indices espectrales, ratios y otras magnitudes). Su relevancia practica radica en que permite preclasificar fuentes antes de recurrir a seguimiento observacional costoso, y en que la validacion cruzada alcanza un 84 % de acierto global y un 67 % de exactitud media por clase.

La ficha tecnica esta limitada por la informacion disponible: el repositorio pesa 0,0 GB, no se publican el numero de parametros del ensemble ni de la red neuronal, ni detalles de arquitectura o de datos de entrenamiento mas alla de los aproximadamente 3.000 objetos citados. El uso previsto es inferencia en CPU mediante una pequena libreria Python incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: cinco modelos de arboles con boosting de gradiente (peso 0,8) mas una red neuronal pequena (peso 0,2) |
| Parametros totales | No disponible (no se publica el numero de parametros del ensemble ni de la red neuronal) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: modelo de clasificacion tabular con 48 variables de entrada |
| Tipos de cuantizacion | No disponible (no aplica a modelos de arboles; no se documenta cuantizacion de la red neuronal) |
| Idiomas soportados | Ingles (en); la interfaz y la documentacion estan en ingles, con nombres de variables parcialmente en aleman |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | No disponible como formato estandar (safetensors, GGUF, etc.); el autor indica que no se usan ficheros pickle y que la carga se realiza con la libreria `kamma_models` incluida en el repositorio |

## Arquitectura y entrenamiento

El modelo es un ensemble heterogeneo orientado a clasificacion tabular. El componente principal son cinco modelos de arboles con boosting de gradiente, que aportan el 80 % del peso en la prediccion final; el 20 % restante corresponde a una red neuronal pequena. No se especifica el tipo exacto de arboles (XGBoost, LightGBM, CatBoost u otros), la profundidad, el numero de estimadores, la arquitectura de la red neuronal ni la funcion de perdida.

El entrenamiento se realizo sobre aproximadamente 3.000 fuentes identificadas del catalogo Fermi LAT 4FGL-DR4 (Abdollahi et al. 2022; Ballet et al. 2023, NASA). Las metricas reportadas proceden de validacion cruzada con todos los pasos de entrenamiento dentro de los pliegues, es decir, sin fuga de informacion entre entrenamiento y validacion. El fichero publicado se reentreno despues con todos los objetos. No se documenta el numero de epocas, la composicion exacta del dataset por clase, el uso de tecnicas de regularizacion ni si hubo ajuste de hiperparametros o calibracion de probabilidades. El autor indica que el desarrollo conto con ayuda de IA (Claude).

## Capacidades

- Clasificacion de fuentes gamma en cinco clases: BL Lac, quasar de espectro plano (FSRQ), pulsares, otras fuentes galacticas y otras fuentes extragalacticas.
- Acepta 48 variables de entrada derivadas de la tabla 4FGL-DR4 y de ratios calculados a partir de ella; los nombres exactos estan en `config.json` y son parcialmente en aleman.
- Devuelve un diccionario de arrays o un DataFrame con las predicciones mediante la funcion `predict(table)`.
- Funciona en CPU sin GPU y sin ficheros pickle, segun la documentacion del autor.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte de agentes: es exclusivamente un clasificador tabular.
- Soporte multilingue limitado al ingles en documentacion; las etiquetas de variables pueden estar en aleman.

## Casos de uso

- Preclasificacion de fuentes del catalogo 4FGL-DR4: aplicar el modelo sobre la tabla completa para obtener una etiqueta probable antes de revisar cada fuente, reduciendo el esfuerzo manual de curaduria del catalogo.
- Priorizacion de seguimiento observacional: ordenar las fuentes candidatas por clase predicha y probabilidad para decidir que objetos merecen tiempo de telescopio o analisis detallado.
- Filtrado de candidatos a pulsar: usar la clase de pulsar, con AUC reportado de 0,98, como primera criba en busquedas de nuevas fuentes pulsantes antes de analisis de curvas de luz.
- Analisis de poblaciones: generar clasificaciones homogeneas para estudios estadisticos de la distribucion de blazares y pulsares en el cielo gamma.
- Validacion de catalogos propios: comparar las etiquetas de un catalogo nuevo con las predicciones del modelo para detectar discrepancias que requieran revision.
- Integracion en pipelines de analisis: incorporar la libreria `kamma_models` en scripts Python que procesen tablas del catalogo de forma automatizada, al ser inferencia ligera en CPU y sin dependencias pesadas.
- Docencia y prototipado: servir como ejemplo reproducible de ensemble tabular sobre datos astronomicos reales, con codigo MIT disponible en GitHub.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas de validacion cruzada (todos los pasos de entrenamiento dentro de los pliegues):

| Metrica | Valor |
|---|---|
| Exactitud global (cross-validation) | 84 % |
| Exactitud media por clase (cross-validation) | 67 % (version anterior: 65 %; rango del 95 % de la ganancia: 0,6 a 3,0 puntos) |
| AUC BL Lac | 0,96 |
| AUC quasar de espectro plano (FSRQ) | 0,95 |
| AUC otras fuentes galacticas | 0,97 |
| AUC pulsares | 0,98 |
| AUC otras fuentes extragalacticas | 0,75 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a un clasificador tabular; no hay comparacion numerica con modelos similares en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que el modelo funciona en CPU sin GPU.
- VRAM estimada: no aplica en CPU; no se publica requisito de VRAM para GPU, aunque por el tamano del repositorio (0,0 GB) y la naturaleza de ensemble de arboles y red neuronal pequena, la huella de memoria es minima.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesaria.
- Opciones de despliegue: carga mediante `kamma_models.load("KAMMA-GAM-01", folder=...)` tras descargar el repositorio con `huggingface_hub.snapshot_download`. Dependencias: numpy y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de clasificacion de fuentes gamma en la documentacion proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaGamma (KAMMA-GAM-01) | Ensemble de arboles + red neuronal pequena, clasificacion tabular | No disponible | No aplica (48 variables) | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las fuentes extragalacticas "otras" casi nunca se reconocen: solo 6 de 95, con AUC de 0,75, la clase mas debil del modelo.
- Las fuentes no identificadas del catalogo son mas debiles que las conocidas, por lo que el autor advierte de una exactitud inferior en ese subconjunto.
- Las 48 variables de entrada deben prepararse manualmente a partir de la tabla 4FGL-DR4; los nombres estan en `config.json` y son parcialmente en aleman, lo que anade riesgo de errores de mapeo.
- Las metricas provienen de validacion cruzada sobre unos 3.000 objetos identificados; el rendimiento en dominios o catalogos distintos no esta validado.
- No se documentan sesgos especificos ni riesgo de alucinacion en el sentido de modelos generativos, pero si existe incertidumbre en las probabilidades predichas que no se ha calibrado de forma publica.
- El modelo se ha desarrollado con ayuda de IA (Claude) segun el propio autor; no se detalla el alcance de esa asistencia.
- Licencia CC BY 4.0 para pesos y textos y MIT para codigo: permiten uso comercial con atribucion en el caso de CC BY 4.0; se recomienda citar el credito indicado por el autor.
- Version 1.0, publicada el 2027-01-01, con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaGamma
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Fermi LAT 4FGL-DR4 (NASA): https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/
- Referencias citadas: Abdollahi et al. 2022; Ballet et al. 2023 (catalogo 4FGL-DR4)
