# artificiallouis/SYNTHSCAN-NO-v3

## Resumen

SYNTHSCAN-NO-v3 es un clasificador de texto especializado en la deteccion de texto generado por IA en noruego (bokmal y nynorsk). Lo desarrolla el usuario artificiallouis y se distribuye a traves de Hugging Face bajo una licencia propia denominada "synthscan-research". Se trata de un fine-tuning de FacebookAI/xlm-roberta-large, un transformer encoder multilingue de tipo RoBERTa, orientado a una tarea de clasificacion binaria o de scoring de autenticidad textual.

El modelo resuelve un problema acotado pero relevante: distinguir contenido humano de contenido sintetico en las dos variantes escritas oficiales del noruego, un par de idiomas con recursos limitados en herramientas de deteccion de IA. La eleccion de XLM-RoBERTa large como base aporta un encoder de aproximadamente 560 millones de parametros con representaciones multilingues preentrenadas, lo que permite adaptar la tarea a un idioma de baja recursos sin entrenar desde cero.

Su relevancia actual es de investigacion: el repositorio tiene 0 descargas y 0 likes, el acceso es restringido (gated) y la licencia es de tipo research, por lo que no esta pensado para despliegue comercial directo. El tamano del repositorio (0,2 GB) es coherente con pesos en safetensors de un encoder large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, fine-tuning) |
| Parametros totales | No disponible de forma explicita; el modelo base XLM-RoBERTa large tiene aproximadamente 560 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Noruego bokmal (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (licencia "other", orientada a investigacion) |
| Formato de pesos | safetensors (PyTorch) |
| Pipeline | text-classification |
| Modelo base | FacebookAI/xlm-roberta-large; tambien referencia intfloat/multilingual-e5-large |
| Tamano del repositorio | 0,2 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de FacebookAI/xlm-roberta-large, un encoder transformer de tipo RoBERTa preentrenado de forma multilingue sobre datos de 100 idiomas. La tarea es de clasificacion de texto (text-classification), lo que implica una cabeza de clasificacion sobre la representacion del token especial de secuencia. Los tags del repositorio mencionan tambien intfloat/multilingual-e5-large como modelo base, lo que sugiere que pudo usarse como fuente de embeddings o como referencia en el pipeline de datos, aunque no se detalla el papel exacto de cada uno.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Al ser un modelo discriminativo de clasificacion y no un modelo generativo, no aplican mecanismos de decodificacion. El nombre "SYNTHSCAN" y la etiqueta "ai-text-detection" indican que el objetivo es puntuar o clasificar si un texto en noruego ha sido producido por un sistema de IA.

## Capacidades

- Clasificacion de texto en noruego bokmal y nynorsk para detectar contenido generado por IA.
- Salida de tipo text-classification (etiqueta y puntuacion de confianza), apta para integrarse en pipelines de moderacion o analisis.
- Procesamiento de secuencias propias de un encoder RoBERTa (hasta 512 tokens en el modelo base), adecuado para parrafos y articulos cortos.
- Capacidad multilingue heredada del preentrenamiento de XLM-RoBERTa, aunque el fine-tuning se ha orientado a nb y nn.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo "thinking".
- No dispone de capacidades de vision, audio ni multmodalidad.
- No es un modelo de agentes: su unico proposito es la clasificacion.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el modelo puede puntuar comentarios y publicaciones para marcar posibles textos generados por IA, integrándose como filtro previo a la revision humana.
- Deteccion de articulos sinteticos en medios digitales: util para redacciones que reciben colaboraciones externas y quieren una senal automatica de autenticidad antes de publicar.
- Investigacion academica en linguistica computacional: permite construir corpus etiquetados de texto humano frente a sintetico en bokmal y nynorsk, un par de idiomas con pocos recursos especificos.
- Analisis de integridad en entornos educativos: como apoyo (no sustituto) para detectar trabajos generados por IA en noruego, siempre con revision humana y advertencias sobre falsos positivos.
- Auditoria de datasets: filtrar o etiquetar grandes colecciones de texto en noruego para estimar la proporcion de contenido sintetico antes de usarlas en entrenamiento.
- Monitorizacion de reseñas y opiniones: detectar resenas generadas automaticamente en plataformas de comercio o turismo en noruego, donde el volumen hace inviable la revision manual.
- Pipeline de confianza y seguridad: combinado con otros clasificadores, como una capa adicional en sistemas de gestion de contenido que necesiten cobertura de idiomas nordicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de aproximadamente 560 M de parametros, la inferencia en precision fp32 requiere del orden de 2,2 GB de VRAM; en fp16 o bf16, alrededor de 1,1-1,3 GB; en int8, por debajo de 1 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para lotes grandes o despliegue en servidor, A10, L4, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, e incluso en CPU para inferencia de baja latencia en lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), TorchServe, o exportacion a ONNX para inferencia optimizada. No hay variantes GGUF publicadas, por lo que llama.cpp u Ollama no estan soportados de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponibles. Para un encoder de este tamano en GPU, se espera latencia de decenas de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v3 | ~560 M (base XLM-R large) | No disponible (base 512) | Deteccion de texto IA en nb/nn | synthscan-research (research) | Gated en Hugging Face |
| XLM-RoBERTa large (base) | ~560 M | 512 | Representaciones multilingues | MIT (segun modelo base) | Publico |
| multilingual-e5-large | ~560 M | 512 | Embeddings multilingues | MIT (segun modelo base) | Publico |
| Detectores de texto IA genericos (p. ej. basados en RoBERTa) | Variable | Variable | Deteccion de texto IA en ingles | Variable | Publicos en su mayoria |

La comparativa se limita a los modelos base referenciados en el repositorio, ya que no se dispone de datos de rendimiento ni de otros detectores especificos para noruego en la informacion proporcionada. La principal diferencia frente a los modelos base es la especializacion en la tarea de deteccion y en el par de idiomas nb/nn, a costa de una licencia restrictiva y acceso gated.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse sobre un dataset no documentado, el modelo puede heredar sesgos del corpus y de XLM-RoBERTa.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en textos humanos con estilo formal o en textos sinteticos editados.
- Limitaciones de contexto e idioma: orientado a nb y nn; el rendimiento en otros idiomas no esta documentado. La longitud de contexto efectiva no se especifica, aunque el modelo base admite 512 tokens.
- Restricciones de licencia: licencia "synthscan-research" de tipo research; el uso comercial no esta permitido sin autorizacion expresa. El acceso es gated y requiere aceptar condiciones.
- Caveats para produccion: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay benchmarks publicados, ni model card detallada, ni garantias de robustez. No debe usarse como unico criterio para decisiones disciplinarias o legales en deteccion de texto IA.
- Al ser un modelo de clasificacion, no genera explicaciones ni justifica sus puntuaciones; en produccion conviene acompanarlo de umbrales calibrados y revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v3
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
