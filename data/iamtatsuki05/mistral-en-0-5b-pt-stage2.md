# iamtatsuki05/Mistral-EN-0.5B-PT-stage2

## Resumen

Mistral-EN-0.5B-PT-stage2 es un modelo de lenguaje de tipo decoder-only con arquitectura Mistral, desarrollado por el usuario iamtatsuki05 dentro del proyecto MIREI. Se trata de la segunda etapa de preentrenamiento (stage2) de un modelo base de aproximadamente 568 millones de parámetros, que continúa el entrenamiento desde el checkpoint Mistral-EN-0.5B-PT-stage1 sobre el corpus google/wiki40b. El modelo ha observado del orden de 1.000 millones de tokens con una ventana de contexto de 8.192 tokens, y está diseñado como backbone generativo para tareas en inglés.

El propósito del modelo es servir como base de experimentación en la línea de investigación del autor sobre arquitecturas encoder/decoder y embeddings de frases, según se desprende de las citas asociadas (NLP2026 y arXiv 2611.41554). No es un modelo afinado para instrucciones ni para diálogo: es un checkpoint de preentrenamiento puro, por lo que su utilidad principal es la continuación de texto y el ajuste fino posterior (SFT, DPO, etc.) por parte de terceros.

Su relevancia radica en tres factores: el tamaño reducido (0,5B), que permite ejecutarlo en hardware de consumo; la licencia MIT, muy permisiva para uso comercial; y su pertenencia a una serie comparativa (existe un gemelo con arquitectura Qwen2.5 bajo la misma receta), lo que lo hace útil para investigación comparativa de arquitecturas. No obstante, al ser un modelo de preentrenamiento de solo 1B de tokens, sus capacidades prácticas son limitadas frente a modelos instruidos del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder-only) |
| Parametros totales | 567.854.592 (≈0,57B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16/float16; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensión de embedding | 1.536 |
| Tokenizer | tokenizer Mistral, vocabulario de 32.000 |
| Codificación posicional | RoPE |
| Modelo base | iamtatsuki05/Mistral-EN-0.5B-PT-stage1 |
| Dataset de entrenamiento | google/wiki40b |
| Tokens observados | ≈1B |
| Tamaño del repo | 1,1 GB |
| Librería | transformers (>=4.51.0) |
| Descargas | 280 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de estilo Mistral, con dimensión de embedding de 1.536, codificación posicional rotatoria (RoPE) y un tokenizer Mistral de 32.000 entradas. El contexto máximo soportado es de 8.192 tokens. El número exacto de capas y cabezas de atención no se detalla en la información disponible, aunque por el recuento de parámetros (568M) y la dimensión de embedding (1.536) se trata de una configuración compacta típica de la familia de 0,5B.

El entrenamiento corresponde a una segunda etapa de preentrenamiento sobre google/wiki40b, con aproximadamente 1.000 millones de tokens procesados y ventanas de 8.192 tokens. No se documenta en la información proporcionada el uso de RLHF, DPO ni ningún proceso de alineación; se trata de un preentrenamiento puro de modelado de lenguaje autorregresivo. Tampoco se especifican detalles sobre composición exacta del dataset, mezcla de datos, hiperparámetros de entrenamiento ni innovaciones técnicas adicionales (atención lineal, decodificación especulativa, etc.). La model card menciona requisitos de `flash-attn>=2.7.3`, lo que sugiere que el entrenamiento o la inferencia recomendada usan FlashAttention 2.

## Capacidades

- Generación de texto autorregresiva en inglés: continuación de prompts, completado de frases y generación libre.
- Modelado de lenguaje base: útil como punto de partida para ajuste fino supervisado y posteriores etapas de alineación.
- Contexto de 8.192 tokens, adecuado para documentos de longitud media.
- Capacidad multilingüe: limitada al inglés según la model card (`language: en`).
- Tool calling / function calling: no documentado; al ser un modelo de preentrenamiento sin instrucciones, no se espera soporte nativo.
- Razonamiento multi-paso y uso como agente: no documentado; improbable sin ajuste fino previo.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible.
- Capacidad de embeddings de frases: el modelo pertenece a una línea de investigación sobre embeddings encoder/decoder, pero esta versión concreta es un backbone generativo, no un modelo de embeddings entrenado para ello.

## Casos de uso

- Investigación comparativa de arquitecturas: al existir un gemelo con arquitectura Qwen2.5 entrenado con la misma receta (google/wiki40b, 8.192 tokens), el modelo permite comparar el comportamiento de Mistral frente a Qwen2.5 en igualdad de condiciones de datos y contexto.
- Punto de partida para ajuste fino supervisado: equipos que quieran construir un asistente especializado en inglés pueden partir de este checkpoint y aplicar SFT sobre un dataset propio, aprovechando la licencia MIT y el bajo coste de cómputo.
- Generación de texto de dominio general en inglés: completado de artículos, resúmenes aproximados o generación de borradores donde no se requiera alta fidelidad factual y se acepte revisión humana.
- Experimentación académica con modelos pequeños: su tamaño (568M) y su contexto de 8.192 tokens lo hacen adecuado para estudiar dinámicas de preentrenamiento, escalado de contexto o técnicas de destilación en entornos con recursos limitados.
- Prototipado rápido en local: con 1,1 GB de pesos, se puede cargar en una GPU de consumo para probar pipelines de generación antes de migrar a modelos mayores.
- Base para estudios de embeddings y representaciones: dada la línea de investigación del autor sobre embeddings de frases con arquitecturas decoder, el checkpoint puede emplearse para extraer representaciones internas y analizar su calidad en tareas de similitud semántica.
- Generación de datos sintéticos de bajo coste: útil para aumentar datasets de entrenamiento en inglés con un modelo pequeño y controlado, siempre con filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16/float16, los 568M de parámetros ocupan aproximadamente 1,1 GB de pesos; con overhead de activaciones y caché KV para 8.192 tokens, se estima un uso de 2-4 GB de VRAM.
- En cuantización de 8 bits, el peso se reduce a ~0,6 GB; en 4 bits, a ~0,3 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es holgadamente ejecutable en GPU de consumo.
- Despliegue: transformers (>=4.51.0) con accelerate y flash-attn 2.7.3 o superior según la model card; también es compatible con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documentan instrucciones para llama.cpp, Ollama o vLLM, aunque al ser un modelo Mistral estándar en safetensors debería ser convertible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja (decenas de milisegundos por token en GPU moderna), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-EN-0.5B-PT-stage2 (este) | 568M | 8.192 | MIT | Preentrenamiento puro, solo inglés, 1B tokens |
| iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2 | ≈0,5B (no confirmado) | 8.192 | MIT (presumible, misma serie) | Gemelo con arquitectura Qwen2.5 y misma receta; ideal para comparación controlada |
| Mistral-EN-0.5B-PT-stage1 | 568M | no disponible | MIT | Etapa previa del mismo modelo; base directa de este checkpoint |
| Qwen2.5-0.5B (oficial) | 494M | 32.768 | Apache 2.0 | Modelo instruido y base de referencia de la comunidad, con contexto mucho mayor y benchmarks publicados |

La comparación con modelos oficiales de la familia 0,5B (Qwen2.5-0.5B, Llama-3.2-1B) es desfavorable en contexto y en capacidades instruidas, pero este checkpoint no compite en ese terreno: su valor es experimental y comparativo dentro de la serie MIREI.

## Limitaciones y advertencias

- Es un modelo de preentrenamiento puro: no sigue instrucciones, no mantiene diálogo estructurado y no tiene alineación (RLHF/DPO). Su salida puede ser incoherente o repetitiva sin ajuste fino.
- Riesgo elevado de alucinación y de generar afirmaciones falsas con aparente fluidez, especialmente al no haber sido entrenado con datos de alta calidad curada más allá de wiki40b.
- Entrenado solo con ~1B de tokens, muy por debajo de los estándares actuales (billones de tokens), lo que limita su conocimiento factual y su calidad general.
- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Ventana de contexto de 8.192 tokens, suficiente para documentos medios pero insuficiente para casos de contexto largo.
- Sesgos: al entrenarse sobre Wikipedia en inglés, hereda los sesgos de cobertura y perspectiva de esa fuente; no se documentan evaluaciones de sesgo.
- Licencia MIT: permite uso comercial y modificación sin restricciones significativas, pero el autor no ofrece garantías ni soporte; la responsabilidad del uso recae en el integrador.
- No hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ) publicadas, lo que puede requerir conversión manual para despliegues en llama.cpp u Ollama.
- El modelo es muy reciente (creado en 2026) y con solo 280 descargas y 0 likes, por lo que carece de validación comunitaria y de reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Mistral-EN-0.5B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/Mistral-EN-0.5B-PT-stage1
- Gemelo Qwen2.5 de la serie: https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Dataset google/wiki40b: https://huggingface.co/datasets/google/wiki40b
- Paper arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
