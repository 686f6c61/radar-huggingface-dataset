# chrisvee/reax-r2-cand-A343

## Resumen

Reax-r2-cand-A343 es un modelo de lenguaje de 30.697.345.340 parámetros (aproximadamente 30,7 mil millones) publicado por el usuario chrisvee en Hugging Face. Se trata de un "weight-space soup" (mezcla de pesos) de dos fine-tunes propios del modelo base MachinePulseAI/karpo-decision-31B, con una proporción declarada de 0,85 sobre el fine-tune derivado de karpo y 0,15 sobre uno denominado "Jeffan". La model card es extremadamente escueta y remite a un fichero de linaje (reax-lineage.json) para más detalle.

El modelo se presenta con arquitectura gemma4_text según las etiquetas de Hugging Face, lo que sugiere una familia derivada de Gemma 4 adaptada a texto. Está pensado para generación de texto y conversación, se distribuye en formato safetensors con licencia Apache 2.0 y declara compatibilidad con endpoints.

Su relevancia es limitada y experimental: no acumula descargas ni interacciones, no publica benchmarks ni documentación técnica sustancial, y su interés principal reside en ser un ejemplo de técnica de model souping aplicada sobre un fine-tune de 31B. Para producción conviene tratarlo con cautela hasta disponer de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_text (transformer decoder-only, segun etiquetas) |
| Parametros totales | 30.697.345.340 (~30,7B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una mezcla en el espacio de pesos (weight-space soup) de dos fine-tunes propios del modelo base MachinePulseAI/karpo-decision-31B. La proporción declarada es 0,85 para el fine-tune derivado de karpo y 0,15 para el denominado Jeffan, con la configuración de karpo como base. La model card remite a un fichero reax-lineage.json para reconstruir el linaje exacto de las mezclas.

No se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta gemma4_text apunta a una arquitectura transformer decoder-only de la familia Gemma 4, pero no hay confirmación técnica en la documentación proporcionada. Tampoco se detalla la estrategia de mezcla (media aritmética, TIES, DARE, etc.) más allá de la proporción indicada.

## Capacidades

- Generación de texto y conversación multi-turno, según la pipeline declarada (text-generation, conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base karpo-decision-31B, sin evaluación publicada.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints declarada en las etiquetas del repositorio.

## Casos de uso

- Experimentación con model souping: el modelo sirve como caso práctico para estudiar cómo afecta la mezcla de pesos (0,85/0,15) al comportamiento de un fine-tune de 31B frente a sus componentes individuales.
- Generación de texto conversacional en entornos de investigación: puede desplegarse para prototipos de chat donde se requiera un modelo de ~31B con licencia Apache 2.0 y sin restricciones comerciales declaradas.
- Base para fine-tuning posterior: al ser un modelo de tamaño medio-grande con licencia permisiva, puede emplearse como punto de partida para adaptaciones de dominio, aunque sin garantías de calidad por falta de benchmarks.
- Evaluación comparativa de linajes: útil para reproducir y comparar el efecto de distintas proporciones de mezcla sobre el modelo karpo original.
- Despliegue en pipelines de generación de texto con transformers: compatible con la librería transformers y con endpoints, lo que facilita su integración en servicios de inferencia estándar.
- Estudio de robustez y alucinación: al no publicarse evaluaciones, puede usarse en trabajos que midan la fiabilidad de modelos souped frente a sus bases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 61,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 31-35 GB, viable en GPUs de 40-48 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 16-20 GB, potencialmente viable en RTX 4090 (24 GB) con contexto limitado.
- GPUs recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU (2x RTX 4090/3090) para FP16.
- Cabe en consumer GPU: sí, en RTX 4090 o RTX 3090 con cuantización de 4 bits y contexto moderado; no en FP16.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si la arquitectura gemma4_text está soportada por dichas herramientas; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chrisvee/reax-r2-cand-A343 | ~30,7B | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| MachinePulseAI/karpo-decision-31B (base) | ~31B | no disponible | no disponible | Hugging Face |
| Gemma 2 27B | 27B | 8K | Gemma license | Hugging Face, ampliamente usado |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación con Gemma 2 27B y Qwen2.5 32B es orientativa por tamaño y licencia; no hay datos de rendimiento de reax-r2-cand-A343 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, razonamiento o seguridad.
- Model card mínima: no se documentan datos de entrenamiento, idiomas ni contexto, lo que dificulta evaluar sesgos y alucinaciones.
- Riesgo de alucinación desconocido: al ser una mezcla de fine-tunes sin evaluación, el comportamiento puede degradarse respecto a los modelos originales.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingüe adecuado.
- Licencia Apache 2.0 declarada, pero el modelo base karpo-decision-31B podría tener condiciones adicionales no reflejadas; conviene verificar su licencia antes de uso comercial.
- Modelo sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026: no hay comunidad ni soporte.
- Compatibilidad de despliegue no verificada con vLLM, TGI o llama.cpp para la arquitectura gemma4_text.

## Enlaces

- Hugging Face: https://huggingface.co/chrisvee/reax-r2-cand-A343
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Fichero de linaje referenciado en la model card: reax-lineage.json (en el repositorio del modelo)
