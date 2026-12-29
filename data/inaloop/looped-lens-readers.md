# Inaloop/looped-lens-readers

## Resumen
`Inaloop/looped-lens-readers` es un conjunto de dos ficheros de pesos (`text_lens.safetensors` y `picture_reader.safetensors`) publicados el 29 de diciembre de 2026 por el usuario Inaloop como participación en el Looped Lens Challenge de NDIF. No es un modelo generativo autónomo, sino un par de "lentes" de interpretabilidad diseñadas para leerse sobre el modelo base `thinkingmachines/Inkling-2-Mini`: funciones que la plataforma NDIF invoca en la posición de lectura de una pregunta, una vez por cada visita a una capa, y que devuelven diez identificadores de token.

Su relevancia es acotada pero específica: cubre un problema de investigación abierto en modelos con bloques recurrentes ("looped"), donde el logit lens estándar produce predicciones pobres, y ofrece dos especializaciones complementarias según el input sea un token de texto o una casilla de una imagen. El repositorio de Hugging Face tiene un tamaño declarado de 0,0 GB, sin etiquetas de pipeline ni idiomas, y no se ha publicado información de arquitectura, parámetros ni contexto del modelo base en los materiales disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene pesos de lentes, no la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`text_lens.safetensors`, `picture_reader.safetensors`) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Rank de las proyecciones | 32 en la lente de texto; 256 por visita en el lector de imágenes |
| Tamaño del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La lente de texto sigue la forma de un tuned lens, inicializada desde el logit lens de partida del reto. Para cada visita `v` a una capa calcula `z = rms(h) + U_v (V_v^T rms(h)) + b_v` con rango 32, y aplica después la normalización final y la capa de salida del propio modelo. Se entrenó sobre preguntas generadas por el autor: preguntas de dos saltos a partir de plantillas, preguntas sobre nombres inventados (capital o moneda del país de una empresa o persona ficticia) y descripciones de una palabra en 30 idiomas, tanto correctas como con la palabra mal escrito. Las descripciones y nombres inventados los produjo Inkling 2 Mini a través de NDIF y solo se conservaron los casos en que el propio modelo acierta. La función de pérdida exige que la lente nombre el término intermedio de la pregunta y lo ordene por encima de las alternativas.

El lector de imágenes resuelve un fallo concreto del logit lens convencional: en la última casilla de una imagen, este tiende a predecir números próximos al ancho en píxeles. El lector se entrena con regresión ridge para reproducir lo que el propio modelo responde sobre la imagen: su respuesta de una palabra a preguntas del tipo "What is the main thing in this picture?", leída en las visitas 43-46, y el logit lens plano en esas mismas visitas sobre seis casillas de la imagen. Calcula `scores = (x A_v) B_v + c_v` sobre una lista fija de palabras (`vocab`), con `x = [rms(h); rms(block state 0)]`, y devuelve el top 10. Las entradas se estandarizan variable a variable (absorbido en `A` y `c`) y cada mapa por visita se recorta a rango 256. El repositorio solo almacena pesos ajustados e identificadores de token: no incluye imágenes, descripciones ni estados capturados. Las imágenes de entrenamiento proceden de COCO 2017 val (Flickr, licencias Creative Commons) y de diagramas dibujados por el autor (emoji, colores, formas, palabras, gráficos).

La distinción entre ambos lectores se hace por la longitud del bloque de estado 0, que es el embedding del token leído: en una casilla de imagen mide entre 8 y 11, mientras que en los tokens de texto comprobados (unos 10.000 casos) es de 40 o más. La regla es usar el lector de imágenes cuando el valor es inferior a 20. Los datos de entrenamiento están separados de las preguntas del reto y de los ítems de WorkspaceBench para Inkling 2 Mini, y las descripciones evitan todas las palabras que son respuesta en los conjuntos multilingües de WorkspaceBench.

## Capacidades
- Lectura de predicciones intermedias por capa y por visita en el modelo base, devolviendo diez identificadores de token por llamada.
- Relleno de predicciones sobre términos intermedios en preguntas de razonamiento de varios saltos (dos saltos con plantillas).
- Recuperación de respuestas de entidades inventadas: capitales o monedas asociadas a empresas o personas ficticias.
- Identificación de palabras a partir de descripciones en 30 idiomas, incluidas descripciones con errores ortográficos en la palabra objetivo.
- Interpretación de preguntas sobre imágenes en la casilla final, con una lista fija de palabras de vocabulario restringido a tokens que se leen como palabras.
- Enrutado automático entre lente de texto y lector de imágenes mediante el umbral de longitud del embedding de estado 0 (inferior a 20 frente a 40 o más).
- No incluye generación de texto, tool calling, capacidades de agente, ni modos de razonamiento: es un artefacto de análisis, no un modelo de chat.

