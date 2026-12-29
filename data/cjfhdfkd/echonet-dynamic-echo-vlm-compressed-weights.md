# cjfhdfkd/EchoNet-Dynamic-Echo-VLM-Compressed-Weights

## Resumen

EchoNet-Dynamic Echo-VLM-Compressed-Weights es un repositorio de investigación publicado por el usuario cjfhdfkd en Hugging Face que agrupa pesos comprimidos de modelos de visión-lenguaje (VLM) ajustados para la predicción de fracción de eyección (EF, *ejection fraction*) a partir de vídeos de ecocardiografía, dentro del marco del conjunto de datos EchoNet-Dynamic. No se trata de un modelo único, sino de un archivo experimental de 12,6 GB que organiza variantes comprimidas de cuatro modelos base: Qwen2.5-VL-7B-Instruct, Lingshu-7B, HuatuoGPT-Vision-7B (versión vídeo) y EchoSonar-R.

El repositorio documenta 108 configuraciones experimentales (cuatro modelos × nueve métodos de compresión × tres tasas de retención nominales: 80 %, 60 % y 40 %). Los métodos cubiertos incluyen descomposición de bajo rango (SVD-LLM, SVD-LLM V2, ZS-SVD, ASVD), poda estructurada y no estructurada (Wanda, LLM-Pruner con y sin recuperación LoRA, FANG) y poda en línea (FastVID). La model card advierte explícitamente de que el archivo está en proceso de publicación por lotes y de que algunos pesos pueden producir salidas inválidas o erróneas.

Su relevancia radica en que ofrece un banco de comparación reproducible para estudiar cómo afecta la compresión de modelos VLM de 7B parámetros a una tarea clínica especializada de vídeo, algo poco habitual en la literatura abierta. La información disponible es parcial: no se especifican la licencia, el pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformers (modelos base de 7B: Qwen2.5-VL-7B-Instruct, Lingshu-7B, HuatuoGPT-Vision-7B y EchoSonar-R); mecanismo de atención y capas concretas no disponibles |
| Parametros totales | 7B en los modelos base no comprimidos; parámetros efectivos por variante comprimida no disponibles |
| Parametros activos | No aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones post-entrenamiento; se aplican métodos de compresión de pesos (descomposición de bajo rango y poda: SVD-LLM, SVD-LLM V2, ZS-SVD, ASVD, Wanda, LLM-Pruner, FANG, FastVID) con tasas de retención del 80 %, 60 % y 40 % |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card menciona shards e índices de shard, pero no confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura novedosa, sino un conjunto de variantes comprimidas derivadas de cuatro VLM de aproximadamente 7B parámetros. Los modelos Qwen, Lingshu y Huatuo parten de versiones ajustadas en EF (el ajuste fusionado con los pesos base, sin LoRA adicional) y se utilizan como control no comprimido almacenado en la carpeta `mother/`, que contiene los shards del modelo fusionado, el índice de shards y los buffers de registro. EchoSonar-R es un ajuste propio del proyecto que depende de checkpoints externos y de una rama visual que debe obtenerse por separado según el archivo THIRD_PARTY_NOTICES.md.

Sobre esos modelos base se aplican métodos de compresión de dos familias. La primera es la descomposición de bajo rango (SVD-LLM, SVD-LLM V2, ZS-SVD y ASVD), todos partiendo del mismo control no comprimido. La segunda es la poda: Wanda, poda directa con LLM-Pruner, recuperación mediante dos rondas de LoRA sobre la versión podada directamente, FANG y FastVID, que opera en línea y cuyos tres niveles comparten los pesos no comprimidos del modelo correspondiente. El diseño experimental suma 108 puntos de configuración, con tasas del 80 %, 60 % y 40 %, aunque la model card advierte de que el porcentaje puede referirse a parámetros de matriz, retención estructural, posiciones no enmascaradas o proporción de tokens visuales según el método. No se detallan los datos de entrenamiento, el número de tokens ni los procedimientos de alineación (RLHF, DPO) empleados en los modelos base.

## Capacidades

- Predicción de fracción de eyección a partir de vídeos de ecocardiografía, tarea principal del experimento.
- Procesamiento de entradas vídeo-lenguaje con modelos del ecosistema Qwen2.5-VL, Lingshu, HuatuoGPT-Vision y EchoSonar-R.
- Generation de texto y respuestas guiadas por instrucciones, heredada de los VLM base.
- Capacidades de razonamiento y tool calling: no confirmadas en la model card (dependen del modelo base, que no se detalla).
- Multilingüismo declarado en chino e inglés.
- Evaluación comparativa de compresión de modelos con múltiples métodos y niveles de retención.

