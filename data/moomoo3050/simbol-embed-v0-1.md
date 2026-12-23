# moomoo3050/simbol-embed-v0.1

## Resumen

Simbol-embed-v0.1 es un modelo de embeddings de texto para búsqueda semántica en 21 idiomas, desarrollado por el usuario moomoo3050 y publicado en Hugging Face. Se trata de un fine-tuning de intfloat/multilingual-e5-small sobre datos de preguntas frecuentes (dataset IrvinTopi/WebFAQHardNegatives) y posteriormente comprimido para poder ejecutarse dentro de una página web, con un tamaño de descarga de aproximadamente 26-31 MB en formato cuantizado.

El modelo mapea texto a vectores de 384 dimensiones y está pensado para tareas de similitud de frases (pipeline sentence-similarity) y extracción de características. Su relevancia radica en que ofrece búsqueda semántica multilingüe con un coste de despliegue muy bajo, apto para inferencia en navegador mediante Transformers.js y WebGPU o WASM, así como en entornos Python sin PyTorch usando ONNX Runtime.

Es una versión alfa (0.1), por lo que el autor advierte de que los vectores pueden cambiar en futuras versiones 0.x. El modelo base es intfloat/multilingual-e5-small, con 69.640.704 parámetros de pesos completos según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia E5-small, encoder transformer) |
| Parametros totales | 69.640.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | q4 (ONNX cuantizado), float16 (safetensors) |
| Idiomas soportados | ar, bn, de, en, es, fa, fi, fr, hi, id, it, ja, ko, pt, ru, sw, te, th, tr, vi, zh (21 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (float16, 139 MB), ONNX (q4, ~26-31 MB) |
| Dimension de embedding | 384 |
| Libreria | sentence-transformers, transformers.js, ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del encoder BERT multilingual-e5-small (69,6 millones de parámetros), entrenado sobre el dataset IrvinTopi/WebFAQHardNegatives, orientado a pares de preguntas y respuestas con negativos difíciles. El autor indica que el modelo se ha comprimido a 31 MB para ejecutarse en una página web, con una versión ONNX cuantizada en q4 y una versión safetensors en float16 (139 MB) que es la que carga sentence-transformers.

Como en la familia E5, el uso requiere prefijos explícitos: `query: ` para consultas y `passage: ` para documentos. El pooling es de media (mean pooling) con normalización L2. Para documentos largos, el autor propone partir el texto en segmentos de hasta ~490 tokens, codificarlos por separado y promediar los vectores ponderados por longitud, de modo que cada documento acabe con un único vector de 384 dimensiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones para similitud semántica y búsqueda.
- Recuperación multilingüe en 21 idiomas, incluyendo cruces entre idiomas (por ejemplo, consulta en coreano contra documentos en inglés y japonés).
- Soporte de prefijos `query:` y `passage:` para distinguir consultas de documentos.
- Ejecución en navegador mediante Transformers.js con WebGPU o WASM.
- Ejecución en Python sin PyTorch usando ONNX Runtime y tokenizers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Procesamiento de documentos largos mediante troceado y promediado ponderado de vectores (implementado en los ejemplos del autor).
- No dispone de tool calling, agentes, visión ni modo de razonamiento: es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones web: el modelo puede ejecutarse íntegramente en el navegador con Transformers.js (26 MB cuantizado), permitiendo búsqueda en FAQ o documentación sin enviar datos a un servidor.
- Atención al cliente multilingüe: dado su soporte de 21 idiomas, permite que una consulta en coreano recupere la respuesta correcta en inglés o japonés, como muestra el ejemplo de la model card.
- Sistemas de FAQ y bases de conocimiento: el fine-tuning sobre WebFAQHardNegatives lo hace adecuado para emparejar preguntas de usuarios con respuestas predefinidas en portales de soporte.
- Deduplicación y agrupación de textos: los vectores de 384 dimensiones permiten detectar documentos duplicados o similares en corpus multilingües.
- RAG ligero en entornos con recursos limitados: al ocupar 26-31 MB en ONNX q4, puede integrarse en pipelines de recuperación en dispositivos de borde o contenedores pequeños.
- Clasificación y filtrado por similitud: útil para enrutar tickets o comentarios hacia categorías predefinidas comparando contra vectores de referencia.
- Procesamiento de documentos largos: con la estrategia de troceado y promediado ponderado descrita por el autor, puede indexar artículos o manuales que superen los 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; el modelo completo en float16 ocupa 139 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En navegador, WebGPU acelera la inferencia y WASM permite ejecución en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos móviles con WebGPU.
- Opciones de despliegue: sentence-transformers, Transformers.js, ONNX Runtime, text-embeddings-inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simbol-embed-v0.1 | 69,6 M | 512 tokens | 384 | MIT | Hugging Face (safetensors, ONNX) |
| intfloat/multilingual-e5-small (base) | 118 M aprox. (no confirmado en la ficha) | 512 tokens | 384 | MIT | Hugging Face |
| Otros modelos de embeddings multilingües pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base intfloat/multilingual-e5-small es la referencia directa; simbol-embed-v0.1 añade fine-tuning sobre FAQ y compresión a ONNX q4 para ejecución en navegador. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Versión alfa (0.1): el autor advierte de que los vectores pueden cambiar en versiones 0.x posteriores, lo que rompería índices ya construidos.
- Los textos no relacionados obtienen puntuaciones altas (el ejemplo del autor muestra 0.789 para un texto no relacionado), por lo que las puntuaciones deben usarse para ranking, no como umbral absoluto de relevancia.
- Contexto limitado a 512 tokens; los textos más largos requieren troceado y promediado manual, con posible pérdida de información.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí puede producir recuperaciones erróneas en dominios muy alejados de los datos de FAQ.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se indican restricciones adicionales.
- La lista de idiomas de la model card aparece truncada en la información disponible; los 21 idiomas figuran en los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/moomoo3050/simbol-embed-v0.1
- Demo en navegador: https://huggingface.co/spaces/moomoo3050/simbol-embed-demo
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset: IrvinTopi/WebFAQHardNegatives (referenciado en los metadatos)
- Paper referenciado en tags: arxiv:2402.05672
