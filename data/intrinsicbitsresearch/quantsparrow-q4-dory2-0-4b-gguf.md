# IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF

## Resumen

QuantSparrow Q4 Dory2.0-4B GGUF es una pareja de cuantizaciones (Q4_K_M y Q8_0) publicada por IntrinsicBitsResearch a partir del GGUF BF16 oficial de NVIDIA Nemotron Labs Dory2.0-4B. El modelo original es un transformer conversacional de aproximadamente 4.116 millones de parámetros orientado a generación de texto en chino e inglés, con especial atención a tareas estructuradas como la extracción de campos de pedidos.

La publicación no es un entrenamiento nuevo: es una conversión con `llama-quantize` que conserva determinados tensores en BF16 y redistribuye el resto en bloques de 4 y 8 bits, reduciendo el repositorio completo a 7,5 GB y permitiendo que los dos perfiles quepan en tarjetas de 8 y 12 GB. La relevancia de esta release radica en que incluye una evaluación propia y reproducible sobre el modelo cuantizado frente al BF16 de referencia en IFEval y GSM8K, además de un protocolo de cuatro pasadas con caché por pasada y un conjunto de pruebas específico de extracción de pedidos en chino.

Es, por tanto, una ficha útil para desarrolladores que quieran ejecutar Dory2.0-4B en equipos de consumo o en nodos modestos con backend GGUF, asumiendo que la información disponible sobre arquitectura interna, contexto nativo y licencia comercial es limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conversacional (familia NVIDIA Nemotron Labs Dory2.0); detalles internos no disponibles |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (D4.gguf, 2.930.687.008 bytes) y Q8_0 (D8.gguf, 4.540.660.768 bytes); ambos conservan tensores selectos en BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en el Hub; copyright NVIDIA Corporation) |
| Formato de pesos | GGUF (dos ficheros: D4.gguf y D8.gguf) |

## Arquitectura y entrenamiento

