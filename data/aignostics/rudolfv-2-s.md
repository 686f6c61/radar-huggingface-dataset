# Aignostics/RudolfV-2-S

## Resumen

RudolfV-2-S es un modelo de visión por computador especializado en patología digital, desarrollado por Aignostics. Se trata de un vision transformer de tipo foundation model entrenado mediante aprendizaje autosupervisado sobre imágenes histopatológicas, y su propósito es extraer representaciones (embeddings) densas de parches de tejido para alimentar tareas downstream como clasificación de tejidos, detección de tumores, segmentación o recuperación de imágenes similares. No es un modelo generativo ni conversacional: su pipeline declarado en Hugging Face es `image-feature-extraction`.

Con 21,39 millones de parámetros, es un modelo deliberadamente compacto, pensado para ser eficiente en inferencia sobre grandes volúmenes de parches (las imágenes de patología completa, o WSI, se dividen en decenas de miles de parches por muestra). Esta escala lo sitúa en la liga de extractores de características tipo ViT-Small, no en la de los grandes modelos multimodales. La relevancia actual del modelo radica en que los foundation models de patología permiten reutilizar representaciones preentrenadas en lugar de entrenar redes desde cero para cada tarea clínica, lo que reduce drásticamente los requisitos de datos anotados.

El acceso al modelo está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es "other", es decir, condiciones personalizadas definidas por Aignostics, no una licencia open source estándar. El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors con código personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) para extraccion de caracteristicas, entrenado con aprendizaje autosupervisado |
| Parametros totales | 21.390.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; el equivalente seria el tamano de parche y la resolucion de entrada, no especificados en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | other (condiciones personalizadas de Aignostics) |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un vision transformer (etiqueta `vision-transformer`) orientado a patologia computacional (`pathology`, `histopathology`, `computational-pathology`, `digital-pathology`) y entrenado de forma autosupervisada (`self-supervised`). No se especifican en la informacion proporcionada el numero de tokens o imagenes de entrenamiento, la composicion del dataset, la resolucion de parche, el tamano de parche (por ejemplo 224x224 o 256x256) ni si se aplicaron tecnicas de destilacion, DINO, MAE, SimCLR u otro objetivo autosupervisado concreto. Tampoco se detalla si hubo ajuste fino supervisado posterior.

El modelo forma parte de la familia RudolfV (la variante "2-S" sugiere una segunda generacion en tamano Small). Al ser un extractor de caracteristicas, su salida esperada es un vector de embedding por imagen o parche, que se usa como entrada a clasificadores lineales, cabezas de atencion multiple (MIL) o pipelines de recuperacion. Cualquier innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.) no esta documentada en la informacion disponible.

## Capacidades

- Extraccion de caracteristicas visuales de imagenes histopatologicas: genera embeddings a partir de parches de tejido teñido (tipicamente H&E).
- Base para clasificacion de tejidos y deteccion de regiones tumorales mediante cabezas ligeras entrenadas sobre los embeddings.
- Soporte para tareas de recuperacion de imagenes (image retrieval) y agrupamiento (clustering) por similitud de representaciones.
- Util como backbone congelado para aprendizaje con pocas etiquetas (few-shot) en dominios clinicos.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision general (solo dominio patologia) ni audio.
- Integrable en `transformers` mediante `AutoModel` con `trust_remote_code=True`.

## Casos de uso

- Deteccion asistida de cancer en WSI: se divide la lamina completa en parches, se extraen embeddings con RudolfV-2-S y se entrena una cabeza MIL para clasificar la lamina como tumoral o benigna; la compacidad del modelo (21 M de parametros) permite procesar decenas de miles de parches por muestra sin un coste prohibitivo.
- Control de calidad de laminas: usar los embeddings para detectar artefactos (tejido quemado, pliegues, desenfoque) mediante un clasificador entrenado sobre representaciones preentrenadas.
- Recuperacion de casos similares en un archivo hospitalario: indexar los embeddings de todas las laminas y hacer busqueda por similitud vectorial para localizar casos histologicamente parecidos.
- Segmentacion de regiones de interes: combinar los embeddings por parche con un decodificador ligero para delimitar areas de tumor, estroma o necrosis.
- Preentrenamiento de modelos downstream con menos datos: usar el backbone congelado y entrenar solo una cabeza lineal en escenarios con pocas anotaciones, habituales en patologia.
- Investigacion traslacional y descubrimiento de biomarcadores morfologicos: extraer representaciones de cohortes grandes y correlacionarlas con variables clinicas o moleculares.
- Clasificacion de subtipos tumorales: entrenar clasificadores sobre los embeddings para distinguir subtipos histologicos en un servicio de anatomia patologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 21,39 M de parametros, los pesos en precision completa ocupan del orden de 85 MB (fp32) o 43 MB (fp16); la VRAM real la domina el tamano de lote y la resolucion de los parches, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para lotes moderados; A100 o H100 solo son necesarias para throughput muy alto sobre cohortes completas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutar el modelo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; el modelo no esta pensado para llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware, del tamano de parche y del lote.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de patologia (por ejemplo, otros foundation models histopatologicos), por lo que no es posible establecer una comparacion rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Modelo de dominio especifico: entrenado para imagenes histopatologicas; su uso fuera de ese dominio (radiologia, fotografia natural) no esta validado.
- No es un modelo diagnostico: los embeddings deben ir acompanados de validacion clinica y regulatoria antes de cualquier uso asistencial.
- Riesgo de sesgo por dominio: el rendimiento puede degradarse con tinciones, escaneres o protocolos de laboratorio distintos de los del entrenamiento.
- Licencia "other": las condiciones de uso comercial, redistribucion y atribucion deben consultarse en la model card y en las condiciones de acceso; no es una licencia open source estandar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad en pipelines automatizados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- No se documentan en la informacion disponible el tamano de parche, la resolucion de entrada ni las metricas de validacion, lo que dificulta reproducir el preprocesamiento esperado.
- Alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en las cabezas downstream entrenadas sobre los embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/Aignostics/RudolfV-2-S
- Repositorio de Aignostics en Hugging Face: https://huggingface.co/Aignostics
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
