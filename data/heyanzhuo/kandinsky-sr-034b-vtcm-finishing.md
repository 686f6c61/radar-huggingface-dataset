# heyanzhuo/kandinsky-sr-034b-vtcm-finishing

## Resumen

kandinsky-sr-034b-vtcm-finishing es un modelo de superresolucion de imagen derivado de Kandinsky-ImageSR-2.0-Flash, destilado a un estudiante de 0,75B de parametros (255,30M segun la model card) por el usuario heyanzhuo. Se trata de un estudiante de tipo "perceptual" entrenado con perdidas ponderadas por rostro y ojos, junto con LPIPS espacial extremo a extremo basado en VGG16 y perdida de Charbonnier, sobre 29.998 pares de latentes del dataset heyanzhuo/kandinsky-sr-flash-latents.

El modelo se distribuye en formato ONNX y esta orientado a despliegue en QNN (Qualcomm Neural Network), lo que lo hace relevante para escenarios de superresolucion en dispositivo o con requisitos de eficiencia. La model card reporta metricas de validacion de una ejecucion de entrenamiento de 4 epocas y 4.996 pasos en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 77,5 minutos.

La ficha se centra en los datos publicados: no hay informacion sobre idiomas, benchmarks comparativos ni pipeline estandar, por lo que esas secciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Destilacion de Kandinsky-ImageSR-2.0-Flash a estudiante con Global-SDPA puro a resolucion 576x704; 31 capas |
| Parametros totales | 255,30M (denominado 0,75B en la model card) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; orientado a QNN y exportado en ONNX |
| Idiomas soportados | No disponibles |
| Licencia | other (ver etiqueta license: other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un estudiante de superresolucion de imagen obtenido por destilacion de Kandinsky-ImageSR-2.0-Flash. La model card indica que el estudiante tiene 255,30M parametros, 31 capas y usa Global-SDPA puro a resolucion 576x704, con pesos exportados en formato ONNX y preparados para QNN.

El entrenamiento se realizo sobre 29.998 pares de latentes del dataset heyanzhuo/kandinsky-sr-flash-latents durante 10 epocas planificadas, con una ejecucion efectiva de 4 epocas y 4.996 pasos con tamano de batch efectivo 24, lo que requirio 77,5 minutos en una NVIDIA RTX PRO 6000 Blackwell Server Edition. Se combinan tres componentes de perdida: una perdida latente ponderada por rostro y ojos (face_w=2.5, eye_w=5.0), LPIPS espacial extremo a extremo con VGG16 y perdida de Charbonnier. La LPIPS se computa decodificando TAEF1-Dec(z_pred) contra el decodificador completo FLUX-Dec(z_target), de modo que el estudiante directamente compensa las diferencias del decodificador TAEF1-Dec. Las metricas de validacion reportadas son Huber 0,018416, L1 0,046902 y LPIPS 0,105647.

## Capacidades

- Superresolucion de imagenes a resolucion de trabajo 576x704 en el espacio latente.
- Enfatizacion perceptual en rostros y ojos gracias a la ponderacion de perdidas (face_w=2.5, eye_w=5.0).
- Nitidez de piel y detalles faciales mediante LPIPS espacial extremo a extremo con VGG16.
- Compensacion integrada del decodificador TAEF1-Dec para acercar la salida al decodificador FLUX-Dec.
- Inferencia en formato ONNX y orientacion a despliegue con QNN.
- Capacidades de texto, codigo, tool calling, agentes o multimodalidad de lenguaje: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Restauracion de retratos y fotos de usuario: el estudiante aplica mayor presion de perdida en rostro y ojos, por lo que es adecuado para escenarios donde la fidelidad facial percibida es critica.
- Superresolucion en dispositivo movil o edge: la exportacion ONNX y la orientacion a QNN permiten integrar la inferencia en chips con aceleracion neuronal de Qualcomm.
- Mejora de miniaturas para plataformas de contenido: la salida a 576x704 con LPIPS extremo a extremo encaja en pipelines de generacion de imagenes de catalogo o tarjetas sociales.
- Produccion de imagenes a partir de generaciones de menor resolucion de Kandinsky: al estar destilado del mismo linaje, se integra en flujos que generan primero a baja resolucion y luego escalan.
- Restauracion de fotografia historica o escaneos de baja resolucion cuando el contenido principal son personas, por la ponderacion face/eye.
- Pipelines de vision con presupuesto de computo reducido: 255,30M parametros permiten ejecutar el modelo de superresolucion en GPUs de gama media o en hardware dedicado, frente a los estudiantes de mayor tamano de la familia.
- Filtro de refinado en procesos de generacion aumentada: sirve como etapa final de nitidez sobre latentes producidos por otros modelos compatibles con decodificador TAEF1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son las de validacion del estudiante:

| Metrica | Valor |
|---|---|
| Mejor Val Huber | 0,018416 |
| Mejor Val L1 | 0,046902 |
| Mejor Val LPIPS | 0,105647 |
| Epocas / pasos | 4 / 4.996 (batch efectivo 24) |
| GPU de entrenamiento | NVIDIA RTX PRO 6000 Blackwell Server Edition |
| Tiempo de entrenamiento | 77,5 min |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 255,30M parametros en ONNX es previsible que quepa en GPUs de consumo, pero no hay datos de precision ni de cuantizacion.
- GPU recomendadas: no disponible; el entrenamiento uso una NVIDIA RTX PRO 6000 Blackwell Server Edition.
- Cabe en GPU de consumo: no confirmado por datos del autor, pero el tamano del estudiante (255,30M parametros) y el formato ONNX son compatibles con GPUs de consumo y hardware edge QNN.
- Opciones de despliegue: ONNX Runtime y QNN; soporte de vLLM, llama.cpp, Ollama o TGI no aplica por tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| kandinsky-sr-034b-vtcm-finishing | 255,30M (0,75B segun model card) | 576x704 | other | ONNX en Hugging Face |
| Kandinsky-ImageSR-2.0-Flash (profesor) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Otros estudiantes de la misma familia (Kandinsky SR Flash) | No disponible | No disponible | No disponible | No disponibles |

No hay datos publicados de comparacion directa con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La model card es muy breve: no documenta sesgos, idiomas, ni composicion del dataset de entrenamiento.
- El riesgo de alucinacion o artefactos de generacion en regiones faciales aplica a la superresolucion, pero no hay informes del autor.
- La licencia es "other" sin texto de licencia visible; antes de uso comercial es necesario consultar la licencia aplicable en el repositorio.
- No hay informacion sobre la precision de los pesos ONNX (FP32, FP16, INT8) ni sobre el esquema de cuantizacion QNN.
- El modelo es de proposito especifico (superresolucion de imagen) y no soporta tareas de texto, codigo ni razonamiento.
- Solo 4 epocas efectivas de destilacion (frente a 10 planificadas), lo que puede implicar margen de mejora adicional.
- Repositorio con 7 descargas y 0 likes: muy poca validacion comunitaria, sin demos publicas.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-034b-vtcm-finishing
- Dataset referenciado: heyanzhuo/kandinsky-sr-flash-latents (no se proporciona URL directa en la informacion disponible)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