## Casos de uso
- Auditoría de razonamiento intermedio en preguntas de dos saltos: la lente permite comprobar en qué visita aparece el término intermedio esperado, lo que sirve para diagnosticar si el modelo resuelve la cadena o acierta por atajo.
- Investigación en modelos con capas recurrentes o compartidas: al evaluar modelos donde varias capas reutilizan pesos, el logit lens plano pierde fiabilidad y esta lente ofrece una lectura calibrada por visita.
- Seguimiento de representaciones en conjuntos multilingües: al cubrir descripciones en 30 idiomas, la lente se puede usar para comparar en qué capa se resuelve la palabra objetivo según el idioma, evitando las respuestas de WorkspaceBench mediante el filtrado aplicado en entrenamiento.
- Análisis de preguntas sobre imágenes en modelos multimodal: el lector de imágenes sustituye una lectura degenerada (números cercanos al ancho en píxeles) por predicciones léxicas en las visitas 43-46, útil para localizar dónde el modelo decide el contenido principal de la escena.
- Andamiaje para participantes del Looped Lens Challenge y de NDIF: los dos ficheros son un punto de partida reproducible que el leaderboard puede invocar directamente, dado que la interfaz esperada es una función en la posición de lectura que devuelve diez token ids.
- Validación de robustez ante errores ortográficos: las descripciones con la palabra mal escrita permiten medir si la representación de destino se mantiene estable bajo ruido léxico.
- Reproducción de experimentos: el código y las notas están publicados en un repositorio de GitHub, lo que facilita reentrenar las lentes con otros conjuntos o con otro modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los dos ficheros contienen únicamente pesos ajustados de baja dimensión (rango 32 para la lente de texto y rango 256 por visita para el lector de imágenes), por lo que su huella en memoria es pequeña; el tamaño del repositorio declarado es de 0,0 GB.
- El coste dominante no es la lente, sino el modelo base `thinkingmachines/Inkling-2-Mini`, para el que no se ha facilitado tamaño, capas ni contexto en la información disponible; la VRAM necesaria para la inferencia depende por completo de ese dato, que no está disponible.
- No se especifican GPU recomendadas ni se confirma compatibilidad con GPU de consumo (RTX 4090 u otras) para el modelo base; no disponible.
- El flujo de ejecución previsto no es un servidor de inferencia local, sino NDIF, que invoca la función de la lente en la posición de lectura; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- No se han publicado cifras de latencia ni de throughput. El cálculo de la lente por visita es una suma más dos productos matriciales de rango bajo, pero la latencia observada vendrá determinada por el acceso remoto a NDIF y por el coste de ejecutar el modelo base.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Modelo base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Inaloop/looped-lens-readers` | Dos lentes (texto e imagen) | `thinkingmachines/Inkling-2-Mini` | MIT | Hugging Face, 0 descargas | Rango 32 en texto, 256 por visita en imagen; enrutado por longitud de estado 0 |
| `speediedan/looped-lens-*` (interpretune) | Lentes para preguntas sobre imágenes | No disponible | No disponible | Hugging Face | Citado por el autor como fuente del método de lectura en posición de imagen |
| `david-vodopija/inkling2-translator-lens` | Lente de traducción | No disponible | No disponible | Hugging Face | Citado por el autor como fuente del método de lectura en posición de imagen |
| Logit lens de partida del reto | Lente base | No disponible | No disponible | NDIF | Punto de partida del que deriva la lente de texto; se degrada en casillas de imagen |

## Limitaciones y advertencias
- No es un modelo generativo: no puede usarse como chatbot, para generar código ni como agente. Quien busque un modelo para producción debe acudir al modelo base `thinkingmachines/Inkling-2-Mini`.
- El entrenamiento y la validación se hicieron sobre preguntas propias del autor; no se pública ninguna métrica cuantitativa que muestre la calidad de la lente frente al logit lens plano ni frente a otras entradas del reto.
- La lista de palabras del lector de imágenes es fija (`vocab`), restringida a tokens que se leen como palabras, y no cubre preguntas abiertas por debajo de esa lista.
- El enrutado entre texto e imagen depende de un umbral empírico (longitud del embedding de estado 0 inferior a 20) verificado sobre unos 10.000 tokens de texto; pueden existir dominios no comprobados donde el umbral falle.
- Las visitas 43-46 asumen una profundidad concreta del modelo base; si el modelo cambia de número de capas o de patrón de recurrencia, el lector de imágenes deja de ser aplicable tal como está.
- Las descripciones de entrenamiento se generaron con el propio modelo evaluado y solo se conservaron los aciertos, lo que introduce un sesgo de selección hacia los casos fáciles para Inkling 2 Mini.
- El modelo base y su licencia no se detallan en la información disponible; aunque la licencia de este repositorio es MIT, las condiciones de uso del modelo base deben comprobarse por separado antes de cualquier explotación comercial.
- Los pesos no contienen datos personales ni imágenes, pero las imágenes usadas en el ajuste proceden de COCO 2017 val (Flickr, Creative Commons) y de diagramas del autor; la licencia MIT del repositorio no reextiende derechos sobre ese material original.
- El repositorio tiene 0 descargas y 0 likes y se publicó el mismo día de esta ficha, por lo que no hay evidencia independiente de funcionamiento fuera del entorno del autor.

## Enlaces
- Hugging Face: https://huggingface.co/Inaloop/looped-lens-readers
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de código y notas: https://github.com/prajvalrasik/looped-lens-experiments
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Lentes de interpretune: https://huggingface.co/speediedan (perfil; modelos `speediedan/looped-lens-*` citados en la model card)
- Lente de traducción de David Vodopija: https://huggingface.co/david-vodopija/inkling2-translator-lens
- Conjunto de imágenes COCO: https://cocodataset.org
- Artículo relacionado sobre expertos compartidos en MoE: https://arxiv.org/html/2606.16825v1
