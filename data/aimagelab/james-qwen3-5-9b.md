# aimagelab/JAMES-Qwen3.5-9b

## Resumen

JAMES-Qwen3.5-9b es un artefacto de investigación publicado por el laboratorio aimagelab (Universidad de Módena y Reggio Emilia) que combina dos componentes sobre el modelo base Qwen/Qwen3.5-9B: un lente jacobiano denominado J-List y un clasificador de alucinaciones denominado JAMES. No se trata de un modelo generativo independiente, sino de un conjunto de pesos auxiliares diseñados para detectar menciones de objetos alucinadas en las descripciones de imágenes que produce el modelo base. El repositorio ocupa 1,0 GB y se distribuye con licencia apache-2.0.

El componente J-List está formado por 31 matrices de 4096x4096 en fp16, una por cada capa del decodificador (de la 0 a la 30), que proyectan el estado de un token visual en la base de la capa final, donde la matriz de desanclaje W_U lo interpreta como una distribución de tokens. El componente JAMES es un clasificador binario sobre las menciones de objetos según el protocolo CHAIR, con 255 características: 93 componentes principales del estado residual en el índice 12 de hidden state más la evidencia del lente J-List en 32 capas.

Su relevancia es metodológica: ofrece una vía de interpretabilidad mecanística aplicada a la detección de alucinaciones en modelos visión-lenguaje, empaquetada como una librería propia (`james`) con una API mínima de pipeline. Está anclado a una revisión concreta del modelo base, lo que condiciona su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con lentes jacobianos y clasificador auxiliar |
| Parametros totales | No disponible (el repositorio contiene 31 matrices de 4096x4096 fp16 más el clasificador; el modelo base tiene 9B según su nombre) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos auxiliares se publican en fp16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`jlist.safetensors`, `james.safetensors`) |

## Arquitectura y entrenamiento

El artefacto se apoya en el modelo base Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parámetros. Sobre él se construye un lente jacobiano (J-List) que aproxima, mediante matrices jacobianas por capa, cómo un estado visual intermedio se transforma en la distribución de tokens de la capa final a través de la matriz de desanclaje. Este enfoque permite leer la "evidencia" que cada capa aporta sobre el token que finalmente se emite, sin necesidad de intervenir en el forward pass del modelo base.

El clasificador JAMES se entrena como un detector de alucinaciones sobre las menciones de objetos de las descripciones de imágenes, siguiendo el protocolo CHAIR. Sus 255 características combinan una reducción PCA a 93 dimensiones del estado residual en el índice 12 de hidden state con la evidencia del lente J-List agregada en 32 capas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; tampoco describe innovaciones adicionales como decodificación especulativa o atención lineal. El artefacto está fijado a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo base.

## Capacidades

- Detección de alucinaciones en descripciones de imágenes: clasifica las menciones de objetos generadas por el modelo base según el protocolo CHAIR.
- Interpretabilidad mecanística: el lente J-List expone la contribución de cada capa del decodificador a la distribución de tokens final sobre tokens visuales.
- Extracción de características residuales: proporciona representaciones PCA del estado residual en la capa 12 para análisis posteriores.
- Integración como pipeline: la librería `james` ofrece `JamesPipeline.from_pretrained` para ejecutar la inferencia sobre una imagen.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, modo thinking, audio ni visión generativa propias; estas dependen del modelo base Qwen/Qwen3.5-9B, no del artefacto auxiliar.

## Casos de uso

- Auditoría de sistemas de captioning: ejecutar el pipeline sobre las descripciones generadas por Qwen3.5-9B para marcar menciones de objetos no presentes en la imagen antes de publicar resultados en producción.
- Investigación en interpretabilidad: analizar con J-List qué capas contribuyen a la emisión de tokens visuales concretos y correlacionar esa evidencia con errores de descripción.
- Evaluación de modelos visión-lenguaje: usar JAMES como métrica complementaria al CHAIR en comparativas internas entre versiones del modelo base.
- Filtrado de datos sintéticos: descartar pares imagen-descripción con alta probabilidad de alucinación antes de incorporarlos a un dataset de entrenamiento.
- Monitorización en producción: integrar el clasificador en un servicio de generación de descripciones para registrar la tasa de alucinaciones por lote y detectar regresiones tras actualizaciones del modelo base.
- Docencia y reproducción científica: servir como ejemplo reproducible de lente jacobiano aplicado a un VLM de 9B, con pesos publicados y API mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,0 GB en safetensors, pero la ejecución requiere cargar además el modelo base Qwen/Qwen3.5-9B (9B parámetros), cuyo consumo depende de la precisión y del backend.
- GPU recomendadas: no disponible; por el tamaño del modelo base, se necesita una GPU con memoria suficiente para 9B parámetros más los pesos auxiliares.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de la cuantización empleada, no documentada.
- Opciones de despliegue: la model card solo documenta la librería `james` mediante `JamesPipeline.from_pretrained("Qwen/Qwen3.5-9B", "<this folder>")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros detectores de alucinaciones ni con otros lentes jacobianos, y no se dispone de datos de rendimiento para establecer una comparativa fundamentada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo base Qwen/Qwen3.5-9B y está fijado a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`; otras revisiones pueden invalidar los pesos auxiliares.
- El clasificador está entrenado sobre el protocolo CHAIR y las menciones de objetos de descripciones de imágenes; su validez fuera de ese dominio no está documentada.
- No se detallan sesgos conocidos, tasas de falsos positivos ni curvas de calibración del clasificador.
- Riesgo de alucinación del propio detector: no se han publicado métricas de precisión, recall ni AUC en la información disponible.
- La model card no especifica idiomas soportados ni limitaciones de contexto.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia y los términos del modelo base Qwen/Qwen3.5-9B, que se distribuye por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimagelab/JAMES-Qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
