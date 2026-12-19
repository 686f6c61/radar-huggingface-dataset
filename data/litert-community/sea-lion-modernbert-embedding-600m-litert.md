# litert-community/SEA-LION-ModernBERT-Embedding-600M-LiteRT

## Resumen

SEA-LION-ModernBERT-Embedding-600M-LiteRT es la conversion a formato LiteRT (`.tflite`) del modelo de embeddings `aisingapore/SEA-LION-ModernBERT-Embedding-600M`, desarrollado originalmente por AI Singapore. El modelo base emplea la arquitectura ModernBERT y genera representaciones vectoriales de 1024 dimensiones optimizadas para idiomas del sudeste asiatico, ademas de ingles y chino. Esta version LiteRT, publicada por la comunidad `litert-community`, esta disenada para inferencia en dispositivo (on-device) y entornos edge.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y portable para tareas de recuperacion semantica y busqueda vectorial en escenarios con recursos limitados, sin depender de infraestructura en la nube. El modelo conserva la funcionalidad de extraccion de caracteristicas del original, con el pooling de atencion integrado en el grafo computacional, lo que simplifica su despliegue en aplicaciones moviles o embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 611,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (firmas estaticas de 64, 128, 256 y 512) |
| Tipos de cuantizacion | FP16 weight-only (`float_casting`) e INT8 dynamic-range (channelwise) |
| Idiomas soportados | en, id, km, lo, ms, my, ta, th, tl, vi, zh |
| Licencia | MIT |
| Formato de pesos | LiteRT (`.tflite`) |
| Dimension de salida | 1024 |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 611,6 millones de parametros disenado para generar embeddings de texto. La conversion a LiteRT se realizo con `litert-torch` y la cuantizacion con `ai-edge-quantizer`. El grafo exportado incluye el pooling de media con mascara de atencion (attention-masked mean pooling) exacto, coincidiendo con la configuracion `1_Pooling/config.json` del modelo original. Cada archivo `.tflite` contiene cuatro firmas estaticas de batch 1 (`embed_64`, `embed_128`, `embed_256`, `embed_512`) que aceptan `input_ids` y `attention_mask` de tipo `int32`.

No se ha anadido entrenamiento adicional ni datos de usuario durante la conversion. La cuantizacion INT8 dynamic-range (channelwise) reduce el tamano a 613,76 MB con una similitud coseno media de 0,999139 y minima de 0,998749 frente al modelo PyTorch en FP32. La version FP16 weight-only ocupa 1171,94 MB y mantiene una similitud coseno de 1,0 en ambos casos. No se dispone de informacion detallada sobre el dataset de entrenamiento original, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones para tareas de recuperacion semantica y similitud.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Soporte multilingue para once idiomas: ingles, indonesio, jemer, lao, malayo, birmano, tamil, tailandes, tagalo, vietnamita y chino.
- Pooling de atencion integrado en el grafo, lo que elimina la necesidad de implementar logica de pooling en el cliente.
- Firmas estaticas de longitud fija (64, 128, 256 y 512 tokens) para optimizar la inferencia en dispositivo.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el modelo puede indexar y recuperar documentos en varios idiomas del sudeste asiatico directamente en el dispositivo, gracias a su formato LiteRT y a las firmas de longitud fija que reducen la sobrecarga de memoria.
- Sistemas de recomendacion en edge: genera embeddings de productos o contenidos para calcular similitud coseno en tiempo real sin conexion a la nube, aprovechando la cuantizacion INT8 de 613,76 MB.
- Clasificacion de textos multilingues: los vectores de 1024 dimensiones pueden alimentar clasificadores ligeros para moderacion de contenido o enrutamiento de consultas en idiomas como indonesio, malayo o vietnamita.
- Recuperacion aumentada en dispositivos sin conectividad: en escenarios de campo o zonas con red limitada, el modelo permite construir un indice vectorial local para busqueda documental.
- Deduplicacion y agrupamiento de documentos: la similitud coseno entre embeddings permite detectar duplicados o agrupar noticias y registros en bases de datos locales.
- Asistentes de atencion al cliente en kioscos o terminales: el modelo puede emparejar consultas de usuarios con respuestas predefinidas en varios idiomas, con latencia baja al ejecutarse en hardware edge.
- Analisis de resenas y opinion en comercio electronico: extraccion de embeddings para agrupar opiniones por tematica en idiomas del sudeste asiatico sin enviar datos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento proporcionada es la paridad frente al modelo PyTorch en FP32:

| Archivo | Cuantizacion | Tamano (MB) | Similitud coseno media vs PT | Similitud coseno minima vs PT |
|---|---|---|---|---|
| `sea_lion_modernbert_600m_fp16.tflite` | FP16 weight-only | 1171,94 | 1,0 | 1,0 |
| `sea_lion_modernbert_600m_wi8.tflite` | INT8 dynamic-range | 613,76 | 0,999139 | 0,998749 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para la version FP16 y 0,6 GB para la version INT8, segun el tamano de los archivos.
- GPU recomendadas: no se especifican GPU concretas; al tratarse de un formato LiteRT orientado a on-device, el despliegue tipico es en CPU, NPU o GPU integrada de dispositivos moviles y embebidos.
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte para RTX 4090, A100 o H100.
- Opciones de despliegue: el modelo se ejecuta mediante el interprete `ai_edge_litert` (Python) o el runtime LiteRT en Android y otros entornos edge. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEA-LION-ModernBERT-Embedding-600M-LiteRT | 611,6 M | Hasta 512 tokens | LiteRT (`.tflite`) | MIT | Hugging Face |
| aisingapore/SEA-LION-ModernBERT-Embedding-600M | 611,6 M | No disponible en la informacion | PyTorch (safetensors) | MIT | Hugging Face |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se proporcionan datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, el riesgo de alucinacion textual no aplica directamente; sin embargo, la calidad de la recuperacion depende de la representacion vectorial.
- Limitaciones de contexto: la longitud maxima es de 512 tokens, con firmas estaticas que obligan a truncar o rellenar las entradas a 64, 128, 256 o 512 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion.
- Caveats para produccion: la cuantizacion INT8 introduce una ligera perdida de similitud coseno (minima de 0,998749 frente a FP32); el modelo esta orientado a extraccion de caracteristicas y no a generacion de texto; no se especifican requisitos de hardware ni latencias, por lo que sera necesario validar el rendimiento en el dispositivo objetivo.
- No se ha anadido entrenamiento adicional durante la conversion, por lo que las limitaciones del modelo base se mantienen.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/SEA-LION-ModernBERT-Embedding-600M-LiteRT
- Modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M
- Perfil del contribuidor: https://huggingface.co/ridloabelian
- Coleccion de cuantizacion edge: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization
