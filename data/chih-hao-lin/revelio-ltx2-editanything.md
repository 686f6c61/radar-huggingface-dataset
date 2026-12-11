# chih-hao-lin/revelio-ltx2-editanything

## Resumen

Revelio es un conjunto de dos adaptadores LoRA (predictor y ejecutor) para edición de vídeo guiada por instrucciones en lenguaje natural, construidos sobre el modelo de difusión de vídeo LTX-2.5 de Lightricks (22B, variante destilada de 8 pasos). Lo desarrolla Chih-Hao Lin (University of Illinois Urbana-Champaign) junto con Jin Huang, Haoxiang Li (Pixocial) y Shenlong Wang, y se publica como artefacto asociado al artículo "Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps" (arXiv:2612.11698).

La innovación central es la edición dispersa: en lugar de regenerar el vídeo completo, un predictor marca un "edit map" con los tokens latentes (bloques de 32x32 píxeles x 8 fotogramas) que la instrucción va a modificar, y un editor disperso regenera únicamente esos tokens, copiando el resto del vídeo de entrada sin cambios. Esto preserva el contenido no editado con fidelidad y reduce el coste computacional frente a la regeneración completa.

El repositorio (2,1 GB) contiene los pesos de los dos LoRA en fp32 con EMA, entrenados adicionalmente sobre EditAnything, Ditto y clips de Waymo, y reproduce los ajustes de inferencia del artículo: 704x384, 73 fotogramas a 24 fps. Es relevante para quien necesite edición de vídeo localizada y temporalmente coherente sin rehacer el metraje completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre difusión de vídeo LTX-2.5; predictor de edit map con cabeza binaria + editor disperso |
| Parametros totales | No disponible (el modelo base LTX-2.5 es de 22B; los LoRA son adaptadores de rank 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de vídeo: 73 fotogramas a 24 fps) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 con EMA) |
| Idiomas soportados | No disponible (las instrucciones de edición se proporcionan en lenguaje natural; el modelo base no declara lista de idiomas) |
| Licencia | LTX-2.x Community License Agreement (con restricciones de uso; ver sección 4 y Acceptable Use Policy) |
| Formato de pesos | safetensors (predictor.safetensors, executor.safetensors) + config.json |

## Arquitectura y entrenamiento

Revelio se compone de dos LoRA de rank 64 sobre LTX-2.5 22B destilado (8 pasos), con el IC-LoRA EditAnything v2 de Alissonerdx fusionado en el modelo base. El predictor es un LoRA de atención más una cabeza binaria que clasifica qué tokens latentes cambiará la instrucción; el ejecutor es un LoRA de atención y feed-forward que regenera solo esos tokens y copia el resto del vídeo de entrada. La granularidad del edit map es de 32x32 píxeles x 8 fotogramas en el espacio latente.

Los pesos publicados corresponden al ajuste fino del artículo, entrenado adicionalmente sobre EditAnything, Ditto y clips de Waymo, y son los usados para los resultados en Waymo y las demos de vídeo. Los pesos se distribuyen en fp32 con media móvil exponencial (EMA). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de esas tres fuentes.

## Capacidades

- Edición de vídeo guiada por instrucciones en lenguaje natural (video-to-video).
- Edición localizada: modifica solo la región y el intervalo temporal afectados por la instrucción, preservando el resto del metraje.
- Predicción de edit map: identifica los tokens latentes que la instrucción va a cambiar antes de regenerar.
- Coherencia temporal dentro de la ventana de 73 fotogramas a 24 fps.
- Resolución de trabajo de 704x384 según los ajustes del artículo.
- Integración con el paquete `revelio` (Apache-2.0) mediante `RevelioPipeline`.
- No se documentan capacidades de tool calling, agentes, audio, visión general ni modo de razonamiento explícito.

## Casos de uso

