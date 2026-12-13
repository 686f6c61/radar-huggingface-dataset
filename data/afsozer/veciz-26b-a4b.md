# afsozer/Veciz-26B-A4B

## Resumen

Veciz-26B-A4B es un modelo de ajuste fino (finetune) especializado en reescritura y edición de texto en turco, desarrollado por el usuario afsozer sobre la base de google/gemma-4-26B-A4B-it. No es un asistente conversacional general, sino una herramienta de simplificación y pulido estilístico: convierte borradores turcos cargados de clichés, falsos contrastes, retórica burocrática o listas de viñetas en negrita en párrafos fluidos y llanos, preservando cifras, fechas, importes, abreviaturas, referencias legales y la orientación semántica del original.

El modelo hereda la arquitectura Mixture-of-Experts de su base, con 25.805.933.872 parámetros totales según los pesos en safetensors (aproximadamente 26B) y unos 4B parámetros activos por token, según indica el autor en la model card. El ajuste se realizó mediante LoRA y DPO, lo que sugiere una adaptación de bajo rango sobre el modelo base seguida de una fase de optimización de preferencias para alinear el estilo de salida.

Su relevancia es acotada pero concreta: cubre un nicho poco atendido como es la edición de estilo en turco para documentos administrativos, correos profesionales, comunicados internos y borradores legales. La licencia Apache 2.0 y el formato transformers/safetensors facilitan su integración en pipelines existentes. El repositorio tiene 51,6 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre base Gemma 4; ajuste fino con LoRA y DPO |
| Parametros totales | 25.805.933.872 (~26B) |
| Parametros activos | ~4B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una variante MLX Karma de 5/8 bits (~17 GB) en afsozer/Veciz-26B-A4B-MLX |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, una arquitectura Mixture-of-Experts con aproximadamente 26B parámetros totales y unos 4B activos por token, según la información del autor. Sobre esa base se aplicó un ajuste fino con LoRA (adaptación de bajo rango) y una fase de DPO (Direct Preference Optimization) orientada a preferir reescrituras limpias, fluidas y fieles al contenido factual del original frente a variantes más retóricas o artificiales.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, la configuración de LoRA (rango, alpha, módulos objetivo) ni los hiperparámetros de DPO. Tampoco se especifica si se congelaron los pesos base o se fusionaron los adaptadores. La innovación técnica declarada es de comportamiento, no de arquitectura: el modelo elimina patrones artificiales (preguntas retóricas, falsos contrastes, cierres aforísticos, encabezados en negrita) y conserva entidades concretas sin añadir hechos, URLs ni firmas nuevas, además de mantener la puntuación turca moderna y evitar el truncamiento o la summarización en documentos largos.

## Capacidades

- Reescritura y simplificación de texto en turco: transforma borradores densos o burocráticos en prosa fluida y llana.
- Edición estilística: elimina clichés, falsos contrastes, preguntas retóricas, cierres aforísticos y listas de viñetas en negrita.
- Preservación de entidades: mantiene cifras, fechas, importes, abreviaturas, artículos de ley y la orientación semántica del original.
- Modo de protección: si el texto ya es claro y natural, respeta la voz del autor y los términos técnicos cuando se le pide conservarlos.
- Procesamiento de documentos completos: según el autor, no tiende a resumir ni a recortar la parte final en textos largos.
- Puntuación turca moderna.
- Entrada multimodal image-text-to-text heredada de la base Gemma 4 (etiqueta del repositorio), aunque la model card no documenta casos de uso de visión.
- No está diseñado como asistente conversacional general; su uso previsto es la edición directa de texto.

## Casos de uso

- Edición de comunicados internos: el modelo convierte anuncios corporativos ampulosos en avisos técnicos directos, como muestra el ejemplo de la actualización de PostgreSQL con ventana de mantenimiento y hora límite de despliegue.
- Correos profesionales: reescribe mensajes excesivamente corteses en correos breves y accionables, conservando fechas de entrega e importes presupuestarios.
- Borradores legales y administrativos: simplifica párrafos de demandas y escritos manteniendo referencias a artículos y fechas, útil para despachos que preparan versiones legibles para clientes.
- Documentación pública y memorias institucionales: transforma listas de datos en negrita en párrafos narrativos con las mismas cifras, adecuado para informes anuales y notas de prensa.
- Redacción periodística: limpia textos con retórica vacía y cierres aforísticos, preservando datos verificables y sin introducir hechos nuevos.
- Normalización de estilo en pipelines editoriales: integración como paso de post-proceso sobre borradores generados por otros modelos o redactados por humanos, con el objetivo de homogeneizar el registro.
- Localización de contenido turco: adaptación de materiales traducidos que suenan artificiales en turco, manteniendo terminología técnica cuando se solicita modo de protección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 52 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 80 GB o multi-GPU.
- Cuantización de 8 bits: aproximadamente 26 GB de pesos, viable en una A100 40 GB o H100.
- Cuantización de 4 bits: en torno a 13-15 GB de pesos, ajustable en una RTX 4090 (24 GB) con margen para contexto moderado.
- Variante oficial MLX Karma 5/8 bits: ~17 GB según el autor, pensada para Apple Silicon.
- GPUs recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB para 8 bits; RTX 4090 o L40S para 4 bits.
- Despliegue: transformers de forma nativa; vLLM y TGI para serving con soporte MoE; llama.cpp/Ollama si se generan GGUF (no publicados en el repositorio principal); MLX para Apple Silicon.
- Latencia y throughput: no disponibles; al ser MoE con ~4B activos, el coste por token debería ser inferior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veciz-26B-A4B | ~26B totales, ~4B activos | no disponible | Reescritura y edición en turco (LoRA + DPO) | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | ~26B totales, ~4B activos | no disponible | Asistente general multimodal | Gemma (términos propios) | Hugging Face |
| afsozer/Veciz-12B | ~12B (según nombre) | no disponible | Reescritura en turco, versión compacta | no disponible | Hugging Face |
| afsozer/Veciz-26B-A4B-MLX | ~26B totales | no disponible | Variante cuantizada 5/8 bits para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: no es un asistente general; su uso fuera de la reescritura en turco puede dar resultados pobres.
- Idioma único: solo turco según la etiqueta del repositorio; no hay evidencia de calidad en otros idiomas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en documentos muy largos pese a la afirmación del autor sobre el procesamiento completo.
- Riesgo de alucinación: aunque el modelo está entrenado para no añadir hechos, URLs ni firmas, no hay garantía formal; en contextos legales o financieros requiere revisión humana.
- Sin benchmarks publicados: no hay métricas objetivas de fidelidad, preservación de entidades ni calidad estilística.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma tiene sus propios términos de uso; conviene verificar la compatibilidad para uso comercial.
- Sin datos sobre sesgos: no se documenta la composición del dataset de ajuste ni posibles sesgos estilísticos o culturales.
- Fecha de creación futura (diciembre de 2026) y metadatos incompletos: conviene tratar la información del autor con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsozer/Veciz-26B-A4B
- Variante MLX: https://huggingface.co/afsozer/Veciz-26B-A4B-MLX
- Modelo compacto: https://huggingface.co/afsozer/Veciz-12B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
