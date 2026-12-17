# 3p3r/aegis-firewall-nsfw-text-light

## Resumen

Aegis Firewall NSFW Text Light es un clasificador de texto en inglés desarrollado por el usuario 3p3r, afinado a partir del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`. Su propósito es servir como filtro de contenido sensible (NSFW) en pipelines de texto, etiquetando fragmentos según su adecuación para entornos laborales o públicos. El modelo se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de consumo.

La relevancia de este modelo radica en su enfoque de despliegue en el borde: incluye etiquetas y configuración para Hailo-10H, un acelerador de IA de bajo consumo, lo que sugiere que está pensado para filtrar contenido en dispositivos locales sin depender de servicios en la nube. El acceso está restringido (gated) y la licencia es CC BY-NC-SA 4.0, lo que limita su uso comercial. No se han publicado resultados de benchmarks ni métricas de rendimiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de sentence-transformers/all-MiniLM-L6-v2) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification |
| Tamaño del repositorio | 0,1 GB |
| Hardware objetivo | Hailo-10H (etiquetas hailo, hailo-10h) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un transformer compacto de la familia MiniLM diseñado originalmente para generar embeddings de frases. Sobre esa base se ha realizado un ajuste fino para la tarea de clasificación de texto, orientado a detectar contenido NSFW. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Los datasets referenciados en las etiquetas del repositorio son `google/civil_comments`, `toxigen/toxigen-data`, `christophsonntag/OLID` y `cardiffnlp/x_sensitive`, todos ellos corpus orientados a toxicidad, discurso de odio y contenido sensible. La inclusión de etiquetas `hailo` y `hailo-10h` indica que el modelo está preparado para compilarse y ejecutarse en el acelerador Hailo-10H, lo que implica un enfoque de despliegue en el borde con requisitos de cómputo reducidos.

## Capacidades

- Clasificación de texto en inglés para detectar contenido NSFW o sensible.
- Filtrado de contenido en pipelines de texto, con salida de etiquetas de clasificación.
- Integración con el acelerador Hailo-10H para inferencia local de bajo consumo.
- Diseño ligero (0,1 GB) apto para entornos con recursos limitados.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.
- No se ha documentado modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Moderación de comentarios en foros y plataformas: el modelo puede clasificar comentarios de usuario en tiempo real para filtrar contenido NSFW antes de su publicación, aprovechando su tamaño reducido para ejecutarse en servidores modestos o en el borde.
- Filtrado de contenido en dispositivos locales con Hailo-10H: al estar preparado para este acelerador, permite moderar texto en dispositivos de bajo consumo sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad.
- Preprocesado de datasets para entrenamiento: puede usarse para limpiar corpus de texto eliminando fragmentos NSFW antes de alimentar modelos generativos, reduciendo el riesgo de que los datos de entrenamiento contengan contenido inapropiado.
- Protección de chatbots y asistentes: integrado como capa previa o posterior a un LLM, filtra entradas y salidas del usuario para evitar que el asistente genere o reciba contenido sensible.
- Cumplimiento normativo en entornos educativos o corporativos: sirve para auditar y marcar comunicaciones internas que puedan violar políticas de uso aceptable, con la ventaja de su licencia no comercial para entornos sin ánimo de lucro.
- Investigación en detección de toxicidad: al estar entrenado sobre datasets como `toxigen` y `OLID`, puede utilizarse como línea base o componente en estudios comparativos de clasificadores de toxicidad en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en cualquier GPU de consumo, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible; el modelo está etiquetado para Hailo-10H, un acelerador de bajo consumo, lo que indica que no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, por su tamaño reducido (0,1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: no disponible; las etiquetas `hailo` y `hailo-10h` sugieren despliegue en el acelerador Hailo-10H. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis Firewall NSFW Text Light | no disponible (base MiniLM-L6-v2) | no disponible | Clasificación NSFW en inglés | CC BY-NC-SA 4.0 | Gated en Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens (aprox.) | Embeddings de frases | Apache 2.0 | Público |
| cardiffnlp/twitter-roberta-base-offensive | ~125 M | 512 tokens (aprox.) | Clasificación de toxicidad | no disponible | Público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre datasets de toxicidad en inglés, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica directamente a un clasificador, pero puede producir falsos positivos o falsos negativos en la detección de contenido NSFW.
- Limitaciones de contexto o idioma: solo soporta inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: CC BY-NC-SA 4.0 impide el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Etiqueta `not-for-all-audiences`: el propio repositorio advierte de que el contenido o los datos asociados pueden no ser aptos para todas las audiencias.
- No se han publicado benchmarks ni métricas de evaluación, lo que dificulta validar su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-nsfw-text-light
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset toxigen/toxigen-data: https://huggingface.co/datasets/toxigen/toxigen-data
- Dataset christophsonntag/OLID: https://huggingface.co/datasets/christophsonntag/OLID
- Dataset cardiffnlp/x_sensitive: https://huggingface.co/datasets/cardiffnlp/x_sensitive