El autor de la cuantización no documenta la arquitectura interna del modelo base más allá de su condición de transformer de generación de texto. La model card indica que Intrinsic Bits Research partió del GGUF BF16 publicado por NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`, revisión `a08b6fd522cfca5b2a5d63cb075073da944125c9`) y aplicó `llama-quantize` para producir dos perfiles: Q4_K_M y Q8_0. En ambos perfiles se retienen ciertos tensores en BF16 para preservar precisión en las capas consideradas sensibles.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del corpus, si hubo ajuste con RLHF o DPO ni sobre innovaciones técnicas concretas del modelo original. Sí se describe el procedimiento de evaluación: cuatro pasadas en bucle con caché por pasada. Para el perfil D8 se recomienda el uso de QuantAll Runtime en su versión de vista previa, con la salvedad de que el kit y el backend personalizado se distribuyen por separado; el perfil D4 se evaluó de forma independiente y no ha sido validado con ese lanzador.

## Capacidades

- Generación de texto conversacional multirrondo en chino e inglés.
- Extracción de campos estructurados en documentos de pedido en chino: identificador de pedido, estado, cantidad, precio unitario, importe total y fecha de entrega.
- Seguimiento de instrucciones complejas verificable (tarea IFEval).
- Razonamiento aritmético y resolución de problemas de matemáticas elementales (tarea GSM8K).
- Compatible con `endpoints_compatible` para su despliegue con la infraestructura de Inference Endpoints de Hugging Face.
- No se documentan capacidades de visión, audio, tool calling, modo de pensamiento ni etiquetas think; no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de pedidos en chino: el modelo devuelve un borrador estructurado con los seis campos clave de un pedido extraído de texto libre; el 65 % de aciertos exactos con D4 y el 72 % con D8 exigen validación humana contra el documento original antes de introducir datos en un ERP.
- Clasificación y ordenación de correos comerciales: extraer estado, cantidad y fecha de entrega de mensajes de proveedores para alimentar un flujo de logística, usando el perfil D8 en un equipo de 12 GB.
- Asistente documental en entornos con GPU de consumo: despliegue en una RTX 3070 de 8 GB con D4 o en una RTX 4070 de 12 GB con D8 mediante `llama.cpp`, sin necesidad de infraestructura en la nube.
- Generación asistida de respuestas de atención al cliente en chino e inglés, con revisión humana posterior y control del sesgo por truncación de respuestas.
- Evaluación comparativa de cuantizaciones: los dos perfiles sirven como banco de pruebas para medir la degradación Q4_K_M frente a Q8_0 y BF16 en tareas de seguimiento de instrucciones y matemáticas.
- Filtro previo de contenido en pipelines de datos: usar D4 en un nodo con 8 GB para resumir o reformatear lotes de textos mixtos chino-inglés antes de enviarlos a un modelo mayor.
- Prueba de integración con QuantAll Runtime: validar el backend personalizado y el bucle de cuatro pasadas con caché en D8 antes de adoptarlo en producción.

## Benchmarks y rendimiento

Evaluación con las mismas 200 preguntas por tarea en una única H100. IFEval con puntuación estricta por nivel de instrucción y límite de 1.024 tokens; GSM8K con verificación numérica exacta y límite de 512 tokens. Las respuestas truncadas se puntúan tal cual se devuelven.

| Modelo | IFEval | GSM8K |
|---|---:|---:|
| Dory2.0-4B BF16 | 152/200 | 183/200 |
| QuantSparrow D8 (Q8_0) | 155/200 | 186/200 |
| AI Labs D8 (Q8_0) | 152/200 | 186/200 |

Evaluación propia de extracción de pedidos en chino (seis campos, todos deben coincidir):

| Perfil | Pedidos simples | Pedidos con modificación de cantidad retirada | Exactos totales | GPU de prueba |
|---|---:|---:|---:|---|
| D4.gguf (Q4_K_M) | 20/20 | 8/20 | 65/100 | RTX 3070, 8 GB |
| D8.gguf (Q8_0) | 20/20 | 8/20 | 72/100 | RTX 4070, 12 GB |

Advertencia del autor: las dos pruebas se ejecutaron en GPU distintas, de modo que la diferencia entre perfiles no puede atribuirse únicamente a la precisión de la cuantización.

## Requisitos de hardware

- Inferencia en D4.gguf (Q4_K_M): fichero de 2,93 GB; verificado en una RTX 3070 de 8 GB con holgura para activaciones y caché KV.
- Inferencia en D8.gguf (Q8_0): fichero de 4,54 GB; verificado en una RTX 4070 de 12 GB.
- Cabe en GPU de consumo: RTX 3070 (8 GB) para D4, RTX 4070 (12 GB) para D8. No se han publicado pruebas con GPUs de datacenter para los perfiles cuantizados; los benchmarks de calidad se ejecutaron en una H100 (BF16, Q8 de QuantSparrow y Q8 de AI Labs).
- Despliegue: GGUF es compatible con `llama.cpp`, Ollama y backends derivados; el autor recomienda QuantAll Runtime (vista previa) para D8 y señala que D4 no se ha validado con ese lanzador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Repositorio completo: 7,5 GB (incluye ambos GGUF, LICENSE y NOTICE).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | IFEval | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Dory2.0-4B BF16 (NVIDIA) | 4,116 M | BF16 | 152/200 | 183/200 | OpenMDW-1.1 | GGUF oficial en el Hub |
| QuantSparrow D8 (Q8_0) | 4,116 M | Q8_0 | 155/200 | 186/200 | OpenMDW-1.1 | GGUF en IntrinsicBitsResearch |
| QuantSparrow D4 (Q4_K_M) | 4,116 M | Q4_K_M | No evaluado en IFEval/GSM8K | No evaluado | OpenMDW-1.1 | GGUF en IntrinsicBitsResearch |
| AI Labs D8 (Q8_0) | No disponible | Q8_0 | 152/200 | 186/200 | No disponible | No disponible |

Las cifras de IFEval y GSM8K con D8 igualan o superan ligeramente al BF16 de referencia en el mismo conjunto de 200 ítems, aunque las diferencias de 3 y 3 puntos sobre 200 no deben interpretarse como una mejora real sin intervalo de confianza. No se dispone de comparación con GPT-4o mini, Qwen o Llama de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Extracción de campos no fiable en casos de modificación: con una modificación de cantidad retirada en el pedido, solo 8 de 20 se resuelven correctamente tanto en D4 como en D8; el autor exige verificar cada borrador contra el documento fuente antes de introducirlo en un sistema de negocio.
- Diferencia de calidad D4 vs D8 confundida con hardware: los testes usaron una RTX 3070 y una RTX 4070, respectivamente, por lo que la caída de 72/100 a 65/100 no puede atribuirse por completo a la cuantización Q4_K_M.
- Sesgos y alucinaciones: no se documentan en la ficha del autor; en tareas extractivas y aritméticas el modelo puntúa por debajo del 100 %, por lo que produce contenido incorrecto con suficiente frecuencia para requerir validación.
- Idiomas: solo chino e inglés; no hay cobertura declarada de castellano ni de otras lenguas.
- Longitud de contexto no documentada; el autor fija límites de 1.024 y 512 tokens únicamente en su evaluación, no como contexto máximo del modelo.
- Licencia: OpenMDW-1.1 con copyright de NVIDIA Corporation; se etiqueta como `other` en el Hub y no se documentan aquí las condiciones para uso comercial, razón por la cual conviene leer LICENSE y NOTICE antes de cualquier despliegue productivo.
- Compatibilidad de ejecución: D4 no está validado con QuantAll Runtime; dos tensores selectos se mantienen en BF16 en ambos perfiles, así que una cuantización adicional puede degradar el comportamiento de forma impredecible.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta y publicado el 28-12-2026: no hay señal de comunidad ni de mantenimiento a largo plazo.
- La marca «Q4» del nombre del repositorio describe el tamaño del modelo (unos 4 BO), no la cuantización; el mismo repositorio contiene un perfil de 8 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF
- Fichero D4.gguf (Q4_K_M): https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF/blob/main/D4.gguf
- Fichero D8.gguf (Q8_0): https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF/blob/main/D8.gguf
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Colección QuantSparrow: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Web oficial en chino: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=zh
- Web oficial en inglés: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=en
- Informe bilingüe (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261228-200#page=10
- QuantAll Runtime (vista previa): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#sparrow
- QuantAll Runtime en inglés: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#sparrow
