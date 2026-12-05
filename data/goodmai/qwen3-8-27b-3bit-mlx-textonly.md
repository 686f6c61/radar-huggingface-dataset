# goodmai/Qwen3.8-27B-3bit-MLX-TextOnly

## Resumen

Qwen3.8-27B-3bit-MLX-TextOnly es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario goodmai. Se trata de una conversión derivada (el autor original de la cuantización es lukaskremla) pensada para ejecutar el modelo en Apple Silicon mediante la librería mlx-lm, sin dependencia de Python en el caso del runtime Basalt que promociona la model card. La variante TextOnly elimina la torre de visión del modelo base y conserva únicamente las capacidades texto a texto.

El modelo base es un transformer de la familia Qwen3.8 con 26.895.993.856 parámetros reales según los safetensors (etiquetado comercialmente como 27B). La cuantización es de tipo weight-only, con esquema affine RTN (round-to-nearest), group-size 64 y 3 bits, lo que reduce el repositorio a 11,8 GB. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en que permite desplegar un modelo de ~27B en hardware de consumo Apple con un footprint de memoria contenido, a costa de una pérdida de precisión propia de una cuantización tan agresiva (3 bits). Está orientada a generación de texto, razonamiento, uso de herramientas y contexto largo, según los tags declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag indica long-context, sin cifra) |
| Tipos de cuantizacion | 3 bits, weight-only, affine, RTN, group-size 64 |
| Idiomas soportados | no disponible (el tag indica multilingual, sin lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 11,8 GB |
| Libreria | mlx (mlx-lm 0.31.2 para la conversion) |
| Modalidad | solo texto (torre de vision eliminada) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.8-27B, convertido a formato MLX con mlx-lm 0.31.2. La arquitectura subyacente es un transformer de la familia Qwen3.8 (el tag qwen3_5 sugiere una generacion intermedia dentro de esa linea), con 26.895.993.856 parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card de esta cuantizacion no los detalla.

La innovacion tecnica de esta publicacion es la cuantizacion en si: weight-only de 3 bits con esquema affine y group-size 64, aplicada mediante RTN. Este enfoque reduce drasticamente el peso en disco y en memoria (11,8 GB) frente al modelo en precision completa, a cambio de una degradacion de calidad que no se documenta con metricas en la model card. La variante TextOnly elimina explicitamente la torre de vision, de modo que solo conserva el pipeline texto a texto. La model card menciona ademas la existencia de cabezas MTP (multi-token prediction) descargables por separado en una coleccion aparte, lo que sugiere soporte de decodificacion especulativa en el ecosistema, aunque no se detalla su integracion en este repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag reasoning); no se especifica si emplea etiquetas think ni un modo de pensamiento explicito.
- Uso de herramientas y function calling (tag tool-use).
- Contexto largo (tag long-context), sin cifra concreta publicada.
- Capacidades multilingues declaradas por tag, sin lista de idiomas.
- Solo texto: no procesa imagenes, audio ni video (la torre de vision fue eliminada).
- No se documentan capacidades de agente multi-paso, matemáticas o codigo de forma explicita, aunque son plausibles en un modelo de esta familia; no confirmadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: desplegado con mlx-lm o Basalt en un Mac con Apple Silicon, permite mantener conversaciones multi-turno sin conexion a la nube, gracias a su footprint de 11,8 GB.
- Automatizacion de tareas de texto en estaciones de trabajo Apple: resumen, reescritura y clasificacion de documentos en local, sin enviar datos a terceros, aprovechando la licencia Apache 2.0.
- Integracion en pipelines de herramientas: el tag tool-use sugiere que puede invocar funciones en flujos de automatizacion (por ejemplo, consultas a APIs internas), aunque la calidad a 3 bits debe validarse en cada caso.
- Prototipado rapido de aplicaciones de razonamiento: util para equipos que quieran evaluar el comportamiento de un modelo de ~27B en un portatil antes de pasar a un despliegue en servidor con el modelo completo.
- Procesamiento de documentos largos: el tag long-context permite experimentar con resumenes y extraccion sobre textos extensos, siempre que se verifique la ventana real soportada.
- Base para experimentos de cuantizacion: investigadores pueden comparar la calidad de esta variante de 3 bits frente al modelo original o a cuantizaciones de 4 y 8 bits para estudiar el impacto de la compresion.
- Despliegue en entornos con restricciones de memoria: escenarios donde no cabe una version de mayor precision pero se necesita un modelo de gran tamano, aceptando el compromiso de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 11,8 GB en disco; en inferencia se necesita al menos esa cantidad mas overhead de runtime, por lo que se recomienda un Mac con 16 GB de memoria unificada como minimo y 24-32 GB para trabajar con contexto largo con holgura.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante MLX. No es un formato pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es memoria unificada de Apple. No se ha validado su ejecucion en CUDA con esta cuantizacion.
- Opciones de despliegue: mlx-lm (libreria declarada), Basalt v0.11.0 (runtime Swift para macOS 27+ promocionado en la model card), y potencialmente otras herramientas compatibles con MLX.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-3bit-MLX-TextOnly | 26,9B | no disponible | 3 bits MLX | Apache 2.0 | Apple Silicon |
| lukaskremla/Qwen3.8-27B-3bit-MLX | no disponible | no disponible | 3 bits MLX | Apache 2.0 (presumible) | Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 26,9B (aprox.) | no disponible | precision completa | Apache 2.0 (presumible) | GPU/servidor |

La diferencia principal frente a la variante con vision es la eliminacion de la torre visual; frente al modelo base, la reduccion de tamano a costa de precision. No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- La cuantizacion a 3 bits con RTN puede degradar de forma notable la calidad en razonamiento, matematicas y codigo; no se aportan metricas que cuantifiquen esa perdida.
- No procesa imagenes: la torre de vision ha sido eliminada deliberadamente.
- No se especifican los idiomas soportados ni la longitud exacta de contexto, lo que dificulta planificar su uso en produccion.
- La model card advierte de que Hugging Face puede mostrar recuentos de parametros incorrectos para cuantizaciones MLX; el dato fiable es el de los safetensors (26.895.993.856).
- Riesgo de alusiones y sesgos heredados del modelo base, no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B por si hubiera terminos adicionales.
- Dependencia del ecosistema Apple/MLX: no es portable directamente a CUDA sin reconversion.
- El repositorio tiene muy poca traccion (158 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-3bit-MLX-TextOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion origen (con vision): https://huggingface.co/lukaskremla/Qwen3.8-27B-3bit-MLX
- Coleccion de cuantizaciones MLX (vision, text-only y MTP): https://huggingface.co/collections/lukaskremla/qwen-38-27b-mlx-quants-vision-text-only-and-mtp
- Runtime Basalt (release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-3bit-MLX-TextOnly&role=chat
