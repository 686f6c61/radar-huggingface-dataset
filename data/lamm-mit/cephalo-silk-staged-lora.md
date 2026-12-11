# lamm-mit/cephalo-silk-staged-lora

## Resumen

Cephalo-Silk staged LoRA es un adaptador PEFT de tipo LoRA publicado por el grupo LAMM del MIT (lamm-mit) que se acopla sobre un checkpoint multimodal de la familia Cephalo, un modelo vision-language entrenado para el análisis de imágenes de estructuras proteicas. El adaptador se ha entrenado en dos etapas (de lo general a lo específico, "general-to-spider") para responder preguntas sobre propiedades moleculares a partir de renderizados de estructuras de proteínas, en el marco del manuscrito *Cephalo-Silk: Protein Image-Property Analysis through General-to-Spider Vision–Language Adaptation*.

Se trata de un adaptador de segunda etapa: no funciona directamente sobre el checkpoint Cephalo original, sino sobre el modelo base fusionado `lamm-mit/Cephalo_protein_predict_all_losstrack50_splitbyProtein_general-merged_Epoch4`, que en el momento de la publicación figura como privado. El adaptador tiene rango LoRA 8 y alpha 16, y un tamaño de repositorio de 0,1 GB.

Su relevancia es acotada y de investigación: es un artefacto experimental asociado a un artículo, con licencia y condiciones de redistribución pendientes de revisión, sin datos de benchmarks publicados en la información disponible y sin validación de carga e inferencia completada según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal tipo mllama / Cephalo vision-language |
| Parametros totales | no disponible (adaptador LoRA de rango 8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (redistribución pendiente de revisión) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rango 8 y alpha 16, pensado para inyectarse en un modelo base multimodal de la familia Cephalo, que sigue una arquitectura tipo mllama (vision-language con codificador de imagen y decodificador de lenguaje). El modelo base declarado es el checkpoint fusionado de proteínas generales `lamm-mit/Cephalo_protein_predict_all_losstrack50_splitbyProtein_general-merged_Epoch4`, derivado de un entrenamiento histórico en el checkpoint `checkpoint-13720`.

El entrenamiento se plantea en dos etapas ("general-to-spider staged fine-tuning"): primero una fase general sobre preguntas y respuestas de proteínas y después una fase específica orientada a la tarea de análisis imagen-propiedad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card advierte explícitamente de que el adaptador no debe describirse como reproducible de forma independiente mientras el modelo base fusionado no sea accesible o no exista un procedimiento determinista de reconstrucción probado.

## Capacidades

- Respuesta a preguntas (QA) sobre propiedades moleculares a partir de imágenes de estructuras proteicas.
- Procesamiento multimodal imagen-texto: entrada de renderizados estructurales y generación de texto.
- Razonamiento guiado sobre propiedades derivadas de la secuencia, con formato de respuesta corta y etiquetas estrictas.
- Fine-tuning especializado sobre un modelo base de proteínas ya ajustado, orientado a tareas de clasificación y QA.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No consta modo thinking, visión general, audio ni otras capacidades especiales más allá del dominio proteico.

## Casos de uso

- Investigación en predicción de propiedades moleculares: el adaptador permite evaluar si un modelo vision-language puede inferir propiedades fisicoquímicas a partir de renderizados de estructuras proteicas, como parte del estudio comparativo del manuscrito.
- Reproducción de experimentos académicos: sirve para replicar las respuestas guardadas en el repositorio de benchmark `cephalo-silk-protein-qa`, que incluye respuestas de QA, scripts de puntuación y sumas de verificación de los pesos del adaptador.
- Análisis de formato y cumplimiento de etiquetas: útil para estudiar la precisión de etiquetas cortas estrictas, que según la model card incluye el cumplimiento de formato y no mide comprensión mecanística.
- Evaluación de estrategias de fine-tuning en dos etapas: permite comparar el enfoque "general-to-spider" frente a un ajuste directo sobre el modelo base.
- Docencia y divulgación sobre modelos multimodales en biología estructural: como ejemplo práctico de adaptación LoRA sobre un modelo VLM especializado en proteínas.
- Auditoría de artefactos de investigación: la suma SHA-256 de los pesos permite verificar la integridad del adaptador en pipelines de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un repositorio de benchmark privado hasta su aprobación y advierte de que la precisión de etiquetas cortas estrictas incluye el cumplimiento de formato y no constituye una medida directa de comprensión mecanística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base multimodal Cephalo, no del adaptador (0,1 GB).
- GPU recomendadas: no disponible; el modelo base es de tipo mllama y probablemente requiere GPU de centro de datos (A100, H100) para inferencia cómoda, aunque no se confirma en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` con el modelo base multimodal y su procesador compatible; no consta soporte validado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la validación de carga e inferencia no está completada según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cephalo-silk-staged-lora (este) | LoRA sobre Cephalo VLM | rango 8, alpha 16 | no disponible | no disponible | adaptador público; base fusionado privado |
| Cephalo (familia base) | VLM para proteínas | no disponible | no disponible | no disponible | checkpoints públicos en lamm-mit |
| Alternativas VLM para proteínas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El adaptador es de segunda etapa y requiere el modelo base fusionado, que figura como privado; no es reproducible de forma independiente según la propia model card.
- La validación de carga e inferencia no está completada.
- Licencia y permisos de redistribución pendientes de revisión; no se autoriza su uso comercial sin confirmación.
- Los renderizados estructurales no son mediciones experimentales de propiedades fisicoquímicas derivadas de la secuencia; riesgo de interpretar erróneamente las salidas.
- La precisión de etiquetas cortas estrictas incluye el cumplimiento de formato y no mide comprensión mecanística.
- Sin datos publicados sobre sesgos, alucinación, idiomas o contexto.
- El repositorio de benchmark y evaluación es privado hasta su aprobación, lo que limita la verificación externa.
- Uso previsto exclusivamente de investigación; no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/lamm-mit/cephalo-silk-staged-lora
- Modelo base: https://huggingface.co/lamm-mit/Cephalo_protein_predict_all_losstrack50_splitbyProtein_general-merged_Epoch4
- Adaptador original de Wei Lu: https://huggingface.co/wlululu/cephalo-silk-staged-lora/tree/ead3cbeebed6d3ab3de236a122f8891da78ff53c
- Repositorio de benchmark (público según la model card): https://github.com/lamm-mit/cephalo-silk-protein-qa
- Repositorio de benchmark original (privado hasta aprobación): https://github.com/wlululu/cephalo-silk-protein-qa
