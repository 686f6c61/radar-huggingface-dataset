# gatilin/paddleocr-vl-1.8-visual-encoder-projector

## Resumen

PaddleOCR-VL-1.8 visual encoder and projector es un componente extraido de forma no oficial del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un subconjunto de pesos que contiene exclusivamente el codificador visual (vision encoder), su cabeza de salida y el proyector visual-a-lenguaje (mlp_AR). El modelo de lenguaje, el detector de layout documental, la logica de decodificacion y el pipeline OCR completo no estan incluidos.

El paquete contiene los 455 tensores aprendidos originales con prefijos `visual.*` y `mlp_AR.*`, preservando los nombres de origen y los valores en BF16. El total de parametros asciende a 491.934.528 (aproximadamente 492 millones), y el repositorio ocupa 1,0 GB. Su utilidad principal es permitir la reutilizacion del front-end visual de PaddleOCR-VL en pipelines propios, sin necesidad de cargar el modelo completo.

Es relevante para desarrolladores que quieran experimentar con la parte de vision de un sistema OCR de ultima generacion o integrarla en arquitecturas multimodales propias, aunque debe tenerse claro que el componente no puede realizar OCR ni parsing de paginas por si solo. La licencia es Apache 2.0, lo que facilita su uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder (transformer) con cabeza de salida y proyector visual-a-lenguaje (mlp_AR) |
| Parametros totales | 491.934.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; el paquete no documenta cuantizaciones adicionales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 (commit ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f) |
| Tamano del repositorio | 1,0 GB |
| Tensores incluidos | 455 (prefijos `visual.*` y `mlp_AR.*`) |

## Arquitectura y entrenamiento

El componente es una extraccion directa de los pesos del codificador visual y el proyector del modelo PaddleOCR-VL-1.8. La arquitectura corresponde a un vision encoder de tipo transformer con su cabeza de salida y un proyector MLP que transforma las representaciones visuales en embeddings compatibles con un modelo de lenguaje. No se ha reentrenado ni afinado: los pesos son los originales del modelo base, preservando nombres y valores en BF16.

El loader incluido restaura dos buffers deterministas no persistentes (posicion y rotatorio) que no estan en el checkpoint. La validacion realizada por el autor consistio en procesar una imagen de COCO128 a resolucion reducida (56 × 56) en CPU y FP32, verificando que las salidas fueran finitas. Esta prueba de humo no cubre resoluciones documentales normales, deteccion de layout, generacion de texto OCR ni rendimiento extremo a extremo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO, ya que el autor no las documenta en esta extraccion.

## Capacidades

- Extraccion de caracteristicas visuales de imagenes documentales mediante el vision encoder original de PaddleOCR-VL-1.8.
- Proyeccion de representaciones visuales al espacio de embeddings del modelo de lenguaje mediante el modulo mlp_AR.
- Reutilizacion como front-end visual en pipelines multimodales propios.
- Compatibilidad con el procesador de imagenes original incluido en `paddle_native`.
- Carga estricta de los 455 tensores en la implementacion fuente.
- No realiza OCR, parsing de paginas, deteccion de layout ni generacion de texto por si solo.
- No incluye tool calling, function calling, agentes ni capacidades multilingues propias (dependen del modelo de lenguaje ausente).

## Casos de uso

- Investigacion en arquitecturas multimodales: permite estudiar e integrar el codificador visual de PaddleOCR-VL-1.8 en prototipos propios sin cargar el modelo completo, reduciendo el consumo de memoria y facilitando la experimentacion.
- Desarrollo de pipelines OCR personalizados: el componente puede actuar como extractor de caracteristicas visuales que alimente un modelo de lenguaje propio, manteniendo el resto del pipeline bajo control del desarrollador.
- Fine-tuning de la parte visual: al ser un checkpoint aislado, es adecuado para ajustar el encoder a dominios especificos (documentos medicos, formularios, facturas) sin tocar el resto del sistema.
- Evaluacion comparativa de encoders visuales: sirve como referencia para comparar el rendimiento del encoder de PaddleOCR-VL frente a alternativas como CLIP o SigLIP en tareas de comprension documental.
- Integracion en sistemas de retrieval multimodal: las representaciones visuales proyectadas pueden indexarse para busqueda semantica sobre imagenes de documentos.
- Educacion y formacion: util para explicar como se descompone un modelo OCR multimodal en sus partes (vision encoder, proyector y LLM), ya que el paquete incluye el codigo fuente original bajo `paddle_native`.
- Prototipado rapido en CPU: la validacion del autor demuestra que el componente puede ejecutarse en CPU en FP32, lo que facilita pruebas iniciales sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una prueba de humo con una imagen de COCO128 a 56 × 56 en CPU FP32, sin metricas de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 492 millones de parametros en BF16, el peso ronda 1 GB, por lo que en FP16/BF16 cabe en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el componente aislado; para pipelines completos se necesitarian GPUs mayores (A100, H100) segun el modelo de lenguaje asociado.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, siempre que se use el componente de forma aislada.
- Opciones de despliegue: el paquete incluye un loader Python propio (`component.load_visual`) y los archivos fuente bajo `paddle_native`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo completo.
- Latencia y throughput: no disponibles; la unica referencia es la prueba de humo en CPU FP32 con una imagen de 56 × 56, sin tiempos publicados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros encoders visuales ni con el modelo base completo, y no se dispone de datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El componente no puede realizar OCR ni parsing de paginas por si solo; requiere un modelo de lenguaje y logica de decodificacion externos.
- No incluye el detector de layout documental ni el pipeline OCR completo del modelo base.
- La validacion es minima (una imagen a 56 × 56 en CPU FP32) y no cubre resoluciones documentales normales ni rendimiento real.
- No se documentan sesgos conocidos, pero al ser una extraccion de un modelo entrenado con datos no especificados, podria heredar sesgos del modelo original.
- Riesgo de alucinacion: no aplica directamente al componente visual, pero si al pipeline completo que se construya a su alrededor.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el codigo fuente conserva los headers de copyright originales.
- El paquete es una produccion independiente y no oficial de PaddlePaddle; no cuenta con soporte oficial.
- La integridad del shard fuente no fue verificada completamente por el autor (solo se comprobaron rangos seleccionados y metadatos SHA-256).

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/paddleocr-vl-1.8-visual-encoder-projector
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Commit del modelo base: ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