- Edición de postproducción localizada: añadir o eliminar un objeto en una secuencia sin regenerar el resto del plano, gracias al editor disperso que copia los tokens no afectados.
- Sustitución de elementos en metraje de conducción: los pesos se entrenaron con clips de Waymo, por lo que encajan en escenarios de escenas viales (por ejemplo, insertar un peatón o un vehículo en una calle).
- Prototipado rápido de efectos en vídeo: el pipeline `RevelioPipeline` permite pasar un `input.mp4` y una instrucción con semilla fija, útil para iterar variantes en un flujo de guion gráfico.
- Limpieza de metraje de archivo: eliminar objetos no deseados (cables, señales, elementos de atrezo) conservando la textura y el movimiento originales del resto del fotograma.
- Generación de variantes para entrenamiento de modelos de vídeo: producir pares entrada/edición controlados sobre clips existentes para aumentar datasets de video-to-video.
- Demostración e investigación: reproducir los resultados del artículo y las demos con los ajustes de inferencia incluidos en `config.json`.
- Previsualización de cambios de vestuario o atrezo en vídeo: modificar un elemento concreto de la escena manteniendo la coherencia temporal en los 73 fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (arXiv:2612.11698) para los resultados, pero no incluye tablas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. Al ejecutar LTX-2.5 22B como modelo base, se requiere una GPU con memoria suficiente para un modelo de difusión de vídeo de ese tamaño; el repositorio de LoRA ocupa 2,1 GB pero no sustituye al modelo base.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base se orienta a GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, sin confirmación oficial.
- ¿Cabe en GPU de consumo? No confirmado; depende del modelo base LTX-2.5 y de la cuantización aplicada, dato no disponible.
- Opciones de despliegue: paquete `revelio` (Apache-2.0) con extra `video` y `RevelioPipeline.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. El modelo base es una variante destilada de 8 pasos, lo que reduce el número de pasos de muestreo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Revelio (este modelo) | LoRA de edición de vídeo sobre LTX-2.5 | Adaptadores rank 64 sobre base de 22B | 73 fotogramas a 24 fps, 704x384 | LTX-2.x Community License | Hugging Face (23 descargas) |
| LTX-2.5 (Lightricks) | Modelo base de difusión de vídeo | 22B (destilado, 8 pasos) | No disponible | LTX-2.x Community License | Hugging Face |
| EditAnything v2 (Alissonerdx) | IC-LoRA de edición | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: es una obra derivada de LTX-2.x sujeta al LTX-2.x Community License Agreement, con restricciones de uso (sección 4, Attachment A y Acceptable Use Policy). Las entidades con ingresos anuales de al menos 10 millones de dólares necesitan una licencia comercial de pago de Lightricks.
- No es un producto oficial de Lightricks ni del autor de EditAnything, y ninguno de los dos lo ha respaldado.
- El uso requiere aceptar la licencia de LTX-2.5 en su página y autenticarse con `hf auth login`; además se descarga el LoRA EditAnything v2, cuyo crédito debe atribuirse (Apache-2.0).
- Ventana de edición limitada a 73 fotogramas a 24 fps y resolución de 704x384 según los ajustes del artículo; no se documenta comportamiento fuera de esos parámetros.
- Riesgo de alucinación y de ediciones no deseadas: el predictor de edit map puede marcar tokens incorrectos, lo que produciría cambios fuera de la región objetivo; no se publican métricas de precisión del predictor.
- Sesgos: no documentados en la model card; al entrenarse con clips de Waymo, EditAnything y Ditto, puede heredar sesgos de esos datasets.
- Idiomas soportados no declarados; el rendimiento con instrucciones en idiomas distintos del inglés no está verificado.
- Adopción muy baja (23 descargas, 0 likes) y publicación reciente (diciembre de 2026), sin validación comunitaria independiente.
- Pesos en fp32 con EMA: mayor huella de almacenamiento y memoria que versiones cuantizadas, que no se ofrecen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chih-hao-lin/revelio-ltx2-editanything
- Página del proyecto: https://chih-hao-lin.github.io/revelio-page/
- Artículo (arXiv): https://arxiv.org/abs/2612.11698
- Código: https://github.com/chih-hao-lin/revelio
- Demo: https://huggingface.co/spaces/chih-hao-lin/revelio
- Colección en Hugging Face: https://huggingface.co/collections/chih-hao-lin/revelio-6b13c56d081f6c966ba889b6
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- LoRA EditAnything v2: https://huggingface.co/Alissonerdx/EditAnything
- Acceptable Use Policy de Lightricks: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Página del autor: https://chih-hao-lin.github.io/
