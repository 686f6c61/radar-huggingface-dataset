# artificiallouis/SYNTHSCAN-NO-v1.5

## Resumen

SYNTHSCAN-NO-v1.5 es un clasificador de texto para la deteccion de contenido generado por IA en noruego (bokmal, `nb`, y nynorsk, `nn`). Lo publica el usuario artificiallouis en Hugging Face y se distribuye con la etiqueta `deprecated`, lo que indica que el autor lo ha marcado como obsoleto en favor de versiones posteriores. Deriva por ajuste fino de dos modelos base: FacebookAI/xlm-roberta-large e intfloat/multilingual-e5-large, segun los metadatos del repositorio.

El modelo resuelve una tarea de clasificacion binaria o de puntuacion: distinguir texto humano de texto sintetico en las dos variantes escritas del noruego. Su relevancia practica es acotada: el repositorio acumula 0 descargas y 0 likes en el momento de la consulta, el acceso esta restringido (gated) y la licencia es propia de investigacion (`synthscan-research`), lo que limita su uso en produccion comercial sin autorizacion expresa.

Al tratarse de un modelo de clasificacion derivado de un encoder de ~560 millones de parametros, no es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y su ambito se limita a la puntuacion de fragmentos de texto en noruego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-RoBERTa, ajuste fino sobre FacebookAI/xlm-roberta-large; segundo base en metadatos: intfloat/multilingual-e5-large) |
| Parametros totales | ~560 millones (correspondientes a xlm-roberta-large; no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los modelos XLM-RoBERTa usan tipicamente 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF, ONNX o cuantizadas) |
| Idiomas soportados | Noruego bokmal (`nb`) y noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia propia de investigacion, categorizada como `other` en Hugging Face) |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de FacebookAI/xlm-roberta-large como modelo base con ajuste fino, y que intfloat/multilingual-e5-large aparece tambien como base en los metadatos. Ambos son encoders transformer de la familia RoBERTa/XLM-R, con atencion bidireccional completa, adecuados para tareas de clasificacion de secuencias. El pipeline declarado es `text-classification`, con etiqueta `ai-text-detection`.

No se han publicado datos sobre el corpus de entrenamiento: no se especifica el numero de tokens, la composicion del dataset (texto humano frente a texto generado por que modelos), ni si se emplearon tecnicas como DPO, RLHF, calibracion o aumento de datos. Tampoco se documentan innovaciones tecnicas especificas. El tamano del repositorio es de 0,2 GB, coherente con un unico conjunto de pesos en precision de 16 bits de un encoder de ~560 millones de parametros, sin adaptadores ni cabezales adicionales visibles.

## Capacidades

- Clasificacion de texto en noruego (bokmal y nynorsk) orientada a la deteccion de texto generado por IA.
- Salida de puntuacion o etiqueta de clase segun el pipeline `text-classification` de Hugging Face.
- Procesamiento de fragmentos de texto de longitud limitada por el encoder subyacente (limite exacto no confirmado).
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: puntuar envios de usuarios para marcar posibles textos generados automaticamente antes de su publicacion o de su envio a revision humana.
- Analisis forense de articulos y notas de prensa: detectar secciones sospechosas de haber sido redactadas por un modelo generativo en medios en bokmal o nynorsk.
- Investigacion academica en deteccion de texto sintetico: servir como linea base o modelo de comparacion en estudios sobre la calidad de clasificadores para lenguas nordicas de bajo recursos.
- Revision de trabajos academicos: filtrado preliminar de ensayos o tareas en noruego para senalar posibles casos de asistencia generativa, siempre con revision humana posterior.
- Auditoria de corpus de entrenamiento: etiquetar grandes volumenes de texto en noruego para filtrar contenido sintetico antes de usarlo en el entrenamiento de otros modelos.
- Monitorizacion de foros y redes sociales: clasificar publicaciones en tiempo real con un encoder ligero (0,2 GB) desplegable en CPU o en una unica GPU de gama media.
- Control de calidad de contenidos editoriales: comprobar de forma automatizada si las traducciones o textos encargados a proveedores presentan patrones propios de generacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,2 y 2,5 GB para inferencia en precision de 16 bits (modelo de ~560 millones de parametros), y menos de 1 GB en cuantizacion de 8 bits o en CPU con pesos reducidos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en GPU de datacenter (A100, H100) aunque el modelo no las aprovecha.
- Cabe holgadamente en GPU consumer, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (PyTorch) e `text-classification` de Hugging Face; no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, ya que es un encoder de clasificacion y no un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v1.5 | Clasificador de deteccion de IA | ~560 M (base XLM-R large) | No disponible | Noruego (nb, nn) | `synthscan-research` (investigacion) | Deprecado, acceso restringido |
| FacebookAI/xlm-roberta-large | Encoder multilingue base | ~560 M | 512 tokens (tipico) | 100 idiomas | MIT | Disponible publicamente |
| intfloat/multilingual-e5-large | Encoder de embeddings | ~560 M | 512 tokens | Multilingue | MIT | Disponible publicamente |

Ambos modelos base estan disponibles sin restricciones, mientras que SYNTHSCAN-NO-v1.5 exige aceptar condiciones en Hugging Face y su licencia propia limita el uso comercial. No se dispone de datos comparativos de rendimiento para SYNTHSCAN-NO-v1.5 frente a otros clasificadores noruegos de deteccion de IA.

## Limitaciones y advertencias

- Modelo marcado como `deprecated`: el autor lo considera obsoleto, por lo que no conviene iniciar proyectos nuevos sobre el.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga, lo que complica su uso en pipelines automatizados.
- Licencia `synthscan-research`: orientada a investigacion; el uso comercial no esta autorizado sin permiso expreso.
- Cero descargas y cero likes registrados en la fecha de consulta: no hay evidencia publica de uso ni de validacion por terceros.
- No hay benchmarks publicados; no es posible cuantificar su precision, su tasa de falsos positivos ni su calibracion.
- Cobertura linguistica limitada a bokmal y nynorsk: no debe aplicarse a otras lenguas ni, sin validacion, a dialectos sin normalizar.
- Riesgo alto de falsos positivos y falsos negativos inherente a los clasificadores de deteccion de IA: no es fiable como prueba pericial ni como unica fuente de decision.
- Longitud de entrada limitada por el encoder subyacente (no confirmada en la informacion): los textos largos deben fragmentarse.
- No se documenta el origen de los datos ni los modelos generadores usados para crear los ejemplos negativos: el clasificador puede degradarse frente a generadores nuevos o frente a texto humano editado.
- Al ser un modelo de clasificacion, no genera explicaciones ni justifica sus decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1.5
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base E5 large multilingue: https://huggingface.co/intfloat/multilingual-e5-large
