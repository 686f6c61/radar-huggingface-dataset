# ellen-donnelly/mossy-ModernBERT-large

## Resumen
mossy-ModernBERT-large es un fork del modelo de codificador answerdotai/ModernBERT-large publicado por ellen-donnelly en Hugging Face. Se trata de un modelo de tipo encoder basado en ModernBERT, que reemplaza la arquitectura RoBERTa clasica por un transformer moderno con atencion alterna local y global, RoPE y contexto largo. El repositorio incluye pesos en safetensors, ONNX y PyTorch, con licencia Apache 2.0.

Con 395.881.664 parametros y 7,5 GB de tamano de repositorio, el modelo esta orientado a tareas de comprension de lenguaje (clasificacion, extraccion, reranking), no a generacion autoregresiva. Su relevancia radica en servir como punto de partida para ajustes finos o cuantizaciones de ModernBERT-large, aunque el fork no documenta cambios especificos respecto al modelo original ni resultados propios.

La model card es minima: unicamente identifica el modelo base, la revision de origen y la licencia. No se proporcionan datos de entrenamiento adicional, idiomas soportados ni pipeline asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) |
| Parametros totales | 395.881.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada aqui) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de answerdotai/ModernBERT-large, basada en un transformer de tipo encoder con atencion alterna entre capas locales y globales, codificacion posicional rotatoria (RoPE) y soporte de contexto largo. Al ser un fork, no se documentan modificaciones arquitectonicas respecto al modelo base; la model card solo indica la revision de origen (`45bb4654a4d5aaff24dd11d4781fa46d39bf8c13`).

No se dispone de informacion sobre el proceso de entrenamiento, el numero de tokens vistos, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se documenta ningun ajuste fino adicional aplicado por el autor del fork.

## Capacidades
- Procesamiento de lenguaje natural basado en encoder: clasificacion de secuencias, etiquetado de tokens, extraccion de informacion y similitud semantica.
- Aplicaciones tipicas de ModernBERT: busqueda semantica y reranking mediante representaciones densas.
- Integracion con la libreria `transformers` de Hugging Face y exportacion a ONNX para inferencia optimizada.
- No es un modelo generativo: no soporta generacion de texto autoregresiva, tool calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso
- Clasificacion de documentos: usar el encoder para asignar categorias a textos largos gracias a la arquitectura de contexto extendido de ModernBERT.
- Reranking en motores de busqueda: puntuar pares consulta-documento para reordenar resultados de un sistema de recuperacion.
- Extraccion de entidades y etiquetado de tokens: ajustar el modelo para NER o extraccion de campos en documentos estructurados.
- Analisis de sentimiento a escala: desplegar en ONNX para procesar grandes volumenes de resenas o comentarios con baja latencia.
- Deteccion de similitud semantica: generar embeddings para deduplicacion de contenido o agrupacion de documentos.
- Moderacion de contenido: clasificar textos potencialmente problematicos en pipelines de contenido generado por usuarios.
- Base para ajuste fino en dominio: partir de este fork como checkpoint inicial en tareas especificas de industria con datasets propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias ni referencias a evaluaciones del modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB para los pesos (395,9 M de parametros).
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en CPU.
- Opciones de despliegue: `transformers`, ONNX Runtime (el repo incluye pesos ONNX), y frameworks de inferencia estandar para encoders.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mossy-ModernBERT-large | 395,9 M | no disponible | Apache 2.0 | Hugging Face (fork) |
| answerdotai/ModernBERT-large | 395,9 M | contexto largo (documentado en el modelo base) | Apache 2.0 | Hugging Face |
| RoBERTa-large | 355 M | 512 tokens | MIT | Hugging Face |
| DeBERTa-v3-large | 435 M | 512 tokens | MIT | Hugging Face |

El fork es funcionalmente equivalente a ModernBERT-large salvo por posibles diferencias no documentadas en los pesos o la configuracion.

## Limitaciones y advertencias
- La model card no documenta cambios respecto al modelo base; no hay garantia de que el fork incluya ajustes o mejoras.
- Al ser un modelo encoder, no puede usarse para generacion de texto ni tareas conversacionales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas o sesgadas segun los datos de entrenamiento heredados.
- No se especifican idiomas soportados; asumir solo ingles sin verificacion previa.
- Sin benchmarks ni evaluaciones publicadas por el autor del fork.
- Descargas y likes en cero en el momento de la consulta: no hay evidencia de uso o validacion por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base y de los datos de entrenamiento subyacentes.

## Enlaces
- Hugging Face: https://huggingface.co/ellen-donnelly/mossy-ModernBERT-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
