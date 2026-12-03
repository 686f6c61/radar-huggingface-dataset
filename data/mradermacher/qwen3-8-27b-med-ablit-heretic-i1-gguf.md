# mradermacher/Qwen3.8-27B-Med-Ablit-Heretic-i1-GGUF

## Resumen

Qwen3.8-27B-Med-Ablit-Heretic-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo sci4ai/Qwen3.8-27B-Med-Ablit-Heretic, una variante "abliterated" (sin rechazo) y orientada a dominio médico del modelo Qwen3.8 de 27B. El modelo base parte de la familia Qwen y ha sido modificado mediante técnicas de abliteration para eliminar los mecanismos de rechazo, además de un ajuste específico para tareas médicas. Esta versión concreta no es un modelo nuevo, sino un conjunto de pesos cuantizados con imatrix (importancia matricial) que permiten ejecutar el modelo en hardware de consumo.

El interés de esta ficha reside en que ofrece un modelo de ~27B parámetros en formato GGUF con múltiples niveles de cuantización (desde IQ1_S de 7,2 GB hasta Q6_K de 22,2 GB), lo que facilita su despliegue en GPU consumer y en CPU. La naturaleza "abliterated" y "uncensored" lo hace relevante para investigación sobre alineación, sesgos y comportamiento de modelos sin restricciones, así como para aplicaciones médicas donde se requiere acceso a información sensible sin filtros excesivos, aunque con los riesgos asociados.

La información disponible es limitada: no se especifican la longitud de contexto, los datos de entrenamiento ni los benchmarks. El modelo base declara únicamente el idioma inglés y no se indica licencia. El repositorio tiene un tamaño de 300,3 GB y acumula 6.637 descargas, lo que sugiere un uso moderado dentro de la comunidad de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. Por el nombre y el tamaño (26,9B parámetros), se trata de un transformer denso de la familia Qwen3.8, presumiblemente con atención multi-cabeza estándar y posiblemente con mejoras de eficiencia propias de la serie Qwen3. El modelo base sci4ai/Qwen3.8-27B-Med-Ablit-Heretic ha sido sometido a un proceso de abliteration, que consiste en identificar y eliminar las direcciones de activación responsables del rechazo a peticiones, y posteriormente ajustado para dominio médico (sufijo "Med"). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Las cuantizaciones i1 han sido generadas con imatrix (matriz de importancia) calculada a partir de un corpus de calibración, lo que mejora la calidad de las cuantizaciones de baja precisión en comparación con las cuantizaciones estáticas. El repositorio incluye el archivo imatrix.gguf para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con especialización en dominio médico según el nombre del modelo base.
- Modo "uncensored": ausencia de mecanismos de rechazo, lo que permite responder a peticiones que otros modelos alineados rechazarían.
- Posible soporte de visión: la model card indica "This is a vision model - mmproj files (if any) will be in the static repository", aunque no se confirma la disponibilidad de archivos mmproj en este repositorio.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo "thinking" ni otras capacidades especiales.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas con su versión alineada para analizar sesgos y direcciones de activación.
- Despliegue en hardware de consumo: las cuantizaciones desde IQ1_S (7,2 GB) hasta Q4_K_M (16,6 GB) permiten ejecutar un modelo de ~27B en GPU con 8-24 GB de VRAM, ideal para prototipado local.
- Aplicaciones médicas experimentales: el ajuste "Med" sugiere uso en consultas de información sanitaria, aunque sin validación clínica documentada; adecuado para investigación, no para diagnóstico.
- Generación de texto sin filtros en entornos controlados: útil para pruebas de robustez, red teaming y evaluación de sesgos en pipelines de investigación.
- Inferencia en CPU: los formatos GGUF con cuantizaciones bajas (Q4_K_S, Q4_0) permiten ejecución en CPU con llama.cpp, facilitando pruebas sin GPU dedicada.
- Fine-tuning posterior: el archivo imatrix.gguf permite generar cuantizaciones personalizadas para dominios específicos, adaptando el modelo a vocabulario técnico.
- Docencia y experimentación: al ser un modelo abliterated, sirve para demostrar en cursos de IA los efectos de la eliminación de rechazos y las implicaciones éticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ1_S: ~7,2 GB
  - IQ2_M: ~10,1 GB
  - IQ3_M: ~12,7 GB
  - Q4_K_M: ~16,6 GB
  - Q5_K_M: ~19,3 GB
  - Q6_K: ~22,2 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; A100/H100 para cuantizaciones altas o despliegue con mayor contexto; GPUs de 8-12 GB pueden usar IQ1-IQ3 con calidad reducida.
- Cabe en GPU consumer: sí, desde GTX 1060 6GB (IQ1_S) hasta RTX 4090 (Q6_K).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio; no se documenta soporte para vLLM o TGI (orientados a safetensors).
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Med-Ablit-Heretic-i1-GGUF (este) | ~26,9B | no disponible | no disponible | GGUF | Abliterated, dominio médico, inglés |
| Qwen3.8-27B-Med-Ablit-Heretic (base) | ~26,9B | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Qwen3.8-27B-Med-Ablit-Heretic-GGUF (static) | ~26,9B | no disponible | no disponible | GGUF | Cuantizaciones estáticas, sin imatrix |
| Otros modelos Qwen3.8 de 27B | ~27B | no disponible | no disponible | varios | No se dispone de datos comparativos |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": puede generar contenido ofensivo, peligroso o inexacto sin filtros, lo que supone un riesgo en producción.
- Riesgo elevado de alucinación en dominio médico: no hay validación clínica ni benchmarks publicados; no debe usarse para diagnóstico o tratamiento.
- Sesgos conocidos: no documentados, pero la abliteration puede amplificar sesgos presentes en los datos de entrenamiento.
- Limitación de idioma: solo inglés según la etiqueta; el rendimiento en castellano no está garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda contactar con el autor del modelo base antes de usarlo en producción.
- Longitud de contexto no disponible: puede limitar aplicaciones que requieran ventanas largas.
- El repositorio tiene 300,3 GB, lo que requiere espacio de almacenamiento considerable para descargar todas las cuantizaciones.
- La model card indica que es un modelo de visión, pero no se confirma la presencia de archivos mmproj en este repositorio; verificar antes de usar capacidades multimodales.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3.8-27B-Med-Ablit-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/sci4ai/Qwen3.8-27B-Med-Ablit-Heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-Med-Ablit-Heretic-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Qwen3.8-27B-Med-Ablit-Heretic-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
