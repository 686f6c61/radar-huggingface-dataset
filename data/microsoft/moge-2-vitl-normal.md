# microsoft/moge-2-vitl-normal

## Resumen

MoGe-2 (variante `vitl-normal`, checkpoint `microsoft/moge-2-vitl-normal`) es un modelo de estimacion de profundidad monoculo (monocular depth estimation) desarrollado por Microsoft Research. Se construye sobre el backbone `facebook/dinov2-large` afinado para la tarea de `depth-estimation`, lo que lo situa en la familia de modelos de vision que predicen un mapa de profundidad denso a partir de una unica imagen RGB.

El modelo se distribuye en Hugging Face con licencia MIT y un tamano de repositorio de 1,3 GB, coherente con un ViT-Large (~300 M de parametros en el backbone) mas una cabeza de decodificacion de profundidad. La nomenclatura "MoGe-2" sugiere una segunda generacion de la linea MoGe (Monocular Geometry Estimation), orientada a la reconstruccion geometrica de escenas, aunque la model card publica unicamente la metadata minima (licencia, modelo base y pipeline tag).

Es relevante para desarrolladores e investigadores que necesitan estimacion de profundidad densa de alta calidad sin depender de sensores activos (LiDAR, estereo), por ejemplo en robotica, realidad aumentada, reconstruccion 3D o generacion de contenido. La eleccion de DINOv2-Large como backbone aporta representaciones visuales autosupervisadas robustas y un punto de partida con amplia validacion en tareas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Large (backbone DINOv2) con cabeza de estimacion de profundidad |
| Parametros totales | no disponible (backbone DINOv2-Large ~300 M; total no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion (repo de 1,3 GB; presumiblemente safetensors/PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de `facebook/dinov2-large` mediante fine-tuning. DINOv2-Large es un Vision Transformer con aproximadamente 300 millones de parametros, entrenado de forma autosupervisada sobre un corpus de imagenes a gran escala, y ampliamente utilizado como extractor de caracteristicas densas. Sobre este backbone, MoGe-2 anade una cabeza de decodificacion que produce un mapa de profundidad por pixel.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de imagenes o pares imagen-profundidad utilizados, la funcion de perdida, ni si se emplearon tecnicas de destilacion, datos sinteticos o supervision con sensores. Tampoco se confirma si el checkpoint `normal` se refiere a una variante de salida de normales de superficie o a una configuracion de normalizacion de la profundidad; este extremo no esta documentado en la model card.

## Capacidades

- Estimacion de profundidad monoculo densa a partir de una imagen RGB.
- Aprovechamiento de caracteristicas DINOv2-Large, utiles para tareas geometricas densas.
- Integracion con el pipeline `depth-estimation` de Hugging Face (`transformers`).
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, texto, audio ni capacidades multilingues.
- No se documentan capacidades de segmentacion, deteccion ni generacion.

## Casos de uso

- Reconstruccion 3D a partir de imagen unica: usar el mapa de profundidad predicho para generar nubes de puntos o mallas en pipelines de fotogrametria ligera.
- Robotica movil: estimacion de distancias a obstaculos en tiempo real a partir de una camara monoculo, sin necesidad de LiDAR.
- Realidad aumentada: oclusion y colocacion coherente de objetos virtuales usando la profundidad estimada de la escena.
- Preprocesado para generacion de video o imagen: mapas de profundidad como control para modelos de difusion condicionados por profundidad.
- Inspeccion y analisis de escenas: calculo de distancias relativas y ordenamiento de capas en imagenes industriales o de obra.
- Investigacion en vision por computador: baseline de profundidad monoculo para comparar metodos de estimacion densa sobre un backbone estandar.
- Automocion y ADAS de bajo coste: percepcion de profundidad complementaria a camaras monocular en sistemas de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un ViT-Large en FP16 suele requerir del orden de 1-2 GB de VRAM para una imagen, pero este dato no esta confirmado para este checkpoint.
- GPU recomendadas: no disponible en la informacion; por tamano del backbone, GPUs con al menos 8 GB de VRAM (RTX 3060/4060 o superiores) serian suficientes en la mayoria de configuraciones, aunque sin confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, dado el tamano del backbone, pero no verificado.
- Opciones de despliegue: pipeline `depth-estimation` de `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsoft/moge-2-vitl-normal | no disponible (~300 M backbone) | imagen RGB | depth-estimation | MIT | Hugging Face |
| Depth Anything (variantes ViT) | ~25 M - 1,3 B segun variante | imagen RGB | depth-estimation | varía por variante | Hugging Face |
| MiDaS (DPT) | ~30 M - 350 M segun variante | imagen RGB | depth-estimation | MIT (segun variante) | Hugging Face / GitHub |
| Marigold | ~1 B (basado en difusion) | imagen RGB | depth-estimation | Apache 2.0 | Hugging Face |

Nota: los datos de modelos comparables provienen de conocimiento general y no de la informacion proporcionada; verificar antes de usarlos en produccion.

## Limitaciones y advertencias

- La model card publica unicamente metadata minima; no hay documentacion sobre sesgos, dominios de entrenamiento ni condiciones de fallo.
- Riesgo de profundidad ambigua o incorrecta en escenas con superficies reflectantes, transparentes o con iluminacion atipica (limitacion habitual en estimacion monoculo, no confirmada para este checkpoint).
- La etiqueta `normal` en el nombre del checkpoint no esta documentada; podria implicar una salida o normalizacion especifica que conviene verificar antes de integrar.
- No se documenta el rendimiento en dominios especificos (interiores, exterior, medico, satelite).
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base DINOv2 (licencia propia de Meta) al redistribuir pesos derivados.
- No hay informacion sobre cuantizaciones oficiales ni sobre latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vitl-normal
- Modelo base: https://huggingface.co/facebook/dinov2-large
- Microsoft: https://www.microsoft.com/
- No se han encontrado en la busqueda web papers, blogs, repos ni demos especificos de MoGe-2.
