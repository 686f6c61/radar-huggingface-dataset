# adah-hahn/quiet-ModernBERT-large

## Resumen

quiet-ModernBERT-large es un fork del modelo encoder answerdotai/ModernBERT-large, publicado por el usuario adah-hahn en Hugging Face. Se trata de una variante derivada (con pesos cuantizados, segun los metadatos del Hub) del modelo ModernBERT-large de Answer.AI, una arquitectura de transformer encoder de tipo bidireccional orientada a tareas de comprension (clasificacion, extraccion de informacion, recuperacion de documentos). El modelo suma 395.881.664 parametros segun los metadatos del Hub y hereda la licencia Apache 2.0 del modelo base.

La model card es minima: unicamente declara el modelo base, la licencia y la revision de origen (`45bb4654a4d5aaff24dd11d4781fa46d39bf8c13`). No se documentan objetivos de entrenamiento, datos adicionales, ni procesos de ajuste propios del fork, por lo que la ficha debe apoyarse en lo que se conoce del modelo base y en los metadatos disponibles del repositorio.

Es relevante porque muestra una instancia muy reciente (creada el 2026-12-28) de un derivado cuantizado de ModernBERT-large, pero con cero descargas y cero likes en el momento de la consulta, lo que implica un modelo sin validacion externa ni reproducibilidad documentada. Cualquier evaluacion de produccion deberia contrastar sus pesos con el checkpoint original antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT), heredada del modelo base answerdotai/ModernBERT-large |
| Parametros totales | 395.881.664 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ModernBERT-large base admite hasta 8192 tokens; valor no verificado en este fork) |
| Tipos de cuantizacion | Pesos cuantizados segun el tag `base_model:quantized:answerdotai/ModernBERT-large`; tipo especifico no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, onnx (tag `onnx`), pytorch |
| Tamano del repositorio | 7,5 GB |
| Revision de origen | 45bb4654a4d5aaff24dd11d4781fa46d39bf8c13 |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT-large de Answer.AI, un transformer encoder bidireccional pensado para ejecucion eficiente en GPU modernas, con atencion de tipo rotativa y capas de normalizacion alternas segun la publicacion original de ModernBERT. Al ser un encoder, no genera texto autoregresivamente: produce representaciones contextuales de entrada que se usan para clasificacion, etiquetado de tokens o embeddings de oraciones y documentos.

No hay informacion en la model card sobre datos de entrenamiento, cantidad de tokens, composicion del corpus, ni sobre si el fork aplico ajuste fino, destilacion o cuantizacion adicional. La unica pista tecnica es la etiqueta `base_model:quantized`, que indica que los pesos son una version cuantizada del checkpoint base. No se documentan innovaciones propias del fork ni procesos de RLHF/DPO (no aplicables a un encoder de este tipo). Cualquier afirmacion sobre calidad o comportamiento cuantizado debe verificarse empiricamente.

## Capacidades

