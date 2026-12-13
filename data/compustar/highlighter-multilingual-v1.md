# compustar/highlighter-multilingual-v1

## Resumen

El mmBERT Highlighter Multilingual v1 es un modelo de extraccion de spans condicionado por consulta, desarrollado por el usuario compustar y publicado en Hugging Face. Su funcion es identificar, dentro de un documento, los fragmentos que responden a una pregunta concreta, devolviendo una probabilidad por token y una puntuacion global de "respondibilidad". Esta pensado como componente de pipelines de generacion aumentada por recuperacion (RAG) y como herramienta de resaltado de evidencia en interfaces de busqueda.

El modelo parte de jhu-clsp/mmBERT-small, un encoder BERT multilingue con un vocabulario BPE de 256.000 tokens que cubre mas de 100 idiomas. Sobre esa base se ha afinado una cabeza de extraccion de spans con el conjunto de datos D3 (130.700 consultas, 43.000 articulos, mas de 11 idiomas y negativos de mismo articulo). La salida se exporta a ONNX en dos variantes: INT8 para el proveedor de ejecucion WASM y Q4 para WebGPU, lo que permite ejecucion integra en el navegador sin servidor ni subida de documentos.

Su relevancia practica esta en el despliegue cliente: con 143 MB en INT8 y una latencia de unos 409 ms por contexto en CPU, ofrece una F1 de tokens de 0,9465, ligeramente superior a la version PyTorch de referencia. El modelo se distribuye con licencia MIT y el repositorio ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (mmBERT-small) con cabezas de clasificacion de tokens y de respuesta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (formato `[BOS] + query (≤120) + [EOS] + documento + [EOS]`) |
| Tipos de cuantizacion | INT8 (WASM) y Q4 MatMulNBits (WebGPU) |
| Idiomas soportados | mas de 100 idiomas segun el vocabulario mmBERT; el entrenamiento cubre 11+ idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); tokenizer en JSON (Hugging Face `PreTrainedTokenizer`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional derivado de jhu-clsp/mmBERT-small. La entrada se construye concatenando un token BOS, los identificadores de la consulta (hasta 120 tokens), un EOS, el documento y un EOS final, con un maximo de 8192 tokens y tokenizacion sin tokens especiales automaticos. Sobre la representacion del encoder se anaden dos cabezas: una lineal por token que produce `token_logits` (probabilidad de que cada token del documento forme parte de la respuesta) y otra a nivel de secuencia que produce `cls_logits` (probabilidad de que el documento sea respondible).

El entrenamiento utiliza el conjunto D3, compuesto por 130.700 consultas y 43.000 articulos en mas de 11 idiomas, con negativos construidos a partir del mismo articulo para forzar al modelo a discriminar entre fragmentos relevantes y fragmentos del mismo dominio pero no respondibles. No se documentan fases de RLHF ni DPO; se trata de un ajuste supervisado de extraccion de spans. La innovacion principal es el empaquetado query-documento en una sola secuencia y la exportacion dual a ONNX con cuantizacion especifica por proveedor de ejecucion.

## Capacidades

- Extraccion de spans condicionada por consulta: dado un par pregunta-documento, devuelve una probabilidad por token del documento.
- Puntuacion de respondibilidad: `cls_logits` indica si el documento contiene o no la respuesta, lo que permite descartar contextos irrelevantes.
- Multilingue: cubre mas de 100 idiomas gracias al vocabulario completo de mmBERT, con entrenamiento efectivo en 11+ idiomas.
- Ejecucion en navegador: inference 100% cliente mediante onnxruntime-web, sin servidor ni subida de datos.
- Post-procesado integrado: el repositorio incluye `sentence_boundary_ids.json` para ajustar los spans a limites de frase y `web_meta.json` con umbrales y numeros de paridad.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un extractor de spans.

## Casos de uso

- Resaltado de evidencia en buscadores documentales: el modelo marca en la interfaz las frases del documento que responden a la consulta del usuario, usando el ajuste a limites de frase y el umbral 0,5 del post-procesado de referencia.
- Filtrado previo en pipelines RAG: la puntuacion `cls_logits` permite descartar documentos no respondibles antes de enviarlos al generador, reduciendo coste y alucinaciones; el umbral documentado es `cls_prob < 0,20` combinado con `max_prob < 0,50`.
- Aplicaciones web con privacidad estricta: al ejecutarse en WASM o WebGPU dentro del navegador, los documentos no salen del dispositivo, lo que encaja en entornos sanitarios, legales o financieros.
- Asistentes de lectura multilingue: con vocabulario de 256.000 tokens y cobertura de 11+ idiomas, puede resaltar respuestas en documentos en idiomas no latinos donde la variante inglesa no rinde bien.
- Verificacion de citas en herramientas de investigacion: dado un articulo y una afirmacion, el modelo senala los pasajes que la sustentan, util para revisiones bibliograficas.
- Extensiones de navegador y editores: el tamano INT8 de 143 MB y la latencia de 409 ms por contexto permiten integraciones ligeras en cliente sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | PyTorch | ONNX FP32 | ONNX INT8 | ONNX WebGPU Q4 |
|---|---|---|---|---|
| F1 de tokens | 0,9403 | 0,9403 | 0,9465 | 0,8679 |
| Latencia (ms por contexto) | 835,9 | 795,2 | 408,7 | 755,8 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de paridad y velocidad medidas por el autor.

## Requisitos de hardware

- VRAM estimada: el modelo INT8 ocupa 143,4 MB y el Q4 WebGPU 220,7 MB; la inferencia cabe en cualquier GPU integrada o dedicada con soporte WebGPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU mediante WASM y en GPU mediante WebGPU (Chrome, Edge y navegadores compatibles).
- Cabe en GPU de consumo: si, en cualquier GPU moderna con WebGPU; en CPU el rendimiento medido es de 408,7 ms por contexto con INT8.
- Opciones de despliegue: onnxruntime-web 1.21.0 (WASM o WebGPU); el modelo es un ONNX estandar y puede ejecutarse tambien con onnxruntime nativo en servidor.
- Advertencia de emparejamiento: el modelo INT8 solo funciona con el proveedor WASM y el Q4 solo con WebGPU; INT8 en WebGPU con onnxruntime-web 1.21.0 produce logits corruptos. El modo "Auto" prefiere WASM INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de tokens | Licencia | Despliegue |
|---|---|---|---|---|---|
| compustar/highlighter-multilingual-v1 | no disponible (base mmBERT-small) | 8192 | 0,9465 (INT8) | MIT | Navegador (ONNX) |
| compustar/highlighter-en-v1 | no disponible | no disponible | no disponible | no disponible | Navegador (ONNX) |
| jhu-clsp/mmBERT-small | no disponible | no disponible | no aplica (modelo base) | no disponible | Servidor |

La variante inglesa `highlighter-en-v1` es mas pequena y precisa para documentos en ingles o alfabeto latino segun el autor, pero no se publican sus metricas en la informacion disponible. No se dispone de comparaciones con otros extractores de spans condicionados por consulta.

## Limitaciones y advertencias

- El modelo solo extrae spans; no genera texto ni responde preguntas por si mismo.
- La variante multilingue es menos precisa que la inglesa en documentos en ingles, segun la propia model card.
- La cuantizacion Q4 para WebGPU degrada la F1 de tokens de 0,9465 a 0,8679, por lo que no es recomendable cuando prima la precision.
- El emparejamiento incorrecto de proveedor de ejecucion (INT8 en WebGPU) produce resultados invalidos sin aviso.
- La consulta se trunca a 120 tokens; consultas mas largas pueden perder informacion.
- No se documentan sesgos especificos ni evaluaciones de robustez por idioma; el rendimiento en idiomas con pocos datos de entrenamiento puede ser inferior.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero no hay garantias de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compustar/highlighter-multilingual-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante inglesa: https://huggingface.co/compustar/highlighter-en-v1
- Demo en vivo: https://compustar-highlighter-journey.static.hf.space/#/playground
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
