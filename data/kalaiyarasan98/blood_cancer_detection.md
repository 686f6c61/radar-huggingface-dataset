# Kalaiyarasan98/blood_cancer_detection

## Resumen

`Kalaiyarasan98/blood_cancer_detection` es un proyecto de clasificacion de imagenes de celulas sanguineas mediante aprendizaje profundo, publicado en Hugging Face por el usuario Kalaiyarasan98. El objetivo declarado es detectar y clasificar distintos tipos y niveles de cancer de sangre a partir de imagenes microscopicas, empleando una red neuronal convolucional (CNN) implementada con TensorFlow/Keras y una interfaz web construida con Streamlit.

No se trata de un modelo de lenguaje ni de un modelo fundacional: es un clasificador de vision por computador de proposito especifico, empaquetado junto con su codigo de entrenamiento, preprocesado e inferencia. El repositorio ocupa aproximadamente 0,1 GB e incluye un artefacto de pesos en formato HDF5 (`blood_cancer_model.h5`), lo que sugiere un modelo Keras de tamano moderado.

Su relevancia es limitada fuera del ambito academico: se presenta explicitamente como proyecto de investigacion y el propio autor advierte de que no esta validado clinicamente. La ficha se redacta a partir de la informacion disponible en la model card, que es escasa en detalles tecnicos cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) implementada en TensorFlow/Keras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | HDF5 (`.h5`, Keras) |
| Tamano del repositorio | ~0,1 GB |
| Modalidad de entrada | imagen de celula sanguinea (microscopia) |
| Modalidad de salida | etiqueta de clase + puntuacion de confianza |
| Framework de inferencia | TensorFlow/Keras, con interfaz Streamlit |

## Arquitectura y entrenamiento

La model card describe un pipeline clasico de vision por computador en seis modulos: recogida del conjunto de datos, preprocesado de imagen (redimensionado, eliminacion de ruido, normalizacion y aumento de datos), extraccion de caracteristicas mediante capas convolucionales, clasificacion multinivel, prediccion y visualizacion de resultados. El entrenamiento se realiza con TensorFlow/Keras y el script `train.py`, sobre un directorio `dataset/` particionado en `train`, `test` y `validation`.

No se especifica en la informacion disponible la arquitectura concreta de la CNN (por ejemplo, si es una ResNet, EfficientNet, VGG o una red propia), el numero de capas, el numero de parametros, el tamano de entrada de las imagenes, el numero de epocas, el optimizador, la funcion de perdida ni el origen exacto del conjunto de datos (solo se indica que proviene de datasets publicos). Tampoco se documenta el numero de clases ni la taxonomia exacta de "niveles" de cancer empleada. No hay evidencia de tecnicas de ajuste fino con preferencias (RLHF/DPO) ni de innovaciones como decodificacion especulativa, atencion lineal o arquitecturas hibridas; son conceptos ajenos a este tipo de clasificador.

## Capacidades

- Clasificacion de imagenes microscopicas de celulas sanguineas en categorias de cancer de sangre.
- Clasificacion multinivel: el sistema predice tanto la categoria como un nivel asociado, segun la taxonomia definida en el conjunto de entrenamiento.
- Preprocesado integrado de imagen: redimensionado, reduccion de ruido, normalizacion y aumento de datos.
- Extraccion automatica de caracteristicas mediante capas convolucionales.
- Salida con etiqueta de clase y puntuacion de confianza.
- Interfaz web de demostracion basada en Streamlit para subir imagenes y visualizar predicciones.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un clasificador de vision de proposito unico.

## Casos de uso

- Investigacion en imagenes medicas: el modelo sirve como punto de partida para experimentos academicos de clasificacion de celulas sanguineas, permitiendo reproducir el pipeline completo (entrenamiento, validacion e inferencia) a partir del codigo incluido en el repositorio.
- Docencia y formacion en deep learning aplicado a salud: el proyecto estructura de forma didactica los modulos de preprocesado, extraccion de caracteristicas, clasificacion y visualizacion, lo que lo hace util como ejemplo practico en cursos de vision por computador.
- Prototipado de herramientas de cribado asistido por ordenador: la interfaz Streamlit permite subir una imagen y obtener una etiqueta con su confianza, lo que facilita validar el flujo de usuario antes de invertir en un sistema mas robusto.
- Comparacion de arquitecturas CNN: al estar el entrenamiento aislado en `train.py`, se puede sustituir la red base por arquitecturas mas avanzadas y medir el impacto en la precision, tal y como propone el propio autor en las mejoras futuras.
- Generacion de conjuntos de datos etiquetados de forma asistida: las predicciones con puntuacion de confianza pueden usarse para preetiquetar imagenes nuevas y acelerar la anotacion manual por parte de especialistas.
- Demostraciones y evaluacion interna de modelos: el repositorio permite desplegar una demo local con `streamlit run app.py` para presentar resultados a equipos clinicos o de investigacion sin infraestructura adicional.
- No debe emplearse, en ningun caso, como sistema de diagnostico clinico ni para apoyar decisiones terapeuticas, segun la advertencia explicita del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (exactitud, precision, recall, F1, AUC) ni comparaciones con otros modelos o conjuntos de datos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Dado el tamano del repositorio (~0,1 GB) y el uso de una CNN en Keras, es razonable esperar un consumo de memoria muy reducido (del orden de cientos de MB a pocos GB), pero no hay datos confirmados.
- GPU recomendadas: no disponibles. El proyecto no especifica requisitos de GPU; puede ejecutarse previsiblemente en CPU para inferencia individual.
- Compatibilidad con GPU de consumo: probable en tarjetas consumer (por ejemplo, RTX 3060 o superiores) para entrenamiento e inferencia, aunque no esta documentado.
- Opciones de despliegue: inferencia mediante TensorFlow/Keras (`predict.py`) y aplicacion web con Streamlit (`streamlit run app.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables ni metricas que permitan establecer una comparacion objetiva con otras CNN de clasificacion de celulas sanguineas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalaiyarasan98/blood_cancer_detection | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un sistema validado clinicamente: el autor indica explicitamente que el proyecto es solo para fines academicos y de investigacion y que no debe usarse para diagnosticar cancer ni tomar decisiones de tratamiento.
- Ausencia total de metricas: no se publican exactitud, sensibilidad, especificidad ni curvas ROC, por lo que no es posible evaluar su fiabilidad.
- Conjunto de datos no documentado: no se especifica el origen, el tamano ni la composicion del dataset, lo que impide valorar sesgos de muestreo o de dominio.
- Riesgo de sobreajuste y de generalizacion limitada: al no haber evaluacion en conjuntos independientes, el rendimiento en imagenes de otras fuentes o equipos de microscopia es desconocido.
- Sesgos potenciales: no disponibles; no se documenta la distribucion demografica ni la variabilidad de las muestras.
- Licencia no disponible: no se indica la licencia del modelo ni del codigo, lo que impide confirmar si se permite el uso comercial.
- Estado del repositorio: 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un proyecto personal sin validacion por parte de la comunidad.
- Interfaz y codigo: la model card incluye una URL de clonado generica (`your-username`), lo que indica que el repositorio de GitHub puede no estar publicado o estar incompleto.
- No apto para produccion sanitaria: cualquier uso en un entorno clinico requeriria validacion regulatoria, auditoria de datos y evaluacion prospectiva que este proyecto no aporta.

## Enlaces

- Hugging Face: https://huggingface.co/Kalaiyarasan98/blood_cancer_detection
- Repositorio de GitHub: no disponible (la model card solo incluye una URL generica de ejemplo)
- Paper: no disponible
- Blog o demo: no disponible
