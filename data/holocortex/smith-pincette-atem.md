# Holocortex/Smith-Pincette-Atem

## Resumen

Smith-Pincette-Atem es un modelo de extraccion de informacion de esquema abierto (open-schema) desarrollado por Holocortex, publicado como preview en su version v0.5. Su funcion es recibir un texto y una lista de campos definidos por el usuario en lenguaje natural (por ejemplo "invoice number", "person" o "due date") y devolver los spans de caracteres exactos del texto que corresponden a cada campo, junto con una puntuacion de confianza. Resuelve el problema de la extraccion de valores arbitrarios sin necesidad de reentrenar un modelo especifico para cada dominio: el mismo modelo sirve para detectar datos personales, campos de documentos de negocio o valores en logs tecnicos.

El modelo se construye sobre el backbone multimodal `google/gemma-4-E2B` (licencia Apache-2.0) mediante adaptadores PEFT y una cabeza de spans propia de 165M parametros (0,66 GB). El repositorio ocupa 0,7 GB y contiene dos adaptadores de backbone mas la cabeza Atem. Procesa textos de cualquier longitud en ventanas de 1.024 tokens con 128 tokens de solapamiento, y opcionalmente puede recibir la imagen de la pagina como pista experimental.

Es relevante ahora porque aborda la extraccion de datos personales y de documentos con un enfoque declarativo y sin esquema fijo, dentro de una familia de modelos (Smith-Pincette) en la que Atem es el miembro mas grande y lento pero el mas flexible. Se trata de un lanzamiento preview: el autor advierte que tanto el modelo como la API pueden cambiar, y que para el conjunto fijo de 43 clases de datos personales existen alternativas mas rapidas de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con adaptadores PEFT, mezcla aprendida de capas ocultas, cabeza de spans y verificador de etiqueta de span |
| Parametros totales | no disponible (cabeza Atem: 165M parametros; backbone Gemma 4 E2B de tamano no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | ventanas de 1.024 tokens con 128 tokens de solapamiento; texto de cualquier longitud |
| Tipos de cuantizacion | no disponible (pesos en safetensors con adaptadores PEFT) |
| Idiomas soportados | ingles y aleman como mejores idiomas cubiertos; otras lenguas europeas en menor grado |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch safetensors (adaptadores PEFT); requiere torch, transformers y peft |

## Arquitectura y entrenamiento

Atem combina el backbone `google/gemma-4-E2B` con dos adaptadores procedentes de una etapa adicional de entrenamiento con tokens enmascarados, que se fusionan en el backbone en el momento de la carga. Sobre esa representacion se aplica un adaptador LoRA, una mezcla aprendida de capas ocultas, una cabeza de spans y un verificador de etiqueta de span, que puntuan los spans candidatos para cada etiqueta solicitada. El texto y la lista de etiquetas se procesan conjuntamente con atencion bidireccional: el modelo lee la ventana completa y la lista de etiquetas antes de decidir. Los spans de etiquetas distintas que se solapan se resuelven por puntuacion.

Los datos de entrenamiento descritos en la model card son documentos generados: logs y trazas de maquina, configuraciones y secretos, chats, formularios y documentos con datos personales, facturas, facturas electronicas, recibos y otros documentos de negocio, renderizados a PDF (algunos en formato adicional no especificado en el texto disponible). No se detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La innovacion principal es la formulacion de esquema abierto: las etiquetas se definen en lenguaje natural en el momento de la inferencia, opcionalmente con una definicion de una linea para desambiguar campos de significado proximo.

## Capacidades

- Extraccion de spans con esquema abierto: acepta cualquier lista de nombres de campo, con o sin definicion, y devuelve spans con offsets de caracteres, etiqueta, puntuacion y texto.
- Extraccion de datos personales (PII): personas, correos, telefonos y otras clases, con la salvedad de que para el conjunto fijo de 43 clases existen modelos mas rapidos de la familia.
- Extraccion de campos de documentos de negocio: numeros de factura, empresas, fechas de emision y vencimiento, importes y monedas como valores separados.
- Extraccion de valores en logs, tickets y texto tecnico.
- Enmascaramiento de texto (`mask`) para sustituir valores detectados por marcadores como `[PERSON]` o `[EMAIL]`.
- Control de umbral de confianza (por defecto 0,65) para ajustar el equilibrio entre exhaustividad y precision.
- Opcion de permitir spans solapados de etiquetas distintas (`allow_overlap=True`).
- Entrada multimodal experimental: puede recibir la imagen de la pagina junto al texto, procesada por el codificador visual de Gemma 4 E2B y colocada delante del texto.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, tool calling ni comportamiento agentico; el modelo es un token-classification especializado en extraccion.

## Casos de uso

- Saneamiento de PII antes de enviar texto a logs o a terceros: el modelo recibe el texto y etiquetas como "person", "email" y "phone number", y devuelve los spans para redactarlos o enmascararlos antes de que el texto salga del perimetro controlado.
- Digitalizacion de facturas y facturas electronicas: con etiquetas como "invoice number", "company", "invoice date", "due date" y "amount", se extraen los campos estructurados de documentos de negocio sin un esquema fijo preentrenado, usando definiciones para separar campos proximos como fecha de emision y fecha de vencimiento.
- Procesamiento de recibos y tickets: extraccion de importes, comercios y fechas; el autor senala que en paginas con mucho diseno la imagen puede cambiar algunos resultados, aunque el texto solo rinde igual o mejor de media.
- Enriquecimiento de tickets de soporte y texto tecnico: identificacion de valores concretos (identificadores, importes, referencias) en tickets y logs para su indexacion o validacion posterior.
- Preprocesado para pipelines de LLM: detectar y marcar datos sensibles antes de que el texto alcance un modelo generativo o un servicio externo, como paso previo a la inferencia.
- Analisis de trazas y configuraciones: busqueda parcial de secretos y credenciales en lineas de configuracion y log, con la advertencia explicita de que no debe usarse como escaner de secretos.
- Extraccion sobre documentos escaneados: previo paso de OCR, aplicando el modelo al texto resultante; la calidad final depende del OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo cualitativo de extraccion sobre una factura con puntuaciones de 0,96 a 1,0 para los campos solicitados, pero no constituye una evaluacion sistematica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB y la cabeza Atem 0,66 GB, a lo que se suma el backbone Gemma 4 E2B y, si se usa la imagen, el codificador visual que se carga en el primer uso.
- GPU recomendadas: no disponible; el autor indica que se recomienda una GPU CUDA para un rendimiento practico.
- En CPU: un texto corto tarda segundos, segun la model card, por lo que no es apto para throughput alto sin GPU.
- Opciones de despliegue: paquete propio `smith-pincette[atem]` instalable desde el repositorio GitHub del proyecto (version v0.55.5), con dependencias de torch, transformers y peft. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor describe Atem como el modelo mas grande y lento de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smith-Pincette-Atem | cabeza de 165M + backbone Gemma 4 E2B | ventanas de 1.024 tokens con solapamiento | Extraccion open-schema, el mas grande y lento de la familia | Apache-2.0 | Hugging Face (preview v0.5) |
| Smith-Pincette-Sensitive | no disponible | no disponible | 43 clases fijas de datos personales, mas rapido | no disponible | misma familia |
| Smith-Pincette-Sprint | no disponible | no disponible | 43 clases fijas de datos personales, mas rapido | no disponible | misma familia |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos hermanos en la informacion proporcionada, por lo que la comparacion se limita a la descripcion cualitativa de la familia. No se identifican en la informacion modelos de terceros comparables.

## Limitaciones y advertencias

- Es un modelo estadistico: fallara valores y devolvera valores incorrectos; no debe usarse como unica salvaguarda cuando una fuga tenga consecuencias legales o de seguridad, ni para publicar, pagar o aprobar nada basandose solo en su salida.
- Extrae de texto: para escaneos y fotos hay que aplicar OCR primero y la calidad depende del OCR.
- La entrada por imagen de pagina es experimental: el modelo se entreno solo con texto, la imagen es una pista que nunca aprendio a usar y, de media, el texto solo rinde igual o mejor; ademas incrementa tiempo y memoria.
- Etiquetas de significado proximo compiten por el mismo texto; hay que aportar definiciones para separarlas (por ejemplo, fecha de factura y fecha de vencimiento).
- Importes y moneda son valores separados; hay que pedir ambos si se necesitan los dos.
- Los secretos y credenciales en configuraciones y lineas de log solo se detectan en parte; no debe usarse como escaner de secretos.
- Mejores idiomas: ingles y aleman; otras lenguas europeas funcionan en menor grado. Los idiomas soportados no estan listados formalmente en la ficha de Hugging Face.
- Requiere GPU para un throughput practico; en CPU un texto corto tarda segundos.
- Es una version preview (v0.5): el autor advierte de asperezas y de posibles cambios en el modelo y en la API.
- Licencia Apache-2.0, que permite uso comercial, pero el backbone Gemma 4 E2B se descarga de Hugging Face en el primer uso y esta sujeto a su propia licencia Apache-2.0; conviene verificar los terminos del backbone.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Atem
- Backbone: https://huggingface.co/google/gemma-4-E2B
- Repositorio del proyecto: https://github.com/holocortex/Smith-Pincette-Models (version v0.55.5)
