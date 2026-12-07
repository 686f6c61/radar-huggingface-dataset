# Chriz94/sleighreader

## Resumen

sleighreader es un adaptador LoRA para el modelo de OCR multimodal Chandra OCR 2 (datalab-to/chandra-ocr-2), desarrollado por el usuario Chriz94. Su funcion es transcribir fotografias de cartas manuscritas respetando la ortografia original del autor, incluidas las faltas: "ranbow unicron" se mantiene como "ranbow unicron". Resuelve un problema concreto del OCR convencional, que tiende a corregir o normalizar el texto y a devolver la estructura de la pagina en HTML en lugar de texto plano.

El adaptador se entrena sobre 3.140 fotos de cartas sinteticas de ninos a Papa Noel, renderizadas con la herramienta synthetic-handwriting en 18 idiomas, y se aplica sobre las capas de atencion y MLP del modelo de lenguaje del modelo base. Es un proyecto de alcance acotado, orientado a un hackathon y a documentos manuscritos sinteticos, no a un OCR de produccion general.

La relevancia es limitada pero ilustrativa: demuestra como un ajuste fino LoRA de rango 16 sobre un OCR multimodal puede reducir el character error rate de 0,291 a 0,036 en su dominio especifico, con un coste de entrenamiento de una sola GPU L4 (24 GB) durante una epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo multimodal image-text-to-text; el modelo base es Chandra OCR 2, cuya arquitectura interna no se detalla en la informacion disponible |
| Parametros totales | no disponible (el adaptador LoRA no declara su numero de parametros; el repositorio ocupa 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | 18 idiomas en los datos de entrenamiento (no se enumeran en la informacion disponible) |
| Licencia | OpenRAIL-M modificada (heredada de Chandra OCR 2, con restricciones de uso del Anexo A) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado a las capas de atencion y MLP del modelo de lenguaje del modelo base Chandra OCR 2. La configuracion es rank 16, alpha 32 y dropout 0,05, con una sola epoca de entrenamiento (aproximadamente 785 pasos) sobre una GPU L4 de 24 GB. El pipeline declarado es image-text-to-text y la libreria de carga es PEFT.

Los datos de entrenamiento son 3.140 fotos de movil de cartas sinteticas en 18 idiomas, generadas con la herramienta synthetic-handwriting (repositorio CNielsen94/synthetic-handwriting). El objetivo de entrenamiento es el texto tal como fue escrito: se conservan las faltas de ortografia y se excluyen las palabras tachadas. El adaptador se entreno y evaluo con imagenes redimensionadas a un maximo de 1600x1600 pixeles y con un prompt fijo de transcripcion linea a linea; sin ese prompt, el modelo base tiende a responder con el diseno de la pagina en HTML.

## Capacidades

- Transcripcion de texto manuscrito en imagenes: convierte fotos de cartas manuscritas en texto plano linea a linea.
- Preservacion de la ortografia original: mantiene las faltas y la puntuacion del autor en lugar de normalizarlas.
- Omision de palabras tachadas: el modelo aprende a excluir el texto tachado de la transcripcion.
- Multilinguee: cubre 18 idiomas segun los datos de entrenamiento, aunque no se enumeran.
- Entrada multimodal imagen-texto: acepta una imagen y una instruccion de texto mediante plantilla de chat.
- Sin modo thinking: el ejemplo de uso desactiva explicitamente el razonamiento (enable_thinking=False).
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio ni matematicas.

## Casos de uso

- Digitalizacion de cartas manuscritas infantiles: el adaptador transcribe fotos de cartas a Papa Noel conservando la ortografia del nino, util para archivos escolares o proyectos de memoria.
- Procesamiento por lotes de correspondencia historica o personal: combinado con vLLM sobre el modelo fusionado, permite procesar grandes volumenes de fotografias de cartas con un unico prompt fijo.
- Investigacion sobre OCR tolerante a errores: sirve como referencia de como un LoRA de bajo rango puede preservar la fidelidad ortografica frente a la correccion automatica del modelo base.
- Prototipos de aplicaciones de lectura asistida: integrado en una app que muestre al usuario el texto de una carta manuscrita sin alterar lo escrito.
- Generacion de datos sinteticos etiquetados: el propio pipeline synthetic-handwriting mas el adaptador permiten crear y validar pares imagen-texto para entrenar otros modelos.
- Experimentacion educativa con PEFT: ejemplo reproducible de ajuste fino de un OCR multimodal en una sola GPU L4, adecuado para talleres y cursos.
- Filtrado y extraccion de texto en archivos fotograficos: para pipelines que necesiten texto plano de documentos manuscritos simples, no de formularios ni escaneos complejos.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| sleighreader | Character error rate (150 cartas no vistas, normalizado, tope 1) | 0,036 |
| Chandra OCR 2 (base) | Character error rate (mismas 150 cartas, mismo prompt, etiquetas de layout eliminadas) | 0,291 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que las 3.140 fotos de entrenamiento proceden del conjunto liberado del hackathon, por lo que las cartas reservadas para prueba podrian haber estado entre ellas; las 150 cartas de la evaluacion final nunca se usaron y el resultado no esta inflado.

## Requisitos de hardware

- VRAM estimada: el adaptador se entreno y probo en una unica GPU L4 de 24 GB; el modelo base en bfloat16 requiere una GPU de esa clase o superior.
- GPU recomendadas: NVIDIA L4 (24 GB) como referencia del autor; A100 o H100 para mayor throughput; RTX 4090 (24 GB) es una opcion consumer con VRAM equivalente.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) ejecutando el modelo base en bfloat16; con cuantizacion no documentada no se puede confirmar en tarjetas menores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; para servir en produccion el autor recomienda fusionar el adaptador (merge_and_unload y save_pretrained) y desplegar el modelo fusionado con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en el conjunto de prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sleighreader (LoRA) | no disponible | no disponible | 0,036 | OpenRAIL-M modificada | Hugging Face, 0 descargas |
| Chandra OCR 2 (base) | no disponible | no disponible | 0,291 | OpenRAIL-M modificada | Hugging Face (datalab-to) |
| Otros OCR multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ha visto escritura manuscrita sintetica: se espera un rendimiento peor en escaneos reales, otros tipos de papel y otros tipos de documento.
- Dominio muy acotado: cartas infantiles a Papa Noel en 18 idiomas; no esta validado para formularios, facturas, documentos impresos ni layouts complejos.
- Riesgo de contaminacion en la evaluacion: parte de las fotos de entrenamiento provienen del conjunto liberado del hackathon, por lo que las puntuaciones propias pueden estar infladas.
- Dependencia estricta del prompt: sin el prompt exacto de transcripcion, el modelo base responde con layout HTML en lugar de texto plano.
- Resolucion fija: entrenado y probado con imagenes redimensionadas a 1600x1600; otros tamanos pueden degradar la calidad.
- Licencia OpenRAIL-M modificada: las restricciones de uso del Anexo A se aplican al adaptador y a cualquier obra derivada; revisar antes de uso comercial.
- No esta respaldado por Datalab, autora del modelo base.
- Sin descargas ni likes en el momento de la consulta, y sin datos publicos de sesgos, alucinacion o comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chriz94/sleighreader
- Modelo base Chandra OCR 2: https://huggingface.co/datalab-to/chandra-ocr-2
- Herramienta de generacion de escritura sintetica: https://github.com/CNielsen94/synthetic-handwriting
- Organizacion Datalab en Hugging Face: https://huggingface.co/datalab-to
