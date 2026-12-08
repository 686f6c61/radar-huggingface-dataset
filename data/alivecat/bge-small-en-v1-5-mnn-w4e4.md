# alivecat/bge-small-en-v1.5-mnn-w4e4

## Resumen

`alivecat/bge-small-en-v1.5-mnn-w4e4` es una conversión cuantizada a 4 bits del modelo de embeddings `BAAI/bge-small-en-v1.5`, empaquetada para el runtime MNN (Mobile Neural Network) de Alibaba. El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un encoder de recuperación densa en inglés que produce embeddings de 384 dimensiones a partir de la representación CLS, normalizados en L2. Esta variante no introduce ningún reentrenamiento: es una conversión de pesos y grafo sin ajuste posterior.

El objetivo de esta ficha es evaluar el artefacto tal y como se publica: un modelo de extracción de características (feature-extraction) pensado para desplegarse en entornos MNN, típicamente dispositivos con recursos limitados o integraciones nativas en aplicaciones móviles y de escritorio. La relevancia práctica es acotada: se trata de un modelo de recuperación en inglés con un límite de contexto de 512 tokens y un repo de tamaño prácticamente nulo (0.0 GB reportados), lo que sugiere que los pesos pueden no estar efectivamente alojados o que el cómputo del tamaño no se ha materializado.

No hay información sobre idiomas más allá del inglés, ni sobre benchmarks, ni sobre parámetros totales en la model card. Todo lo que se detalla a continuación se limita a lo declarado por el autor y a las características conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), conversión a grafo MNN |
| Parametros totales | no disponible (el modelo base bge-small-en-v1.5 ronda los 33M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Pesos de grafo a 4 bits (W4) y embeddings de token a 4 bits (E4); el autor lo denomina W4E4 |
| Idiomas soportados | inglés (el modelo base es inglés; la model card no declara otros idiomas) |
| Licencia | MIT |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `embeddings_int4.bin`), tokenizer en `tokenizer.mtok` |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-small-en-v1.5` es un encoder tipo BERT de tamaño small orientado a recuperación densa: dado un texto, devuelve un vector de 384 dimensiones correspondiente al token CLS, normalizado en L2. La model card indica que para consultas cortas debe anteponerse una vez el prefijo `Represent this sentence for searching relevant passages: `, mientras que los pasajes se codifican sin prefijo. Esta asimetría es la convención habitual de la familia BGE v1.5.

La conversión a MNN se realizó con la versión 3.6.0 del runtime, aplicando cuantización de 4 bits tanto a los pesos del grafo como a la tabla de embeddings de token, y desactivando la fusión de transformadores (Transformer fusion). El checkpoint se convirtió sin entrenamiento adicional. El vocabulario WordPiece coincide con el vocabulario uncased de Google BERT. No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada, ni sobre si hubo RLHF/DPO (poco probable en un encoder de recuperación). No se declaran innovaciones técnicas adicionales más allá de la propia cuantización W4E4 para MNN.

## Capacidades

- Generación de embeddings densos de 384 dimensiones, normalizados en L2, para recuperación de pasajes.
- Codificación de consultas y pasajes con convención asimétrica (prefijo solo en consultas cortas).
- Extracción de características (pipeline `feature-extraction`).
- Uso en inglés exclusivamente, según lo declarado.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No soporta visión ni audio.
- No soporta generación de texto, código ni matemáticas.

## Casos de uso

- Búsqueda semántica en inglés sobre corpus de documentos: se codifican los pasajes una vez y se indexan los vectores de 384 dimensiones; en consulta se aplica el prefijo indicado y se recupera por similitud coseno. Adecuado por su tamaño reducido y su contexto de 512 tokens.
- RAG (retrieval-augmented generation) en aplicaciones móviles o de escritorio: al estar empaquetado para MNN, puede integrarse en apps nativas que ya usan ese runtime sin depender de un servicio externo de embeddings.
- Deduplicación y clustering de textos cortos: los embeddings normalizados permiten agrupar documentos similares por similitud coseno en pipelines de limpieza de datos.
- Clasificación de texto por vecino más cercano: usar los embeddings como features de entrada para clasificadores ligeros en inglés.
- Filtrado de candidatos en motores de búsqueda híbridos: combinar la recuperación densa con BM25 para reordenar resultados en inglés.
- Despliegue en dispositivos con recursos limitados: la cuantización W4E4 reduce el peso del modelo, lo que encaja en entornos MNN de baja memoria, siempre que el runtime soporte esta arquitectura de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un encoder small cuantizado a 4 bits, la huella debería ser muy reducida, pero no se aportan cifras.
- GPU recomendadas: no disponible; el formato MNN está orientado a CPU y aceleradores móviles más que a GPU de servidor.
- ¿Cabe en GPU de consumo? No disponible como dato confirmado; por tamaño del modelo base (small) es plausible, pero no se declara.
- Opciones de despliegue: runtime MNN (versión 3.6.0 o compatible). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alivecat/bge-small-en-v1.5-mnn-w4e4 | no disponible | 512 | MNN W4E4 | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 | no disponible en la información | 512 | safetensors/PyTorch | MIT | Hugging Face |
| Otras variantes cuantizadas de BGE small | no disponible | 512 | GGUF/ONNX, etc. | MIT | no disponible en la información |

La comparación relevante es con el modelo base sin cuantizar: esta variante añade el empaquetado MNN y la cuantización W4E4, a costa de perder compatibilidad con toolchains estándar de PyTorch/Transformers. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Solo inglés: no se declaran otros idiomas, por lo que su uso multilingüe no está soportado.
- Límite de contexto de 512 tokens: los textos más largos deben truncarse o dividirse.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperaciones irrelevantes si se usa fuera de su dominio o idioma.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; el modelo base puede heredar sesgos del corpus de entrenamiento, no detallado aquí.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones (LICENSE, LICENSE-BERT.txt, NOTICE) incluidas en el repo.
- Dependencia del runtime MNN: requiere una versión que soporte esta arquitectura de embeddings; no es directamente cargable en Transformers, vLLM o llama.cpp.
- Repo de 0.0 GB: conviene verificar que los siete ficheros de runtime estén efectivamente presentes antes de integrarlo en producción.
- Conversión sin reentrenamiento: cualquier degradación por cuantización W4E4 no está cuantificada en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/alivecat/bge-small-en-v1.5-mnn-w4e4
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a
- Runtime MNN: https://github.com/alibaba/MNN
