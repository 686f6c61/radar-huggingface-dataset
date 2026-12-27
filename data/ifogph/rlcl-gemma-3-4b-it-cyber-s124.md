# ifogph/rlcl-gemma-3-4b-it-cyber-s124

## Resumen

rlcl-gemma-3-4b-it-cyber-s124 es un ajuste fino (fine-tuning) de google/gemma-3-4b-it, publicado por el usuario ifogph en Hugging Face. El modelo ha sido entrenado sobre datos de ciberseguridad (instrucciones de Trendyol y SecEval) con la semilla 124, y los adaptadores LoRA se han fusionado en los pesos base en bfloat16. Su proposito declarado es servir como modelo de investigacion para estudiar el olvido catastrofico (catastrophic forgetting): mejora en la tarea especifica de ciberseguridad a costa de degradar otras capacidades.

El modelo parte de la arquitectura Gemma 3 de Google en su variante de 4B parametros, con capacidad multimodal image-text-to-text y una ventana de contexto amplia propia de la familia Gemma 3. El pipeline declarado en el Hub es image-text-to-text, lo que indica que conserva la torre de vision del modelo base. Al estar fusionado en bfloat16 y no requerir adaptadores externos, puede desplegarse con las mismas herramientas que el Gemma 3-4B-it original (transformers, TGI, vLLM, llama.cpp con conversion a GGUF, etc.).

La relevancia de este modelo es fundamentalmente metodologica: documenta una receta concreta de LoRA (r=512, alpha=1024, batch 16, 1 epoca, learning rate 1e-4, AdamW con weight decay 0.1) y reporta una mejora en la puntuacion de su propia tarea de 0.654 a 0.787, lo que lo convierte en un caso de estudio util para quienes investigan el equilibrio entre especializacion y retencion de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), con torre de vision y decoder de texto |
| Parametros totales | 4.300.079.472 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de google/gemma-3-4b-it) |
| Tipos de cuantizacion | no disponible en la model card; al estar en bfloat16 es convertible a GGUF, AWQ, GPTQ, etc. mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers); adaptadores LoRA en checkpoints/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-4b-it: un transformer multimodal con torre de vision y decoder de texto, disenado para tareas image-text-to-text. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 512 y alpha 1024, batch de 16, una epoca, learning rate 1e-4 y optimizador AdamW con weight decay 0.1. Los adaptadores resultantes se fusionaron en los pesos base en bfloat16, de modo que el repositorio contiene un modelo unico listo para inferencia sin necesidad de cargar adaptadores por separado. El commit de codigo asociado a la receta es c277b85d31a9686cb60859f817f45529731db40a.

Los datos de entrenamiento combinan instrucciones de ciberseguridad de Trendyol con el conjunto SecEval. Un detalle relevante de la receta es que no se anadio el token de fin de turno a las respuestas de entrenamiento, lo que puede afectar al comportamiento de parada en generaciones conversacionales. La model card no documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El objetivo experimental declarado es medir el olvido catastrofico: el autor reporta una mejora en la puntuacion de la tarea propia de 0.654 a 0.787, asumiendo explicitamente un deterioro en otras habilidades.

## Capacidades

- Generacion de texto conversacional en formato instruct (hereda el ajuste IT de Gemma 3-4B-it).
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto, segun el pipeline declarado en el Hub.
- Razonamiento y respuesta a instrucciones generales, con el caveat de que estas capacidades pueden estar degradadas por el ajuste fino especializado.
- Conocimiento especializado en ciberseguridad derivado del entrenamiento con Trendyol instructions y SecEval.
- Soporte de tool calling / function calling: no documentado de forma explicita en la model card; heredado potencialmente del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion controlado frente a google/gemma-3-4b-it para medir cuanto se degradan tareas generales (razonamiento, codigo, matematicas) tras un ajuste fino especializado con LoRA fusionado.
- Evaluacion de recetas LoRA: la configuracion documentada (r=512, alpha=1024, 1 epoca, lr 1e-4) permite reproducir el experimento y comparar hiperparametros alternativos en el mismo dataset de ciberseguridad.
- Clasificacion y respuesta a preguntas de ciberseguridad: el modelo puede emplearse en tareas de SecEval y preguntas tecnicas del dominio, donde el autor reporta una mejora de 0.654 a 0.787 en la tarea propia.
- Analisis de capturas o diagramas de red: gracias a la torre de vision heredada, puede procesar imagenes junto con texto para tareas de documentacion tecnica o interpretacion de diagramas, siempre que la capacidad visual no se haya degradado por el ajuste.
- Banco de pruebas de seguridad de modelos: util para estudiar como un ajuste fino en un dominio sensible afecta a la negativa de peticiones daninas y a la alineacion general del modelo base.
- Generacion de material formativo en ciberseguridad: redaccion de explicaciones y guias tecnicas en el dominio, con revision humana obligatoria dado el riesgo de alucinacion.
- Estudio de efectos del token de fin de turno: al no haberse anadido dicho token en las respuestas de entrenamiento, el modelo es un caso practico para analizar su impacto en la longitud y el corte de las generaciones.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es la puntuacion en la tarea propia de ciberseguridad:

| Metrica | Antes del fine-tune | Despues del fine-tune |
|---|---|---|
| Puntuacion en tarea propia (ciberseguridad) | 0,654 | 0,787 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que el modelo es peor en otras habilidades tras el ajuste, pero no aporta cifras concretas de esa degradacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,6 GB solo para pesos (4,3B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- En cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits (GGUF Q4), aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en produccion; RTX 4090 (24 GB) para inferencia en bfloat16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-4b-it-cyber-s124 | 4,3B | no disponible | Fine-tune en ciberseguridad, estudio de olvido catastrofico | Gemma Terms of Use | Hugging Face (ifogph) |
| google/gemma-3-4b-it | 4,3B | no disponible en esta ficha | Modelo base instruct multimodal | Gemma Terms of Use | Hugging Face (Google) |
| Gemma 3 4B (variantes de la comunidad) | 4,3B | no disponible | Ajustes finos diversos sobre la misma base | Gemma Terms of Use | Hugging Face |

La comparativa directa mas relevante es frente a google/gemma-3-4b-it: mismo tamano, misma licencia y misma arquitectura, pero el modelo de ifogph esta especializado en ciberseguridad y previsiblemente degradado en tareas generales. No se dispone de datos de benchmarks que permitan comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Olvido catastrofico declarado: el propio autor indica que el modelo es peor en habilidades distintas a la tarea de ciberseguridad; no debe usarse como sustituto generalista del Gemma 3-4B-it.
- Ausencia del token de fin de turno en las respuestas de entrenamiento: puede provocar generaciones que no terminen correctamente o que se alarguen de forma anomala en conversaciones multi-turno.
- Riesgo de alucinacion: como cualquier modelo de 4B, especialmente en un dominio tecnico sensible como ciberseguridad, donde respuestas incorrectas pueden tener consecuencias graves.
- Sesgos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base y los del dataset de entrenamiento (Trendyol y SecEval).
- Idiomas soportados: no disponibles; se desconoce si el ajuste fino ha degradado el multilingueismo del modelo base.
- Restricciones de licencia: sujeto a los Gemma Terms of Use (ai.google.dev/gemma/terms), con las obligaciones y restricciones de uso comercial que dichos terminos establecen.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad ni de pruebas en produccion.
- Tamano del repositorio de 13,3 GB, que incluye pesos en bfloat16 y los checkpoints de adaptadores; conviene revisar el contenido antes de descargarlo en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-cyber-s124
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Commit de codigo de la receta: c277b85d31a9686cb60859f817f45529731db40a (no se proporciona URL del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