- Representacion contextual de texto bidireccional, apta para clasificacion de secuencias y etiquetado de tokens.
- Generacion de embeddings de oraciones y documentos para busqueda semantica y recuperacion.
- Reranking de pares consulta-documento (uso habitual de encoders ModernBERT en pipelines RAG).
- Extraccion de informacion (NER, relaciones, respuestas extractivas) mediante cabezas de clasificacion.
- Soporte de multiples formatos de inferencia: pesos PyTorch/safetensors y ONNX.
- Capacidad de generacion de texto: no (es un encoder, no un modelo causal).
- Tool calling / function calling: no documentado.
- Uso como agente o razonamiento multi-paso: no aplicable ni documentado.
- Multilingue: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Busqueda semantica en documentacion tecnica: usar las representaciones del encoder para generar embeddings y alimentar un indice vectorial; el modelo puede gestionar pasajes largos si se confirma el contexto extendido del base ModernBERT.
- Reranking en pipelines RAG: emplear el encoder para puntuar pares consulta-fragmento y reordenar los resultados de un primer recuperador, mejorando la precision en dominios como soporte o legal.
- Clasificacion de tickets y correos: anadir una cabeza lineal de clasificacion sobre la representacion del token de pooling para enrutar incidencias por categoria en produccion.
- Extraccion de entidades en documentos financieros o contractuales: etiquetado de tokens para identificar entidades, clausulas y fechas con inferencia por lotes.
- Moderacion y filtrado de contenido: clasificacion rapida de textos cortos y medios con un encoder de 396M de parametros, adecuado para latencia baja en CPU/GPU consumer.
- Analisis de sentimiento y opinion en resenas: ajuste con datos propios y despliegue en ONNX para servir predicciones con baja latencia en entornos sin GPU.
- Enriquecimiento de catalogos: generacion de embeddings para similitud entre productos o articulos y deteccion de duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias del fork ni evaluaciones de la cuantizacion aplicada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB para los 396M de parametros, mas activaciones (dependientes de la longitud de secuencia).
- VRAM estimada en FP16/BF16: entorno a 0,8 GB de pesos mas activaciones.
- VRAM estimada con cuantizacion INT8: entorno a 0,4 GB de pesos mas activaciones.
- GPU recomendadas: RTX 3060/4060 en adelante para inferencia por lotes; A10G, L4 o A100/H100 si se procesan grandes lotes o secuencias largas.
- Cabe sobradamente en GPU consumer (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, incluso GPUs con 4-6 GB segun cuantizacion y longitud de secuencia).
- Opciones de despliegue: PyTorch (transformers), ONNX Runtime, vLLM (soporte parcial para encoders), TGI y llama.cpp solo si se dispone de una conversion GGUF (no declarada).
- Latencia y throughput: no disponibles; dependen de la batch, la longitud de secuencia y el backend. Un encoder de este tamano suele servir cientos de inferencias por segundo en GPU moderna con lotes medios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quiet-ModernBERT-large (este) | 395.881.664 | No disponible (base: hasta 8192) | safetensors, onnx, pytorch | Apache 2.0 | Hugging Face, 0 descargas |
| answerdotai/ModernBERT-large | 395M aprox. | Hasta 8192 tokens | safetensors | Apache 2.0 | Hugging Face, ampliamente validado |
| DeBERTa-v3-large | 435M aprox. | 512 tokens | safetensors | MIT | Hugging Face |
| BERT-large | 340M aprox. | 512 tokens | safetensors | Apache 2.0 | Hugging Face |

Nota: los datos del modelo base (contexto de 8192 tokens) provienen de la arquitectura ModernBERT original y no estan verificados en este fork. La comparativa de rendimiento no puede completarse por ausencia de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin descargas ni likes en el momento de la consulta: no existe validacion externa de sus pesos ni pruebas comunitarias.
- La cuantizacion puede degradar la precision en tareas sensibles (clasificacion fina, NER); es necesario evaluar con datos propios frente al checkpoint original.
- No es un modelo generativo: no sirve para chat, redaccion ni generacion de codigo.
- No se documentan idiomas soportados; el comportamiento multilingue no esta garantizado.
- Riesgo de sesgos y alucinacion: al ser un encoder no alucina en sentido generativo, pero si hereda sesgos de los datos de entrenamiento del modelo base, no documentados aqui.
- No hay informacion sobre datos de entrenamiento ni sobre si el autor aplico ajustes propios ademas de la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de los pesos (source revision declarada) y la trazabilidad del repositorio antes de integrarlo en produccion.
- El pipeline no esta declarado en el Hub, por lo que es necesario configurar manualmente la tarea y el pooling al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/adah-hahn/quiet-ModernBERT-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Papel de ModernBERT: no disponible en la informacion proporcionada
- Repositorio y demos del autor: no disponibles en la informacion proporcionada
