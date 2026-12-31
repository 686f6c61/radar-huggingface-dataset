# bha6kar/Qwen3.5-0.8B-doc-forgery-detect

## Resumen

Qwen3.5-0.8B-doc-forgery-detect es un adaptador LoRA publicado por el usuario bha6kar sobre el modelo multimodal Qwen/Qwen3.5-0.8B, orientado a la deteccion forense de texto alterado digitalmente en recibos y facturas escaneados. El adaptador responde a una unica pregunta si/no ("has any text in it been digitally altered by an image editor?") sobre cada recorte de la pagina y devuelve una probabilidad agregada por pagina.

El adaptador se entrena y evalua sobre DocTwin-Bench, un banco de pruebas en el que cada pagina falsificada tiene su gemela genuina, de modo que el modelo debe detectar la edicion y no la diferencia entre tipos de documento. Con 0,8B de parametros en el modelo base, el adaptador ocupa aproximadamente 0,1 GB en el repositorio y esta pensado para ejecutarse en una GPU consumer; el modelo base se distribuye bajo Apache 2.0, mientras que los datos de entrenamiento provienen de corpus con terminos propios, algunos solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B, modelo multimodal image-text-to-text |
| Parametros totales | No disponible (modelo base de 0,8B parametrico, mas el adaptador LoRA; el tamano del repo es 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other / mixed-dataset-terms; el modelo base es Apache 2.0, los datos derivados de CORD, SROIE, WildReceipt, XFUND y Ghega mantienen sus propios terminos |
| Formato de pesos | safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA de rango 32 y alpha 64 aplicado sobre todas las capas lineales tanto del codificador de vision como del modelo de lenguaje de Qwen3.5-0.8B. El modelo base es un modelo multimodal del tipo image-text-to-text. La inferencia se realiza en modo eval con `PeftModel.from_pretrained` y bimodal  bfloat16.

El entrenamiento consistio en supervised fine tuning con Hugging Face Transformers 5.20, sobre una unica GPU A100 80GB alquilada en RunPod, supervisando solo los tokens de respuesta. Se usaron 55.041 recortes de paginas de DocTwin-Train (excluyendo DocILE): 8.633 recortes positivos que contienen una edicion completa generada con flux2-klein y 46.408 recortes negativos procedentes de paginas genuinas o de zonas de paginas falsificadas alejadas de la edicion. Se hicieron 2 epocas (3.442 pasos) con tamano de lote 32, tasa de aprendizaje 1e-4 con decaimiento coseno. El checkpoint final usado fue el paso 3.200, seleccionado unicamente con la validacion de DocTwin-Train (AUC emparejada de 0,998); el conjunto de test se evaluo una sola vez.

## Capacidades

- Verificacion forense de documento: dado un recorte de recibo o factura, responde "yes" o "no" a si el texto fue alterado con un editor de imagenes de IA.
- Puntuacion por pagina: la pagina se divide en tiles de 768 px con paso 512 px y se devuelve como puntuacion la mayor probabilidad de "yes" entre todos los tiles.
- Entrada multimodal: acepta imagen y texto mediante el pipeline image-text-to-text de Transformers.
- Deteccion de ediciones generadas por modelos de imagen distintos de los usados en entrenamiento: en evaluacion, los tiles con ediciones de qwen-image-edit (no vistas en entrenamiento) obtienen AUC de 0,946 a 0,978.
- Capacidades heredadas del modelo base (generacion de texto, chat con plantilla de conversacion): no evaluadas ni documentadas por el autor en esta ficha; la interfaz recomendada desactiva el modo "thinking" de Qwen (`enable_thinking=False`).
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso en este adaptador.
- Modelo solo en ingles.

## Casos de uso

- Revision previa de gastos de empresa: el adaptador puede pasarse sobre escaneos de recibos y facturas en una cola de procesamiento para marcar automaticamente las paginas con mayor probabilidad de alteracion antes de que un revisor humano las examine, dado que el umbral de 0,5 presenta aproximadamente un 22% de falsos positivos en paginas regeneradas y conviene ajustarlo.
- Deteccion de facturas manipuladas en cuentas por pagar: integrado en el flujo de AP, el modelo puntua cada factura recibida y una puntuacion alta se convierte en motivo de revision manual o de solicitud de documento original, evitando pagos sobre importes editados.
- Auditoria y controles contables: como filtro en procesos de auditoria forense, permite priorizar muestras de expedientes a inspeccionar en lugar de revisar todos los justificantes uno a uno.
- Verificacion de recibos en plataformas de reembolso: en reclamaciones de gastos o devoluciones, se puede usar como primera pasada para detectar justificantes cuya importe o fecha fueron retocados con herramientas de edicion generativa.
- Peritaje asistido para analistas documentales: la puntuacion por tile sirve para localizar de forma aproximada la zona de la pagina con mayor probabilidad de edicion (el tile con maxima probabilidad) y orientar la inspeccion manual, aunque no genera una mascara precisa.
- Deteccion de fraude en pipelines de captura de documentos: el adaptador puede combinarse con OCR previo y ejecutarse solo sobre las regiones de texto de recibos y facturas escaneados a resolucion completa, ya que el entrenamiento se hizo con recortes de 768 px sobre escaneos de CORD, SROIE, WildReceipt, XFUND y Ghega.
- Evaluacion comparativa de editores de imagen generativa: como banco de pruebas, permite medir la detectabilidad de ediciones producidas por generadores concretos sobre corpus de recibos, aunque fuera del dominio de entrenamiento y sin garantia de generalizacion.

## Benchmarks y rendimiento

El autor publica resultados en DocTwin-Bench (paginas de test, todas las fuentes excepto DocILE; 5.985 paginas y 8.796 pares puntuados) con `eval/metrics.py` de DocTwin. Cada celda compara paginas falsificadas con las gemelas genuinas de las mismas paginas.

| Celda (escenario / generador) | AUC | IC 95% | F1 a 0,5 |
|---|---|---|---|
| F1 / flux2-klein | 0,960 | 0,948 a 0,970 | 0,876 |
| F1 / qwen-image-edit | 0,978 | 0,970 a 0,985 | 0,888 |
| F2 / flux2-klein | 0,948 | 0,937 a 0,959 | 0,913 |
| F2 / qwen-image-681-edit | 0,946 | 0,936 a 0,955 | 0,889 |
| F3 / flux2-klein | 0,986 | 0,979 a 0,992 | 0,957 |
| F3 / qwen-image-edit | 0,978 | 0,972 a 0,984 | 0,931 |
| Media macro | 0,966 | peor celda 0,946 | no disponible |

El autor indica que el modelo base sin entrenar, preguntado con la pregunta de deteccion de DocTwin sobre la pagina completa (sin tiling), obtiene un AUC macro de 0,511 (peor celda 0,483), equivalente a azar. El error de calibracion esperado es 0,076.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada, pero el modelo base es de 0,8B en bfloat16 (aproximadamente 1,6 GB de pesos) mas el adaptador (repo de 0,1 GB), por lo que se estima una huella de pocos GB con la activacion de vision.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una A100 80GB, pero la inferencia de un 0,8B en bfloat16 cabe en GPUs consumer (p. ej. RTX 3060 12 GB o superiores) sin cuantizacion.
- Cabe en GPU consumer: si, dado el tamano del modelo base; con cuantizacion de 4 bits el peso del modelo baja a menos de 1 GB, aunque no hay cuantizaciones publicadas para el adaptador.
- Opciones de despliegue: inferencia con Transformers y PEFT como en el ejemplo del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles; la inferencia hace una pasada por cada tile (tiles de 768 px con paso 512 px), por lo que el coste escala con el numero de tiles por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bha6kar/Qwen3.5-0.8B-doc-forgery-detect | 0,8B base + LoRA | no disponible | AUC macro 0,966 en DocTwin-Bench | other / mixed-dataset-terms (base Apache 2.0) | Hugging Face, PEFT |
| Qwen/Qwen3.5-0.8B (sin adaptar) | 0,8B | no disponible | AUC macro 0,511 con la pregunta completa de DocTwin | Apache 2.0 | Hugging Face, Transformers |
| Detector no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone como referencia comparable del modelo base sin ajustar en las mismas paginas; no se han encontrado otros detectores de falsificacion documental en la informacion proporcionada para comparar parametros o contexto.

## Limitaciones y advertencias

- No localiza la edicion: devuelve una probabilidad por tile y el tile con mayor probabilidad es solo un indicador aproximado, no una mascara.
- DocILE no se incluyo ni en entrenamiento ni en test porque es de acceso restringido.
- Se entreno solo con recibos y facturas de CORD, SROIE, WildReceipt, XFUND y Ghega y con dos editores; otros tipos de documento, escaneres o editores pueden producir puntuaciones distintas.
- Calibracion: el error de calibracion esperado es 0,076; en paginas F1 (gemelas regeneradas a la misma resolucion) hay aproximadamente un 22% de falsos positivos con umbral 0,5. El autor recomienda elegir el umbral con datos propios.
- La generalizacion a editores no vistos no es uniforme: las celdas con qwen-image-edit, ausente del entrenamiento, caen hasta 0,946 de AUC frente a 0,986 en la mejor celda.
- La licencia no es limpia para uso comercial: el adaptador sigue los terminos Apache 2.0 del base, pero los datos derivan de corpus con terminos propios, algunos solo para investigacion; hay que revisarlos antes de cualquier uso comercial.
- Uso previsto solo en ingles y para detectar documentos financieros editados, no para facilitar falsificaciones.
- Una puntuacion alta debe tratarse como motivo para revisar el documento, no como prueba de fraude.

## Enlaces

- Hugging Face: https://huggingface.co/bha6kar/Qwen3.5-0.8B-doc-forgery-detect
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- DocTwin (repositorio): https://github.com/UCSB-AI/DocTwin
