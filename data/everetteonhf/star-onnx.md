# everetteonhf/star-onnx

## Resumen

`everetteonhf/star-onnx` es una exportación a ONNX del modelo STAR (Style Transformer for Authorship Representations), desarrollado originalmente por el grupo AIDA de la Universidad Politécnica de Madrid (AIDA-UPM). STAR es un transformer basado en RoBERTa-large entrenado con aprendizaje contrastivo supervisado para generar representaciones de estilo de escritura, es decir, embeddings que capturan características estilísticas del texto (no solo semánticas) útiles para tareas de atribución de autoría.

El modelo original está orientado a la extracción de características (`feature-extraction`) y se distribuye en dos variantes ONNX: una en FP32 (1,42 GiB) y otra cuantizada a INT8 (358 MiB), lo que facilita su despliegue en entornos sin GPU o con recursos limitados mediante el runtime de ONNX. Su relevancia actual radica en que permite ejecutar análisis estilístico de texto (atribución de autoría, detección de autoría en redes sociales, perfilado estilístico) en producción de forma ligera y portable.

El repositorio tiene un uso muy reducido (24 descargas, 0 likes) y no incluye información sobre licencia ni idiomas soportados en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa-large (encoder) |
| Parámetros totales | no disponible (modelo base RoBERTa-large, aproximadamente 355 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-large admite hasta 512 tokens) |
| Tipos de cuantización | FP32 y INT8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, `onnx/model_q8.onnx` INT8) |

## Arquitectura y entrenamiento

El modelo base STAR se construye sobre RoBERTa-large, un transformer encoder con atención bidireccional. Según el paper asociado (arXiv:2310.11081, "Understanding writing style in social media with a supervised contrastively pre-trained transformer"), el entrenamiento emplea aprendizaje contrastivo supervisado para que los embeddings resultantes separen textos según su estilo de escritura en lugar de su contenido semántico. El objetivo es que textos del mismo autor queden próximos en el espacio de representaciones y textos de autores distintos queden alejados.

La exportación a ONNX no introduce cambios arquitectónicos: se limita a convertir los pesos del modelo original a formato ONNX y a generar una versión cuantizada a INT8. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo de extracción de características no es habitual).

## Capacidades

- Extracción de embeddings de estilo de escritura a partir de texto.
- Representaciones útiles para atribución de autoría y análisis estilístico.
- Generación de vectores comparables mediante similitud coseno o distancia euclídea.
- Ejecución en runtime ONNX (portable, sin dependencia obligatoria de PyTorch).
- Versión cuantizada INT8 para despliegue con menor huella de memoria.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Atribución de autoría en redes sociales: el modelo genera embeddings estilísticos que permiten clasificar textos según su autor probable mediante un clasificador entrenado sobre esas representaciones, aprovechando que STAR fue entrenado específicamente para separar estilos de escritura.
- Detección de cuentas coordinadas o suplantación: comparando embeddings de estilo entre publicaciones se pueden agrupar textos con patrones estilísticos sospechosamente similares, útil en análisis de desinformación.
- Perfilado estilístico de usuarios: los embeddings sirven como características de entrada para modelos downstream que infieren rasgos de estilo (formalidad, registro, longitud de frase) sin necesidad de ingeniería de características manual.
- Clasificación de documentos por estilo: en entornos editoriales o forenses, el modelo permite agrupar documentos por estilo de redacción para tareas de verificación o agrupación.
- Despliegue en entornos sin GPU: la versión ONNX INT8 (358 MiB) permite ejecutar la extracción de características en CPU con el runtime de ONNX, adecuada para servicios con recursos limitados o edge computing.
- Investigación en estilometría: como extractor de características reproducible (el repo GitHub del paper incluye código de replicación), sirve de base para experimentos académicos sobre estilo de escritura.
- Pipeline de moderación o análisis de contenido: los embeddings estilísticos pueden combinarse con clasificadores para detectar textos generados o patrones anómalos de redacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en FP32 y menos de 1 GB en INT8 (el archivo INT8 ocupa 358 MiB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; para INT8 basta con CPU o GPU de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), posible conversión a otros runtimes compatibles con ONNX; el modelo original también puede ejecutarse con PyTorch/Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| everetteonhf/star-onnx | ~355 M (RoBERTa-large) | no disponible (hasta 512 en RoBERTa) | Extracción de estilo | no disponible | Hugging Face (ONNX) |
| AIDA-UPM/star | ~355 M (RoBERTa-large) | no disponible (hasta 512 en RoBERTa) | Extracción de estilo | no disponible | Hugging Face (PyTorch) |
| roberta-large | ~355 M | 512 | Extracción de características generales | MIT (según modelo original) | Hugging Face |
| sentence-transformers (p. ej. all-mpnet-base-v2) | ~110 M | 384 | Embeddings semánticos | Apache 2.0 | Hugging Face |

La diferencia clave frente a roberta-large y a modelos de sentence-transformers es que STAR está especializado en estilo de escritura (entrenado con contraste supervisado), no en semántica general.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos de redes sociales, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica directamente (no es generativo), pero los embeddings pueden no representar bien estilos fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el modelo base RoBERTa-large está orientado principalmente a inglés.
- Restricciones de licencia: la licencia no está disponible en los metadatos, por lo que no se puede garantizar su uso comercial sin consultar al autor original.
- Caveats para producción: el repositorio tiene muy poco uso (24 descargas) y no hay validación comunitaria; conviene verificar la equivalencia numérica entre la versión ONNX y el modelo PyTorch original antes de desplegar.
- El modelo no es generativo ni soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/everetteonhf/star-onnx
- Modelo base: https://huggingface.co/AIDA-UPM/star
- Paper: https://arxiv.org/abs/2310.11081
- Repositorio GitHub de replicación: https://github.com/jahuerta92/star
