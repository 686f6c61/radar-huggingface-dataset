# mradermacher/Inkling-2-Mini-Heretic-BF16-i1-GGUF

## Resumen

Inkling-2-Mini-Heretic-BF16-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo darrellbest/Inkling-2-Mini-Heretic-BF16. Se trata de una variante "abliterated" y "uncensored" (etiquetada como heretic) de un modelo base denominado Inkling-2-Mini, con arquitectura Mixture of Experts (MoE) según las etiquetas de la model card y un total de 26.070.385.152 parámetros (unos 26.000 millones) según los safetensors del modelo original.

El valor de este repositorio no reside en un modelo nuevo, sino en ofrecer versiones cuantizadas con imatrix (i1) que permiten ejecutar un modelo de aproximadamente 26.000 millones de parámetros en hardware mucho más modesto que el BF16 original. Las cuantizaciones van desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), cubriendo desde configuraciones muy agresivas hasta otras prácticamente sin pérdida perceptible.

Es relevante para desarrolladores que quieran desplegar localmente un modelo conversacional sin censura, con licencia Apache 2.0, usando llama.cpp u Ollama, y que necesiten elegir el equilibrio entre tamaño, velocidad y calidad. La model card indica además que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según etiquetas de la model card |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix i1) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16 original en el modelo base; safetensors en el base) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como MoE (Mixture of Experts) y de tipo vision, pero no detalla el número de expertos, la proporción de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El modelo base es darrellbest/Inkling-2-Mini-Heretic-BF16, una variante "abliterated" (sin censura) del modelo Inkling-2-Mini, presumiblemente obtenida mediante técnicas de abliteration o edición de pesos para eliminar comportamientos de rechazo.

Las cuantizaciones de este repositorio emplean el método i1 de mradermacher, que utiliza un fichero imatrix (importance matrix) para ponderar la cuantización según la relevancia de cada peso. La model card incluye también referencias a gráficas comparativas de perplejidad entre tipos de cuantización, aunque los datos concretos no se recogen en el texto proporcionado.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversational).
- Modelo de visión: la model card indica explícitamente que es un modelo de visión y que los archivos mmproj están en el repositorio estático.
- Comportamiento "uncensored" / "abliterated": ausencia de rechazos por contenido, orientado a usos sin restricciones de alineación.
- Capacidad multilingüe limitada al inglés según el campo language.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo conversacional de ~26B en equipos de gama alta: gracias a las cuantizaciones Q4_K_M (17,6 GB) o IQ4_XS (14,5 GB), se puede ejecutar en una GPU consumer con 24 GB de VRAM (RTX 3090/4090) usando llama.cpp u Ollama.
- Investigación sobre alineación y censura: al ser una variante abliterated, es útil para estudiar cómo cambia el comportamiento del modelo al eliminar las capas de rechazo, comparando respuestas frente al modelo base.
- Procesamiento de imágenes con modelo local: al ser un modelo de visión, puede emplearse para descripción de imágenes o tareas multimodales siempre que se descargue el mmproj del repositorio estático y se use un runtime compatible (llama.cpp con soporte multimodal).
- Prototipado de asistentes sin filtros editoriales: para entornos de investigación creativa o generación de contenido donde los rechazos del modelo base resultan un obstáculo.
- Evaluación de cuantizaciones: el repositorio ofrece una escala completa de cuantizaciones (de IQ1_S a Q6_K) que permite medir el impacto de la compresión en la calidad de salida sobre un mismo modelo.
- Inferencia en CPU o configuraciones híbridas: las cuantizaciones más pequeñas (IQ1_S, IQ2_XXS, Q2_K) permiten ejecutar el modelo en sistemas con 8-12 GB de RAM/VRAM, aunque con degradación notable de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ1_S: ~8,7 GB
  - IQ2_M: ~10,8 GB
  - Q2_K: ~11,0 GB
  - IQ3_M: ~13,0 GB
  - IQ4_XS: ~14,5 GB
  - Q4_K_M: ~17,6 GB (recomendada por el autor)
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cuantizaciones Q4_K_M y superiores; A100/H100 para BF16 o despliegues con contexto largo.
- Cabe en GPU consumer: sí, desde IQ1_S en adelante; Q4_K_M encaja en 24 GB de VRAM; las cuantizaciones Q2/IQ2 pueden caber en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. La model card menciona endpoints_compatible y uso con transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": no aplica filtros de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso. No es apto para producción orientada al público sin capas adicionales de moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al ser una variante editada, la calidad puede diferir del modelo original.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Cuantizaciones agresivas: las versiones IQ1_S, IQ1_M y Q2_K_S degradan la calidad de forma notable (el propio autor las describe como "for the desperate" o "very low quality").
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Parámetros activos: al ser MoE, no se conoce la proporción activa, lo que dificulta estimar el coste real de inferencia frente a un modelo denso de 26B.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento del modelo no está alineado y la responsabilidad del contenido generado recae en el desplegador.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar la integridad de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-BF16-i1-GGUF
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-BF16-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Heretic-BF16-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
