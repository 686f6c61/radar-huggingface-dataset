# much1na/ettin-h768-12L-pruned

## Resumen
El modelo much1na/ettin-h768-12L-pruned es un modelo de la familia Ettin de tipo encoder (ModernBERT) con 768 dimensiones de hidden y 12 capas, afinado para la tarea de fill-mask y publicado por el usuario much1na en el Hub de Hugging Face. Segun los metadatos del Hub, cuenta con 99.504.832 parametros totales y el repositorio ocupa 0,4 GB en formato safetensors. El nombre indica que se trata de una version podada (pruned) del modelo base, aunque la model card no documenta el procedimiento de poda ni los resultados obtenidos.

La model card esta generada automaticamente con la plantilla estandar de transformers y no contiene informacion tecnica especifica: todos los campos aparecen como "[More Information Needed]". Aunque la arquitectura declarada es ModernBERT y el pipeline es fill-mask, no se especifican datos de entrenamiento, idiomas, licencia ni benchmarks, por lo que la evaluacion practical del modelo queda limitada a lo que pueden inferir los desarrolladores a partir de los metadatos del Hub y de la documentacion publica de ModernBERT.

Es relevante por dos motivos: primero, los modelos encoder estilo ModernBERT ofrecen una alternativa eficiente y de contexto largo para tareas de comprension y enmascaramiento frente a los decodificadores; segundo, al tratarse de un modelo podado de 12 capas y 0,4 GB, puede ejecutarse en hardware modesto, aunque la falta de documentacion exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, fill-mask) |
| Parametros totales | 99.504.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Pipeline | fill-mask |
| Autor | much1na |
| Fecha de creacion | 2026-12-24 |
| Fecha de actualizacion | 2026-12-24 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
La arquitectura es ModernBERT, un transformer encoder con atencion bidireccional disenado para longitud de contexto extendida (hasta 8192 tokens en las versiones publicadas de la familia) y mejoras como Rotary Positional Embeddings (RoPE), atencion alternada local/global y preprocesado estandarizado. El tag arxiv:1910.09700 corresponde al paper de Machine Learning Impact calculator (Lacoste et al., 2019), no a un paper propio del modelo, y aparece unicamente como referencia de calculo de emisiones.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF/DPO (en un encoder de fill-mask no es habitual) ni sobre el procedimiento de poda. El sufijo "pruned" sugiere una reduccion de capas o dimensiones respecto a un checkpoint base mayor, pero no se documenta que checkpoint fue la fuente, que criterio de poda se aplico ni si hubo recuperacion de rendimiento posterior. No se dispone de detalles sobre decodificacion especulativa ni otras innovaciones de inferencia.

## Capacidades
- Enmascaramiento y prediccion de tokens (fill-mask): tarea principal declarada en el pipeline del Hub.
- Representaciones de texto bidireccionales: util para clasificacion, extraccion de caracteristicas y recuperacion de similitud semantica.
- Contexto largo: la arquitectura ModernBERT soporta ventanas extendidas, aunque el valor concreto del modelo no esta documentado.
- Multilingue: no confirmado, ya que la model card no declara idiomas.
- Tool calling / function calling: no disponible (no es una capacidad tipica de un encoder fill-mask).
- Agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Correccion ortografica y autocompletado: el modelo puede predecir el token enmascarado en una frase, por lo que sirve como base para detectar errores de escritura o sugerir palabras en editores y formularios.
- Clasificacion de texto por afinamiento: al ser un encoder de ~100M de parametros, se puede ajustar con un cabezal de clasificacion para analisis de sentimiento, spam o moderacion sin requerir grandes recursos.
- Recuperacion semantica y busqueda: sus embeddings bidireccionales permiten calcular similitud entre consultas y documentos, util como retriever en pipelines RAG.
- Extraccion de entidades nombradas: afinandolo con datos etiquetados se puede usar para NER en documentos estructurados o textos administrativos.
- Reranking en sistemas de busqueda: como encoder de 12 capas y 0,4 GB, puede puntuar pares consulta-documento en tiempo real en entornos con GPU modesta.
- Filtrado y deduplicacion de corpus: las representaciones del encoder permiten agrupar y deduplicar grandes colecciones de documentos con latencia baja.
- Prototipado en portatil o CPU: el tamano reducido (99,5M de parametros, 0,4 GB) permite experimentar en hardware consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: ~0,4 GB de pesos mÃ¡s activaciones y overhead, aproximadamente 1-1,5 GB en practica.
- VRAM estimada en fp16/bf16: ~0,2 GB de pesos, menos de 1 GB en total con overhead.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM es suficiente; RTX 3050, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en consumer GPU y en CPU: si, incluso en CPU con buen throughput para un encoder de 12 capas.
- Opciones de despliegue: transformers, vLLM (si se usa como encoder/embeddings), llama.cpp requieren conversion a GGUF (no incluida en el repo), Ollama no aplica directamente, TGI no es la ruta principal para fill-mask.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| much1na/ettin-h768-12L-pruned | 99,5M | no disponible | fill-mask | no disponible | Hugging Face |
| ModernBERT-base (publico) | 149M | 8192 tokens | encoder general | Apache 2.0 (segun documentacion publica) | Hugging Face |
| DeBERTa-v3-base | 184M | 512 tokens | encoder general | MIT (segun documentacion publica) | Hugging Face |

La comparativa se limita a arquitecturas encoder de tamano similar; los datos de rendimiento del modelo pruned no estan publicados, por lo que no se puede establecer una comparacion cuantitativa. Las cifras de los modelos de referencia corresponden a su documentacion publica y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al no haber informacion sobre datos de entrenamiento no se pueden evaluar sesgos.
- Riesgo de alucinacion: bajo en sentido estricto porque es un fill-mask, pero las predicciones de tokens pueden ser incorrectas o reflejar patrones de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no documentadas; no se puede confirmar la ventana de contexto real tras la poda ni los idiomas soportados.
- Restricciones de licencia: licencia no disponible; antes de cualquier uso comercial es imprescindible aclarar los terminos con el autor o consultar el repositorio base.
- Caveats para produccion: modelo sin descargas ni likes, con model card automatica y sin documentacion tecnica; no debe desplegarse en produccion sin una evaluacion propia en el dominio objetivo.
- Al tratarse de un modelo podado sin documentacion del procedimiento, es posible que haya degradacion de rendimiento frente al checkpoint original; se recomienda validar en tareas concretas antes de adoptarlo.
- Los metadatos indican 99.504.832 parametros, cifra coherente con un encoder de 12 capas y hidden 768, pero no se publican arquitectura exacta ni hiperparametros.

## Enlaces
- Hugging Face: https://huggingface.co/much1na/ettin-h768-12L-pruned
- Paper de referencia citado en la model card (Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Documentacion de ModernBERT (familia base, no del modelo pruned): no disponible en la informacion proporcionada
- Repositorio o demo adicionales: no disponibles en la informacion proporcionada
