# micklee17/t5gemma-2-270m-cantonese

## Resumen
`micklee17/t5gemma-2-270m-cantonese` es un modelo de traduccion texto a texto obtenido por ajuste fino de `google/t5gemma-2-270m-270m`, un modelo seq2seq de la familia T5Gemma 2 de Google con 270 millones de parametros. Lo publica el usuario micklee17 el 24 de diciembre de 2026 en Hugging Face, bajo la licencia Gemma, y su tarea declarada es la traduccion hacia cantonés (yue).

El modelo resuelve un problema muy concreto: convertir texto en chino estandar o mandarin a cantonés coloquial escrito, incluyendo el paso de registro escrito a registro hablado. Es relevante porque los modelos multilingues generalistas suelen producir cantonés poco natural o mezclado con mandarin, mientras que aqui se busca una variante colloquial especifica con un modelo pequeno, desplegable en entornos con pocos recursos (hasta se distribuyen pesos ONNX e int4 para edge y WebAssembly).

Al estar construido sobre un encoder-decoder de 270M, el contexto y las capacidades estan acotados, y el autor no ha publicado datos de entrenamiento ni evaluaciones comparativas; las cifras de descargas (34) y likes (0) indican un modelo recien publicado y practicamente sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq (encoder-decoder) de la familia T5Gemma 2 (`transformers`, tipo `t5gemma2`) |
| Parametros totales | 270M (segun el identificador del modelo base `google/t5gemma-2-270m-270m`) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Se distribuyen pesos en int4 (segun tags); no se detallan otras variantes |
| Idiomas soportados | Chino (`zh`), cantonés (`yue`), chino tradicional; traduccion mandarin-a-cantonés |
| Licencia | Gemma (tag `license:gemma`); la ficha de Hugging Face no muestra campo de licencia independiente |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura T5Gemma 2 de Google en su variante de 270M parametros, es decir, un transformer encoder-decoder orientado a generacion texto a texto. La ficha declara el uso de `transformers`, `onnx` y `onnxruntime`, lo que indica que el autor ha exportado el modelo a ONNX para inferencia fuera de PyTorch, incluido WebAssembly.

No hay informacion publicada sobre el corpus de entrenamiento: no se especifican tokens vistos, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste fino. Los tags describen la finalidad del ajuste (conversion de mandarin/traditional-chinese a escrito-to-spoken y colloquial-cantonese), pero no los detalles del procedimiento.

## Capacidades
- Generacion de texto condicionada a una entrada, en formato text2text-generation, orientada a traduccion.
- Traduccion de chino estandar o mandarin a cantonés coloquial escrito.
- Conversion de registro escrito a registro hablado en cantonés.
- Manejo de texto en chino tradicional (tag `traditional-chinese`).
- Inferencia mediante ONNX Runtime y posible despliegue en navegador (WebAssembly) o en dispositivos edge.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).
- Capacidades multilingues: limitadas a los idiomas listados (chino, cantonés); no se detalla cobertura de otros idiomas.

## Casos de uso
- Subtitulado o localizacion de contenido para audiencias de Hong Kong y Macao: convertir guiones en mandarin o chino estandar a cantonés coloquial antes de grabar o publicar, aprovechando el ajuste especifico a registro hablado.
- Atencion al cliente en cantonés: traducir plantillas y respuestas generadas en chino estandar a un tono cantonés natural para usuarios de Hong Kong, con coste de inferencia muy bajo por el tamano de 270M.
- Traduccion en el navegador mediante WebAssembly: al distribuir ONNX en int4, el modelo puede ejecutarse localmente sin enviar texto del usuario a un servidor, util para herramientas de chat o formularios con requisitos de privacidad.
- Aplicaciones en dispositivos edge: integracion en movil o equipos de bajo consumo para traduccion sin conexion de mensajes o notas entre mandarin y cantonés.
- Preprocesado en pipelines de datos: normalizar texto en chino escrito a cantonés hablado para entrenar modelos de TTS en cantonés o generar datasets de dialogo.
- Prototipado de chatbots regionales: usar el modelo como paso de reescritura estilistica detras de un LLM generalista que genere texto en chino estandar, reduciendo el coste frente a usar un modelo cantonés grande.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: para 270M parametros, aproximadamente 540 MB en fp16, en torno a 1 GB en fp32 y alrededor de 150-300 MB en int4 (segun la cuantizacion int4 distribuida).
- GPU recomendadas: cualquier GPU consumer permite la inferencia holgadamente (RTX 3060, RTX 4060, RTX 4090), y tambien CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre; tambien es viable en CPU y en dispositivos edge.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime (incluido WebAssembly), y exportaciones ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micklee17/t5gemma-2-270m-cantonese | 270M | No disponible | No disponible | Gemma | Hugging Face (safetensors, ONNX) |
| google/t5gemma-2-270m-270m (base) | 270M | No disponible | No disponible | Gemma | Hugging Face |
| Modelos de traduccion chino-multilingue generalistas | No disponible | No disponible | No disponible | Variable | Disponible, pero sin ajuste especifico a cantonés en la informacion consultada |

No se dispone de comparativas con otros modelos especificos de traduccion a cantonés en la informacion proporcionada.

## Limitaciones y advertencias
- No hay datos sobre sesgos del modelo; al derivar de un modelo base entrenado con datos web, es probable que herede sesgos no documentados.
- Riesgo de alucinacion: al ser un modelo de 270M sin evaluacion publicada, puede producir traducciones incorrectas o mezclar variantes sin aviso.
- No se especifica la longitud de contexto soportada; textos largos pueden truncarse o degradar la calidad.
- Cobertura linguistica limitada a chino, cantonés y chino tradicional; no hay datos sobre idiomas adicionales.
- Restricciones de licencia: el tag indica `license:gemma`, que suele incluir condiciones de uso comercial, pero la ficha no muestra un campo de licencia y no se puede confirmar el texto exacto aplicado.
- Para produccion: sin benchmarks ni evaluacion humana publicada, el modelo debe validarse antes de usarse en tareas sensibles; el autor no documenta el proceso de entrenamiento ni la calidad del corpus.
- El modelo se ha publicado el 24 de diciembre de 2026 con 34 descargas, por lo que no existe validacion externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/micklee17/t5gemma-2-270m-cantonese
- Modelo base referenciado: google/t5gemma-2-270m-270m (no se proporciona URL en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
