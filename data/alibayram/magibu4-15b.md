# alibayram/magibu4-15b

## Resumen

Magibu4-15B es un modelo de lenguaje derivado de google/gemma-4-31B mediante técnicas de poda (pruning) de parámetros, publicado por el usuario alibayram en Hugging Face. El resultado es un modelo de aproximadamente 15.500 millones de parámetros (15,496.659.456 según los pesos en safetensors), es decir, en torno a la mitad del tamaño del modelo base original, manteniendo la arquitectura del transformer Gemma 4 en su variante de texto. El modelo está orientado a generación de texto y declara soporte para turco (tr) e inglés (en).

La relevancia de esta ficha es doble: por un lado, documenta un experimento de compresión de un modelo Gemma 4 de 31B a la mitad de su tamaño, algo interesante para quienes necesitan reducir requisitos de hardware; por otro, advierte de que se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados en la información disponible, y con acceso restringido (gated) en Hugging Face. La licencia declarada es Apache 2.0, aunque el modelo base Gemma 4 de Google tiene sus propios términos de uso que conviene verificar antes de un despliegue comercial.

El modelo se distribuye en formato safetensors y es compatible con la librería transformers a través del pipeline de text-generation, con la etiqueta de arquitectura gemma4_text. No se dispone de información pública sobre el proceso exacto de poda, el dataset de recuperación o fine-tuning posterior, ni sobre resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante de texto; etiqueta gemma4_text) |
| Parámetros totales | 15.496.659.456 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; se asume compatibilidad con cuantización estándar vía transformers/llama.cpp, sin confirmar) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 (sujeta además a los términos del modelo base Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Gemma 4 de Google en su variante de texto (gemma4_text). Según los metadatos, se trata de un modelo derivado mediante poda (pruning) del modelo base google/gemma-4-31B, reduciendo el número de parámetros de aproximadamente 31.000 millones a unos 15.500 millones. No se especifica en la información disponible qué técnica de poda se empleó (estructurada o no estructurada), qué capas o cabezas se eliminaron, ni si hubo una fase de recuperación mediante fine-tuning o destilación sobre el modelo original.

Tampoco se detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La etiqueta base_model:finetune sugiere que el autor realizó algún ajuste sobre el resultado de la poda, pero no se aporta información sobre datos, hiperparámetros ni metodología. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto en turco e inglés, según los idiomas declarados en la model card.
- Hereda las capacidades del modelo base Gemma 4, aunque la poda puede degradar parcialmente el rendimiento en tareas complejas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües limitadas a los idiomas declarados (tr, en); no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada; la etiqueta gemma4_text sugiere que se trata únicamente de la variante de texto.

## Casos de uso

- Generación de contenido en turco: el modelo puede redactar artículos, resúmenes o respuestas conversacionales en turco, uno de los dos idiomas declarados, lo que lo hace útil para productos dirigidos al mercado turco.
- Asistencia conversacional bilingüe turco-inglés: adecuado para chatbots que atiendan a usuarios en ambos idiomas, siempre que se valide la calidad tras la poda.
- Prototipado e investigación sobre compresión de modelos: sirve como caso de estudio para comparar el rendimiento de un Gemma 4 de 31B frente a su versión podada a la mitad.
- Despliegue en hardware con recursos limitados: al tener aproximadamente la mitad de parámetros que el modelo base, permite inferencia en GPUs con menos VRAM que las necesarias para el 31B original.
- Fine-tuning específico de dominio en turco: al ser un modelo de 15B con licencia Apache 2.0, puede servir de base para ajustes posteriores en tareas verticales (legal, sanitario, atención al cliente).
- Experimentación académica con modelos derivados: útil para estudiar el impacto de la poda en tareas de generación de texto y evaluar la degradación respecto al modelo original.
- Generación de texto en pipelines de transformers: integrable en flujos existentes mediante la librería transformers y el pipeline de text-generation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 31 GB solo para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB.
- VRAM estimada con cuantización de 8 bits: aproximadamente 16-18 GB.
- VRAM estimada con cuantización de 4 bits: aproximadamente 8-10 GB.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S.
- GPU consumer: posible en RTX 4090 (24 GB) con cuantización de 8 bits o inferior; en RTX 3090/4080 (16-24 GB) solo con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (confirmado por la librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque al publicarse en safetensors podrían requerir conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alibayram/magibu4-15b | 15,5B | No disponible | Apache 2.0 | Gated en HF | Derivado podado de Gemma 4 31B |
| google/gemma-4-31B (base) | ~31B | No disponible | Términos Gemma | HF (Google) | Modelo original sin podar |
| Modelos de ~14-15B de la familia Gemma/Qwen | ~14-15B | Variable | Variable | HF | Alternativas de tamaño similar; datos concretos no disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia pública de validación por parte de la comunidad.
- Sin benchmarks publicados: se desconoce el impacto real de la poda en la calidad de generación, razonamiento y código.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia: aunque se declara Apache 2.0, el modelo base Gemma 4 de Google tiene sus propios términos de uso que pueden imponer restricciones adicionales al uso comercial; conviene revisarlos.
- Idiomas limitados a turco e inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente agravado por la poda si esta no se acompañó de un fine-tuning de recuperación.
- Sesgos: no documentados; se heredan los del modelo base y los del corpus de ajuste, no especificado.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alibayram/magibu4-15b
- Modelo base: https://huggingface.co/google/gemma-4-31B
