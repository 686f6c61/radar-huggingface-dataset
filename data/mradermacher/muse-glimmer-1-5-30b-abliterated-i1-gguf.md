# mradermacher/Muse-Glimmer-1.5-30B-abliterated-i1-GGUF

## Resumen
Muse-Glimmer-1.5-30B-abliterated-i1-GGUF es un conjunto de cuantizaciones GGUF en formato i1 (imatrix) generado por mradermacher a partir del modelo base mrfakename/Muse-Glimmer-1.5-30B-abliterated, una variante "abliterated" (sin censura, con la dirección de rechazo suprimida) de la familia Muse-Glimmer 1.5 de 30B. El repositorio no aporta pesos originales en safetensors, sino múltiples ficheros GGUF listos para inferencia local con llama.cpp y derivados, cubriendo desde IQ1_S (6,6 GB) hasta Q6_K (23,0 GB).

El modelo cuenta con 27.854.794.240 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0. La model card indica que es un modelo con capacidades de visión (existe un repositorio hermano estático con los ficheros mmproj), de modo que puede emplearse como modelo multimodal en entornos con soporte GGUF. El repositorio pesa 303,4 GB en total, ya que incluye todas las variantes de cuantización.

Es relevante ahora porque combina un modelo de ~28B con cuantizaciones agresivas (hasta 6-7 GB) que permiten ejecutarlo en GPU de consumo, y porque la variante abliterated elimina los mecanismos de rechazo del modelo original, algo demandado por desarrolladores que necesitan modelos sin filtrado para investigación, generación creativa o entornos de pruebas controlados. Dado que no se publican benchmarks ni contexto en la información disponible, la evaluación debe basarse en el comportamiento observado en uso propio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con visión según la model card) |
| Parametros totales | 27.854.794.240 (aprox. 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; incluye fichero imatrix para crear cuantizaciones propias |
| Idiomas soportados | inglés (según metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el base en safetensors se encuentra en el repositorio mrfakename/Muse-Glimmer-1.5-30B-abliterated |

## Arquitectura y entrenamiento
La información disponible no especifica la arquitectura interna del modelo base (transformer estándar, MoE, híbrido, etc.). La model card del repositorio de cuantización únicamente indica que se trata de cuantizaciones ponderadas con imatrix del modelo mrfakename/Muse-Glimmer-1.5-30B-abliterated, que el modelo es de visión (existen ficheros mmproj en el repositorio estático) y que la variante es "abliterated", lo que implica que se ha aplicado una técnica de supresión de la dirección de rechazo sobre los pesos del modelo original.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones como decodificación especulativa o atención lineal. Las cuantizaciones i1 emplean la información de la matriz de importancia (imatrix) calculada sobre corpus de calibración para asignar bits de forma no uniforme, lo que suele mejorar la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades
- Generación de texto conversacional en inglés.
- Capacidades de visión según la model card del repositorio (existen ficheros mmproj en el repositorio estático asociado).
- Comportamiento "uncensored"/abliterated: reduce los rechazos del modelo original ante peticiones sensibles.
- Compatible con endpoints (tag endpoints_compatible) y con la librería transformers.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilíngües: no disponibles; los metadatos indican solo inglés.
- Modo thinking o razonamiento explícito: no disponible.

## Casos de uso
- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (17,0 GB) o Q4_K_S (16,2 GB) caben en tarjetas de 24 GB como la RTX 4090, permitiendo ejecutar un modelo de ~28B en un único equipo. Las variantes IQ2/IQ3 (8-14 GB) permiten además despliegue en GPU de 12-16 GB con degradación de calidad aceptable para chat.
- Investigación sobre seguridad y alineación: la variante abliterated permite estudiar el efecto de eliminar la dirección de rechazo y comparar comportamientos frente al modelo original, útil en entornos de evaluación controlada.
- Generación creativa sin filtros editoriales: escritura de ficción, guiones o narrativa adulta en inglés donde los modelos alineados suelen rechazar contenido legítimo.
- Asistentes conversacionales con requisitos de privacidad: ejecución completamente local con llama.cpp u Ollama, sin envío de datos a servicios externos, aprovechando la ventana de contexto del modelo (longitud exacta no disponible).
- Análisis de imágenes en local: gracias al soporte de visión (mmproj en el repositorio estático), puede usarse para descripción de imágenes, extracción de texto o clasificación visual en un pipeline offline.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y todas las variantes desde 6,6 GB a 23,0 GB, lo que sirve para medir la curva de degradación calidad/tamaño en proyectos de investigación sobre cuantización de LLM.
- Servidores de inferencia autoalojados: los GGUF son compatibles con llama.cpp server, Ollama y otros backends que consumen GGUF, permitiendo montar un API compatible con OpenAI en infraestructura propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (en función de la cuantización elegida; los tamaños en disco de cada GGUF son orientativos de la VRAM necesaria, más el overhead de KV cache):
  - i1-IQ1_S (6,6 GB) e IQ1_M (7,2 GB): aptos para GPU de 8-10 GB, calidad muy degradada (etiquetados por el autor como "for the desperate").
  - i1-IQ2_XXS a IQ2_M (8,1-9,9 GB): GPU de 10-12 GB.
  - i1-Q3_K_S a IQ3_M (12,6-12,9 GB): GPU de 16 GB.
  - i1-Q4_K_S / Q4_K_M (16,2-17,0 GB): GPU de 24 GB (RTX 4090, RTX 3090, A5000).
  - i1-Q5_K_M (19,9 GB) e i1-Q6_K (23,0 GB): GPU de 24 GB ajustada o 32-48 GB (A6000, A100 40 GB).
- GPU recomendadas: RTX 4090/3090 (24 GB) para Q4_K_M y superiores; A100 40/80 GB o H100 para pesos sin cuantizar o Q6_K con contexto amplio; GPU de 12-16 GB para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o Q5, y en GPUs de 12-16 GB con IQ2/IQ3. Para configuraciones muy ajustadas también es viable el offloading parcial de capas a CPU.
- Opciones de despliegue: llama.cpp y derivados (llama.cpp server, LM Studio), Ollama (importando el GGUF), text-generation-webui y otros backends que consumen GGUF. Para los pesos base en safetensors, transformers y vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa rigurosa con modelos concretos: la información proporcionada no incluye benchmarks ni contexto del base original. Como referencia estructural de la categoría:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-i1-GGUF (este) | 27,9B | no disponible | Apache 2.0 | Cuantizaciones i1 GGUF, variante abliterated, visión |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | ~27,9B | no disponible | Apache 2.0 | Modelo base en safetensors (referenciado por este repo) |
| mradermacher/Muse-Glimmer-1.5-30B-abliterated-GGUF | ~27,9B | no disponible | Apache 2.0 | Cuantizaciones static (no imatrix) del mismo base |

No se dispone de comparativas de rendimiento frente a modelos de otros autores.

## Limitaciones y advertencias
- Sesgos y seguridad: al tratarse de una variante abliterated, el modelo puede generar contenido sensible sin los mecanismos de rechazo habituales; no es adecuado para despliegues públicos sin filtrado externo.
- Riesgo de alucinación: no hay datos de evaluación; como en cualquier LLM de esta escala, el riesgo existe y debe mitigarse con validación externa.
- Idiomas: los metadatos indican únicamente inglés; el rendimiento en castellano no está garantizado.
- Contexto: no disponible la longitud máxima; conviene verificar la configuración del modelo base antes de usar en aplicaciones con prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio deriva de un modelo abliterated cuyas condiciones específicas de uso no se detallan; revisar la model card del base.
- Cuantizaciones extremas (IQ1, IQ2): degradación de calidad significativa, especialmente en razonamiento y seguimiento de instrucciones; el propio autor advierte de su baja calidad.
- Vision: el soporte multimodal requiere los ficheros mmproj del repositorio estático; las cuantizaciones i1 del repositorio principal no los incluyen.
- Repositorio con 0 likes y fecha de creación muy reciente (2026-12-21): poca validación comunitaria disponible.
- El repositorio ocupa 303,4 GB; descargar únicamente la cuantización deseada, no el repositorio completo.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Página de vista general de cuantizaciones del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-abliterated-i1-GGUF
- Guía de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
