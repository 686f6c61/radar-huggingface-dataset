# carlos3576534/ulamander-vision-2b-gguf

## Resumen

Ulamander Vision 2B (GGUF) es una adaptación mediante QLoRA del modelo multimodal Qwen2-VL-2B-Instruct, orientada a la extracción de campos estructurados en JSON a partir de documentos escaneados. Lo desarrolla el usuario independiente carlos3576534 dentro del proyecto Ulamander IA, y su propósito concreto es convertir imágenes de documentos (recibos, informes médicos, facturas) en salidas JSON con un esquema predefinido, en lugar de generar descripciones libres.

El modelo parte de la arquitectura Qwen2-VL de 2 mil millones de parámetros, con un proyector de visión separado (mmproj) que debe cargarse junto a los pesos cuantizados. El ajuste se realizó con QLoRA de 4 bits sobre el dataset público CORD-v2 (recibos con su JSON de referencia) y una porción de ejemplos sintéticos que replican el esquema de producción de Ulamander IA. Está publicado en formato GGUF para su uso con llama.cpp.

Su relevancia es doble: por un lado, demuestra un flujo completo de ajuste de un modelo visión-lenguaje pequeño para una tarea de extracción documental en hardware modesto (dos GPU T4); por otro, la model card documenta con inusual honestidad un fallo de generalización de esquema (la versión v2 memorizó las claves de recibo) y su corrección parcial en la v3, lo que lo convierte en un caso de estudio útil sobre sobreajuste de formato en tareas de extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL): torre de visión + proyector mmproj + modelo de lenguaje |
| Parametros totales | 2B (según modelo base Qwen2-VL-2B-Instruct; recuento no verificado en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; Q8_0 para el proyector de visión (mmproj) |
| Idiomas soportados | es, it, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2-VL-2B-Instruct: un codificador visual que procesa la imagen, un proyector que alinea las representaciones visuales con el espacio del modelo de lenguaje, y un transformer decoder de 2B parámetros que genera la salida. En este repositorio el proyector se distribuye como archivo mmproj independiente en cuantización Q8_0, y debe cargarse junto con los pesos del modelo para habilitar la entrada de imágenes.

El ajuste se hizo con QLoRA a 4 bits sobre el dataset CORD-v2 (recibos con su JSON de verdad, licencia CC-BY-4.0), ejecutado en un notebook de Kaggle sobre dos GPU T4. La innovación metodológica relevante no está en la arquitectura sino en la composición del dataset: la versión v3 incorpora aproximadamente un tercio de ejemplos con el prompt y el esquema reales de producción (claves `visits`, `start_page`, `visit_date`, `category`, `doctor_name`, `title`, `summary`, `visit_type`, `related_to_visit_index`) con valores sintéticos, ya que no existe un corpus abierto de informes médicos italianos ni suficientes documentos reales anotados. No se documentan datos sobre volumen de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Lectura de texto en imágenes de documentos: identifica encabezados, nombres, departamentos y fechas en documentos escaneados reales.
- Extracción estructurada a JSON siguiendo un esquema dictado en el prompt (corregido en v3; la v2 ignoraba el esquema y emitía siempre claves de recibo).
- Comprensión de documentos tipo recibo e informe médico, gracias al entrenamiento sobre CORD-v2 y ejemplos sintéticos del dominio médico.
- Generación de texto libre y resúmenes a partir del contenido del documento.
- Capacidad multilingüe limitada a español, italiano e inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documenta modo de razonamiento explícito, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Digitalización de informes médicos: el modelo recibe la imagen escaneada de un informe y devuelve un JSON con fecha de visita, categoría, médico y resumen, listo para insertarse en la base de datos de una aplicación de gestión sanitaria. Adecuado por su entrenamiento específico en el esquema de producción de Ulamander IA.
- Clasificación y titulación automática de documentos: a partir de la imagen, genera un título y una categoría (por ejemplo, "Ortopedia") que permiten organizar un archivo documental sin intervención manual, tal como se validó con un referto real.
- Extracción de campos de recibos y facturas: el entrenamiento sobre CORD-v2 le permite recuperar ítems, totales y fechas de tickets y facturas en formato JSON, útil en flujos de contabilidad o gastos.
- Preprocesado en pipelines RAG documentales: el JSON estructurado que produce puede alimentar un índice de búsqueda o una base de datos relacional antes de que un modelo mayor genere respuestas, reduciendo coste frente a enviar imágenes a un modelo grande.
- Prototipado en local con hardware modesto: al estar en GGUF Q4_K_M y pesar unos 2,7 GB en el repositorio, puede ejecutarse en un portátil o estación de trabajo sin GPU dedicada mediante llama.cpp, lo que facilita pruebas de concepto de extracción documental.
- Asistencia a la revisión humana con supervisión: dado que los campos opcionales pueden contener valores inventados (documentado en `doctor_name`), encaja en flujos donde un operador valida el JSON generado antes de confirmarlo, por ejemplo en la carga de historiales clínicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una validación cualitativa con dos documentos reales (un referto de ortopedia y una factura), sin métricas cuantitativas de precisión, recall ni exactitud de campos.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB e incluye los pesos Q4_K_M del modelo y el proyector mmproj Q8_0; el peso efectivo en memoria dependerá de la cuantización y del backend, dato no especificado en la model card.
- Entrenamiento realizado en dos GPU T4 (16 GB cada una) mediante QLoRA de 4 bits, lo que da una referencia del orden de magnitud de recursos necesarios para el ajuste.
- Inferencia validada en CPU con llama-mtmd-cli, por lo que cabe en equipos sin GPU dedicada; no se documentan requisitos mínimos de VRAM.
- Despliegue previsto con llama.cpp (`llama serve` con los archivos del repositorio y el mmproj); no se mencionan vLLM, TGI, Ollama ni otros backends.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ulamander Vision 2B (v3) | 2B | no disponible | Sí (imagen + texto) | Apache 2.0 | GGUF |
| Qwen2-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | Sí (imagen + texto) | Apache 2.0 | safetensors, GGUF |
| Qwen2-VL-7B-Instruct | 7B | no disponible en esta ficha | Sí (imagen + texto) | Apache 2.0 | safetensors, GGUF |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para Ulamander Vision 2B, y la diferencia frente a su modelo base es de especialización (extracción a JSON con esquema fijo) más que de capacidad general, con el riesgo asociado de sobreajuste de formato documentado en la propia model card. Frente a Qwen2-VL-7B, el modelo de 2B ofrece menor coste de despliegue pero también menor capacidad general; no se dispone de datos para cuantificar esa diferencia.

## Limitaciones y advertencias

- Riesgo de invención de campos: la validación real detectó que `doctor_name` ("Dr. Ricci") era probablemente copiado de los datos sintéticos de entrenamiento y no leído del documento, violando la instrucción de no inventar datos. Los campos opcionales requieren revisión humana.
- La versión v2 presenta un fallo grave de generalización: ignora el esquema pedido en el prompt y emite siempre claves de recibo, incluso cuando se solicita texto libre. No debe usarse en producción; solo la v3 es recomendada.
- El modelo está entrenado sobre recibos y ejemplos sintéticos de informes médicos; su generalización a otros tipos de documento o a dominios no vistos no está garantizada.
- El corpus de validación es mínimo: dos documentos reales y un único referto para probar el esquema de producción, insuficiente para estimar tasas de error.
- Errores cosméticos en la generación, como frases duplicadas en el resumen ("de control de control de ortopedia").
- Idiomas limitados a español, italiano e inglés; no se documenta comportamiento en otras lenguas.
- Licencia Apache 2.0, que permite uso comercial, pero el dataset CORD-v2 tiene licencia CC-BY-4.0 y conviene verificar las obligaciones de atribución si se redistribuye el modelo derivado.
- El recuento de parámetros no está verificado en este repositorio y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se documentan sesgos específicos, pero al derivar de Qwen2-VL-2B-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/carlos3576534/ulamander-vision-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Notebook de entrenamiento: `ulamander-vision-train` en Kaggle (referenciado en la model card, sin URL directa)
- Código del esquema de producción: `ulamander-ia/api/src/lib/extraction.ts` (referenciado en la model card, sin URL directa)
