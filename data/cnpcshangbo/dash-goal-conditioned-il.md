# cnpcshangbo/dash-goal-conditioned-il

## Resumen

Dash goal-conditioned imitation learning v1 es una política de imitación condicionada por objetivo para el robot educativo Wonder Workshop Dash, publicada por el usuario cnpcshangbo. El modelo predice el desplazamiento del robot en el siguiente segundo (avance, desplazamiento lateral y cambio de rumbo) a partir de un fotograma en escala de grises de 64x48 píxeles capturado con un teléfono, el desplazamiento del segundo anterior y una posición objetivo expresada en el marco del robot. No es un modelo visión-lenguaje-acción: no acepta entrada de lenguaje ni utiliza un backbone preentrenado.

Técnicamente es una regresión ridge sobre 65 características hechas a mano (48 medias de bloques de imagen, 8 valores de gradiente horizontal, 4 valores de acción previa y 5 valores de objetivo), con pesos almacenados en `model.npz` e inferencia dependiente únicamente de NumPy. Se entrenó con 524 muestras procedentes de 3 ejecuciones de exploración muestreadas a 2 fps.

Su relevancia es la de un baseline reproducible y deliberadamente pequeño: sirve como primera pieza verificable de una cadena de datos a política y como comprobación de que el dataset de exploración de Dash permite entrenar una política. El autor publica los resultados tal cual, incluidos los que empeoran respecto a la línea base de persistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion ridge lineal sobre 65 caracteristicas hechas a mano (48 medias de bloques de imagen, 8 gradientes horizontales, 4 valores de accion previa, 5 valores de objetivo) |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB; los pesos se guardan en `model.npz`, sin recuento publicado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; la entrada es un fotograma de 64x48 en escala de grises, una accion previa y un vector de objetivo |
| Tipos de cuantizacion | No disponible; los pesos son arrays de NumPy en `model.npz` |
| Idiomas soportados | No disponible (no acepta entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy (`model.npz`) |

## Arquitectura y entrenamiento

El modelo no emplea un transformer, sino una regresión ridge sobre un vector de características diseñado a mano. Las 65 entradas se reparten así: 48 medias de bloques de la imagen en escala de grises de 64x48, 8 valores de gradiente horizontal, 4 valores correspondientes a la acción previa (el desplazamiento del segundo anterior en el marco del robot) y 5 valores de objetivo (avance, lateral, distancia, seno y coseno del rumbo). La salida son los tres componentes de la acción: metros hacia delante, metros laterales y cambio de rumbo en radianes. La inferencia se realiza con `inference.py` y solo requiere NumPy.

Los datos de entrenamiento son 524 muestras de 3 ejecuciones de exploración (gain-session1, curves-session1 y nearest-session2) muestreadas a 2 fps. Cada muestra empareja un fotograma de teléfono de 64x48 en escala de grises con odometría; la etiqueta de acción es el desplazamiento del segundo siguiente en el marco del robot y los objetivos provienen del registro de eventos del planificador de exploración. Las dos primeras muestras de cada ejecución tienen acción previa cero porque no existe un desplazamiento anterior. Los pesos publicados se reentrenaron con las 524 muestras completas, mientras que la tabla de resultados refleja validación cruzada dejando fuera una ejecución entera.

El autor documenta que estas 3 ejecuciones no fueron filtradas por las puertas de calidad de datos del proyecto (definiciones gate v0, fechadas el 2026-12-29, sin umbrales numéricos ni veredictos registrados todavía), por lo que el modelo debe leerse como un baseline entrenado sin filtrado por puertas.

## Capacidades

- Predicción del desplazamiento del robot en el siguiente segundo: avance en metros, desplazamiento lateral en metros y cambio de rumbo en radianes.
- Condicionado por objetivo: acepta una posición objetivo en el marco del robot (avance, lateral, distancia, seno y coseno del rumbo) y ajusta la predicción en consecuencia.
- Imitación de comportamiento de exploración a partir de un fotograma en escala de grises de 64x48 píxeles.
- Inferencia autocontenida con NumPy, sin dependencias de frameworks de aprendizaje profundo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es una política de un solo paso, sin planificación.
- No tiene capacidades multilingües: no existe entrada de lenguaje.
- No incluye modo de razonamiento explícito ni capacidades de visión más allá del fotograma de entrada.

## Casos de uso

- Baseline de referencia para el dataset de exploración de Dash: permite comprobar que el dataset puede entrenar una política y ofrece cifras de error reproducibles con validación cruzada dejando fuera una ejecución, de modo que cualquier extensión posterior puede compararse directamente.
- Evaluación de la contribución del objetivo: el modelo permite cuantificar el efecto de añadir el objetivo comparando con variantes sin objetivo, como muestra la caída del error de rumbo de 11.3 a 6.1 grados.
- Prototipado de políticas de robot de bajo coste: al ejecutarse solo con NumPy y sobre un fotograma de 64x48, se puede desplegar en hardware modesto junto a la cámara del teléfono para experimentos de control a 2 Hz.
- Investigación educativa en imitación condicionada por objetivo: el modelo sirve como ejemplo mínimo y auditable de imitación con condicionamiento por meta, con código de entrenamiento e inferencia separados.
- Verificación de cadenas de datos: permite contrastar la calidad de futuras ejecuciones del dataset frente a un baseline entrenado sin filtrado por puertas de calidad.
- Estudio de errores en modelos lineales sobre características de imagen: los resultados documentados (la imagen apenas supera la predicción de la acción media) sirven para justificar técnicamente la incorporación de contexto de mapa o de modelos no lineales.

## Benchmarks y rendimiento

Resultados offline con validación cruzada dejando fuera una ejecución entera (leave-one-run-out). Cada ejecución se excluye completa, de modo que ningún fotograma de prueba aparece en entrenamiento. Los errores son el error absoluto medio del desplazamiento del segundo siguiente.

| Modelo | Avance (m) | Lateral (m) | Rumbo (grados) |
|---|---|---|---|
| Acción media | 0.055 | 0.007 | 14.4 |
| Solo imagen | 0.053 | 0.007 | 14.1 |
| Persistencia (repetir acción previa) | 0.026 | 0.006 | 9.0 |
| Imagen + acción previa | 0.030 | 0.007 | 11.3 |
| Solo objetivo | 0.051 | 0.009 | 6.3 |
| Acción previa + objetivo | 0.032 | 0.010 | 6.1 |
| Imagen + acción previa + objetivo (este modelo) | 0.033 | 0.010 | 6.1 |

Hallazgos relevantes según el autor: añadir el objetivo reduce el error de rumbo de 11.3 a 6.1 grados y supera a la persistencia en rumbo; sin embargo, la imagen aporta casi nada cuando ya están presentes el objetivo y la acción previa. El error de avance sigue siendo peor que la persistencia (0.033 frente a 0.026 m), algo que el autor atribuye a que el robot suele detenerse o girar sobre sí mismo y a que un modelo lineal suaviza esos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la inferencia solo requiere NumPy sobre un vector de 65 características.
- GPU recomendadas: ninguna; CPU es suficiente.
- Cabe en GPU de consumo: sí, y también en CPU o en dispositivos embebidos, aunque no se publican requisitos medidas de memoria.
- Opciones de despliegue: `inference.py` con NumPy y los pesos `model.npz`; el proyecto no ofrece formatos GGUF ni integraciones publicadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dash goal-conditioned IL v1 | Regresion ridge sobre caracteristicas hechas a mano | Fotograma 64x48, accion previa, objetivo | No disponible | Apache 2.0 | Hugging Face |
| Dash goal-conditioned IL v1, variante "accion previa + objetivo" | Regresion ridge sin caracteristicas de imagen | Accion previa y objetivo | No disponible | Apache 2.0 | Publicada en la misma model card |
| Dash goal-conditioned IL v1, variante "accion media" | Linea base sin aprendizaje | Accion media del dataset | No aplica | Apache 2.0 | Publicada en la misma model card |
| Modelos vision-language-action | Red neuronal preentrenada | Lenguaje, imagen y estado del robot | No disponible | No disponible | No disponibles |

No se dispone de modelos comparables de terceros en la información proporcionada; las únicas referencias cuantitativas son las variantes del mismo modelo publicadas en su model card.

## Limitaciones y advertencias

- Escala de datos mínima: 524 muestras de 3 ejecuciones, una habitación y un robot. El autor indica que nada generaliza más allá de ese entorno.
- Solo evaluación offline: la política no ha conducido el robot real, por lo que el comportamiento en bucle cerrado, el error acumulativo y la seguridad no están probados.
- Origen de los objetivos: las metas provienen del planificador que generó los datos; una política que reciba objetivos de otra fuente puede comportarse de forma distinta.
- Modelo lineal sobre características de imagen hechas a mano: no puede representar decisiones de evitación de obstáculos que dependan de la disposición de la escena.
- Error de avance superior a la persistencia: 0.033 m frente a 0.026 m en validación cruzada, por lo que no debe usarse como controlador de avance fiable.
- Sin filtrado por puertas de calidad: las 3 ejecuciones de entrenamiento no tienen veredicto formal en gate v0 y el autor no reclama ningún beneficio de las puertas.
- Sin capacidades de lenguaje, tool calling, agentes ni multi-paso; la entrada se limita a imágenes en escala de grises de muy baja resolución y vectores de estado y objetivo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se ha validado el funcionamiento del modelo fuera del experimento de laboratorio.
- No se han identificado sesgos concretos en la información disponible, aunque el entrenamiento con 3 ejecuciones de una única sala implica un sesgo de entorno evidente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cnpcshangbo/dash-goal-conditioned-il
- Dataset de vídeos de exploración: https://huggingface.co/datasets/cnpcshangbo/dash-exploration-video
- Copia archivada con DOI: https://doi.org/10.5281/zenodo.25737084
- Registros de ejecuciones y predicciones: https://github.com/cnpcshangbo/wonder_dash/tree/main/datasets/dash-exploration
- Definiciones de las puertas de calidad de datos: https://github.com/cnpcshangbo/wonder_dash/blob/main/datasets/dash-exploration/README.md#data-quality-gates
