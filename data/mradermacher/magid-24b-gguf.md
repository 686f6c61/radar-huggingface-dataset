# mradermacher/MagiD-24B-GGUF

## Resumen

MagiD-24B-GGUF es la versión cuantizada en formato GGUF del modelo MagiD-24B, publicado por el usuario mradermacher a partir del modelo original de win10/MagiD-24B. Se trata de un merge de modelos (fusión) realizado con la herramienta lazymergekit, que combina los pesos de varios modelos base para obtener un modelo de aproximadamente 23.570 millones de parámetros (23,57B). La relevancia de esta ficha radica en que ofrece el modelo en múltiples niveles de cuantización GGUF, lo que permite su despliegue en hardware de consumo mediante llama.cpp u Ollama, algo imposible con los pesos completos en precisión nativa.

El modelo está etiquetado únicamente para inglés y no dispone de información pública sobre arquitectura interna, datos de entrenamiento o resultados de benchmarks. Al ser un merge, su comportamiento depende enteramente de los modelos que lo componen, cuyos detalles no se especifican en la información disponible. La licencia tampoco está declarada, lo que supone un riesgo relevante para uso comercial.

La versión GGUF incluye además un suplemento multimodal (archivos mmproj), lo que sugiere que el modelo base podría tener capacidades de visión, aunque no se confirma en la documentación. El repositorio ocupa 162,8 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, con versiones IQ disponibles en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusión creado con lazymergekit) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card indica que se trata de un merge creado con mergekit y lazymergekit, técnicas que combinan los pesos de varios modelos preentrenados mediante métodos como SLERP, TIES o DARE. No se especifican los modelos de origen de la fusión, los datos de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

La única información técnica concreta es que el proceso de cuantización utilizó la versión 2 del pipeline de mradermacher y que el tipo de conversión fue "hf". La presencia de archivos mmproj (multi-modal projection) sugiere que el modelo base incorpora un codificador visual, pero no se detalla su funcionamiento ni el modelo de visión subyacente.

## Capacidades

- Generación de texto en inglés: capacidad básica esperada de un modelo de 23,57B parámetros, aunque no se documentan tareas específicas.
- Posible soporte multimodal: la inclusión de archivos mmproj indica que el modelo base podría procesar imágenes, pero no se confirma ni se detalla en la documentación.
- Razonamiento y código: no disponible, no se especifica en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (14,4 GB) y Q4_K_S (13,6 GB) permiten ejecutar el modelo en GPUs con 16 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, ideal para experimentación sin infraestructura cloud.
- Prototipado rápido de aplicaciones de texto en inglés: al ser un modelo de 23,57B parámetros, ofrece mayor capacidad que modelos de 7B-13B en tareas de generación, y su formato GGUF facilita la integración con Ollama para pruebas de concepto.
- Investigación sobre fusiones de modelos: útil para estudiar el comportamiento de merges creados con lazymergekit y comparar su rendimiento frente a los modelos originales, aunque requiere validación empírica propia.
- Generación de texto en entornos con recursos limitados: la cuantización Q2_K (9,0 GB) permite ejecutar el modelo en GPUs de 12 GB, sacrificando calidad por viabilidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y calidad de salida para un mismo modelo.
- Experimentación con modelos multimodales: si se confirma la capacidad de visión mediante los archivos mmproj, podría usarse para tareas de descripción de imágenes en inglés, aunque sin garantías documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~9,0 GB (cabe en GPUs de 12 GB)
  - Q3_K_M: ~11,6 GB
  - IQ4_XS: ~13,0 GB
  - Q4_K_M: ~14,4 GB (recomendado, cabe en RTX 4090 de 24 GB y en GPUs de 16 GB)
  - Q5_K_M: ~16,9 GB
  - Q6_K: ~19,4 GB
  - Q8_0: ~25,2 GB (requiere GPU de 24 GB o superior con margen ajustado)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K; A100 o H100 para Q8_0 y para mayor throughput; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q4_K_S.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs de 16 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MagiD-24B-GGUF | 23,57B | no disponible | no disponible | GGUF | Merge con lazymergekit, solo inglés |
| Modelos de ~24B comparables | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas directas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría, ya que no se conocen los modelos de origen del merge ni sus resultados de rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: la ausencia de licencia explícita impide determinar si el uso comercial está permitido; se recomienda contactar con el autor del modelo base (win10) antes de cualquier despliegue en producción.
- Idiomas: el modelo está etiquetado únicamente para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: al no disponer de benchmarks ni documentación sobre el entrenamiento, no es posible evaluar la fiabilidad de las respuestas; se debe validar empíricamente antes de usar en producción.
- Modelo de fusión sin documentación: al ser un merge, su comportamiento puede ser impredecible y no se conocen los sesgos heredados de los modelos originales.
- Contexto desconocido: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- Soporte multimodal incierto: la presencia de archivos mmproj no garantiza que la funcionalidad de visión esté correctamente integrada o documentada.
- Repositorio de gran tamaño: 162,8 GB en total, lo que requiere espacio de almacenamiento considerable si se descargan múltiples cuantizaciones.
- Sin mantenimiento documentado: la model card es una plantilla genérica de mradermacher, sin información específica sobre el modelo fusionado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MagiD-24B-GGUF
- Modelo base original: https://huggingface.co/win10/MagiD-24B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/MagiD-24B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#MagiD-24B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
