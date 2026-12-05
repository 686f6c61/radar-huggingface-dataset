# iamtatsuki05/Llama-JP-1B-PT-stage2

## Resumen

Llama-JP-1B-PT-stage2 es un modelo de lenguaje decoder-only de 1.407.538.944 parámetros (aproximadamente 1,4 mil millones) desarrollado por iamtatsuki05 dentro del proyecto MIREI. Continúa el preentrenamiento del checkpoint stage1 sobre el corpus japonés fujiki/wiki40b_ja, acumulando unos 2.200 millones de tokens vistos con una ventana de contexto de 8.192 tokens. Su propósito es servir como backbone generativo en japonés para tareas posteriores de ajuste fino y evaluación de arquitecturas.

El modelo forma parte de una serie que compara recetas de entrenamiento idénticas sobre arquitecturas distintas: un ModernBERT (encoder) y este Llama (decoder). Esta comparación se documenta en los artículos citados por el autor sobre embeddings de frase basados en decoder frente a encoder, lo que convierte al checkpoint en una pieza de investigación más que en un asistente listo para producción.

Es relevante por tres motivos: su licencia MIT sin restricciones de uso comercial, su tokenizador SentencePiece con vocabulario de 102.400 entradas optimizado para japonés, y su tamaño contenido que permite ejecutarlo en hardware de consumo. No obstante, al ser un modelo de preentrenamiento puro (PT), no ha pasado por instrucción, RLHF ni alineación, por lo que su comportamiento es el de un modelo de continuación de texto, no el de un chatbot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only transformer) |
| Parametros totales | 1.407.538.944 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de transformers (bfloat16 en el ejemplo oficial) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Tamano del repositorio | 2,8 GB |
| Modelo base | iamtatsuki05/Llama-JP-1B-PT-stage1 |
| Dataset de entrenamiento | fujiki/wiki40b_ja |
| Tokens observados | aproximadamente 2.200 millones |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo Llama con dimensión de embedding de 1.792, codificación posicional rotatoria (RoPE) y atención con soporte para FlashAttention 2 (`flash_attention_2` en la implementación de referencia). El tokenizador es SentencePiece con un vocabulario de 102.400 tokens, dimensionado para cubrir de forma eficiente el japonés y reducir la fragmentación de caracteres frente a tokenizadores multilingües genéricos.

El entrenamiento consiste en una segunda etapa de preentrenamiento sobre fujiki/wiki40b_ja, partiendo del checkpoint stage1, con aproximadamente 2.200 millones de tokens procesados y ventanas de 8.192 tokens. No se documenta en la model card el uso de RLHF, DPO, SFT ni ninguna fase de alineación; tampoco se detalla la composición exacta del dataset más allá de la fuente wiki40b en japonés. La innovación metodológica del proyecto MIREI no está en el modelo en sí, sino en la comparación controlada entre arquitecturas encoder (ModernBERT) y decoder (Llama) bajo una receta de entrenamiento idéntica, tal como reflejan las publicaciones citadas.

## Capacidades

- Generación de texto en japonés por continuación de prompt (modelo de preentrenamiento, sin formato de instrucciones).
- Modelado de lenguaje causal con contexto de hasta 8.192 tokens.
- Capacidad de servir como base para ajuste fino supervisado y para tareas posteriores de NLP en japonés.
- Soporte de inferencia eficiente con FlashAttention 2 y bfloat16.
- No dispone de tool calling, function calling ni soporte de agentes: no se menciona en la model card.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas al japonés según la propia ficha del autor.
- Uso previsto como backbone para investigación en embeddings de frase y comparación de arquitecturas.

## Casos de uso

- Investigación en embeddings de frase: el checkpoint sirve como decoder de referencia para replicar los experimentos de los artículos citados, comparando su rendimiento con el ModernBERT de la misma serie bajo condiciones idénticas de entrenamiento.
- Ajuste fino para clasificación o generación de texto japonés: al ser un modelo PT de 1,4 mil millones de parámetros, se puede especializar con SFT sobre dominios concretos (noticias, soporte técnico, documentación) partiendo de una base ya entrenada en japonés.
- Continuación de texto y autocompletado en aplicaciones editoriales japonesas: con 8.192 tokens de contexto puede mantener coherencia en documentos largos, aunque requiere validación humana por tratarse de un modelo sin alinear.
- Generación de datos sintéticos en japonés: útil para aumentar corpus de entrenamiento en pipelines de destilación o aumento de datos, con filtrado posterior de calidad.
- Prototipado de bajo coste en hardware de consumo: su tamaño permite experimentar con generación en japonés en una única GPU consumer, lo que facilita la docencia y la experimentación académica.
- Evaluación comparativa de arquitecturas: sirve como baseline decoder en estudios que midan el impacto de la arquitectura (encoder frente a decoder) en tareas downstream en japonés.
- Base para modelos de diálogo tras SFT: aunque no está instruido, puede convertirse en un asistente conversacional japonés tras un ajuste supervisado con datos de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,8 GB para los pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con contexto moderado; A100 o H100 para entrenamiento y evaluación a contexto completo de 8.192 tokens.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: transformers con accelerate y FlashAttention 2 (configuración oficial), text-generation-inference (el repo está etiquetado como endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-JP-1B-PT-stage2 | 1,41 mil millones | 8.192 | japonés | MIT | Modelo PT sin alinear; comparación controlada con ModernBERT-JP |
| iamtatsuki05/ModernBERT-JP-1B-PT-stage2 | no disponible en la información | 8.192 | japonés | MIT (misma serie) | Arquitectura encoder; misma receta y dataset, orientado a embeddings |
| iamtatsuki05/Llama-JP-1B-PT-stage1 | no disponible en la información | no disponible | japonés | MIT (misma serie) | Checkpoint previo del que parte este modelo |
| Modelos Llama pequeños de Meta (por ejemplo, Llama 3.2 1B) | aproximadamente 1,2 mil millones | 128.000 | multilingüe | licencia comunitaria Llama | Multilingüe e instruido; no comparable en japonés especializado ni en licencia MIT |

La comparación con alternativas externas de la misma categoría (modelos japoneses de 1-2 mil millones de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de preentrenamiento puro: no ha recibido instrucción ni alineación, por lo que no responde a instrucciones de forma fiable y puede generar contenido incoherente o inapropiado.
- Riesgo de alucinación elevado: al no haber pasado por RLHF ni verificación factual, las continuaciones pueden contener afirmaciones falsas con apariencia plausible.
- Sesgos: el corpus wiki40b_ja hereda los sesgos de la Wikipedia japonesa; no se documenta ningún proceso de mitigación.
- Limitación idiomática: solo se declara soporte de japonés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto limitado a 8.192 tokens, inferior al de modelos contemporáneos con ventanas de 32.000 o 128.000 tokens.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en aplicaciones reguladas.
- Corpus de entrenamiento pequeño (aproximadamente 2.200 millones de tokens) en comparación con modelos de escala similar entrenados con billones de tokens, lo que limita su conocimiento factual.
- No se documentan evaluaciones de seguridad, red teaming ni filtros de contenido.
- Para producción se recomienda ajuste fino supervisado, evaluación específica del dominio y filtros de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage1
- Modelo hermano ModernBERT-JP-1B-PT-stage2: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage2
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset fujiki/wiki40b_ja: https://huggingface.co/datasets/fujiki/wiki40b_ja
- Paper arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