## Casos de uso

- Investigación sobre compresión de modelos médicos: el repositorio permite comparar 108 configuraciones de métodos como SVD-LLM, Wanda, LLM-Pruner o FastVID con tasas del 80 %, 60 % y 40 % sobre la misma tarea de EF, lo que facilita estudiar el compromiso entre tamaño y precisión.
- Estudio de viabilidad de despliegue en hardware limitado: las variantes al 40 % de retención permiten estimar qué tamaño mínimo de modelo mantiene una precisión aceptable antes de diseñar un sistema clínico embebido.
- Desarrollo de pipelines de análisis de ecocardiografía vídeo: los modelos ajustados en EF (Qwen, Lingshu, Huatuo) sirven como referencia para extraer automáticamente funciones cardíacas de vídeos.
- Benchmarking de métodos de poda en tareas de vídeo densas: FastVID y su comparación con poda offline resultan útiles para evaluar técnicas que seleccionan tokens visuales en tiempo de inferencia.
- Reproducibilidad de experimentos académicos: los shards fusionados de `mother/` y los detalles de recuperación con LoRA permiten replicar metodologías de compresión sin entrenar desde cero.
- Base para transferencia a dominio clínico: los pesos pueden servir como punto de partida para investigadores que quieran añadir supervisión adicional, siempre que se obtengan las licencias apropiadas por origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de EF (como MAE o R²) por configuración, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible. Por tamaño del repo (12,6 GB) y modelos base de 7B, la inferencia en fp16 requiere aproximadamente 14-16 GB, pero las variantes comprimidas no especifican el ahorro real ni parámetros activos.
- GPU recomendadas: no disponibles. Por escala de 7B, cabría esperar viabilidad en A10G/A100/H100 y posiblemente en consumer GPU de 24 GB como RTX 4090, si bien la model card no lo confirma.
- Cabe en consumer GPU: no confirmado para estas variantes.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card no aporta resultados de benchmarks, por lo que la comparación se limita a las categorías de las que hay datos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (EF fine-tuned) | 7B | No disponible | No disponible | No disponible | Incluido como control `mother/` en este repo |
| Lingshu-7B (EF fine-tuned) | 7B | No disponible | No disponible | No disponible | Incluido como control `mother/` en este repo |
| HuatuoGPT-Vision-7B (EF fine-tuned) | 7B | No disponible | No disponible | No disponible | Incluido como control `mother/` en este repo |
| EchoSonar-R | No disponible | No disponible | No disponible | No disponible | Requiere checkpoints externos y rama visual |

## Limitaciones y advertencias

- Archivo en proceso de publicación por lotes: la model card indica que algunos archivos pueden no estar disponibles y hay que revisar el contenido del repositorio antes de descargar.
- Riesgo de salidas inválidas: la model card avisa explícitamente de que los experimentos de compresión incluyen versiones que pueden generar salidas erradas o inválidas.
- Uso exclusivamente de investigación: los pesos no han sido validados clínicamente y no deben emplearse en diagnóstico ni en decisiones clínicas.
- Licencia no disponible: no se especifican términos de uso, por lo que no puede asumirse permiso para uso comercial. Además, las licencias de los modelos base (Qwen, Lingshu, Huatuo, EchoSonar-R) deben consultarse en sus orígenes respectivos mediante THIRD_PARTY_NOTICES.md.
- Dependencias externas: EchoSonar-R no es autónomo; requiere checkpoints y una rama visual externos.
- Ámbito lingüístico limitado declarado a chino e inglés.
- Advertencia sobre la métrica de compresión: el porcentaje de retención (80 %, 60 %, 40 %) no tiene el mismo significado entre métodos, lo que complica la comparación directa.
- Sesgos y alucinación: no se han publicado análisis específicos; por tratarse de modelos de lenguaje con rama visual, cabe esperar riesgo de alucinación, pero no hay datos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/cjfhdfkd/EchoNet-Dynamic-Echo-VLM-Compressed-Weights
- Archivo de terceros citado en la model card: THIRD_PARTY_NOTICES.md (ruta en el repositorio)
- Repositorio del conjunto de datos EchoNet-Dynamic: no disponible en la información proporcionada
- Papers, blogs, demos o repositorios adicionales: no disponibles en la búsqueda web proporcionada
